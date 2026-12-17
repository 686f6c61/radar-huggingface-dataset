# k3dani/Qwen4-35B-A3B-hu-MLX-4bit

## Resumen

Qwen4-35B-A3B-hu-MLX-4bit es una cuantizacion MLX de 4 bits de un fine-tune en hungaro del modelo Qwen4-35B-A3B, publicada por el usuario k3dani como artefacto de investigacion no oficial. El modelo base es un transformer MoE (mixture of experts) de Qwen con 35B parametros totales y aproximadamente 3B activos por token, adaptado al hungaro mediante LoRA fusionado sobre un checkpoint FP8. Esta version concreta redistribuye la precision de cuantizacion: los expertos enrutados y la tabla de embeddings n-gram se cuantizan a 4 bits, mientras que el resto de capas (atencion, Gated DeltaNet, expertos compartidos, proyecciones de hiperconexion, router y lm_head) se mantienen a 8 bits con group size 64.

El modelo es relevante para desarrolladores que trabajan con Apple Silicon y necesitan un modelo multimodal (image-text-to-text) en hungaro con un equilibrio razonable entre tamano (32 GiB de pesos) y calidad. La receta de cuantizacion mixta reduce la perdida frente al modelo FP8 de referencia a entre 0,5% y 0,9% en bits por caracter, frente al 6-9% que pierde la receta estandar de mlx-vlm a 4 bits. Es importante senalar que todas las mediciones se realizaron en una NVIDIA GB10 (DGX Spark) con el backend CUDA de MLX, y el autor indica explicitamente que no se ha probado en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, hiperconexiones y vision tower; cuantizacion mixta MLX |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group size 64) para expertos enrutados y tabla n-gram; 8-bit affine (group size 64) para el resto; vision tower en BF16 |
| Idiomas soportados | hungaro (hu), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 33,6 GB (32 GiB de pesos) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un transformer MoE con 40 capas de expertos enrutados (256 expertos por capa con proyecciones gate/up/down), atencion con Gated DeltaNet, proyecciones de hiperconexion, expertos compartidos y una torre de vision para entrada image-text-to-text. El checkpoint fuente es un fine-tune en hungaro (v2) con LoRA fusionado y un fix en lm_head, publicado en FP8. La cuantizacion MLX se realizo con mlx-vlm 0.8.5 descomprimiendo primero los pesos FP8 a BF16 y aplicando un predicado de cuantizacion personalizado que asigna 4 bits a los expertos enrutados y a la tabla de embeddings n-gram, y 8 bits al resto de modulos cuantificables.

El autor probo tambien un AWQ consciente de MoE sobre los expertos enrutados (escalas por canal plegadas en la norma de hiperconexion y en las proyecciones up de los expertos, calibrado con texto hungaro e ingles), pero las diferencias quedaron por debajo de la variacion entre conjuntos de test, por lo que no se incluyo en esta release. El MTP draft head no se incluye y la torre de vision no esta cuantizada (BF16) ni probada. Los archivos de tokenizer se simplificaron eliminando las entradas auto_map y los archivos Python de codigo remoto; el tokenizer carga desde tokenizer.json y produce los mismos token ids que el original en 400 documentos de prueba.

## Capacidades

- Generacion de texto en hungaro e ingles, con modo de razonamiento (thinking) activable o desactivable mediante la plantilla de chat.
- Entrada multimodal image-text-to-text (torre de vision presente, aunque no probada en esta build).
- Fine-tune especifico para hungaro orientado a respuestas empresariales cotidianas, texto legal y legislativo.
- Soporte de conversacion multi-turno mediante plantilla de chat compatible con mlx-vlm.
- Capacidad de generacion de codigo y matematicas heredada del modelo base Qwen4-35B-A3B (no medida en esta build).
- Tool calling y function calling: no disponible como dato verificado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato verificado en esta ficha.

## Casos de uso

- Redaccion de correspondencia empresarial en hungaro: el modelo fue evaluado especificamente en respuestas empresariales cotidianas (200 respuestas held-out), por lo que es adecuado para generar cartas a proveedores, comunicaciones internas y respuestas a clientes con un tono formal en hungaro.
- Procesamiento de documentacion legal y legislativa hungara: el conjunto de evaluacion de negocio y legal contiene aproximadamente un 45% de legislacion, lo que indica que el fine-tune esta orientado a este dominio; puede usarse para resumir, explicar o extraer informacion de textos legales.
- Extraccion de datos de facturas: el autor menciona la extraccion de facturas como una de las tareas previstas del fine-tune (aunque no medida en esta build), aprovechando la capacidad multimodal image-text-to-text para procesar documentos escaneados.
- Asistentes de escritura en hungaro sobre Apple Silicon: al estar en formato MLX, puede integrarse en aplicaciones locales para macOS con mlx-vlm, ofreciendo generacion de texto en hungaro sin depender de servicios en la nube.
- Sistemas RAG en hungaro: el fine-tune incluye pruebas de RAG en su evaluacion (no medidas en esta build), lo que lo hace candidato para responder preguntas sobre corpus hungaros empresariales o legales.
- Traduccion y adaptacion de contenido entre hungaro e ingles: el modelo soporta ambos idiomas y puede usarse para tareas de traduccion o generacion bilingue en entornos donde se requiere calidad en hungaro.
- Prototipado de investigacion en cuantizacion MoE: al ser un artefacto de investigacion con receta de cuantizacion documentada y reproducible, sirve como referencia para estudiar el impacto de la precision mixta en modelos MoE.

## Benchmarks y rendimiento

El autor publica metricas de bits por caracter (bits per character) y perdida frente al modelo FP8 de referencia en total negative log-likelihood, medidas en una NVIDIA GB10 con MLX 0.32.5 (backend CUDA) y vLLM para las filas FP8 y NVFP4.

| Modelo | Tamano | Wikipedia hungara (30 docs, 28.064 tokens) | Respuestas empresariales hungaras (40 docs, 9.689 tokens) | Negocio y legal hungaro (30 docs, 19.257 tokens) | Wikipedia inglesa (20 docs, 13.011 tokens) |
|---|---:|---:|---:|---:|---:|
| v2 FP8 (referencia) | 60 GB | 0,8523 | 0,8815 | 0,8151 | 0,6451 |
| NVFP4 release | 46,9 GB | +0,47% | +0,57% | +0,35% | no disponible |
| MLX 8-bit (no publicado) | 56 GiB | -0,01% | no disponible | no disponible | no disponible |
| **Este modelo (MLX 4-bit mixto)** | **32 GiB** | **+0,88%** | **+0,59%** | **+0,56%** | **+0,54%** |
| Igual con MoE-AWQ (no publicado) | 32 GiB | +0,80% | +0,82% | +0,54% | +0,43% |
| Receta MLX 4-bit por defecto (no publicado) | 30 GiB | +6,35% | +9,20% | +6,95% | +6,35% |
| 4-bit por defecto con tabla n-gram a 8 bits (no publicado) | 40 GiB | +6,36% | +8,09% | +6,87% | +6,06% |

No se midieron en esta build: juicio ciego de escritura, pruebas legales y RAG, ni extraccion de facturas. Una prueba de humo corta en hungaro (carta a proveedor, explicacion de nomina, thinking desactivado) produjo respuestas fluidas sin caracteres chinos, a unos 30 tokens por segundo en la GB10.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GiB de pesos en 4-bit mixto; con overhead de contexto y activaciones, se recomienda al menos 36-40 GiB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, unica plataforma donde se ha medido), Apple Silicon con al menos 48 GB de memoria unificada (no probado por el autor), NVIDIA A100 80GB o H100 para despliegues con margen amplio.
- Cabe en consumer GPU: no en GPUs de 24 GB (RTX 4090); si en Mac con 48 GB o mas de memoria unificada, aunque el autor no lo ha verificado.
- Opciones de despliegue: mlx-vlm 0.8.5 (probado), backend CUDA de MLX (probado en GB10); vLLM no aplica directamente a este formato MLX, aunque el checkpoint FP8 fuente si se evaluo con vLLM.
- Latencia y throughput estimados: aproximadamente 30 tokens por segundo en NVIDIA GB10 con MLX 0.32.5; no hay datos para Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bits/char vs FP8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-MLX-4bit (este) | 35B totales, 3B activos | no disponible | +0,54% a +0,88% | Apache 2.0 | MLX, safetensors, 32 GiB |
| Qwen4-35B-A3B-hu-FP8 (base) | 35B totales, 3B activos | no disponible | referencia | Apache 2.0 | FP8, 60 GB |
| Qwen4-35B-A3B-hu NVFP4 | 35B totales, 3B activos | no disponible | +0,35% a +0,57% | Apache 2.0 | NVFP4, 46,9 GB |
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Hugging Face |

## Limitaciones y advertencias

- Modelo no oficial: no es una release de Qwen ni esta respaldado por el equipo de Qwen ni por Apple.
- No probado en Mac: todas las mediciones se hicieron en NVIDIA GB10 con backend CUDA de MLX; el rendimiento en Apple Silicon es desconocido.
- Torre de vision no cuantizada (BF16) y no probada: las capacidades multimodales no estan verificadas en esta build.
- MTP draft head no incluido, por lo que no se dispone de decodificacion especulativa con ese cabezal.
- Perdida de calidad de cuantizacion: entre 0,54% y 0,88% en bits por caracter frente al FP8 de referencia, segun el conjunto de evaluacion.
- Evaluaciones incompletas: no se midieron juicio ciego de escritura, pruebas legales y RAG, ni extraccion de facturas.
- Sesgos conocidos: no disponibles como dato verificado; al ser un fine-tune en hungaro sobre un modelo base multilingue, puede heredar sesgos del modelo original y del corpus de fine-tune.
- Riesgo de alucinacion: no cuantificado en esta build; como todo modelo generativo, requiere validacion en produccion.
- Limitaciones de idioma: el fine-tune esta orientado a hungaro e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion no oficial conviene verificar la licencia del modelo base Qwen4-35B-A3B.
- Recuento de parametros no verificado: el tamano de 35B totales y 3B activos proviene del nombre del modelo, no de un recuento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-MLX-4bit
- Modelo base (FP8): https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
