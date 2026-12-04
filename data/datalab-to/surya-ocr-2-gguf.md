# datalab-to/surya-ocr-2-gguf

## Resumen

Surya es un modelo de reconocimiento óptico de caracteres (OCR) y análisis de documentos desarrollado por Datalab, una empresa especializada en inteligencia documental. Con aproximadamente 650 millones de parámetros, Surya 2 se posiciona como una solución compacta pero de alta precisión para convertir documentos PDF e imágenes en texto estructurado, incluyendo análisis de maquetación (layout), orden de lectura y reconocimiento de tablas. El modelo se distribuye en formato GGUF y se ejecuta mediante un VLM servido por vLLM (GPU) o llama.cpp (CPU / Apple Silicon).

La relevancia de Surya 2 radica en su combinación de precisión y eficiencia: alcanza un 83,3 % en olmOCR-bench, el mejor resultado para modelos de menos de 3.000 millones de parámetros, y procesa 5 páginas por segundo en una RTX 5090. Además, mantiene un rendimiento multilingüe del 87,2 % en un conjunto interno de 91 idiomas, lo que lo convierte en una opción atractiva para pipelines de digitalización documental a gran escala.

El modelo se apoya en la arquitectura Qwen3.5 (según los tags de Hugging Face) y se integra en el ecosistema transformers con pipeline image-text-to-text. Su licencia openrail modificada permite uso gratuito para investigación, uso personal y startups con menos de 5 millones de dólares de financiación o ingresos, mientras que el código de la librería `surya-ocr` se publica bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parámetros totales | 632.103.744 (~650 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el repositorio distribuye pesos en formato GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | Multilingüe; evaluado en 91 idiomas (sin listado explícito) |
| Licencia | OpenRail modificada (AI Pubs Open Rail-M); código Apache 2.0 |
| Formato de pesos | GGUF (repositorio GGUF); la librería transformers también está soportada |

## Arquitectura y entrenamiento

Surya 2 es un modelo de lenguaje-visión (VLM) construido sobre la arquitectura Qwen3.5, según los tags del repositorio. El modelo integra en un único VLM las tareas de análisis de maquetación, OCR y reconocimiento de tablas, sustituyendo a los múltiples modelos especializados de versiones anteriores. La detección de texto y el reconocimiento OCR se mantienen como componentes separados dentro del pipeline, tal como se indica en la model card.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un benchmark interno de 91 idiomas para evaluar el rendimiento multilingüe, pero no especifica la composición lingüística del corpus de entrenamiento. Como innovación destacable, el modelo unifica layout, OCR y table recognition en un solo VLM servido por vLLM o llama.cpp, lo que simplifica el despliegue y reduce la latencia frente a pipelines con múltiples modelos.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes y PDF, con salida de texto y bounding boxes.
- Análisis de maquetación (layout analysis): detección de tablas, imágenes, encabezados y otros bloques documentales.
- Orden de lectura (reading order) para reconstruir el flujo lógico del documento.
- Reconocimiento de tablas con identificación de filas y columnas.
- Procesamiento multilingüe: 87,2 % en un conjunto interno de 91 idiomas.
- Procesamiento por lotes de imágenes, PDFs o carpetas completas mediante la CLI `surya_ocr`.
- Soporte de rangos de páginas (`--page_range`) para procesar subconjuntos de PDFs.
- Integración con servidores de inferencia externos mediante `SURYA_INFERENCE_URL`.
- Interfaz interactiva vía Streamlit (`surya_gui`) para pruebas con imágenes o PDFs.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido; el modelo está especializado en inteligencia documental.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo procesa documentos página a página con una CLI que acepta imágenes, PDFs o carpetas completas, generando un `results.json` con bloques de texto y coordenadas. Su throughput de 5 páginas/s en RTX 5090 lo hace viable para lotes de miles de documentos.
- Extracción de datos de formularios fiscales y corporativos: la combinación de layout analysis y table recognition permite identificar campos, filas y columnas en formularios escaneados, facilitando la extracción estructurada de importes, fechas y conceptos.
- Reconstrucción de orden de lectura en periódicos y revistas: el modelo detecta bloques y establece el orden de lectura, lo que permite generar texto lineal a partir de maquetaciones complejas de varias columnas.
- Procesamiento de apuntes manuscritos: la model card incluye ejemplos de notas manuscritas con OCR, layout y table recognition, lo que lo hace adecuado para digitalizar cuadernos y documentos escaneados a mano.
- Enriquecimiento de pipelines RAG: al convertir PDFs en texto estructurado con bloques y tablas, Surya 2 alimenta sistemas de recuperación aumentada con contenido documental limpio y con orden de lectura correcto.
- Digitalización multilingüe de bibliotecas y archivos: con un rendimiento del 87,2 % en 91 idiomas, puede emplearse para digitalizar colecciones con documentos en múltiples lenguas sin cambiar de modelo.
- Automatización de extracción de tablas financieras: el reconocimiento de filas y columnas permite convertir tablas de informes anuales o extractos en estructuras tabulares procesables.
- Despliegue en entornos sin GPU: gracias al formato GGUF y a llama.cpp, puede ejecutarse en CPU o Apple Silicon para digitalización en local o en servidores sin acelerador gráfico.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| olmOCR-bench | 83,3 % | Mejor resultado para modelos de menos de 3.000 M de parámetros |
| Benchmark interno multilingüe (91 idiomas) | 87,2 % | Conjunto interno de Datalab |
| Throughput | 5 páginas/s | RTX 5090 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general, dado que el modelo está especializado en OCR y análisis documental.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~650 M de parámetros, en cuantización GGUF de 4 bits el modelo ocuparía del orden de 0,4-0,5 GB de pesos, más el overhead del servidor vLLM o llama.cpp.
- GPU recomendadas: RTX 5090 para el máximo throughput documentado (5 páginas/s); cualquier GPU consumer con suficiente VRAM para el backend vLLM debería ser viable dado el reducido tamaño del modelo.
- Cabe en GPU consumer: sí, por el tamaño del modelo (~650 M de parámetros); la model card cita explícitamente la RTX 5090.
- Opciones de despliegue: vLLM (GPU), llama.cpp (CPU / Apple Silicon), transformers, servidor de inferencia externo vía `SURYA_INFERENCE_URL`, CLI `surya_ocr` y app Streamlit `surya_gui`.
- Latencia y throughput: 5 páginas/s en RTX 5090 según la model card; no se documentan latencias para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | olmOCR-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surya 2 (datalab-to) | ~650 M | No disponible | 83,3 % | OpenRail modificada | Hugging Face, GGUF |
| Chandra (datalab-to) | No disponible | No disponible | No disponible | No disponible | Plataforma gestionada de Datalab |
| Modelos OCR de menos de 3.000 M | Varios | No disponible | Inferior al 83,3 % según la model card | No disponible | No disponible |

La model card indica que Surya 2 obtiene la mejor puntuación en olmOCR-bench entre modelos de menos de 3.000 M de parámetros, pero no proporciona una tabla comparativa con modelos concretos ni sus resultados. Chandra, el modelo de mayor precisión de Datalab, se ofrece a través de la plataforma gestionada y no se detallan sus especificaciones en la información disponible.

## Limitaciones y advertencias

- La licencia de los pesos es una OpenRail modificada: uso gratuito para investigación, uso personal y startups con menos de 5 M USD de financiación o ingresos; el uso comercial más amplio requiere licencia de pago.
- El código de la librería `surya-ocr` es Apache 2.0, pero esa licencia no cubre los pesos del modelo.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; al ser un modelo OCR, los riesgos se centran en errores de reconocimiento en documentos de baja calidad, manuscritos complejos o idiomas poco representados.
- Riesgo de alucinación: no se documenta explícitamente; en tareas OCR, el riesgo se traduce en texto reconocido incorrectamente o bloques mal segmentados.
- La longitud de contexto no está disponible, lo que limita la planificación de documentos con páginas muy densas o de gran resolución.
- No se especifica la lista completa de los 91 idiomas evaluados ni el rendimiento por idioma.
- La detección de texto y el OCR son modelos separados, lo que añade complejidad al pipeline frente a una solución monolítica.
- No se documentan resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K), por lo que no debe evaluarse como modelo de lenguaje generalista.

## Enlaces

- Hugging Face: https://huggingface.co/datalab-to/surya-ocr-2-gguf
- Página principal de Datalab: https://www.datalab.to
- Documentación: https://docs.datalab.to
- Playground público: https://www.datalab.to/playground
- Precios y licencias comerciales: https://www.datalab.to/pricing
- Repositorio de Chandra: https://github.com/datalab-to/chandra
- Dataset olmOCR-bench: https://huggingface.co/datasets/allenai/olmOCR-bench
- Paper de referencia (arxiv:2105.15203): https://arxiv.org/abs/2105.15203
