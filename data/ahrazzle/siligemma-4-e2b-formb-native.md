# ahrazzle/SiliGemma-4-E2B-FormB-Native

## Resumen

SiliGemma-4-E2B-FormB-Native es una implementación bare-metal en C++20 y CUDA `sm_86` del modelo `google/gemma-4-E2B-it`, publicada por Moissanite Labs / Foundation-0 (usuario `ahrazzle`). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: un archivo binario de pesos `.slgb` junto con una suite de kernels CUDA que elimina por completo Python, PyTorch, `transformers` y `cuBLAS` en el momento de la decodificación, empaquetando el modelo de texto completo en una arena estática de GPU de 2.744,94 MiB (2,68 GiB) con contexto de 128K y cero asignaciones dinámicas.

El modelo base subyacente es Gemma 4 E2B instruct, del que hereda la licencia Apache 2.0. El checkpoint original contiene 4.647.449.891 parámetros de texto; la versión empaquetada poda 60 tensores muertos (`k_proj`, `v_proj`, `k_norm` de las capas 15 a 34), ahorrando 18.880.512 parámetros, y cuantiza los lineales vivos a `4.5 bpw` con un esquema propio denominado `A_16 Block-H4`.

La relevancia de esta ficha radica en su enfoque de ingeniería: decodificación sin derrames de registros (`0 B` stack, `0 B` spill, `0 LDL`/`STL` en SASS), reducciones de `0 ULP`, corrección SECDED con canarios de inyección de fallos y un bucle recurrente `U-4` en las capas 25 a 33 que añade profundidad efectiva sin coste adicional de caché KV. Es un caso atípico dentro del ecosistema Hugging Face, orientado a despliegues de inferencia con restricciones severas de memoria y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con bucle recurrente `U-4` en capas 25-33 y hub steering Cayley-Woodbury en capas 10-14; runtime bare-metal C++20/CUDA `sm_86` |
| Parametros totales | 4.647.449.891 (checkpoint de texto del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (arena estática `kArena128K`) |
| Tipos de cuantizacion | `A_16 Block-H4` a 4.5 bpw (lineales vivos y `lm_head`); `BF16` para `embed_tokens`; `FP32` para normas y escalares; `BF16` para controladores `U-4` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de `google/gemma-4-E2B-it`) |
| Formato de pesos | `.slgb` (archivo binario propietario, `gemma4_formb_g32.slgb`, 2.094.062.080 B, cabecera CRC-32 `flags=3`); no compatible con `safetensors` ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer Gemma 4 de la variante E2B instruct. Sobre esa arquitectura, el artefacto Form B introduce dos modificaciones estructurales en el grafo de inferencia. En primer lugar, las capas 10 a 14 comparten un hub de steering mediante la identidad de Cayley-Woodbury, con una matriz `8x8` en memoria constante (`c_wb_inv_256b`, 256 B) que preserva las normas de fila con una deriva de `3.672e-9` y un sobrecoste de latencia del `+13,11%` (de 65,13 a 73,67 µs con `D=1536`). En segundo lugar, las capas 25 a 33 forman un bucle recurrente `U-4` con controladores `BF16` de rango 16 (2.695.680 parámetros, 5,14 MiB) que añade profundidad efectiva sin escribir bytes de caché KV (`K=1` diff `= 0.0`), con un factor de contracción estable de `rho_hat = 0.1062` en CUDA y `0.1228` en Torch, muy por debajo del umbral de 0.6180.

El empaquetado cuantiza 276 lineales vivos a `A_16 Block-H4` con grupo `g=32` y 4.5 bpw (1.055.711.232 B), más una sombra de `lm_head` a 4.5 bpw (226.492.416 B) con 142.467.072 codewords y 71.233.536 escalas. La verificación SECDED `[16, 11, 4]` protege el plano de paridad LSB de `A_16` (máscara `0x11111111`) y reporta cero errores de síndrome sobre el total de codewords. Los 20 kernels compilan con `nvcc -arch=sm_86 -O3 --Werror all-warnings`, `max_registers = 48`, `0 B` de pila y cero instrucciones `LDL`/`STL`. No se documenta en la información disponible ningún proceso de RLHF, DPO ni dataset de entrenamiento adicional: el autor no entrena el modelo, solo lo empaqueta y lo ejecuta.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct `google/gemma-4-E2B-it`.
- Decodificación con contexto largo de hasta 128K tokens en una arena estática de GPU, sin asignaciones dinámicas durante más de 1.000 pasos.
- Verificación de integridad de pesos en tiempo de carga mediante CRC-32 y SECDED, con canarios de inyección de fallos (`HoloSphereRazorCanary64`).
- Transferencia asíncrona de `embed_tokens` por DMA (`17.920 B/token` en pinned PLE H2D) con un `+0,01%` de parada de DMA (de 11,1712 a 11,1729 ms).
- Control de vocabulario fail-closed con `bos=2` y comprobación de `< 262.144` entradas.
- Profundidad efectiva ampliable en tiempo de inferencia mediante el bucle `U-4` (`K=1`, `K=2`, `K=3`), con slots de controlador inicializados a identidad exacta hasta que se carguen controladores calibrados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Inferencia de baja latencia en GPUs `sm_86` con presupuesto de VRAM ajustado: el artefacto cabe en 2.744,94 MiB estáticos, lo que permite desplegar un modelo de 4.647 millones de parámetros con contexto de 128K en tarjetas donde el stack PyTorch no cabría con esa ventana.
- Servicio de chat en inglés con contexto documental largo: la arena de 128K admite conversaciones multi-turno o documentos extensos sin reasignación de memoria, útil en asistentes de lectura de contratos o informes.
- Despliegue embebido o en contenedores mínimos: al enlazar solo contra `linux-vdso`, `libstdc++`, `libm`, `libgcc_s`, `libc` y el cargador dinámico, el binario evita la dependencia de Python y de `transformers`, simplificando la imagen de contenedor.
- Entornos con requisitos de integridad de datos: la verificación SECDED sobre 142.467.072 codewords y los canarios de inyección de fallos permiten detectar corrupción de pesos en memoria, adecuado para auditoría o cómputo de confianza.
- Evaluación de investigación sobre profundidad recurrente: el bucle `U-4` con `K` configurable permite medir el efecto de capas recurrentes sobre la perplejidad (`WT2_test` de 5,410329 a 5,202459 nats entre `K=1` y `K=2`) sin coste de caché KV.
- Benchmarking de kernels CUDA: la suite `siligemma_bench_sm86` con reducciones de `0 ULP` (`tree_reduce_128_sm86`) sirve como referencia para validar compiladores y arquitecturas `sm_86`.
- Pruebas de paridad entre backends: el par Form A (`ahrazzle/SiliGemma-4-E2B-FormA`, cargable con `transformers`) y Form B permite comparar resultados entre el stack PyTorch y el runtime bare-metal.

## Benchmarks y rendimiento

Los datos disponibles proceden de la evaluación Stage-1 en Torch/CUDA del autor. El binario `.slgb` distribuido inicializa el controlador `U-4` a identidad exacta (`wf=0, wg=0, mq=0`), por lo que `K=2` produce `h_out = h_in` hasta que se carguen controladores calibrados; las cifras de Countdown y GSM8K se obtuvieron en el arnés PyTorch de Stage-1.

| Benchmark | `K=1` (35L) | `K=2` (44L, 0 B KV extra) | `K=3` (53L) | Delta `K=1 -> K=2` |
|---|---|---|---|---|
| `WT2_test` (16x256) NLL, Torch | 5,410329 | 5,202459 | 5,199883 | -0,207870 nats (`rho_hat = 0,1228`) |
| `WT2_test` (16x256) NLL, CUDA | 5,412680 | 5,205190 | 5,217070 | -0,207490 nats |

| Métrica de ingeniería | Valor |
|---|---|
| Deriva de norma en hub steering (CUDA / Torch) | `1.308e-9` / `2.058e-7` |
| Sobrecoste de latencia del hub steering | `+0,19%` (11,180 a 11,201 ms) |
| Delta NLL del hub steering (`WT2_test`) | -0,038026 nats |
| Parada de DMA por PLE | `+0,01%` (11,1712 a 11,1729 ms) |
| Deriva de norma Cayley-Woodbury `8x8` | `3.672e-9` |
| Sobrecoste AB/BA Cayley-Woodbury | `+13,11%` (65,13 a 73,67 µs, `D=1536`) |
| Factor de contracción `U-4` (CUDA / Torch) | `0,1062` / `0,1228` (umbral 0,6180) |
| Errores de síndrome SECDED | 0 sobre 142.467.072 codewords |
| Reparaciones LSB SEC / trampas DED / canarios | 3/3 / 3/3 / 1/1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.744,94 MiB (2,68 GiB) de asignación estática de GPU para el contexto de 128K, con cero asignación dinámica adicional durante más de 1.000 pasos de decodificación.
- Arquitectura de GPU requerida: `sm_86` (Ampere consumer y profesional). Los kernels se compilan con `nvcc -arch=sm_86`, por lo que no hay binarios para `sm_80`, `sm_89`, `sm_90` ni arquitecturas anteriores.
- GPU compatibles por arquitectura: RTX 3090, RTX 3080, RTX 3070, A10, A40, RTX A4000/A5000/A6000 y demás tarjetas `sm_86`. No se documenta soporte para A100 (`sm_80`), H100 (`sm_90`) ni RTX 4090 (`sm_89`) sin recompilación.
- Cabe en GPU consumer: sí, en cualquier tarjeta `sm_86` con al menos 3.072 MiB de VRAM libre, dado que el autor verifica el ajuste con el límite `<= 3.072 MiB`.
- Opciones de despliegue: exclusivamente el binario `siligemma_bench_sm86` y el runtime bare-metal del repositorio `Moissanite-Labs/siligemma`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.slgb` no es cargable por `transformers`. Para el stack estándar existe el hermano Form A (`ahrazzle/SiliGemma-4-E2B-FormA`).
- Latencia y throughput: no se publica throughput de tokens por segundo. Se documentan latencias parciales: 11,180 a 11,201 ms con hub steering activo y 65,13 a 73,67 µs para la operación Cayley-Woodbury `8x8` con `D=1536`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| SiliGemma-4-E2B-FormB-Native | 4.647.449.891 (texto) | 128K | `A_16 Block-H4` 4.5 bpw | Apache 2.0 | Bare-metal C++20/CUDA `sm_86` | Hugging Face, 832 descargas |
| SiliGemma-4-E2B-FormA | 4.647.449.891 (texto) | no disponible | no disponible | Apache 2.0 | PyTorch / `transformers` | Hugging Face |
| google/gemma-4-E2B-it | 4.647.449.891 (texto) | no disponible en la información | `BF16` original | Apache 2.0 (con términos de uso de Gemma) | PyTorch / `transformers` | Hugging Face |

La comparativa se limita al linaje Gemma 4 E2B porque la información proporcionada no incluye datos verificables de otros modelos de tamaño similar. No se dispone de cifras de MMLU, HumanEval ni GSM8K para ninguno de los tres, por lo que la comparación se restringe a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El artefacto distribuido inicializa el controlador `U-4` a identidad exacta (`wf=0, wg=0, mq=0`): con `K=2` el resultado es `h_out = h_in` hasta que se carguen controladores calibrados, de modo que la mejora de perplejidad documentada no se reproduce con el binario tal cual.
- Las cifras de Countdown y GSM8K citadas en la model card se obtuvieron en el arnés PyTorch de Stage-1, no en el runtime bare-metal, lo que limita su validez como benchmark del artefacto final.
- Solo se declara inglés (`en`) como idioma soportado; no hay evidencia de capacidades multilingües.
- El formato `.slgb` es propietario y no es compatible con `safetensors`, GGUF ni `transformers`; el modelo no se puede cargar con las herramientas estándar del ecosistema.
- Los kernels solo compilan para `sm_86`; no hay binarios para A100, H100 ni RTX 4090 sin recompilación manual y sin garantía de que los límites de registros (`max_registers = 48`) y la ausencia de spill se mantengan en otras arquitecturas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad; al heredar el comportamiento del modelo base, arrastra los sesgos de `google/gemma-4-E2B-it` sin mitigaciones adicionales declaradas.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card enlaza los términos de uso de Gemma de Google; conviene verificar las condiciones de uso comercial del modelo base antes de un despliegue en producción.
- El repositorio tiene 0 likes y 832 descargas en el momento de la consulta, sin revisión independiente de terceros sobre las afirmaciones de rendimiento.
- No se documenta soporte de tool calling, agentes, visión ni audio, por lo que no debe asumirse ninguna de estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormB-Native
- Colección Siliquant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siligemma
- Licencia: https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Hermano Form A (PyTorch): https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormA
