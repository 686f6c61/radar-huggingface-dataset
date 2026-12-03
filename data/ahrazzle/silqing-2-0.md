# ahrazzle/Silqing-2.0

## Resumen

Silqing 2.0 es una release de inferencia en CUDA `sm_86` e Intel AVX-512 para el modelo `thinkingmachines/Inkling-2-Mini`, desarrollada por Moissanite Labs / Foundation-0 (usuario `ahrazzle`). No se trata de un modelo entrenado desde cero, sino de una reimplementación bare-metal orientada al rendimiento y a la precisión numérica que reutiliza el archivo de pesos cuantizados `.slqi` de 11.239 GiB de su predecesor `ahrazzle/Silqing`, junto con el `config.json` exacto del modelo upstream. El modelo base es un transformer con mezcla de expertos (MoE) de 26.390B parámetros totales (26.07B de texto) con 5.35B activos con `K=3`, 24 capas físicas y un núcleo recurrente de 12 capas en el rango L6..17.

La aportación técnica principal de la versión 2.0 es un anillo de caché KV cuantizado con rotación ortogonal exacta `H_8 x Had.16.3` sobre vectores de `head_dim = 128`, con centroides Lloyd-Max simétricos calibrados exclusivamente sobre `wikitext-2-raw-v1/validation`. Esto permite comprimir la caché KV de 32.768 tokens en 226,62 MiB (perfil `3bK/3bV`) o 189,62 MiB (perfil `3bK/2bV`), con una tasa de retención del 100% (40/40) en pruebas Passkey Needle.

El interés de esta ficha reside en que documenta una técnica de cuantización de KV cache y una implementación de inferencia de bajo nivel (kernels CUDA con cero spill de registros, rutas AVX2/AVX-512 para expertos en CPU) que puede servir de referencia a quien necesite desplegar modelos MoE grandes en hardware consumer. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (24 capas físicas, loop core de 12 capas en L6..17) |
| Parámetros totales | 26.390B (26.07B de texto) |
| Parámetros activos | 5.35B con `K=3` |
| Longitud de contexto | 32.768 tokens (`K=3`); el perfil `3bK/2bV` permite 128K en 681,62 MiB de caché KV |
| Tipos de cuantización | Pesos en archivo `.slqi` (11.239 GiB); KV cache en `3bK/3bV` (3,0625 bpw) y `3bK/2bV` (2,5625 bpw) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (archivo propietario de SiliQuant); no se indica disponibilidad de safetensors ni GGUF |
| Expertos por capa | 128 enrutados, top-8 |
| `head_dim` | 128 |
| `use_value_norm_no_gamma` | `true` |
| Tensores `k_bias` de texto | 0 |
| Librería | `custom-cuda` |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un transformer con mezcla de expertos que combina 24 capas físicas con un núcleo recurrente de 12 capas (L6..17) que se ejecuta en bucle, lo que reduce el número de parámetros únicos manteniendo profundidad efectiva. Cada capa enruta tokens a 128 expertos con top-8 y `K=3` expertos activos en la configuración de referencia, resultando en 5.35B parámetros activos sobre 26.39B totales. La proyección `W_o` del núcleo recurrente se mantiene en BF16 sin cuantizar (168 tensores).

Silqing 2.0 no entrena el modelo: reempaqueta los pesos en el archivo `.slqi` (bit-idéntico al de Silqing 1.0, 12.067.738.528 bytes, repack de 0,0 s) y sustituye la ruta de inferencia. Las innovaciones técnicas documentadas incluyen: (1) una transformación ortogonal de entrada plana `R = 1/√128 (H_8 ⊗ I_16) diag(s) (I_8 ⊗ Had.16.3) diag(d)` aplicada a cada vector clave y valor, verificada como ortogonal exacta (`R^T R = I_128`, `crest² = 1`); (2) centroides Lloyd-Max simétricos calibrados solo sobre validación de wikitext-2; (3) una división de mantisa BF16 en tres términos (`a_hi + a_mid + a_lo`) para la proyección `W_o`, que recupera precisión FP32 de 24 bits sin cargas extra de pesos; (4) fusión de particiones split-KV con online-softmax en FP64; (5) kernels CUDA `sm_86` con cero spill de registros (40 kernels principales y 141 de benchmark/compartidos, todos ≤48 registros, 0 B de spill, 0 instrucciones LDL/STL); y (6) rutas AVX2/AVX-512 para el pool de expertos fríos en CPU, con transposición 16x16 y protección de saturación `VPMADDUBSW` fail-closed para `u ≤ 128`.

## Capacidades

- Generación de texto en inglés con un modelo MoE de 26.39B parámetros y 5.35B activos.
- Razonamiento multi-paso y matemáticas: se reportan evaluaciones en GSM8K y Countdown, aunque con deltas de calidad medidos frente a la referencia FP32.
- Recuperación de contexto largo: 100% (40/40) en Passkey Needle a longitudes de 1.024 y 2.048 tokens con cinco profundidades, sobre ambos perfiles de KV cuantizado.
- Inferencia con caché KV cuantizada de forma agresiva (hasta 2,5625 bpw) manteniendo paridad numérica cercana a FP32.
- Ejecución híbrida GPU/CPU: expertos calientes en GPU `sm_86` y expertos fríos en CPU con rutas AVX2/AVX-512.
- Verificación de integridad de cómputo mediante Freivalds sobre `GF(2^61 - 1)` (64/64 exactos) y trampas de seguridad SECDED/IRIS.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de contexto largo en GPU consumer: el perfil `3bK/3bV` permite ejecutar 32.768 tokens de contexto dentro de 6,122 GiB de VRAM estática en una RTX 3080 Laptop de 8 GiB, lo que habilita asistentes de documento largo en portátiles con GPU de gama media.
- Servicio de inferencia con caché KV comprimida: con 189,62 MiB para 32K tokens en el perfil `3bK/2bV`, se pueden mantener muchas sesiones concurrentes en memoria, útil para servidores de chat multi-usuario con presupuesto de VRAM ajustado.
- Recuperación aumentada (RAG) sobre corpus extensos: la retención del 100% en Passkey Needle a 1.024 y 2.048 tokens con cinco profundidades respalda casos de recuperación de pasajes largos dentro de la ventana de contexto.
- Inferencia híbrida CPU/GPU en equipos sin GPU de datacenter: la ruta AVX2/AVX-512 para expertos fríos permite ejecutar el MoE en un portátil con Core i9-11900H y RTX 3080, sin necesidad de A100 ni H100.
- Evaluación de técnicas de cuantización de KV: el repositorio documenta paridad numérica frente a FP32 (1,371e-05 en B=1, 3,529e-05 en B=2) y sirve como banco de pruebas reproducible para investigadores que estudien rotaciones Hadamard y centroides Lloyd-Max.
- Integración en pipelines de inferencia de baja latencia: los kernels `sm_86` con cero spill y la fusión split-KV en FP64 reducen el error de paridad 29,9x en B=2, lo que es relevante en decodificación especulativa y generación por lotes donde la estabilidad numérica afecta a la calidad.
- Prototipado de modelos MoE en hardware de consumo: con 134,07 tok/s en B=16 K=3, el modelo es viable para pruebas de concepto y desarrollo local antes de migrar a infraestructura mayor.

## Benchmarks y rendimiento

Los datos proceden de mediciones en vivo sobre una NVIDIA GeForce RTX 3080 Laptop GPU (8 GiB, sm_86) e Intel Core i9-11900H, con `t_max_per_b = 64`.

| Métrica | Resultado | Referencia |
|---|---|---|
| Paridad FP32, B=1 | 1,371e-05 | — |
| Paridad FP32, B=2 (pos=0..259) | 3,529e-05 | 1,055e-03 antes de la cura (29,9x mejor) |
| Paridad FP32, B=1 (pos=0..1030, dist≥1024) | 8,392e-05 | — |
| Paridad FP32, B=16 | 2,131e-04 (16/16 top-1) | — |
| Passkey Needle (L=1024/2048, 5 profundidades) | 100,00% (40/40) | — |
| WT2 (diferencia en nats) | +0,0124 | — |
| Countdown (diferencia en nats) | +0,0009 | — |
| GSM8K con KV cuantizada `3bK/3bV` | +0,0258 nats vs FP32 KV | 0,0058 por encima del objetivo de +0,02 |
| Throughput B=1 K=3 | 36,47 tok/s (cold_stall 0,3439) | 39,34 tok/s con KV FP32 |
| Throughput B=16 K=3 | 134,07 tok/s | 120,74 tok/s con KV FP32 (+11,0%) |
| Ajuste estático T=32.768 | 6,122 GiB, 0 B de asignación dinámica | pos=32767 ejecutado, pos=32768 rechazado |
| Caché KV 32K `3bK/3bV` | 226,62 MiB (5,2245x vs BF16) | 1.184,00 MiB BF16 |
| Caché KV 32K `3bK/2bV` | 189,62 MiB (6,2439x vs BF16) | — |
| Verificación Freivalds | 64/64 exactos | — |
| Trampas de seguridad | 0/0 limpio, 3/3 SEC, 3/3 DED, 1/1 IRIS, 3/3 runtime | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,122 GiB estáticos para el modelo completo con T=32.768 y caché KV cuantizada; el archivo de pesos ocupa 11,239 GiB en disco y se carga en el dispositivo según la ruta de ejecución.
- GPU recomendadas: NVIDIA con arquitectura `sm_86` (RTX 30xx) o superior; la verificación se realizó en una RTX 3080 Laptop de 8 GiB. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en RTX 3080 Laptop (8 GiB) con el perfil `3bK/3bV` y T=32.768, según las mediciones del autor.
- CPU: se requiere soporte AVX2 o AVX-512 para el pool de expertos fríos; probado en Intel Core i9-11900H.
- Opciones de despliegue: la librería es `custom-cuda`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,47 tok/s en B=1 K=3 y 134,07 tok/s en B=16 K=3, medidos en el hardware indicado.
- Requisito de compilación: kernels CUDA `sm_86` con cero spill de registros; no se indica soporte para otras arquitecturas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Silqing 2.0 | 26,39B totales / 5,35B activos | 32.768 (128K con `3bK/2bV`) | Apache 2.0 | Hugging Face, 128 descargas |
| Silqing 1.0 (`ahrazzle/Silqing`) | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (`thinkingmachines/Inkling-2-Mini`) | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | Hugging Face |

Silqing 2.0 se diferencia de su predecesor por el anillo KV cuantizado con rotación `H_8 x Had.16.3`, la cura de paridad split-KV (29,9x) y el endurecimiento AVX2/AVX-512. No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta soporte multilingüe.
- La caché KV cuantizada introduce una degradación medible: GSM8K presenta +0,0258 nats frente a FP32 KV, 0,0058 por encima del objetivo declarado de +0,02, lo que el autor reconoce explícitamente.
- El throughput en B=1 K=3 (36,47 tok/s) es inferior al de la ruta FP32 (39,34 tok/s) y el de B=16 (134,07 tok/s) queda por debajo del objetivo de 155 tok/s en portátil, según el propio autor.
- El formato de pesos `.slqi` es propietario; no hay safetensors ni GGUF, lo que limita la portabilidad a otros runtimes.
- Requiere hardware `sm_86` y AVX2/AVX-512; no se documenta funcionamiento en GPUs de otras arquitecturas ni en CPU sin estas extensiones.
- La licencia Apache 2.0 se hereda del modelo base; deben revisarse las condiciones de `thinkingmachines/Inkling-2-Mini` para uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 26B con 5,35B activos, es esperable un comportamiento similar al de su base.
- Sesgos conocidos: no documentados.
- El repositorio tiene 128 descargas y 0 likes, con fecha de creación y actualización del 30 de noviembre de 2026; se trata de una release reciente y poco validada por la comunidad.
- Las mediciones provienen de un único equipo (RTX 3080 Laptop + i9-11900H); no hay validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Silqing-2.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Moissanite-Labs/silqing
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Release previa: https://huggingface.co/ahrazzle/Silqing
