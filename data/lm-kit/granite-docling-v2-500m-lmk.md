# lm-kit/granite-docling-v2-500m-lmk

## Resumen

Granite Docling V2 500M es un modelo compacto de visión-lenguaje desarrollado por IBM, diseñado específicamente para transcripción de páginas y análisis de maquetación de documentos. La versión aquí descrita es una cuantización y empaquetado realizado por lm-kit, que distribuye el decodificador en formato Q4_K_M y el proyector de visión en F16, incluyendo el enrutador de densidad y ambas rutas de detalle visual del modelo original.

El modelo resuelve el problema del parseo estructurado de documentos (OCR enriquecido): no se limita a extraer texto, sino que reconstruye la estructura de la página en formato Markdown, tablas HTML, fórmulas LaTeX y texto posicionado, utilizando los prompts de tarea DocLang entrenados por IBM. Con aproximadamente 419,7 millones de parámetros reales, está pensado para despliegue en entornos con recursos limitados donde un VLM de mayor tamaño resultaría inviable.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 permisiva y soporte de formatos de despliegue ligeros (GGUF y el contenedor propietario .lmk), lo que facilita su integración en pipelines de extracción documental, aplicaciones de escritorio y flujos de digitalización sin dependencia de infraestructura GPU de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (decodificador transformer + proyector de visión), con enrutador de densidad y rutas de detalle visual |
| Parámetros totales | 419.676.160 (dato real de safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (decodificador), F16 (proyector de visión y decodificador alternativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M y F16), archivo .lmk (contenedor LM-Kit) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje compuesta por un codificador visual, un proyector multimodal y un decodificador de lenguaje. La model card de lm-kit menciona explícitamente la inclusión de un "enrutador de densidad" (density router) y "ambas rutas de detalle visual" (both vision detail paths), lo que sugiere un mecanismo de enrutamiento que selecciona el nivel de detalle visual procesado según la tarea o la región de la imagen. El decodificador se distribuye cuantizado en Q4_K_M, mientras que el proyector de visión se mantiene en F16 para preservar la calidad de la representación visual.

El entrenamiento se orienta a tareas de transcripción de documentos mediante los prompts de tarea DocLang definidos por IBM, que permiten solicitar distintas salidas estructuradas (Markdown, tablas HTML, LaTeX, texto posicionado, maquetación). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripción de páginas de documentos a Markdown, preservando estructura y jerarquía.
- Extracción de tablas en formato HTML.
- Reconocimiento y conversión de fórmulas matemáticas a LaTeX.
- Extracción de texto con posicionamiento (coordenadas o disposición espacial).
- Análisis de maquetación de página (layout).
- Salida en texto plano además de los formatos estructurados.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Soporte de los prompts de tarea DocLang entrenados por IBM para seleccionar el tipo de salida.
- Integración con el runtime LM-Kit mediante la clase `VlmOcr` y la intención `VlmOcrIntent`.
- No se documenta soporte de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede transcribir la página a Markdown o HTML y extraer tablas de líneas de detalle, lo que permite alimentar sistemas de contabilidad sin OCR genérico ni post-procesado manual.
- Extracción de tablas financieras: gracias a la salida HTML de tablas, resulta adecuado para convertir balances y estados de resultados en estructuras parseables por pipelines de datos.
- Conversión de artículos científicos a Markdown con LaTeX: la capacidad de generar fórmulas en LaTeX lo hace útil para repositorios de documentación técnica y bases de conocimiento científico.
- Procesamiento por lotes en entornos con recursos limitados: con ~420 millones de parámetros y cuantización Q4_K_M, puede ejecutarse en CPU o GPU modesta dentro de flujos de digitalización masiva.
- Integración en aplicaciones .NET de escritorio: el runtime LM-Kit y el contenedor .lmk permiten incorporar OCR estructurado directamente en aplicaciones C# sin infraestructura de servidor adicional.
- Análisis de maquetación para accesibilidad: la salida de texto posicionado y layout facilita la reconstrucción del orden de lectura en documentos complejos.
- Preprocesado para RAG documental: la transcripción estructurada a Markdown sirve como etapa previa de chunking y indexación en sistemas de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,1 GB; la variante Q4_K_M del decodificador más el proyector F16 debería situarse en el rango de 1 a 3 GB de memoria en inferencia, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Por tamaño, es compatible con GPU de consumo de gama media y con ejecución en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: runtime LM-Kit (con soporte de Granite Docling V2), llama.cpp u otros runtimes compatibles con GGUF mediante el par decodificador Q4_K_M + proyector mmproj F16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Granite Docling V2 500M (lm-kit) | ~419,7 M | no disponible | Apache 2.0 | GGUF, .lmk | OCR y parseo de documentos |
| ibm-granite/granite-docling-v2-500m | ~419,7 M | no disponible | Apache 2.0 | safetensors (original) | OCR y parseo de documentos |
| Alternativas de OCR VLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos competidores que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es una cuantización de terceros (lm-kit): la calidad puede diferir de la del modelo original de IBM, especialmente en la decodificación Q4_K_M.
- No se documentan los idiomas soportados; el rendimiento multilingüe es incierto y debe validarse empíricamente.
- No se especifica la longitud de contexto, lo que limita la planificación de documentos de muchas páginas o imágenes de alta resolución.
- Riesgo de alucinación inherente a los modelos generativos: la transcripción puede introducir texto o estructuras no presentes en la imagen, especialmente en documentos de baja calidad.
- El contenedor .lmk requiere un runtime LM-Kit con soporte específico para Granite Docling V2; no es portable a otros entornos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM y de los datos de entrenamiento subyacentes.
- El modelo está especializado en documentos: no es adecuado como modelo de propósito general para conversación, código o razonamiento abierto.
- No se documenta soporte de tool calling ni de flujos agénticos, por lo que no debe asumirse en producción.

## Enlaces

- [Modelo en Hugging Face (lm-kit)](https://huggingface.co/lm-kit/granite-docling-v2-500m-lmk)
- [Modelo base en Hugging Face (IBM)](https://huggingface.co/ibm-granite/granite-docling-v2-500m)
