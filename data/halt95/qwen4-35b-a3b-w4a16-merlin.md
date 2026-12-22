# halt95/Qwen4-35B-A3B-W4A16-Merlin

## Resumen

Qwen4-35B-A3B-W4A16-Merlin es una cuantización W4A16 del modelo base Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token e incorporación de visión. La publica el usuario halt95 y está pensada para servirse con el motor de inferencia Merlin (versión 3.0.3.1), un runtime propio del mismo autor. El checkpoint reduce el peso de los expertos enrutados a INT4 (formato g128 simétrico en base rotada por Hadamard) y mantiene en BF16 el resto de componentes, con el objetivo de caber en dos o cuatro GPU de 24 GB (RTX 3090) manteniendo el contexto completo de 1.048.576 tokens.

El interés actual del modelo radica en que demuestra que un MoE de 35B con ventana de 1M y torre de visión puede ejecutarse en hardware Ampere de consumo (sm86) mediante cuantización agresiva combinada con decodificación especulativa (DFlash2), caché KV en FP8 y una tabla de embeddings n-gram (PLE) de 20B parámetros alojada en RAM del host. El repositorio ocupa 111,1 GB, pero la model card indica que el checkpoint en disco son 42,3 GiB, lo que sugiere que el tamaño del repo incluye ramas adicionales como `ple-bf16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet, 10 capas de atención completa, 256 expertos enrutados por capa en 40 capas, torre de visión |
| Parametros totales | 35B (modelo base); tabla PLE de embeddings n-gram de 20B adicional |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 g128 simétrico en base rotada por Hadamard para expertos enrutados), FP8 E4M3 para tabla PLE, BF16 para el resto, caché KV en FP8 con escalas calibradas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), servido con librería vllm y motor Merlin |
| Repositorio | 111,1 GB (checkpoint en disco: 42,3 GiB según la model card) |
| Descargas / likes | 896 / 8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención completa, más 256 expertos enrutados por capa de los cuales se activan 3B parámetros por token. Incluye una torre de visión que habilita la modalidad image-text-to-text. Esta cuantización mantiene en BF16 los expertos compartidos, routers, embeddings, lm_head, la torre de visión y una capa MTP (multi-token prediction), mientras que los expertos enrutados se comprimen a INT4 en una base rotada por Hadamard que solo el motor Merlin sabe leer.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Como innovaciones técnicas destacables del checkpoint: decodificación especulativa con el drafter DFlash2, caché KV en FP8 con escalas calibradas (`qsa_kv_scales.json`), y la tabla PLE de 20B parámetros en FP8 E4M3 con una única escala global, alojada en RAM del host durante el servicio. No se proporcionan datos sobre el proceso de cuantización (calibración, número de muestras, etc.).

## Capacidades

- Generación de texto y razonamiento con modo "thinking" y nivel de esfuerzo configurable (la model card cita "Thinking on, effort high" en los benchmarks).
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en BF16.
- Procesamiento de contexto largo: ventana nativa de 1M tokens con caché KV en FP8.
- Decodificación especulativa mediante capa MTP y drafter DFlash2, integrada en el motor Merlin.
- Multilingüe limitado: la model card solo declara inglés.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes completos, libros o bases de código enteras en una sola pasada, útil para resúmenes y preguntas sobre corpus largos sin fragmentación.
- Procesamiento de documentación técnica con imágenes: al combinar visión y contexto largo, permite extraer información de manuales con diagramas, capturas de pantalla o tablas escaneadas junto al texto asociado.
- Servicio de chat en GPU de consumo: desplegado en 2× o 4× RTX 3090 con el motor Merlin, ofrece 271-284 tok/s en un stream y hasta 1.192 tok/s con 8 streams concurrentes, adecuado para prototipos y entornos de investigación con presupuesto de hardware limitado.
- Investigación sobre cuantización y decodificación especulativa: el checkpoint y el motor Merlin sirven como banco de pruebas para estudiar el impacto de W4A16 en base rotada, FP8 KV y MTP en modelos MoE grandes.
- Razonamiento con esfuerzo alto: el modo thinking con effort high está pensado para tareas que requieren cadenas de razonamiento largas, como análisis matemático o depuración de código complejo, aunque no se publican benchmarks específicos.
- Prellenado de prompts largos en pipelines offline: con 9.394-15.748 tok/s de prefill en 32K, es viable procesar lotes de documentos largos en tareas de extracción o clasificación batch.

## Benchmarks y rendimiento

La model card solo publica métricas de rendimiento de inferencia con el motor Merlin (thinking on, effort high, layouts 2× TP2+EP y 4× TP2×PP2+EP):

| GPUs | Decode, 1 stream (4K / 1M) | 8 streams a la vez | Prefill en frío (32K) | Contexto máximo |
|---|---|---|---|---|
| 4× RTX 3090 | 284 / 239 tok/s | 1.192 tok/s | 15.748 tok/s | 1M |
| 2× RTX 3090 | 271 / 250 tok/s | 1.060 tok/s | 9.394 tok/s | 1M |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 42,3 GiB en disco; la model card indica que una sola GPU de 24 GB no es suficiente. Se ha probado en 2× RTX 3090 (24 GB) con pool KV de 1.477.361 tokens y en 4× RTX 3090 con pool KV de 4.644.803 tokens.
- GPU recomendadas: RTX 3090 (Ampere, sm86) en configuraciones de 2 o 4 unidades; se requiere P2P funcional entre tarjetas (`nvidia-smi topo -p2p r` debe mostrar `OK`). No se documentan pruebas en A100, H100 ni otras GPU.
- RAM del host: 69 GiB disponibles, de los cuales unos 20 GiB se reservan para la tabla n-gram PLE y el embedding de tokens.
- Opciones de despliegue: motor Merlin 3.0.3.1 (servidor compatible con OpenAI en `127.0.0.1:8000`, instalación con `./setup.sh --model qwen4-35b-a3b`); la librería declarada es vllm, pero el formato de cuantización en base rotada por Hadamard solo lo lee Merlin, por lo que no es portable a vLLM estándar, llama.cpp, Ollama o TGI.
- Existe una rama `ple-bf16` con la tabla n-gram en BF16 como alternativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-Merlin | 35B totales / 3B activos | 1M | Apache-2.0 | HF, requiere motor Merlin |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en esta ficha | Apache-2.0 (según el checkpoint) | HF |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Solo declara inglés como idioma soportado; el rendimiento en castellano no está verificado.
- El formato de cuantización (INT4 en base rotada por Hadamard) es propietario del motor Merlin: no es compatible con vLLM estándar, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere al menos 2 GPU de 24 GB con P2P funcional y 69 GiB de RAM en el host; no cabe en una sola tarjeta de consumo.
- No hay benchmarks de calidad publicados, por lo que no se conoce la degradación introducida por la cuantización W4A16 ni por la caché KV en FP8.
- No se documenta soporte de tool calling ni de uso agéntico, lo que limita su uso en pipelines con herramientas externas.
- Riesgo de alucinación no cuantificado en la información disponible.
- La model card no detalla sesgos conocidos ni el proceso de calibración de la cuantización.
- El tamaño del repositorio (111,1 GB) incluye ramas adicionales; hay que asegurarse de descargar solo la rama principal para ajustarse a los 42,3 GiB del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin
- Rama ple-bf16: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/tree/ple-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card: https://github.com/halt95/merlin-engine/blob/main/benchmarks/2026-12-14/Qwen4-35B-A3B-BENCH-CARD.md
- Changelog: https://github.com/halt95/merlin-engine/blob/main/docs/CHANGELOG.md
- Matriz de hardware: https://github.com/halt95/merlin-engine/blob/main/docs/merlin/hardware-matrix.md
- Licencia: https://huggingface.co/halt95/Qwen4-35B-A3B-W4A16-Merlin/blob/main/LICENSE
