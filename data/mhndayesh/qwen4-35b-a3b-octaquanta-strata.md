# mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata

## Resumen
`Qwen4-35B-A3B-OctaQuanta-Strata` es una recualización experimental de `Qwen/Qwen4-35B-A3B` publicada por el usuario `mhndayesh` en el formato propietario `.strata v1.1`, desarrollado dentro del ecosistema OctaQuanta. Se trata de un conjunto de 7 variantes cuantizadas entre 2 y 4 bits (unos 11,86 GB en el extremo inferior y 19,92 GB en el extremo superior) que se compara en la propia model card con la versión oficial FP8 del modelo base, mencionando valores de perplejidad ligeramente inferiores (`7,169` frente a `7,206`).

El modelo base está etiquetado como `qwen4_moe`, con aproximadamente 20.480.458.752 pesos en los metadatos del Hub. Sin embargo, la model card no proporciona datos de arquitectura ni de contexto del modelo base, y las únicas métricas de rendimiento publicadas son de velocidad (`t/s`) y perplejidad, además de una verificación de recuperación en contexto de hasta 16K tokens.

Su interés radica en que propone un esquema de cuantización vectorial basado en retículos (Trellis/ODCE8, `e8p12`, `S4_K`) con objetivos de baja huella de memoria, con el objetivo de ejecutar modelos MoE grandes en GPU de consumo (el autor usa una AMD RX 9070 XT de 16 GB). El código, los modelos y la comparativa de calidad se tratan como material referencial en una ficha resumida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE del modelo base (según etiquetas `qwen4_moe`, `moe`); no se detalla el número de expertos ni el tamaño de cada uno |
| Parámetros totales | 20.480.458.752 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | 16K verificado en contexto; no se especifica la ventana máxima del modelo base |
| Tipos de cuantización | 2 bits, 3 bits y 4 bits; el autor menciona 2,0 bpw y formatos como `q4_0`, `q8_0`, `S4_K` y `e8p12` |
| Idiomas soportados | Inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata v1.1` (formato propietario de OctaQuanta); la versión estándar disponible en GGUF se puede ver en un enlace aparte |

El repositorio ocupa un tamaño total aproximado de 250,7 GB por incluir todas las variantes y ficheros auxiliares; la model card indica que las variantes funcionales ocupan entre 11,86 GB y 19,92 GB, junto con una serie de ficheros híbridos.

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento, de RLHF o de tuning; el trabajo publicado es únicamente de cuantización. El esquema de cuantización parte de una cuantización vectorial de los pesos mediante cuatro esquemas propietarios denominados OctaQuanta/ODCE8, `e8p12`, `S4_K` y `Trellis-quantization`. La variante de mayor calidad se denomina `ultra`, y en el fichero de modelo se añade un `lm_head` en `vhead_bp` de 242,5 MiB, así como una serie de optimizaciones de runtime como el *prefetch* asíncrono PLE, una decodificación secuencial `Q4_0` en GPU con `k_ple_q4_0_dequant` (72 B/fila en H2D frente a 512 B/fila en FP32), doble buffer paginado y la primera operación `hint_next` en los bucles de prefill 2x/MTP. Ninguna de estas innovaciones modifica el modelo base; todas afectan al decodificador de cuantización en tiempo de ejecución.

Las pruebas de calidad publicadas son de perplejidad y de recuperación de información en contexto largo. El leaderboard de benchmarks de razonamiento, código o matemáticas del modelo base no aparece en la información disponible.

## Capacidades
- Generación de texto y razonamiento en inglés y chino, heredados del modelo base `Qwen4-35B-A3B`.
- Generación de código y tareas técnicas: la model card y el ecosistema mencionan el uso como asistente de razonamiento general; sin embargo, no se aportan métricas específicas de código.
- Modo *thinking* con etiquetas `think` reportado por la compatibilidad de *llama.cpp* del proyecto, aunque en esta model card solo aparece de forma residual; no se describen benchmarks de matemáticas ni de agentes.
- Multi-turno y uso en contexto largo: se ha verificado la recuperación de agujas en 3K, 8K y 16K tokens (105/105 comprobaciones superadas, 0 repeticiones, 0 bucles) en las 7 variantes.
- Aceleración MTP (*multi-token prediction*) y decodificación con sufijos (`--tree 16`), que afectan al throughput en decodificación.
- Si bien las etiquetas describen `tool calling`, `function calling` y capacidades de agente, la model card no las documenta como capacitadas específicas del modelo; se indican como no verificables.

## Casos de uso
- Despliegue local en hardware de consumo de gama media-alta: las variantes de 11,86 GB (`2,0 bpw`) y 13,71 GB (`fast_mix`) caben en una GPU con 16 GB, como la AMD RX 9070 XT empleada por el autor. El modelo MoE permite acelerar la decodificación con MTP.
- Servicio de chat multi-turno en inglés y chino: se puede usar el modelo base sobre `.strata` con ventana de 16K verificada, de modo que cabe un contexto largo de conversación en un único CUDA/ROCm/SYCL/Metal sin almacenar la versión BF16 de 70+ GB.
- *Prefill* de documentos largos en un único servidor: el autor reporta 5.851 t/s en prefill adicional y 3.944 t/s en prefill de 8K en la RX 9070 XT, lo que supone un caso de búsqueda y resumen de documentos legales o técnicos en una sola GPU.
- Evaluación experimental del esquema OctaQuanta: el modelo es un candidato de referencia para investigar cuantización por retículos y vectorial en modelos MoE, midiendo perplejidad comparada frente a FP8 y `Q8_0` (7,169/7,166 frente a 7,206 en FP8).
- Escenarios con presupuesto de VRAM determinista: la combinación de `--kv k8v4` y `max_ctx >= 16384` se aplica automáticamente desde la versión `v0.5.1`, lo que permite ajustar la longitud de KV sin env manuuales `STRATA_*`.
- Integración en pipelines de inferencia con `octaquanta-Strata` sobre ROCm, CUDA, SYCL, Metal y CPU: es útil para entornos heterogéneos en los que no hay una GPU NVIDIA de gama alta; la versión GGUF de `llama.cpp` está disponible en un repositorio separado.

## Benchmarks y rendimiento
La model card solo publica datos de perplejidad y de velocidad, no de benchmarks de razonamiento, código o matemáticas. Los valores numéricos son los siguientes:

| Métrica | Valor publicado |
|---|---|
| Perplejidad `qwen4_v5_ultra` (`q8_0` / `f16`) | 7,169 / 7,166 |
| Perplejidad `qwen4_v5_ultra_lite` | 7,199 |
| Perplejidad oficial FP8 (referencia de la model card) | 7,206 |
| Prefill `pp512` con `qwen4_v5_ultra` (MTP) | 3.140 t/s |
| Decodificación `--spec 3` con `qwen4_v5_ultra` (2 GPU) | 186,1 t/s |
| Decodificación a 16K con `qwen4_v5_ultra` | 141,8 t/s |
| Prefill `pp512` con `e8p12` (plain/MTP) | 5.166 / 5.548 t/s |
| Decodificación con `e8p12` MTP (fp8) | 195,8 t/s |
| Prefill de 8K con `e8p12` | 3.944 t/s |
| Prefill `pp512` con `fast_mix` (plain) | 5.135 t/s |
| Decodificación MTP con `fast_mix` (`q4_0`) | 167,3 t/s |
| Decodificación a 16K con `fast_mix` | 143,1 t/s |
| Prefill de `pp512` con `ultra_lite` (plain/MTP) | 4.662 / 3.122 t/s |
| Recuperación en contexto (3K/8K/16K) | 105/105 pruebas pasadas, 5/5 agujas exactas, 0 repeticiones, 0 bucles |

Nota: todos los datos de hardware se midieron en una AMD RDNA4 (RX 9070 XT, `gfx1201`). No se han medido resultados de benchmarks en hardware no RDNA4, tal como advierte la propia model card. No se dispone de MMLU, HumanEval, GSM8K ni de comparativa con otros modelos en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: las variantes van de 11,86 GB (4 bits a 12 GB) hasta 19,92 GB (`ultra` con `S4_K`) en memoria de pesos. En la RX 9070 XT de 16 GB solo caben las variantes de hasta ~14 GB; los modelos `ultra`/`ultra_lite` necesitan 17,47-19,92 GB y, por tanto, GPU con 24 GB o más, o bien descarga a CPU mediante AVX2+FMA+F16C.
- GPU probadas: AMD RDNA4 `gfx1201` (RX 9070 XT, 16 GB) es la única con cifras publicadas; la model card afirma compatibilidad con CDNA `gfx906`, `gfx90a`, `gfx942`, RDNA1 `gfx1010`, RDNA2 `gfx1030`-`gfx1036` y RDNA3/3,5 `gfx1100`-`gfx1103`/`gfx1151`, además de NVIDIA CUDA, Intel Arc SYCL, Apple Metal y CPU.
- NVIDIA Tesla A100/H100, RTX 4090, etc.: no hay datos de rendimiento específicos en esta ficha. Solo se indica la compatibilidad.
- Despliegue: el formato `.strata` requiere el fork `mhndayesh/octaquanta-Strata` (rama `odce8-q4lite`). Para `llama.cpp` y Ollama u otros motores que lean GGUF está publicado `mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF`. Se pueden usar vLLM o TGI únicamente si esos motores soportan el formato base del modelo original; el autor no publica dataset de benchmarks en vLLM.
- Latencia/throughput: ver la tabla de benchmarks. Las cifras van desde 3.122 hasta 5.851 t/s en prefill y 141,8-198,5 t/s en decode según la variante y el hardware. El chunk de MTP en Windows está limitado a 512 por defecto, y se aplica gestor de VRAM propio en Windows que reserva hasta `min(1920 MiB, 12% VRAM)`.

## Comparativa con modelos similares
No se ofrece comparación directa con modelos comparables en la información disponible. La única referencia cuantitativa es la version oficial FP8 de `Qwen4-35B-A3B` que la model card cita para justificar la pérdida de calidad (perplejidad 7,206 frente a 7,169). Tampoco hay datos públicos de rendimiento de `Qwen4-35B-A3B` en su versión BF16. Por tanto, no es posible construir una tabla comparativa fiable con alternativas de la misma categoría.

| Modelo | Perplejidad | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OctaQuanta-Strata (`ultra`) | 7,169 (q8_0) / 7,166 (f16) | 19,92 GB | Apache 2.0 | Formato propietario `.strata` |
| Qwen4-35B-A3B-OctaQuanta-Strata (`e8p12`) | No disponible | no reportado | Apache 2.0 | Prefill 5.166 t/s en RX 9070 XT |
| Qwen4-35B-A3B oficial (FP8) | 7,206 | no disponible | Apache 2.0 | Comparativa del autor; sin medición de throughput propia publicada |
| Otro cuantizador externo | No disponible | no disponible | — | No disponible |

## Limitaciones y advertencias
- El modelo se declara experimental y los resultados están verificados únicamente en AMD RDNA4 (RX 9070 XT). Las cifras en CDNA, RDNA1/2/3 o NVIDIA son declaraciones de compatibilidad sin mediciones.
- No se han publicado métricas de razonamiento, código o matemáticas; solo perplejidad y tiempo por bit. La afirmación de que la calidad "supera al FP8 oficial" se basa en los valores de perplejidad citados y debe considerarse una referencia no independiente.
- Cualquier cambio en los pesos `.strata` obliga a utilizar el fork de `octaquanta-Strata` rama `odce8-q4lite`, lo que dificulta la integración con los flujos estándar de `transformers` o `vLLM`.
- La cuantización a 2 y 3 bits puede degradar tareas sensibles a la precisión numérica, como matemáticas y cadenas de razonamiento largas, aunque no se documenta en qué medida.
- Riesgo de alucinación y sesgos propios del modelo base Qwen4, no evaluados en la model card. No se ha publicado ninguna auditoría de sesgo.
- La licencia Apache 2.0 del modelo base no resuelve necesariamente el régimen de uso del formato `.strata`, aunque la etiqueta declare `license: apache-2.0`.
- El soporte de idiomas está limitado a inglés y chino; el castellano no figura en la lista de idiomas soportados.
- Desde el punto de vista de un servidor de producción, la rama de código citada (`odce8-q4lite`) y los millones de comprobaciones no son un sustituto de una versión estable del motor.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF para `llama.cpp`: https://huggingface.co/mhndayesh/Qwen4-35B-A3B-OctaQuanta-GGUF
- Colección OctaQuanta: https://huggingface.co/collections/mhndayesh/octaquanta
- Runtime Strata (rama `odce8-q4lite`): https://github.com/mhndayesh/octaquanta-Strata
- Toolkit de cuantización: https://github.com/mhndayesh/OctaQuanta
- Fork de `llama.cpp` del proyecto: https://github.com/mhndayesh/octaquanta-llama.cpp
- Guía de instalación para agentes: https://github.com/mhndayesh/octaquanta-Strata/blob/odce8-q4lite/AGENT_SETUP.md
- Auditoría de prefill (json): https://github.com/mhndayesh/OctaQuanta/blob/main/audits/t030_all7_strata_prefill.json
