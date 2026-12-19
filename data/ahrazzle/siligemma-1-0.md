# ahrazzle/SiliGemma-1.0

## Resumen

SiliGemma 1.0 (`ahrazzle/SiliGemma-1.0`) es un motor de inferencia bare-metal en C++20 y CUDA para el decodificador de texto de `google/gemma-4-E2B-it`, empaquetado junto con un archivo de pesos cuantizado en formato propietario `.slgb`. Lo desarrolla Moissanite Labs / Foundation-0 (usuario `ahrazzle`) y su propuesta no es un modelo nuevo, sino una implementación de inferencia que elimina por completo Python, PyTorch, `transformers` y `cuBLAS` en la fase de decodificación.

El punto fuerte declarado es la paridad numérica exacta con una referencia FP32 de PyTorch (error máximo de logits de `6.51e-5`, coseno de `0.9999999999993`), evitando la deriva de BF16. El archivo ocupa `2,094,062,080 B` (`1.95 GiB`) y el motor sirve un contexto de 128K en `2.33 GiB` de VRAM sobre una única GPU Ampere de consumo (RTX 3080 Laptop), con un presupuesto de memoria estático y sin asignación dinámica durante más de 1.000 pasos.

La relevancia actual es de nicho pero clara: para despliegues en GPU Ampere donde se exija numerica exacta, memoria acotada y ausencia de dependencias del stack de Python. El compromiso admitido por el autor es el rendimiento en un solo flujo: `135.02 tok/s` con `B=1`, por debajo del umbral de `150 tok/s` que ellos mismos se habían fijado, frente a `873.20 tok/s` con `B=16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base `google/gemma-4-E2B-it`), con hub compartido de KV en `L10..L14` y bucle recurrente en `L25..L33` |
| Parametros totales | no disponible (el repo pesa `2,094,062,080 B`, `1.95 GiB`, en cuantizacion de `4.5 bpw`) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (`128K` context, `2.33 GiB` de VRAM) |
| Tipos de cuantizacion | `A_16 Block-H4` Extended Hamming `[16, 11, 4]`, `4.5 bpw`, `g=32`, formato `.slgb` |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (heredada de `gemma-4-E2B-it`; enlace a la licencia de Gemma 4) |
| Formato de pesos | `.slgb` (archivo empaquetado propietario); no se ofrece safetensors ni GGUF |

## Arquitectura y entrenamiento

SiliGemma 1.0 no entrena un modelo nuevo: parte de `google/gemma-4-E2B-it` y lo exporta como decodificador de texto. Sobre esa base se añaden dos modificaciones estructurales en tiempo de ejecución: un hub de clave/valor compartido entre las capas `L10..L14` (`20x shared_KV`), dirigido mediante una inversa de Cayley-Woodbury de `8x8` almacenada en `256 B` de memoria constante con un sobrecoste de latencia del `1.89%`, y un bucle recurrente que reejecuta las capas `L25..L33` (`K=2`) sin caché KV adicional ni pesos extra. El autor indica que `60` tensores KV muertos de `L15..L34` se omiten físicamente.

El motor consta de `33` kernels CUDA especializados compilados con `nvcc -arch=sm_86 -O3 --Werror all-warnings`, con un máximo de `48` registros por hilo, `0 B` de pila, `0 B` de derrame de registros y `0` instrucciones `LDL`/`STL` en el SASS. La ruta de producto punto entero exacto divide las activaciones en tres miembros en base 128 y multiplica de forma exacta (`dp4a22`), con un error máximo de `6.509e-5` y `6/6` aciertos top-1 en `B=1`; para `B=16` usa una ruta FP16 en Tensor Cores (`mma.sync.m16n8k16`) con error máximo de `1.125e-4`, coseno de `0.9999999999987` y `48/48` aciertos top-1. Incluye además `tree_reduce_128_sm86` canónico de `0 ULP` y telemetría inline `IRIS` con Hamming `SECDED` (`3/3` SEC, `3/3` DED, `1/1` trampas de troyano, `0` errores no inyectados en `142,467,072` palabras de código). No se documenta en la información disponible ningún proceso de RLHF o DPO propio ni el volumen de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto en inglés, con modo conversacional heredado de la variante instruct.
- Razonamiento y matemáticas en la medida en que los soporte el modelo base `gemma-4-E2B-it` (no se publican resultados que lo cuantifiquen aquí).
- Paridad numérica FP32 exacta en decodificación, lo que permite reproducir fielmente el comportamiento del modelo de referencia.
- Ejecución con presupuesto de memoria estático: `2.33 GiB` para 128K de contexto, sin asignación dinámica durante más de 1.000 pasos.
- Procesamiento por lotes con ruta Tensor Core para `B=16`.
- Cumplimiento fail-closed de `bos=2` en la generación.
- Sin capacidades multimodales: es un export de solo texto.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia de baja latencia en GPU de consumo: desplegar el modelo en una RTX 3080 Laptop con `2.33 GiB` de VRAM a 128K de contexto, útil para entornos de desarrollo y prototipado donde no hay acceso a GPUs de datacenter.
- Servicio por lotes de alto rendimiento: con `B=16` el motor alcanza `873.20 tok/s`, adecuado para tareas de generación masiva offline (resúmenes, clasificación, extracción) donde el throughput agregado importa más que la latencia por petición.
- Reproducción numérica de experimentos: al mantener un error máximo de logits de `6.51e-5` frente a FP32, sirve para validar resultados de investigación que requieran fidelidad numérica y no toleren la deriva de BF16.
- Despliegue en entornos sin stack de Python: pipelines en C++20/CUDA sin `transformers`, PyTorch ni `cuBLAS`, útil en sistemas embebidos o contenedores mínimos con requisitos de auditoría de dependencias.
- Eficiencia energética en el borde: `73.49 W` a `B=1` y `0.54624 J/tok` permiten estimar coste energético en despliegues con presupuesto de potencia ajustado.
- Verificación de integridad en producción: la telemetría Hamming `SECDED` y las trampas de troyano integradas en los kernels permiten detectar corrupción de pesos o manipulación en entornos con requisitos de integridad.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput `B=16` | `873.20 tok/s` | RTX 3080 Laptop, `K=1`, ruta Tensor Core FP16 |
| Throughput `B=1` | `135.02 tok/s` | RTX 3080 Laptop, ruta `dp4a22` |
| Mejora vs. version anterior (`B=16`) | `3.87x` (`225.81` -> `873.20 tok/s`) | misma GPU |
| Mejora vs. version anterior (`B=1`) | `1.51x` (`89.50` -> `135.02 tok/s`) | misma GPU |
| Error maximo de logits `B=1` | `6.509e-5` | frente a FP32 `Gemma4ForCausalLM`, `6/6` top-1 exacto |
| Error maximo de logits `B=16` | `1.125e-4` | coseno `0.9999999999987`, `48/48` top-1 exacto |
| Perplejidad WikiText-2 | `128.413` | hub y bucle ajustados |
| Potencia `B=1` | `73.49 W` | `0.54624 J/tok` |
| VRAM a 128K | `2,388.06 MiB` (`2.33 GiB`) | `0 B` de asignacion dinamica en 1.000 pasos |
| Sobrecoste del hub Cayley-Woodbury | `+1.89%` latencia | inversa `8x8` en `256 B` de memoria constante |
| Stalls de DMA PLE asincrono | `0.802%` | — |
| Errores no inyectados en codigos | `0` en `142,467,072` palabras de codigo | `3/3` SEC, `3/3` DED, `1/1` trampas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: `2.33 GiB` (`2,388.06 MiB`) para contexto de 128K con el archivo `.slgb` de `1.95 GiB`.
- GPU objetivo: arquitectura Ampere `sm_86`; el autor valida en una NVIDIA RTX 3080 Laptop.
- Cabe en GPU de consumo Ampere (RTX 3080/3090 y familia 30xx con `sm_86`); no se documenta compatibilidad con arquitecturas anteriores o posteriores.
- Despliegue: motor propio en C++20/CUDA del repositorio `Moissanite-Labs/siligemma` (empaquetador, motor y verificador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `135.02 tok/s` a `B=1` y `873.20 tok/s` a `B=16`; consumo de `73.49 W` y `0.54624 J/tok` a `B=1`.
- Dependencias: no requiere Python, PyTorch, `transformers` ni `cuBLAS` en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma 1.0 | no disponible (`1.95 GiB` a `4.5 bpw`) | 128K | `135.02 tok/s` (`B=1`), `873.20 tok/s` (`B=16`), PPL WT2 `128.413` | Apache 2.0 (heredada) | Hugging Face, motor C++/CUDA propio |
| `google/gemma-4-E2B-it` (base) | no disponible | no disponible | no disponible | licencia Gemma 4 | Hugging Face |
| Motor de inferencia estandar (p. ej. `transformers` + PyTorch) | mismo modelo base | no disponible | no disponible | — | ecosistema Python |

La comparativa se limita al modelo base y a la alternativa de ejecutar el mismo modelo con el stack estándar; no se dispone de datos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Solo texto: es un export del decodificador, sin visión ni audio.
- Rendimiento en un solo flujo por debajo del objetivo del autor: `135.02 tok/s` frente al umbral pre-registrado de `150 tok/s`, limitado por la sincronización de normas por capa y la baja ocupación.
- Acoplamiento fuerte al hardware: compilado específicamente para `sm_86` (Ampere); no hay garantía de funcionamiento en otras arquitecturas sin recompilación.
- Formato propietario `.slgb` y librería `custom-cuda`: no es interoperable con el ecosistema estándar (safetensors, GGUF) ni con servidores de inferencia habituales.
- Licencia: aunque la etiqueta del repo indica Apache 2.0, el enlace apunta a la licencia de Gemma 4; conviene verificar las condiciones reales de uso comercial antes de producción.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad factual ni de tasas de alucinación.
- Sesgos: no se publica análisis de sesgos del modelo base ni del export.
- El bucle recurrente `L25..L33` y el hub compartido `L10..L14` son modificaciones de ejecución que alteran el grafo respecto al modelo original; aunque la paridad de logits es alta, no se documenta una evaluación de calidad a largo plazo con contextos muy extensos.
- La información disponible es escasa en cuanto a datos de entrenamiento, número de parámetros y benchmarks estándar, lo que dificulta comparaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-1.0
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Repositorio del motor: https://github.com/Moissanite-Labs/siligemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Perfil del autor: https://huggingface.co/ahrazzle
