# baranyalcin/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización post-entrenamiento en formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario baranyalcin. El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, con 40 capas y 256 expertos enrutados más un experto compartido, del que se activan 8 expertos enrutados por token. La cuantización se realizó con llm-compressor en una sola pasada (one-shot), sin entrenamiento ni fine-tuning, usando 256 muestras de calibración, y se almacena en el formato `compressed-tensors` con empaquetado `nvfp4-pack-quantized` de bloques de tamaño 16.

El objetivo de esta versión es reducir el peso en disco y la memoria de GPU para aprovechar los kernels nativos FP4 de las GPU NVIDIA Blackwell. El checkpoint ocupa 46,3 GB en disco, frente a 113,7 GB del original en BF16 y 60,2 GB de la versión oficial en FP8 (un 23 % menos que esta última y un 59 % menos que BF16). En vLLM, los pesos ocupan 22,63 GiB de VRAM, manteniendo la tabla de embeddings n-gram en memoria de CPU (20,5 GB).

Es relevante ahora porque demuestra que una cuantización FP4 agresiva sobre un MoE grande mantiene la calidad casi intacta en tareas de razonamiento matemático (196/200 en GSM8K, idéntico al BF16 y al FP8 oficiales) y aumenta el throughput con 32 peticiones concurrentes, a cambio de un aumento del 3,9 % en perplejidad sobre WikiText-2 respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atención híbrida: 30 capas de Gated DeltaNet (atención lineal) y 10 capas de atención dispersa; 40 capas, 256 expertos enrutados + 1 compartido, 8 expertos enrutados por token |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones) en expertos enrutados, expertos compartidos y proyecciones de atención; FP8 (E4M3) en la tabla de embeddings n-gram; BF16 en el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `compressed-tensors` (`nvfp4-pack-quantized`, block size 16), safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un backbone MoE de 40 capas con dos mecanismos de atención distintos: 30 capas usan Gated DeltaNet (atención lineal) y 10 capas usan atención dispersa. Cada capa MoE dispone de 256 expertos enrutados más un experto compartido, con 8 expertos enrutados activos por token. Adicionalmente, el modelo incluye una tabla de embeddings n-gram por capa (PLE, per-layer embedding) de 20,5B parámetros, un codificador de visión de 27 bloques (0,45B), conexiones hiper-conexiones (0,34B) y una capa de predicción multi-token (MTP) de 0,86B para decodificación especulativa.

La cuantización de esta versión concreta es exclusivamente post-entrenamiento, sin entrenamiento ni fine-tuning adicional. Se cuantizaron 30.880 módulos en total: 30.720 proyecciones de expertos enrutados (40 capas × 256 expertos × 3 proyecciones), 120 proyecciones de expertos compartidos y 40 proyecciones de atención, todos a NVFP4. La tabla de embeddings n-gram se copió sin cambios de la versión oficial FP8 de Qwen (FP8 E4M3). El resto de componentes (Gated DeltaNet, embeddings de tokens, `lm_head`, codificador de visión, hiper-conexiones, routers, indexador de atención dispersa y capa MTP) permanecen en BF16. No se indica el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO en su desarrollo.

## Capacidades

- Generación de texto y razonamiento: el modelo produce razonamiento antes de la respuesta (la codificación de chat por defecto añade la línea de sistema "Reasoning effort is set to high."); los controles de razonamiento se describen en la model card del modelo base.
- Capacidades multimodales de entrada: el pipeline es `image-text-to-text` y el checkpoint conserva el codificador de visión en BF16 (27 bloques, 0,45B parámetros).
- Soporte de tool calling y function calling: vLLM incluye un parser específico `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Soporte de razonamiento con parser dedicado: `--reasoning-parser qwen4` en vLLM.
- Decodificación especulativa: la capa MTP del checkpoint permite usar `speculative_config={"method": "mtp", "num_speculative_tokens": 3}` en vLLM.
- Capacidades multilingües: no disponible (el campo de idiomas no está publicado).
- Capacidades de agente y razonamiento multi-paso: no se detallan explícitamente en la información disponible.

## Casos de uso

- Razonamiento matemático en producción: el modelo mantiene 196/200 aciertos en los primeros 200 problemas de GSM8K, idéntico al BF16 original y al FP8 oficial, por lo que es adecuado para pipelines de resolución de problemas aritméticos con verificación de calidad ya validada.
- Servicio de chat multimodal: al conservar el codificador de visión en BF16 y el pipeline `image-text-to-text`, puede desplegarse con vLLM para responder consultas sobre imágenes combinadas con texto.
- Agentes con tool calling: los parsers `qwen4` de razonamiento y tool calling en vLLM permiten integrar el modelo en flujos de agente que invocan funciones externas y encadenan pasos.
- Despliegue de alto throughput en Blackwell: con 22,63 GiB de VRAM para pesos y un throughput superior al BF16 y al FP8 oficiales con 32 peticiones concurrentes en el motor offline, es adecuado para servir cargas concurrentes en GPU Blackwell (probado en RTX PRO 6000 Blackwell).
- Reducción de huella en disco y memoria: el checkpoint de 46,3 GB (frente a 113,7 GB en BF16) facilita el almacenamiento y la distribución en entornos con espacio limitado.
- Decodificación especulativa de baja latencia: la capa MTP permite acelerar la generación con `num_speculative_tokens: 3`, útil en aplicaciones interactivas donde la latencia por token es crítica.
- Evaluación de cuantizaciones: sirve como referencia reproducible para comparar el impacto de NVFP4 frente a FP8 y BF16 en un MoE de 35B, con perplejidad y GSM8K documentados.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-NVFP4 | BF16 original | FP8 oficial |
|---|---|---|---|
| WikiText-2 (perplejidad) | 7,8366 | 7,5405 | 7,5449 |
| GSM8K (primeros 200 problemas) | 196/200 | 196/200 | 196/200 |
| Tamaño en disco | 46,3 GB | 113,7 GB | 60,2 GB |
| VRAM de pesos en vLLM | 22,63 GiB | no disponible | no disponible |
| Throughput offline (32 peticiones concurrentes) | superior a BF16 y FP8 | inferior | inferior |

La perplejidad de la versión NVFP4 es un 3,9 % superior a la del BF16 original, frente a un 0,06 % de la versión FP8 oficial. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 22,63 GiB en vLLM, que mantiene la tabla de embeddings n-gram (20,5 GB) en memoria de CPU. La máquina de pruebas tenía aproximadamente 176 GB de RAM de sistema; no se determinó el mínimo.
- GPU recomendadas: NVIDIA Blackwell con kernels FP4 nativos (vLLM seleccionó `CutlassNvFp4LinearKernel` para las capas lineales y `CutlassExpertsFp4` para los expertos). Probado en RTX PRO 6000 Blackwell.
- GPU consumer: no disponible; no se indica compatibilidad con GPU consumer ni con arquitecturas anteriores a Blackwell.
- Opciones de despliegue: vLLM nightly (probado con `0.36.0rc1.dev308+gd52acf286`, `0.36.0rc1.dev380+g4dbe93475` y `0.36.0rc1.dev392+g1bd35fc70`), con `trust_remote_code=True`, `max_model_len=4096` o `8192`, `gpu_memory_utilization=0.9`. Requiere instalar `tiktoken` y `xgrammar`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; solo se indica que el throughput offline con 32 peticiones concurrentes es superior al del BF16 y al FP8 oficiales.
- Decodificación especulativa: soportada mediante la capa MTP con 3 tokens especulativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 (compressed-tensors) | Apache-2.0 | Hugging Face (baranyalcin) |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B (FP8 oficial) | 35B totales / 3B activos | no disponible | FP8 | Apache-2.0 | Hugging Face (Qwen) |

Frente al BF16 original, la versión NVFP4 reduce el tamaño en un 59 % y la perplejidad aumenta un 3,9 %, manteniendo GSM8K idéntico. Frente al FP8 oficial, reduce el tamaño en un 23 % y el throughput es superior con 32 peticiones concurrentes, a cambio de un aumento de perplejidad mayor (3,9 % frente a 0,06 %). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Aumento de perplejidad: 7,8366 frente a 7,5405 del BF16 original (3,9 % superior), lo que puede traducirse en degradación en tareas sensibles a la precisión no cubiertas por GSM8K.
- Dependencia de hardware: los kernels NVFP4 requieren GPU NVIDIA Blackwell; no se documenta compatibilidad con GPU anteriores ni con GPU consumer.
- Requisito de código remoto: `trust_remote_code=True` es obligatorio para el tokenizador y el codificador de chat; los archivos Python (`tokenization_qwen4.py`, `encoding_qwen4.py`, `processing_qwen4.py`, `qwen4_detector.py`) son copias sin cambios del repositorio base en la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`. Se recomienda fijar una revisión concreta con `revision=` para evitar cambios no controlados.
- Requisito de vLLM nightly: la versión estable de vLLM no está confirmada; se probó con builds nightly concretos.
- Memoria de CPU: la tabla de embeddings n-gram (20,5 GB) se mantiene en RAM de sistema; no se determinó el mínimo de RAM necesario.
- Alcance del recuento de parámetros sin verificar: el dato de 35B no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos y riesgos de este.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Licencia: Apache-2.0, permisiva para uso comercial, pero sujeta a las condiciones de la licencia del modelo base.
- Modo de razonamiento: la codificación de chat por defecto activa "Reasoning effort is set to high.", lo que incrementa el número de tokens generados antes de la respuesta y afecta a la latencia y al coste.

## Enlaces

- Hugging Face: https://huggingface.co/baranyalcin/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
