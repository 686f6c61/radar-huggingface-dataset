# furiosa-ai/Qwen3-VL-2B-Instruct

## Resumen

`furiosa-ai/Qwen3-VL-2B-Instruct` es un paquete de despliegue publicado por FuriosaAI que contiene los pesos de `Qwen/Qwen3-VL-2B-Instruct`, un modelo denso de visión-lenguaje de 2.000 millones de parámetros de la serie Qwen3-VL, junto con un Furiosa Executable Bundle (FXB) compilado para ejecutarse en la NPU FuriosaAI RNGD mediante la librería `furiosa-llm`. No es un modelo nuevo ni un ajuste fino: es una redistribución del modelo upstream con artefactos de compilación específicos para hardware de FuriosaAI.

El modelo combina un codificador de visión con un decodificador transformer denso, emplea embeddings posicionales Interleaved-MRoPE y fusión de características multinivel DeepStack, y procesa entradas de imagen, vídeo y texto para generar texto. Esta edición es la variante Instruct (sin modo de razonamiento explícito) y soporta tool calling mediante el parser `hermes`, exponiendo una API compatible con OpenAI a través de `furiosa-llm serve`.

Su relevancia radica en que permite ejecutar un VLM de 2B en una única tarjeta RNGD (8 PEs por tarjeta, tensor-parallel de 8 PEs) sin cuantización adicional, manteniendo la precisión de los pesos originales, y con soporte de mensajes multimodales estilo OpenAI con partes `image_url`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso con codificador de visión; Interleaved-MRoPE y DeepStack) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sin cuantización (misma precisión que los pesos upstream) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + Furiosa Executable Bundle (FXB); librería `furiosa-llm` |
| Entrada / salida | Imagen + texto / texto |
| Hardware objetivo | FuriosaAI RNGD (1 tarjeta, tensor-parallel de 8 PEs) |
| Tamaño del repositorio | 15,9 GB |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL en configuración densa: un codificador de visión acoplado a un decodificador transformer denso de 2.127.532.032 parámetros totales. Incorpora Interleaved-MRoPE como esquema de embeddings posicionales y DeepStack para la fusión de características visuales a varios niveles, lo que permite integrar información de distintas capas del codificador visual en el decodificador de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, ya que la model card de este repositorio es una ficha de despliegue y remite a la model card upstream de `Qwen/Qwen3-VL-2B-Instruct` para esos detalles. La innovación destacable de este repositorio concreto es de infraestructura: la inclusión de un FXB precompilado que mapea el modelo a una única tarjeta RNGD con tensor-parallel de 8 PEs, sin cuantización, ejecutable con `furiosa-llm serve`.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen + texto) mediante mensajes de chat estilo OpenAI con partes `image_url`.
- Comprensión visual: OCR, análisis de documentos y gráficos, razonamiento espacial y comprensión de vídeo, según la descripción del modelo upstream.
- Tool calling / function calling nativo, habilitado en el servidor con `--enable-auto-tool-choice --tool-call-parser hermes`.
- Conversación multiturno con rol de sistema, usuario y asistente en formato chat.
- Procesamiento de imágenes remotas (`http://`, `https://`), inline en base64 (`data:`) y locales (`file://`, requiriendo `--allowed-local-media-path`).
- Control de tamaño de imagen mediante `min_pixels` y `max_pixels` en el procesador multimodal.
- Límite configurable de imágenes por prompt (`--image-limit-per-prompt`) y restricción de dominios remotos (`--allowed-media-domains`).
- Edición Instruct sin modo de razonamiento explícito (no es la variante Thinking).

## Casos de uso

- Digitalización y extracción de documentos: el modelo puede recibir una imagen de factura, formulario o tabla y devolver texto estructurado, aprovechando sus capacidades de OCR y análisis de documentos descritas para la serie Qwen3-VL.
- Análisis de gráficos y dashboards: enviar una captura de un panel de métricas y pedir resúmenes o detección de anomalías visuales, útil en herramientas internas de monitorización.
- Atención al cliente multimodal: gestionar conversaciones multiturno donde el usuario adjunta capturas de pantalla o fotos de productos, con la API compatible con OpenAI facilitando la integración en backends existentes.
- Agentes con acceso a herramientas: combinar tool calling (`hermes`) con entrada visual para construir agentes que inspeccionan imágenes y deciden llamadas a funciones, por ejemplo para clasificar tickets con adjuntos y abrir incidencias.
- Comprensión de vídeo en pipelines de moderación o catalogación: procesar fotogramas o clips para etiquetado automático de contenido, con control de resolución mediante `min_pixels`/`max_pixels`.
- Asistencia en accesibilidad: describir imágenes o escenas para usuarios con discapacidad visual en aplicaciones de escritorio o móvil, con despliegue en una única tarjeta RNGD.
- Automatización de QA visual en CI: comparar capturas de interfaz generadas en pruebas y describir diferencias, integrándolo como servicio HTTP en un pipeline.
- Razonamiento espacial en robótica o logística: interpretar imágenes de almacenes o entornos para localizar objetos y describir relaciones espaciales, aprovechando las capacidades de razonamiento espacial del modelo upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: FuriosaAI RNGD, una única tarjeta por instancia (8 PEs por tarjeta, tensor-parallel de 8 PEs).
- VRAM: no disponible como dato de GPU; el despliegue de referencia es sobre NPU RNGD, no sobre GPU.
- GPU recomendadas: no disponible para este repositorio; la model card indica que el modelo upstream también funciona con vLLM, SGLang y Transformers, pero no detalla GPUs concretas.
- Tamaño del repositorio: 15,9 GB, lo que da una cota superior del espacio en disco necesario para pesos y artefactos FXB.
- Opciones de despliegue: `furiosa-llm serve Qwen/Qwen3-VL-2B-Instruct` (servidor compatible con OpenAI en el puerto 8000 por defecto); alternativamente vLLM, SGLang y Transformers usando el modelo upstream.
- Latencia y throughput: no disponible.
- Opciones de servidor relevantes: `--allowed-local-media-path`, `--allowed-media-domains`, `--image-limit-per-prompt`, `--media-io-kwargs`, `--mm-processor-kwargs`, `--enable-auto-tool-choice`, `--tool-call-parser hermes`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/Qwen3-VL-2B-Instruct | 2.127.532.032 (denso) | No disponible | Imagen + texto / texto | Apache 2.0 | Hugging Face, librería `furiosa-llm`, hardware RNGD |
| Qwen/Qwen3-VL-2B-Instruct (upstream) | 2.127.532.032 (denso) | No disponible | Imagen + texto / texto | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers |
| Qwen3-VL (variante Thinking de 2B) | No disponible | No disponible | Imagen + texto / texto | Apache 2.0 | Hugging Face (serie Qwen3-VL) |
| Otros VLM de ~2B (p. ej. familia PaliGemma o SmolVLM) | No disponible en la información proporcionada | No disponible | Imagen + texto / texto | No disponible | No disponible |

La diferencia principal entre este repositorio y el upstream es el empaquetado: pesos idénticos más un FXB para RNGD, con soporte de servidor `furiosa-llm` y parser de tool calling `hermes`. No hay datos de benchmarks que permitan comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Es un paquete de despliegue, no un modelo entrenado por FuriosaAI: cualquier limitación del modelo upstream `Qwen/Qwen3-VL-2B-Instruct` se hereda íntegramente.
- Al ser un modelo de 2B parámetros, la capacidad de razonamiento complejo y el conocimiento factual son limitados en comparación con modelos de mayor escala; riesgo de alucinación en preguntas abiertas y en lectura de documentos densos.
- La model card no documenta sesgos conocidos, composición del dataset ni idiomas soportados; no hay información sobre cobertura multilingüe verificable.
- La longitud de contexto no está indicada en la información disponible, lo que impide planificar cargas de trabajo con documentos o vídeos largos sin consultar la model card upstream.
- El despliegue de referencia está atado a hardware FuriosaAI RNGD; fuera de esa plataforma hay que usar el modelo upstream con vLLM, SGLang o Transformers, perdiendo los artefactos FXB.
- El repositorio ocupa 15,9 GB, muy por encima de lo esperable para 2B parámetros en bf16, debido a los artefactos compilados adicionales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de Furiosa-LLM y del runtime de RNGD, que pueden tener licencias propias distintas de la del modelo.
- La variante es Instruct (sin modo de razonamiento explícito); para tareas que requieran cadenas de pensamiento largas puede ser preferible la variante Thinking de la serie.
- En producción conviene acotar el tamaño de imagen (`min_pixels`/`max_pixels`), el número de imágenes por prompt y los dominios remotos permitidos para evitar abusos de memoria y SSRF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-VL-2B-Instruct
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM (introducción): https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guía de modelos visión-lenguaje: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html
- Opciones de servidor multimodal: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html#server-options
- Opciones multimodales: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html#multimodal-options
- Guía de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Servidor Furiosa-LLM (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/ (referencia de servidor; la URL de la model card aparece truncada)
