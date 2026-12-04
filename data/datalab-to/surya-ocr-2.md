# datalab-to/surya-ocr-2

## Resumen

Surya OCR 2 es un modelo de reconocimiento óptico de caracteres (OCR) y análisis de documentos desarrollado por Datalab. Se trata de un modelo de visión-lenguaje (image-text-to-text) de aproximadamente 650 millones de parámetros, construido sobre la arquitectura Qwen 3.5, que convierte imágenes de páginas y PDF en texto estructurado, incluyendo detección de bloques, análisis de maquetación (layout), orden de lectura y reconocimiento de tablas con filas y columnas.

El modelo resuelve el problema de la digitalización fiable de documentos heterogéneos: periódicos, libros de texto, formularios fiscales, notas manuscritas y documentos corporativos. Su relevancia actual radica en que alcanza un 83,3% en olmOCR-bench, la puntuación más alta entre modelos de menos de 3.000 millones de parámetros, y un 87,2% en un conjunto interno de evaluación de 91 idiomas, con un rendimiento de 5 páginas por segundo en una RTX 5090.

La versión 2 unifica las tareas de layout, OCR y reconocimiento de tablas en un único VLM servido mediante vLLM (GPU) o llama.cpp (CPU y Apple Silicon), lo que simplifica el despliegue respecto a pipelines con múltiples modelos especializados. El repo ocupa 2,8 GB y los pesos están en safetensors, con integración nativa en la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (image-text-to-text), familia Qwen 3.5 |
| Parametros totales | 686.154.304 (aproximadamente 650 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explícita; el despliegue vía llama.cpp permite cuantización GGUF |
| Idiomas soportados | 91 idiomas según el benchmark interno del autor; lista completa no disponible |
| Licencia | openrail (AI Pubs Open Rail-M modificada para los pesos; código Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Surya OCR 2 es un modelo de visión-lenguaje que combina un codificador visual con un modelo de lenguaje de la familia Qwen 3.5 (según la etiqueta `qwen3_5` del repositorio). El modelo ejecuta layout, OCR y reconocimiento de tablas a través de una única pasada de inferencia sobre la imagen de la página, en lugar de encadenar modelos especializados independientes. La detección de texto y el reconocimiento de texto se mantienen como componentes separados dentro del pipeline, según indica la model card.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La model card referencia el paper arXiv:2105.15203, correspondiente a la arquitectura Donut, base habitual en modelos de comprensión de documentos.

## Capacidades

- OCR de texto impreso y manuscrito sobre imágenes, PDF y carpetas de documentos.
- Detección de bloques de texto con bounding boxes por página.
- Análisis de maquetación (layout) que identifica tablas, imágenes, encabezados y otros elementos.
- Orden de lectura (reading order) para reconstruir el flujo lógico del documento.
- Reconocimiento de tablas con identificación de filas y columnas.
- Salida estructurada en JSON con bloques por página.
- Procesamiento multilingüe: 87,2% en un conjunto interno de 91 idiomas.
- Procesamiento por rangos de páginas en PDF (`--page_range`).
- Integración con vLLM en GPU y llama.cpp en CPU/Apple Silicon mediante un gestor de inferencia propio.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos históricos y periódicos: el modelo detecta bloques y reconstruye el orden de lectura, lo que permite convertir hemerotecas escaneadas en texto consultable manteniendo la estructura de columnas.
- Extracción de datos de formularios fiscales: el reconocimiento de tablas con filas y columnas facilita volcar declaraciones y formularios a estructuras tabulares para su posterior validación.
- Procesamiento de facturas y documentos corporativos en pipelines ETL: la salida JSON por bloques se integra directamente en sistemas de contabilidad o ERP sin post-procesado manual de maquetación.
- Accesibilidad documental: la conversión de PDF escaneados a texto estructurado permite generar versiones legibles por lectores de pantalla y motores de búsqueda.
- Digitalización de apuntes manuscritos: la model card incluye ejemplos de notas manuscritas con OCR, layout y reconocimiento de tablas, útil en entornos educativos.
- Indexación y búsqueda semántica de corpus documentales: el texto extraído con orden de lectura correcto alimenta sistemas RAG con contexto coherente, evitando fragmentos desordenados.
- Procesamiento masivo en CPU: gracias al backend llama.cpp, permite digitalizar lotes de documentos en servidores sin GPU, a costa de menor throughput que los 5 páginas/s en RTX 5090.
- Aplicación interactiva de prueba: el paquete incluye `surya_gui`, una app Streamlit para validar resultados sobre imágenes o PDF antes de integrar en producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| olmOCR-bench | 83,3% | Mejor puntuación entre modelos de menos de 3.000 M de parámetros |
| Benchmark interno multilingüe | 87,2% | Conjunto de 91 idiomas |
| Throughput | 5 páginas/s | Medido en RTX 5090 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 686 M de parámetros en precisión completa (fp16), aproximadamente 1,4 GB solo para pesos; en la práctica, el uso real depende de la resolución de imagen y del backend. Con cuantización GGUF de 4 bits, el modelo ocupa del orden de 400-500 MB.
- GPU recomendadas: RTX 5090 para el throughput máximo documentado (5 páginas/s); cualquier GPU con 4 GB o más de VRAM debería poder ejecutar el modelo en fp16, aunque no se documentan cifras para otras tarjetas.
- Cabe en GPU de consumo: sí, dado el tamaño de 650 M de parámetros.
- Opciones de despliegue: vLLM (GPU) y llama.cpp (CPU / Apple Silicon), gestionados por el propio paquete `surya-ocr`; también se puede apuntar a un servidor existente con `SURYA_INFERENCE_URL`. La librería transformers figura como librería principal del repo.
- Latencia y throughput: 5 páginas/s en RTX 5090 según el autor; no se documentan cifras para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | olmOCR-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surya OCR 2 | ~650 M | no disponible | 83,3% | openrail (pesos), Apache 2.0 (código) | Hugging Face, pip |
| Chandra (Datalab) | no disponible | no disponible | no disponible (el autor lo describe como su modelo de mayor precisión) | no disponible | Plataforma gestionada de Datalab |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con Chandra, el modelo de mayor precisión del mismo autor, sin cifras publicadas. No se dispone de datos de otros modelos OCR comparables en la documentación facilitada.

## Limitaciones y advertencias

- La licencia de los pesos es una AI Pubs Open Rail-M modificada: uso gratuito para investigación, uso personal y startups con menos de 5 millones de dólares de financiación o ingresos. El uso comercial más amplio requiere licencia de pago a través de Datalab.
- El código es Apache 2.0, pero esa licencia no cubre los pesos del modelo.
- Riesgo de errores de OCR en documentos de baja calidad, manuscritos complejos o tipografías inusuales; la model card separa explícitamente los errores de detección de texto de los de OCR.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- La lista completa de los 91 idiomas soportados no está publicada; el 87,2% es una media sobre un conjunto interno, por lo que el rendimiento por idioma puede variar.
- La longitud de contexto no está documentada, lo que dificulta estimar el tamaño máximo de página o documento procesable en una sola pasada.
- El throughput de 5 páginas/s está medido en una RTX 5090; en CPU mediante llama.cpp el rendimiento será sustancialmente menor y no se cuantifica.
- Para producción a gran escala conviene validar la precisión en el dominio concreto (formularios, manuscritos, tablas densas) antes de confiar en la salida sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datalab-to/surya-ocr-2
- Página del proyecto: https://www.datalab.to
- Documentación: https://docs.datalab.to
- Playground público: https://www.datalab.to/playground
- Precios y licencia comercial: https://www.datalab.to/pricing
- Repositorio de Chandra: https://github.com/datalab-to/chandra
- Paper de referencia (Donut): https://arxiv.org/abs/2105.15203
- Dataset de evaluación olmOCR-bench: https://huggingface.co/datasets/allenai/olmOCR-bench
