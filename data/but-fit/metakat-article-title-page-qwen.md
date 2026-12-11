# BUT-FIT/metakat-article-title-page-qwen

## Resumen

MetaKat Article Title Page Qwen es un modelo de visión-lenguaje especializado en la extracción de metadatos estructurados a partir de las páginas iniciales de artículos y reseñas en publicaciones periódicas digitalizadas. Lo desarrolla el grupo BUT-FIT (Brno University of Technology, Facultad de Tecnologías de la Información) y se distribuye como un ajuste fino del modelo Qwen3.5-2B de Alibaba, concretamente sobre la distribución de Unsloth. El modelo resuelve un problema muy concreto de las bibliotecas digitales y los repositorios académicos: transformar la información impresa en la cabecera de un artículo (títulos, autores, afiliaciones, resúmenes, palabras clave, fechas, DOI, declaraciones de derechos) en un JSON conforme a un esquema formal.

Con 2.274.069.824 parámetros y una ventana de contexto configurada a 8.192 tokens en la receta de servicio recomendada, el modelo opera en la franja de los 2.000 millones de parámetros, lo que lo hace desplegable en una única GPU de consumo. Su entrada combina una imagen de página redimensionada con el algoritmo `line24` y el texto OCR en formato ALTO, sin prompt de sistema, y su salida es un objeto JSON con un esquema documentado en el repositorio.

Es relevante ahora porque cubre una tarea de extracción documental de alta precisión en el ámbito del patrimonio bibliográfico digitalizado, donde los modelos generalistas suelen fallar al respetar esquemas estrictos y enums cerrados de códigos de idioma ISO 639-2/B. El checkpoint publicado corresponde al paso 600 del ajuste fino, fusionado en precisión de 16 bits, y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), visión-lenguaje; detalles internos de capas y atención no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuración de servicio recomendada (vLLM `--max-model-len 8192`) |
| Tipos de cuantizacion | Pesos publicados en 16 bits (merged); cuantizaciones GGUF/AWQ/GPTQ no disponibles en el repositorio |
| Idiomas soportados | No disponible (la salida usa códigos ISO 639-2/B para el contenido extraído, pero no se declara el conjunto de idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, una arquitectura transformer multimodal de la familia Qwen3.5 orientada a tareas de imagen-texto a texto. Sobre esa base se aplicó un ajuste fino con LoRA, cuyo resultado se fusionó en un export autónomo de 16 bits correspondiente al checkpoint 600. El modelo base procede de la distribución de Unsloth (`unsloth/Qwen3.5-2B`, revisión `fffbc0d`), que a su vez deriva de `Qwen/Qwen3.5-2B`.

La innovación principal no está en la arquitectura sino en el diseño de la tarea: el modelo recibe una imagen de página redimensionada con `line24` junto con el texto OCR ALTO y devuelve un JSON que respeta un esquema formal completo, incluido un enum cerrado de códigos de idioma ISO 639-2/B. El entrenamiento se orientó a la extracción de metadatos de páginas de apertura de artículos y reseñas, con umbral de página de apertura de 0,5 y hasta 2.048 tokens de salida permitidos en la evaluación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Extracción de metadatos estructurados desde imágenes de páginas de publicaciones periódicas, combinando visión y OCR.
- Generación de JSON conforme a un esquema formal con campos obligatorios y enums cerrados (roles de agente, tipos de agente, códigos ISO 639-2/B).
- Identificación de títulos principales y paralelos, subtítulos, números y nombres de parte.
- Extracción de autores y contribuyentes con rol, tipo (personal, corporativo, conferencia), tratamientos, afiliaciones, correo electrónico y ORCID.
- Detección de resúmenes y listas de palabras clave con su idioma.
- Extracción de clasificaciones temáticas con esquema y valores.
- Procesamiento de reseñas: obras reseñadas con su cita completa, títulos, creadores, datos de publicación, series, ISBN, extensión e idioma original.
- Extracción de fechas (publicación, recepción, revisión, aceptación), DOI y declaraciones de copyright, licencia y financiación.
- Modo conversacional con plantilla de chat de Qwen; el autor recomienda desactivar el modo de razonamiento (`enable_thinking: false`) en el servicio.
- No se documentan capacidades de tool calling, agentes multi-paso ni audio.

## Casos de uso

- Digitalización de revistas académicas en bibliotecas: el modelo procesa la página de apertura de cada artículo junto con su OCR ALTO y devuelve un JSON listo para ingestión en un repositorio institucional, evitando la catalogación manual campo por campo.
- Enriquecimiento de metadatos en repositorios OAI-PMH: integrado en un pipeline que recorre páginas digitalizadas, genera registros con título, autores, afiliaciones, DOI y fechas, y los mapea a Dublin Core o MODS.
- Extracción de afiliaciones y ORCID para desambiguación de autores: el campo `agents[]` incluye afiliación, correo y ORCID, lo que permite alimentar sistemas de identificación de investigadores con datos impresos en la cabecera.
- Procesamiento de reseñas de libros en revistas: el campo `reviewedWorks[]` captura la obra reseñada, su ISBN, editorial, serie e idioma original, lo que facilita la creación de índices de reseñas.
- Cumplimiento y gestión de derechos: la extracción de `copyrightStatement`, `licenceStatement` y `fundingStatement` permite auditar las condiciones de reutilización de cada artículo digitalizado de forma automatizada.
- Investigación en humanidades digitales: la estructuración masiva de metadatos de publicaciones periódicas históricas permite análisis bibliométricos y estudios de redes de colaboración a partir de corpus digitalizados.
- Verificación de páginas de apertura: con el umbral de 0,5 y la devolución de un array `items` vacío cuando no hay artículo, el modelo sirve para clasificar qué páginas de un volumen contienen el inicio de un artículo y cuáles no.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en 16 bits, los 2.274 millones de parámetros ocupan aproximadamente 4,5 GB solo en pesos, más memoria para el encoder visual, el procesador de imagen y la caché KV; se estiman entre 6 y 8 GB en FP16/BF16. En cuantización de 8 bits, alrededor de 3-4 GB; en 4 bits, alrededor de 2-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio de alto rendimiento con vLLM; RTX 4090, RTX 4080 o RTX 3090 para despliegue en una sola GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en 16 bits, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con `--max-model-len 8192`, `--limit-mm-per-prompt '{"image":1}'` y `--default-chat-template-kwargs '{"enable_thinking":false}'`. También es compatible con la librería `transformers`; llama.cpp, Ollama y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaKat Article Title Page Qwen | 2,27 B | 8.192 (config. servicio) | Extracción de metadatos de páginas de artículo | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2 B aprox. | No disponible | Visión-lenguaje generalista | No disponible en la información | Hugging Face |
| Modelos OCR/VLM generalistas de 2-3 B | Variable | Variable | OCR y descripción de documentos | Variable | Hugging Face |

La comparación con alternativas específicas de extracción de metadatos documentales no está disponible en la información proporcionada. Frente a su modelo base Qwen3.5-2B, la diferencia principal es la especialización en un esquema JSON cerrado y la integración con OCR ALTO, no un aumento de capacidades generales.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en páginas de apertura de artículos y reseñas de publicaciones periódicas; su uso fuera de ese dominio no está validado.
- Requiere como entrada una imagen redimensionada con `line24` y el texto OCR en formato ALTO; no se documenta su comportamiento con otras representaciones de OCR o imágenes sin texto OCR.
- El rendimiento depende de la calidad del OCR subyacente: errores en el ALTO se propagan a los metadatos extraídos.
- No se declaran los idiomas de entrenamiento, por lo que el soporte multilingüe real es desconocido pese a que la salida use códigos ISO 639-2/B.
- Riesgo de alucinación en campos opcionales (DOI, ORCID, correo electrónico, declaraciones de copyright) cuando la página no los contiene; conviene validar contra el esquema y contra la imagen original.
- El checkpoint publicado corresponde al paso 600 del ajuste fino; no se documenta una evaluación comparativa con otros checkpoints.
- No se dispone de datos de sesgos, benchmarks de robustez ni evaluación en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar antes de un despliegue comercial.
- El modo de razonamiento debe desactivarse según la receta del autor; activarlo puede alterar el formato de salida JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-article-title-page-qwen
- Modelo base (distribución Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B/tree/fffbc0d8711cf87df6d1f97938c5e50ef94aadc7
- Modelo original Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor de destino de páginas de apertura MetaKat (resizing `line24` y ALTO): https://github.com/DCGM/MetaKat/blob/12100d8/metakat/toc/engines/core/toc_destination/engine_vlm_article_opening.py
- Esquema JSON de salida: incluido en el repositorio como `schema.json`
- Licencia Apache 2.0: incluida en el repositorio como `LICENSE`
