# ggufvault/Huihui-gemma-4-E4B-it-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-E4B-it-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo multimodal huihui-ai/Huihui-gemma-4-E4B-it-abliterated, que a su vez deriva de google/gemma-4-E4B-it. La publica el usuario ggufvault y esta disenada para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con lo que se puede desplegar localmente en hardware de consumo.

El modelo combina texto e imagen (pipeline image-text-to-text) con arquitectura `Gemma4ForConditionalGeneration`, unos 8.000 millones de parametros segun la model card y 7.518.069.290 parametros segun los metadatos del Hub. La variante "abliterated" aplica una modificacion de pesos para reducir los rechazos y sesgos de censura del modelo original, con lo que produce respuestas menos restrictivas. La cuantizacion usa iMatrix (imatrix) con `IQ4_NL` y se distribuye junto a un `mmproj` para el proyector multimodal.

Es relevante para desarrolladores que quieran un modelo multimodal pequeno, con licencia Apache 2.0 y ejecutable sin dependencias de nube, aunque la modificacion abliterated introduce caveats importantes de seguridad y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, texto + vision + audio segun metadatos) |
| Parametros totales | ~8.000 millones (model card); 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (se referencia 128k en la tabla de benchmarks del modelo base) |
| Tipos de cuantizacion | IQ4_NL con iMatrix (imatrix); fichero GGUF + mmproj |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con template de chat embebido (`tokenizer.chat_template`, 11.926 caracteres) |
| Modelo base | huihui-ai/Huihui-gemma-4-E4B-it-abliterated (upstream: google/gemma-4-E4B-it) |
| Tamano del repo | 6,1 GB |
| Pipeline | image-text-to-text / any-to-any |
| Temperatura/top_p/top_k por defecto | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

La arquitectura declarada es `Gemma4ForConditionalGeneration`, un transformer multimodal de la familia Gemma 4 con capacidad de entrada de texto e imagen y, segun la tabla de benchmarks, tambien audio (CoVoST, FLEURS). El formato GGUF incluye `mmproj`, el proyector que permite procesar imagenes junto al modelo de lenguaje. La cuantizacion se ha realizado con llama.cpp usando iMatrix (imatrix) en `IQ4_NL`.

No hay informacion detallada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si la variante base de Google emplea RLHF o DPO. La modificacion "abliterated" de huihui-ai es una tecnica de edicion de pesos orientada a eliminar direcciones de rechazo (refusal), lo que se traduce en un comportamiento menos restrictivo, pero tambien en una perdida de alineamiento de seguridad que conviene evaluar antes de usar en produccion. No se documentan innovaciones tecnicas adicionales en los datos disponibles.

## Capacidades

- Generacion de texto y conversacion multi-turno con template de chat Gemma 4 Turn Format.
- Razonamiento, matematicas y codigo (segun benchmarks del modelo base: MMLU Pro 69,4%, AIME 2026 sin herramientas 42,5%, LiveCodeBench v6 52,0%).
- Capacidades de vision: interpretacion de imagenes, documentos y problemas graficos (MMMU Pro 52,6%, MATH-Vision 59,5%).
- Capacidades de audio (CoVoST 35,54, FLEURS 0,08 en el modelo base).
- Procesamiento de contexto largo: la variante base alcanza hasta 128k en MRCR v2 (25,4%), aunque el rendimiento cae frente a modelos mayores.
- Soporte de tool calling aparente: la plantilla Jinja2 del template incluye `format_parameters` para definicion de herramientas y parametros.
- Comportamiento "uncensored" o menos restrictivo por la modificacion abliterated.
- Compatible con despliegue en llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles.

## Casos de uso

- Asistente local multimodal sin conexion: el modelo procesa imagenes y texto con un GGUF de ~6,1 GB, adecuado para ejecucion en un portatil con GPU de consumo.
- Analisis de documentos e imagenes: con el proyector mmproj se pueden pasar capturas, escaneos o diagramas y obtener resumenes o extraccion de texto, util en trabajo de oficina sin subir datos a la nube.
- Generacion de codigo asistida: los benchmarks del modelo base (LiveCodeBench v6 52%) lo hacen util para autocompletado, explicacion de fragmentos y scripts pequenos en entornos locales.
- Chatbot de soporte con restricciones reducidas: el comportamiento abliterated permite conversaciones tecnicas de seguridad, red team o contenidos que otros modelos rechazan, siempre con evaluacion interna previa.
- Prototipado de agentes con tool calling: la plantilla de chat incluye estructuras de parametros que permiten invocar funciones en pipelines experimentales.
- Evaluacion e investigacion: como base para estudios de abliteration, cuantizacion imatrix o degradacion de capacidades tras cuantizar, comparando frente al modelo original.
- Despliegue en entornos air-gapped: al ser GGUF y Apache 2.0, se puede instalar en redes aisladas sin dependencias externas.

## Benchmarks y rendimiento

Los unicos datos disponibles son las cifras del modelo base google/gemma-4-E4B-it copiadas en la model card; no son resultados del modelo abliterated ni del GGUF cuantizado.

| Benchmark | Gemma 4 E4B | Gemma 3 27B (no think) | Gemma 4 12B Unified | Gemma 4 26B A4B |
|---|---|---|---|---|
| MMLU Pro | 69,4% | 67,6% | 77,2% | 82,6% |
| AIME 2026 no tools | 42,5% | 20,8% | 77,5% | 88,3% |
| LiveCodeBench v6 | 52,0% | 29,1% | 72,0% | 77,1% |
| Codeforces ELO | 940 | 110 | 1659 | 1718 |
| GPQA Diamond | 58,6% | 42,4% | 78,8% | 82,3% |
| Tau2 (media de 3) | 42,2% | 16,2% | 69,0% | 68,2% |
| BigBench Extra Hard | 33,1% | 19,3% | 53,0% | 64,8% |
| MMMLU | 76,6% | 70,7% | 83,4% | 86,3% |
| MMMU Pro | 52,6% | 49,7% | 69,1% | 73,8% |
| OmniDocBench 1.5 (menor es mejor) | 0,181 | 0,365 | 0,164 | 0,149 |
| MATH-Vision | 59,5% | 46,0% | 79,7% | 82,4% |
| MedXPertQA MM | 28,7% | no disponible | 48,7% | 58,1% |
| CoVoST | 35,54 | no disponible | 38,5 | no disponible |
| FLEURS (menor es mejor) | 0,08 | no disponible | 0,069 | no disponible |
| MRCR v2 8 needle 128k | 25,4% | 13,5% | 43,4% | 44,1% |

No se han publicado resultados de benchmarks especificos del modelo abliterated ni de esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal en `IQ4_NL` ronda los 6 GB; con contexto activo y cache KV se recomienda entre 8 y 12 GB de VRAM para uso comodo.
- GPU recomendadas: una RTX 4070 Ti / RTX 4080 / RTX 4090 (16-24 GB) permite cargar el modelo completo con margen para contexto largo; en GPUs de 12 GB como la RTX 3060 funciona con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB usando `IQ4_NL` y en CPU con memoria RAM de 16 GB (mas lento).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien servidores compatibles con el formato GGUF/llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependera de la GPU, el backend y la longitud de contexto.
- Para vision hay que cargar tambien el `mmproj`, lo que incrementa ligeramente el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-E4B-it-abliterated-i1-GGUF | ~8B (7,5B en metadatos) | no disponible (base: 128k) | Apache 2.0 | Si (texto, imagen, audio) | Variante abliterated y cuantizada IQ4_NL |
| google/gemma-4-E4B-it | ~8B | 128k | Gemma Terms / Apache 2.0 (segun el repo citado) | Si | Modelo original sin modificacion de seguridad |
| huihui-ai/Huihui-gemma-4-E4B-it-abliterated | ~8B | 128k | Apache 2.0 | Si | Original abliterated en safetensors |
| Gemma 4 E2B | ~4B | no disponible | Apache 2.0 | Si | Version menor, peor rendimiento en benchmarks |

## Limitaciones y advertencias

- La modificacion abliterated anula parte del alineamiento de seguridad; puede generar contenido no apto para entornos de cara al publico sin filtros adicionales.
- No hay evaluaciones publicadas del efecto de la abliteration sobre la calidad general; los benchmarks copiados corresponden al modelo base no modificado.
- La cuantizacion `IQ4_NL` reduce precision, algo especialmente sensible en tareas de matematicas, codigo y reconocimiento de documentos; los numeros reales pueden ser inferiores a los de la tabla.
- Riesgo de alucinacion: como todo modelo de ~8B, especialmente en contextos largos y preguntas factuales especializadas.
- No se documentan sesgos especificos; al derivar de Gemma, hereda los sesgos del modelo base.
- El rendimiento en contexto largo del modelo base E4B es bajo (MRCR v2 128k 25,4%), asi que no es adecuado para tareas que requieran recuperar informacion en ventanas muy extensas.
- La licencia del repo es Apache 2.0, pero el uso debe compatibilizarse con las condiciones de Google Gemma 4; conviene revisar los terminos del modelo original antes de uso comercial.
- No hay informacion sobre idiomas soportados; el comportamiento fuera de ingles puede ser irregular.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recien publicado y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Huihui-gemma-4-E4B-it-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Upstream Google: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Recursos de marca (logo): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
