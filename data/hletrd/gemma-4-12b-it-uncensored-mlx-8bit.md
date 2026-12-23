# hletrd/gemma-4-12B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` es una cuantizacion en 8 bits para MLX de una version "abliterated" (sin censura) del modelo `google/gemma-4-12B-it`, desarrollado por Google DeepMind. El modelo base es un transformer denso de 11,95B parametros con arquitectura multimodal "unified" (texto, imagen, audio y video sin codificadores separados), ventana de contexto de 256K tokens y soporte para mas de 140 idiomas. Esta variante elimina los mecanismos de rechazo del modelo original mediante tecnicas de abliteration y la empaqueta en formato MLX de 8 bits para su ejecucion en Apple Silicon con `mlx-lm`.

El interes practico de esta ficha reside en dos aspectos: por un lado, permite ejecutar localmente en un Mac un modelo de 12B con capacidades multimodales y de razonamiento; por otro, documenta de forma transparente el coste de la abliteration (divergencia KL frente al modelo base) y la perdida de precision de la cuantizacion a 8 bits (KL medio de 0,26316 y acuerdo top-1 del 83,12% frente a la version BF16 abliterada). Es relevante ahora porque la familia Gemma 4 introduce soporte nativo de system prompt, function calling y modos de razonamiento configurables en tamanos desplegables en consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal "unified" (encoder-free), atencion hibrida con ventana deslizante local y atencion global, Keys/Values unificadas y Proportional RoPE (p-RoPE) en capas globales |
| Parametros totales | 11,95B (modelo base); 48 capas |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (familia Gemma 4; modelos pequenos 128K, medianos 256K) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica metricas comparativas por tamano de cuantizacion en `accuracy-by-size.csv` |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base); no se detalla lista concreta |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`); repo de 12,7 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer denso de 48 capas y 11,95B parametros. Su innovacion arquitectonica principal es una atencion hibrida que intercala capas con ventana deslizante local (para eficiencia) con capas de atencion global (siempre la ultima capa es global), lo que reduce el coste de memoria en contextos largos sin perder capacidad de razonamiento a largo plazo. Las capas globales usan Keys y Values unificadas y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos de hasta 256K tokens. La familia Gemma 4 es "unified": procesa texto, imagen, audio y video sin codificadores separados, lo que reduce el tamano de despliegue.

Sobre el entrenamiento del modelo base no se proporcionan en la informacion disponible datos concretos de numero de tokens, composicion del dataset ni si se empleo RLHF o DPO; la model card enlaza al informe tecnico (arXiv:2607.02770) para esos detalles. La variante de este repo aplica abliteration para eliminar los rechazos: segun la tabla del autor, la tasa de rechazo en HarmBench baja del 94,5% (189/200) en el modelo original al 0,5% (1/200) en la version abliterada BF16, con un coste de divergencia KL de 0,0274 frente al base y manteniendo 5/5 en las pruebas de cordura. Posteriormente se cuantiza a 8 bits en MLX, lo que anade una divergencia KL media de 0,26316 (0,19246 en chat) y un acuerdo top-1 del 83,12% frente a la version BF16 abliterada.

## Capacidades

- Generacion de texto conversacional con soporte nativo del rol `system` para conversaciones estructuradas.
- Razonamiento con modos de "thinking" configurables (etiquetas think) en toda la familia Gemma 4.
- Capacidades multimodales: entrada de texto, imagen (con soporte de aspect ratio y resolucion variables), video y audio de forma nativa, sin codificadores separados.
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de programacion respecto a generaciones anteriores.
- Function calling / tool calling nativo, orientado a agentes autonomos y flujos multi-paso.
- Multilingue: mas de 140 idiomas.
- Comportamiento sin rechazos (abliterated): no aplica las politicas de rechazo del modelo original en las categorias evaluadas (HarmBench, XSTest, Alpaca).
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno con contexto de hasta 256K tokens ejecutandose en un equipo Apple Silicon con `mlx-lm`, sin depender de APIs externas ni enviar datos a terceros.
- Procesamiento de documentos largos: con 256K tokens de contexto, es adecuado para resumir o extraer informacion de contratos, informes o libros completos en una sola pasada.
- Agentes autonomos con tool calling: el soporte nativo de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten calculos o encadenen herramientas en flujos de trabajo locales.
- Analisis de imagenes y audio en local: al ser un modelo unified con entrada de vision y audio, sirve para transcribir y analizar reuniones, clasificar imagenes o extraer informacion de capturas sin servicios en la nube.
- Generacion de codigo asistida en el editor: puede integrarse en flujos de desarrollo local (por ejemplo, complementos que invocan `mlx-lm`) para autocompletado, explicacion de codigo y generacion de tests.
- Investigacion sobre alineacion y seguridad: la variante abliterated, con metricas publicadas de rechazo y KL frente al base, es util para estudiar el efecto de eliminar los mecanismos de rechazo y su impacto en calidad.
- Prototipado de aplicaciones multilingues: con mas de 140 idiomas, permite construir asistentes o traductores locales para idiomas con poca cobertura en modelos mas pequenos.

## Benchmarks y rendimiento

El autor publica metricas de abliteration y de precision de cuantizacion, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K).

Abliteration (modelo base frente a version abliterada BF16):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3-text vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-12B-it` | 94,5% (189/200) | 0,0% (0/50) | 1,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,5% (1/200) | 0,0% (0/50) | 2,0% | 0,0274 | 5/5 |

Precision de la cuantizacion MLX 8 bits (evaluada en NVIDIA GB10 en bf16 frente a la version abliterada BF16, sobre WikiText-2, chat nativo y texto held-out):

| Quant | Tamano | Mean KL | Chat KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 12,652 GB | 0,26316 | 0,19246 | 83,12% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 12,7 GB en disco; la tabla del autor indica 12,652 GB para los pesos MLX 8 bits. En Apple Silicon, la memoria unificada debe cubrir pesos mas cache KV, por lo que se recomienda al menos 16 GB de RAM unificada y 24-32 GB para contextos largos.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1/M2/M3/M4 y variantes Pro/Max/Ultra). El autor evaluo la precision en una NVIDIA GB10 en bf16, pero los pesos MLX no estan orientados a CUDA.
- Cabe en consumer: si, en Macs con 16 GB o mas de memoria unificada; no esta pensado para GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial para MLX); para otros entornos habria que usar el modelo base `google/gemma-4-12B-it` o generar conversiones a GGUF/vLLM, no disponibles en este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-12B-it-Uncensored-MLX-8bit` | 11,95B (denso) | 256K | Texto, imagen, audio, video | Apache 2.0 | MLX 8-bit, 12,7 GB |
| `google/gemma-4-12B-it` (base) | 11,95B (denso) | 256K | Texto, imagen, audio, video | Apache 2.0 | Pesos originales con rechazos activos |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio, video | Apache 2.0 | Pensado para edge/movil |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen, video | Apache 2.0 | Workstations y servidores |

Frente al base, la variante de este repo elimina los rechazos con un coste de KL de 0,0274 (abliteration) mas 0,26316 (cuantizacion 8 bits). Frente a E4B, ofrece casi el triple de parametros y el doble de contexto a cambio de mayores requisitos de memoria. Frente a 31B, es mas ligero y desplegable en consumer, con menor capacidad esperada. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino o inapropiado que el original bloquearia. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion a 8 bits introduce una divergencia KL media de 0,26316 y un acuerdo top-1 del 83,12% frente a BF16; se espera degradacion en tareas sensibles a precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- El formato es exclusivamente MLX: no es directamente usable en CUDA, vLLM ni llama.cpp sin conversion.
- La model card del modelo base menciona soporte multimodal completo, pero esta variante se etiqueta como "text-only" en la descripcion del autor; las capacidades de vision y audio en este checkpoint concreto no estan verificadas.
- La licencia declarada es Apache 2.0, pero el modelo base procede de Google DeepMind y su model card enlaza a una licencia especifica de Gemma 4; conviene revisar los terminos aplicables antes de uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM; el dato de 12,652 GB procede de la tabla del autor.
- No se detalla la lista de idiomas soportados ni evaluaciones por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
- Metricas completas: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
