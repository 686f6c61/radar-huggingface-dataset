# mchen04/Qwen4-35B-A3B-4bit-MLX

## Resumen

Qwen4-35B-A3B-4bit-MLX es una cuantización a 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario mchen04 y publicada bajo licencia Apache-2.0. Se trata de una conversión "no podada" (unpruned): conserva los 256 expertos en las 40 capas MoE del modelo original, con `num_experts_per_tok=8`, y mantiene la torre de visión en bfloat16. El resultado es un artefacto de 33,4 GB en disco con 35.484.178.323 parámetros residentes (55,96B incluyendo los embeddings PLE offloaded), empaquetado para ejecutarse en Apple Silicon mediante la librería MLX.

El modelo resuelve un problema concreto: permitir inferencia multimodal (image-text-to-text) de un MoE de 35B en equipos con memoria unificada limitada, como un Mac mini M4 de 24 GiB. Para ello incorpora un cargador de expertos con presupuesto de memoria acotado (`run_bounded.py`) que mantiene los pesos no-MoE residentes (~2,3 GiB) y sirve los expertos activos desde safetensors mapeados en memoria a través de una caché LRU Metal de copia cero.

Es relevante ahora porque demuestra que un MoE multimodal de gran tamaño puede ejecutarse en hardware de consumo Apple con latencias medibles (3,07–3,75 tok/s de decodificación) y calidad verificada (PPL 3,89, 9/10 en QA de texto, 4/4 en QA de visión), aunque con un compromiso claro en velocidad frente a variantes podadas del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), 40 capas MoE, 256 expertos por capa, `num_experts_per_tok=8` |
| Parametros totales | 35.484.178.323 residentes; 55.960.000.000 aproximados incluyendo PLE |
| Parametros activos | 8 expertos por token (top-k=8) sobre 256; no se especifica el recuento exacto de parámetros activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en lineales y `switch_mlp`; 8-bit affine (group_size=64) en router gates; 4-bit affine (group_size=32) en PLE; bfloat16 sin cuantizar en torre de visión, norms, biases, `conv1d`, `patch_embed` y embeddings rotatorios/posicionales. Bits efectivos: 4,645 bits/param (residente), 4,775 bits/param (total con PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `ple-store.json` para mmap de PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas MoE, 256 expertos por capa y 8 expertos activados por token. La variante multimodal incorpora una torre de visión que procesa imágenes junto al texto, lo que habilita la tarea image-text-to-text. La cuantización de mchen04 conserva la totalidad de los expertos (sin poda REAP) y aplica precisión diferenciada: 4 bits para las proyecciones lineales y `switch_mlp`, 8 bits para las puertas del router (`mlp.gate`, `shared_expert_gate`) con el fin de preservar la calidad del enrutamiento, y 4 bits con group_size=32 para los Per-Layer Embeddings (PLE, 20,48B parámetros) almacenados de forma offloaded en `ple-store.json` (11,92 GiB en disco).

La innovación técnica principal es el cargador de expertos con memoria acotada: dado que los 256 expertos a 4 bits suman 19,19 GiB residentes, por encima del límite de working-set Metal de 17,76 GiB en un M4 de 24 GiB, el script `run_bounded.py` mantiene los pesos no-MoE en memoria y sirve los expertos activos desde safetensors mapeados mediante una caché LRU Metal con presupuesto de bytes y copia cero. La conversión se realizó desde el commit inmutable `849378c8db0d4537b7c6731738147378729d8920` del modelo original, con paridad de artefacto verificada en 1.435/1.435 tensores de inferencia y 31/31 tensores especulativos `mtp.*` (que `mlx-vlm` descarta en inferencia mediante `sanitize()`). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento multimodal image-text-to-text: responde preguntas sobre imágenes (verificado 4/4 en QA de visión).
- Respuesta a preguntas de conocimiento general (verificado 9/10 en QA de texto held-out).
- Razonamiento de sentido común y factual en contextos cortos y medios (hasta 4096 tokens probados).
- Inferencia con temperatura 0,0 para respuestas deterministas.
- Ejecución en Apple Silicon mediante MLX con cargador de memoria acotada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador puede ejecutar un modelo de 35B con visión en un Mac mini M4 de 24 GiB usando `run_bounded.py`, respondiendo preguntas sobre capturas de pantalla o imágenes sin enviar datos a la nube. Es adecuado por su naturaleza image-text-to-text y su licencia Apache-2.0.
- Prototipado de aplicaciones de visión por computador: integración en scripts de análisis de imágenes (descripción, QA visual) mediante `mlx-vlm` en equipos Apple Silicon de 32 GiB o más, donde `mlx_vlm.load` funciona directamente sin modificaciones del checkpoint.
- Evaluación de cuantizaciones MoE: sirve como referencia "no podada" para comparar calidad (PPL 3,89) frente a variantes podadas REAP192 (PPL 3,69) y REAP128 (PPL 4,11) del mismo autor, útil en investigación sobre poda de expertos.
- Investigación en eficiencia de memoria: el cargador con caché LRU (tasa de acierto del 66,3% sobre 647.950 peticiones de expertos) es un banco de pruebas para estudiar el trade-off entre memoria y velocidad en MoE.
- Generación de código asistida en local: aunque no se han publicado benchmarks de código, el modelo base de 35B con 8 expertos activos puede emplearse en tareas de autocompletado y explicación de código en entornos con requisitos de privacidad.
- Docencia y experimentación con modelos grandes: permite a estudiantes e investigadores ejecutar un MoE multimodal de 35B en hardware de consumo, con scripts reproducibles (`reproduce.py`) y dependencias fijadas.
- Procesamiento por lotes de documentos con imágenes: para volúmenes moderados donde el throughput de ~3 tok/s es aceptable, se puede usar en pipelines offline de extracción de información de imágenes escaneadas.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac mini M4 de 24 GiB con `run_bounded.py` (caché de 10 GiB, 3 repeticiones, 64 tokens generados, 0 errores):

| Metrica | Valor |
|---|---|
| Perplejidad held-out (543 tokens) | 3,8851 (mean_nll = 1,3572) |
| QA de texto held-out | 9/10 (90%) |
| QA de visión held-out | 4/4 (100%) |
| Tasa de acierto caché LRU de expertos | 66,3% (647.950 peticiones) |

Rendimiento por longitud de contexto:

| Contexto | Prompt tok/s (mediana) | Decode tok/s (mediana) | Memoria Metal pico |
|---|---|---|---|
| 128 | 5,66 (5,59–5,77) | 3,75 (3,05–3,84) | 8,29 GiB |
| 1024 | 22,57 (22,45–22,73) | 3,07 (3,04–3,12) | 8,88 GiB |
| 4096 | 36,46 (34,03–40,61) | 3,48 (3,24–3,55) | 9,70 GiB |

Comparación con variantes del mismo autor (M4, decode tok/s a 128/1024/4096):

| Edición | Expertos | Precisión | PPL | QA texto | QA visión | Decode tok/s |
|---|---|---|---|---|---|---|
| Esta edición | 256 (100%) | 4-bit | 3,89 | 9/10 | 4/4 | 3,75 / 3,07 / 3,48 |
| REAP192 | 192 (75%) | 4-bit | 3,69 | 9/10 | 4/4 | 38,7 / 38,6 / 34,8 |
| REAP128 | 128 (50%) | 4-bit | 4,11 | 10/10 | 3/4 | 39,4 / 38,8 / 34,8 |
| REAP128 | 128 (50%) | 6-bit | 3,77 | 10/10 | 3/4 | 27,3 / 27,0 / 25,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: 19,19 GiB residentes para los 256 expertos a 4 bits; 31,15 GiB totales en disco. Con el cargador acotado, pico de memoria Metal de 8,29–9,70 GiB según contexto (caché de 10 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada. Verificado en Mac mini M4 de 24 GiB. En equipos con 32 GiB o más, `mlx_vlm.load` funciona directamente sin modificaciones.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA/AMD convencionales mediante MLX; MLX está orientado a Apple Silicon. En Apple Silicon de 24 GiB requiere el cargador acotado; en 32 GiB o más funciona el cargador estándar.
- Opciones de despliegue: `mlx` 0.32.5 y `mlx-vlm` (commit f7fcdbe), `transformers` 5.26.0, `huggingface_hub` 2.5.0, `tiktoken`, `xgrammar`, `torchvision`, `pillow`. Scripts incluidos: `run_bounded.py` y `reproduce.py`. vLLM, llama.cpp, Ollama y TGI no están soportados por el formato MLX.
- Latencia y throughput: decodificación de 3,07–3,75 tok/s y prefill de 5,66–36,46 tok/s según contexto en M4 de 24 GiB. Las variantes podadas alcanzan ~38 tok/s de decodificación, unas 10 veces más rápidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos | Contexto | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-MLX (esta edición) | 35,48B residentes / 55,96B totales | 256 (100%) | no disponible | 3,89 | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-REAP192-4bit-MLX | 35,48B (192 expertos) | 192 (75%) | no disponible | 3,69 | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-REAP128-4bit-MLX | 35,48B (128 expertos) | 128 (50%) | no disponible | 4,11 | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-REAP128-6bit-MLX | 35,48B (128 expertos) | 128 (50%) | no disponible | 3,77 | Apache-2.0 | Hugging Face (MLX) |

Las tres alternativas son del mismo autor y derivan del mismo modelo base. La edición no podada ofrece la mayor fidelidad estructural (256 expertos) pero un throughput aproximadamente 10 veces menor que las variantes REAP en el mismo hardware. La REAP192 logra la mejor PPL (3,69) con 25% menos expertos, mientras que la REAP128 a 6 bits equilibra calidad (3,77) y velocidad (25,5–27,3 tok/s). No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Throughput muy bajo: 3,07–3,75 tok/s de decodificación en M4 de 24 GiB, lo que limita su uso interactivo. Las variantes podadas son ~10 veces más rápidas.
- Requiere hardware Apple Silicon y la librería MLX; no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- En Macs de 24 GiB, `mlx_vlm.load` estándar produce OOM de Metal; es obligatorio usar el cargador acotado incluido, lo que añade complejidad operativa.
- La tasa de acierto de la caché LRU de expertos es del 66,3%, por lo que aproximadamente un tercio de las peticiones de expertos implican acceso a disco, con impacto en latencia.
- La conversión completa a bf16 sin pérdidas (113,68 GB) no se pudo verificar por falta de espacio en disco en el equipo del autor; solo se validó la paridad por shards.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la QA held-out es de solo 10 preguntas de texto y 4 de visión, muestra insuficiente para caracterizar el comportamiento en producción.
- Longitud de contexto máxima: no disponible; solo se probaron contextos de hasta 4096 tokens.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado (el autor indica Apache-2.0 en el commit de origen).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.
- El autor reporta un error 403 al crear la colección de Hugging Face, lo que sugiere posibles problemas de gestión del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-4bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante REAP192: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-4bit-MLX
- Variante REAP128 4-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-4bit-MLX
- Variante REAP128 6-bit: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP128-6bit-MLX
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm.git
- Commit del modelo base: `849378c8db0d4537b7c6731738147378729d8920`
