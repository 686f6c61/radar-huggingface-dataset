# bodhan-ai/indic-ocr

## Resumen

Indic-OCR es un modelo vision-language de bodhan-ai orientado a OCR y análisis de documentos en lenguas índicas. Convierte imágenes de documentos en texto estructurado e incorpora tareas de parsing documental, análisis de layout y recuperación del orden de lectura, lo que lo diferencia de un OCR plano que solo devuelve caracteres sueltos.

El modelo se distribuye en formato safetensors con un repositorio de 2,1 GB y cubre 24 idiomas: inglés y 23 lenguas de la India (asamés, bengalí, bodo, dogri, guyaratí, hindi, kannada, cachemir, konkani, maithili, malayalam, manipuri, maratí, nepalí, oriya, panyabí, sánscrito, santali, sindhi, tamil, telugu y urdú, entre otras). Los tags del repositorio indican una arquitectura que combina un backbone de detección RT-DETR para layout con un modelo de lenguaje basado en Qwen para la generación de texto, dentro de un pipeline image-to-text.

Su relevancia actual radica en el vacío de herramientas de OCR de calidad para lenguas índicas con alfabetos brahmicos y sistemas de escritura complejos, un segmento desatendido por los OCR comerciales centrados en latín. El acceso está restringido: requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con backbone de deteccion RT-DETR y modelo de lenguaje basado en Qwen (detalles exactos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 24: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | other (licencia personalizada; acceso restringido con aceptacion de condiciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,1 GB |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

Los tags del repositorio describen una arquitectura híbrida de visión y lenguaje: un componente de detección de objetos RT-DETR para el análisis de layout (localización de bloques de texto, tablas, figuras y regiones del documento) y un modelo de lenguaje de la familia Qwen que recibe la información visual y genera la transcripción y la estructura del documento. El pipeline declarado es image-to-text y las tareas cubiertas incluyen OCR, document-parsing, layout-analysis y reading-order, lo que sugiere que el modelo no solo transcribe sino que reconstruye el orden lógico de lectura de la página.

No se ha publicado en la información disponible el número de parámetros, el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco hay detalle sobre innovaciones concretas de decodificación o atención. Cualquier afirmación sobre estos puntos sería especulativa.

## Capacidades

- Reconocimiento óptico de caracteres en 24 idiomas, con cobertura amplia de escrituras brahmicas (devanagari, bengalí, tamil, telugu, kannada, malayalam, guyaratí, oriya, panyabí) y escrituras persoárabes (urdú, sindhi, cachemir).
- Análisis de layout documental: detección de regiones, bloques de texto, tablas y figuras mediante el componente RT-DETR.
- Recuperación del orden de lectura, necesario para documentos multicolumna, formularios y páginas con mezcla de texto e imágenes.
- Parsing documental: salida estructurada más allá del texto plano, apta para extracción de campos.
- Procesamiento de inglés junto a las lenguas índicas, lo que permite documentos bilingües.
- Capacidades de modelo vision-language: interpretación de la imagen completa, no solo de líneas aisladas.
- No se dispone de información sobre soporte de tool calling, modo agente, razonamiento multi-paso ni modos de pensamiento extendido.

## Casos de uso

- Digitalización de archivos administrativos en la India: el modelo procesa formularios, certificados y expedientes con texto en hindi, tamil o bengalí y devuelve el contenido estructurado respetando el orden de lectura, algo crítico en documentos con campos y tablas.
- Extracción de datos de libros de texto y material educativo: dado el enfoque de Bodhan.AI en el sistema educativo indio, el modelo sirve para convertir escaneos de libros en texto indexable y reutilizable en plataformas de aprendizaje.
- Procesamiento de documentos multilingües bilingües inglés-lengua índica: informes oficiales y publicaciones que mezclan inglés con una lengua regional se transcriben en una sola pasada gracias a la cobertura de 24 idiomas.
- Automatización de archivos judiciales y notariales: documentos con layout complejo, sellos y tablas se analizan con el componente de layout para separar regiones antes de la transcripción.
- Construcción de corpus para entrenamiento de modelos en lenguas de bajos recursos: la salida de OCR de calidad alimenta datasets de texto en idiomas como santali, bodo, konkani o maithili, donde escasean corpus digitales.
- Digitalización de prensa histórica regional: periódicos en escrituras brahmicas con columnas múltiples se procesan recuperando el orden de lectura correcto entre columnas.
- Integración en pipelines de gestión documental empresarial: el modelo puede actuar como etapa de ingesta que convierte PDFs escaneados en texto estructurado antes de pasar a un sistema de búsqueda o extracción de entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa 2,1 GB en safetensors, lo que sugiere un modelo de tamaño moderado; la VRAM necesaria para inferencia en precisión nativa sería del orden de 3 a 5 GB, aunque no se dispone de cifras oficiales.
- No hay información publicada sobre GPU recomendadas ni sobre si el modelo cabe en tarjetas de consumo como la RTX 4090 o la RTX 3090; por el tamaño del repositorio, es plausible que quepa en GPU de consumo de gama alta, pero es una estimación no confirmada.
- No se han documentado opciones de despliegue específicas (vLLM, llama.cpp, Ollama, TGI) ni formatos GGUF cuantizados en la información disponible.
- No hay datos de latencia ni throughput.
- El acceso restringido implica que la descarga y el despliegue requieren aceptar previamente las condiciones en Hugging Face.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Los modelos OCR multilingües habituales (como los basados en TrOCR o los pipelines de PaddleOCR y Surya) no aparecen en la información proporcionada, y no se han publicado métricas de Indic-OCR que permitan comparar parámetros, contexto o rendimiento. Cualquier tabla comparativa sería inventada.

## Limitaciones y advertencias

- Licencia "other" con acceso restringido: es imprescindible revisar las condiciones de uso antes de emplearlo en producción o con fines comerciales; no se garantiza uso comercial libre.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en documentos degradados (baja resolución, ruido, inclinación).
- La cobertura de 24 idiomas no implica calidad homogénea: las lenguas con menos datos de entrenamiento (santali, bodo, konkani, maithili) probablemente rindan peor que hindi o bengalí, aunque no hay métricas que lo confirmen.
- No se conoce la longitud de contexto del componente de lenguaje, lo que limita prever el comportamiento en documentos muy largos o páginas densas.
- Al ser un modelo vision-language, existe riesgo de que el componente generativo "complete" texto ausente o ilegible en lugar de marcarlo, un riesgo típico de los OCR generativos.
- No hay información sobre requisitos de licencia para redistribución de los pesos ni sobre restricciones de uso en productos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bodhan-ai/indic-ocr
- Sitio de Bodhan.AI: https://bodhan.ai/
- No se han encontrado en la búsqueda web papers, blogs técnicos, repositorios de código ni demos adicionales.
