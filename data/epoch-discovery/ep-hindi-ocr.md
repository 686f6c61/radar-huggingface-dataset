# epoch-discovery/ep-hindi-ocr

## Resumen

ep-hindi-ocr es un modelo de reconocimiento óptico de caracteres (OCR) especializado en hindi y escritura devanagari, desarrollado por epoch-discovery como un ajuste fino (finetune) de nvidia/Nemotron-3.5-Parse. El modelo aborda el problema de la digitalización fiable de documentos en hindi, un idioma con más de 600 millones de hablantes y una representación comparativamente escasa en herramientas OCR de código abierto de alta calidad. Se distribuye como un modelo de 630,8 millones de parámetros en formato safetensors, con un tamaño de repositorio de 2,5 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para despliegue en hardware moderado.

La arquitectura declarada es `nemotron_parse`, un modelo multimodal de tipo image-text-to-text orientado a la comprensión de documentos, con código personalizado (`custom_code`) en la librería transformers. Su relevancia actual radica en que cubre un nicho poco atendido: OCR para devanagari con licencia abierta específica para el ecosistema índico (Indic Open Model License v1.0). El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de la descarga. La longitud de contexto y los detalles de cuantización no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nemotron_parse (image-text-to-text multimodal, transformers con custom_code) |
| Parámetros totales | 630.800.504 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | indic-open-model-license-v1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en nvidia/Nemotron-3.5-Parse, un modelo multimodal de tipo image-text-to-text diseñado para la comprensión de documentos (document AI). Sobre esta base, epoch-discovery ha realizado un ajuste fino específico para OCR en hindi con escritura devanagari. La pipeline declarada es `image-text-to-text`, lo que implica que el modelo acepta pares de imagen y texto y genera texto como salida, permitiendo tareas de transcripción y extracción de contenido a partir de imágenes de documentos.

No se han proporcionado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas en la información disponible. El modelo requiere `custom_code` en la librería transformers, es decir, código personalizado que debe cargarse con `trust_remote_code=True`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) para texto en hindi con escritura devanagari.
- Comprensión de imágenes de documentos (image-text-to-text), con salida textual.
- Extracción de contenido textual a partir de imágenes de documentos escaneados o fotografías.
- Capacidad conversacional (tag `conversational`), lo que sugiere interacción de tipo chat orientada a tareas de extracción.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al hindi según el tag de idioma `hi`.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de visión general (más allá de documentos): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos administrativos en hindi: el modelo puede procesar imágenes de formularios, notificaciones y expedientes gubernamentales en devanagari para convertirlos en texto estructurado, facilitando la gestión documental en organismos públicos y empresas que operan en el norte de la India.
- Extracción de datos de documentos fiscales y financieros: ideal para transcribir facturas, recibos y declaraciones impresas en hindi, permitiendo construir pipelines de ingestión para sistemas contables y ERP que necesitan operar con documentación local.
- Digitalización de literatura y prensa en hindi: bibliotecas, hemerotecas y editores pueden usar el modelo para transcribir prensa histórica o libros escaneados y hacerlos indexables y buscables.
- Automatización de procesos de KYC en entidades financieras: el modelo permitiría extraer información de documentos de identidad y comprobantes de domicilio impresos en hindi, reduciendo la intervención manual en la verificación de clientes.
- Sistemas de accesibilidad para documentos: aplicaciones que convierten documentos en hindi en texto legible por lectores de pantalla o asistentes de voz en dispositivo.
- Procesamiento de expedientes judiciales y legales: despachos y tribunales que trabajan con documentación en hindi pueden digitalizar e indexar expedientes para búsqueda y revisión, apoyándose en la salida de tipo image-text-to-text.
- Investigación lingüística y de OCR: investigadores que desarrollan datasets o evalúan sistemas de OCR indic pueden emplear el modelo como referencia de base para transcribir y anotar documentos en devanagari.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 630,8 millones de parámetros; en precisión completa (FP16 o BF16) el peso de los parámetros es de aproximadamente 1,26 GB, más los buffers y la memoria de activaciones. En cuantización de 8 bits se situaría en torno a 0,63 GB y en 4 bits en torno a 0,32 GB, aunque estos valores son estimaciones, ya que no se han publicado datos oficiales de cuantización.
- GPU recomendadas: no se ha especificado un requisito mínimo en la información. Dado su tamaño y su naturaleza multimodal de procesamiento de imágenes, se recomienda una GPU con al menos 8-16 GB de VRAM para el procesamiento de imágenes de documentos, aunque se debe verificar en la práctica.
- GPU de consumo: por el tamaño de los parámetros, el modelo podría encajar en GPU de consumo con suficiente VRAM (por ejemplo, RTX 3060 12 GB o superiores), aunque el componente de visión y el procesamiento de imágenes incrementan los requisitos. No disponible como dato verificado oficialmente.
- Opciones de despliegue: el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. Se puede cargar con la librería transformers (requiere `trust_remote_code=True`). No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI, aunque llama.cpp o GGUF requerirían una conversión no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso | Rendimiento |
|---|---|---|---|---|---|---|
| ep-hindi-ocr | 630,8 M | no disponible | hindi | indic-open-model-license-v1.0 | gated (requiere aceptar condiciones) | no disponible |
| nvidia/Nemotron-3.5-Parse (modelo base) | no disponible | no disponible | no disponible | no disponible | según nvidia | no disponible |
| Alternativas OCR de código abierto (por ejemplo, Tesseract, TrOCR) | no disponible en la información | no disponible | no disponible | no disponible | no disponible | no disponible |

La búsqueda web proporcionada no incluye modelos comparables con especificaciones verificables; el único referente directo es el modelo base nvidia/Nemotron-3.5-Parse, del cual este modelo es un ajuste fino especializado. No se dispone de datos comparativos de benchmarks.

## Limitaciones y advertencias

- El acceso está restringido (gated): es necesario aceptar las condiciones en la página de Hugging Face antes de la descarga y uso, lo que añade una fricción en la automatización de pipelines.
- Licencia: Indic Open Model License v1.0. Las condiciones de uso comercial deben revisarse en el texto de la licencia; no se especifican aquí los términos completos, por lo que debe consultarse antes de uso en producción.
- Idiomas: el modelo está etiquetado únicamente para hindi; no se garantiza el rendimiento en otros idiomas o escrituras índicas distintas de devanagari.
- Riesgo de alucinación: no hay información publicada sobre tasas de error o alucinación del modelo en tareas de OCR; en modelos de imagen-texto existe el riesgo de generar texto plausible pero incorrecto al transcribir documentos de baja calidad.
- Longitud de contexto: no disponible, lo que dificulta planificar el procesamiento de documentos extensos en una sola pasada.
- Cuantización: no se documentan tipos de cuantización soportados, lo que limita la optimización en despliegues con hardware restringido.
- Requiere `custom_code` (trust_remote_code): debe auditarse el código personalizado antes de ejecutarlo en entornos de producción, ya que implica cargar código remoto.
- Datos de entrenamiento y benchmarks ausentes: no se pueden verificar las métricas de precisión del modelo ni el origen de los datos de ajuste fino.
- El modelo tiene un número muy bajo de descargas y likes (4 y 0 en el momento del registro), lo que sugiere un uso limitado en la comunidad y escasa validación externa.

## Enlaces

- [Hugging Face: epoch-discovery/ep-hindi-ocr](https://huggingface.co/epoch-discovery/ep-hindi-ocr)
- [Modelo base: nvidia/Nemotron-3.5-Parse](https://huggingface.co/nvidia/Nemotron-3.5-Parse)
