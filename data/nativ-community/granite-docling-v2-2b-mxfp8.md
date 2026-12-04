# nativ-community/granite-docling-v2-2b-mxfp8

## Resumen

Granite Docling V2 2B MXFP8 es una cuantización en formato MXFP8 del modelo multimodal IBM Granite Docling V2 2B, publicada por la comunidad nativ-community para su ejecución en Apple Silicon mediante la librería MLX. El modelo original, desarrollado por IBM, es un sistema de conversión de documentos que transforma imágenes de páginas (PDF renderizado a imagen) en DocLang, un formato estructurado que preserva texto, maquetación, tablas y fórmulas matemáticas. Esta versión cuantizada mantiene la pila de visión en BF16 y reduce los pesos del decoder a MXFP8 con tamaño de grupo 32.

El modelo resuelve el problema del parsing documental de alta fidelidad: reconocimiento óptico de caracteres, análisis de layout, reconocimiento de tablas y de fórmulas, todo en un único paso image-text-to-text. Frente a pipelines tradicionales que encadenan varios modelos especializados, Docling unifica estas tareas en un solo modelo de 2.200 millones de parámetros con una ventana de contexto de 131.072 tokens, lo que permite procesar páginas densas y documentos de varias páginas sin truncamiento.

La relevancia de esta ficha concreta reside en su empaquetado: es una exportación MLX de 8 bits (MXFP8) de 2,72 GB que permite ejecutar el modelo de forma local en Macs con Apple Silicon, sin GPU dedicada ni servicios en la nube. La licencia Apache 2.0 del modelo base facilita su uso comercial. Es importante señalar que no es un modelo conversacional: está diseñado para tareas de conversión documental con prompts específicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: IBM Granite Docling V2) |
| Parámetros totales | 2.201.851.376 (2,2 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | MXFP8 (8 bits, tamaño de grupo 32); pila de visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2,72 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text con un stack de visión separado del decoder de lenguaje. La exportación MXFP8 mantiene la pila de visión en BF16 y cuantiza los pesos del modelo de lenguaje a 8 bits con formato MXFP8 y tamaño de grupo 32, lo que reduce el peso total a 2,72 GB. La model card indica explícitamente que se trata de checkpoints de generación estándar y que no se incluyen pesos separados de drafter MTP (multi-token prediction), por lo que no se dispone de decodificación especulativa en este paquete.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del exportador indica que cada exportación se recargó y verificó con conversión de páginas completas y de tablas únicamente, y aclara que se trata de comprobaciones funcionales, no de una evaluación de benchmarks.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento óptico de caracteres (OCR) multilingüe en 12 idiomas.
- Análisis de maquetación (layout analysis) de documentos.
- Reconocimiento de tablas, incluyendo el modo de extracción solo de tablas mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas.
- Procesamiento de páginas completas mediante el prompt `<doclang>`.
- Soporte de entrada de imagen única por inferencia (`num_images=1` en el ejemplo de la model card).
- Multilingüe: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- No es un modelo conversacional: la model card recomienda usar sus prompts de tarea documentados en lugar de preguntas conversacionales.

## Casos de uso

- Digitalización de archivos PDF escaneados: renderizar cada página a imagen y ejecutar el modelo con el prompt `<doclang>` para obtener texto estructurado con layout preservado, adecuado para ingestión en sistemas de gestión documental.
- Extracción de tablas financieras: usar el prompt `<doclang> [<table>]` para aislar tablas de balances, facturas o informes y convertirlas a un formato estructurado procesable.
- Conversión de papers científicos: el reconocimiento de fórmulas permite preservar expresiones matemáticas al digitalizar artículos académicos, algo que los OCR genéricos suelen perder.
- Procesamiento local en Mac: al ser una exportación MLX de 2,72 GB, permite ejecutar el pipeline de conversión íntegramente en Apple Silicon sin enviar documentos sensibles a la nube, útil en entornos con requisitos de privacidad.
- Construcción de pipelines RAG sobre documentación corporativa: la salida DocLang con estructura preservada facilita el chunking semántico y la indexación de manuales, contratos o normativas multilingües.
- Digitalización multilingüe de expedientes: con 12 idiomas soportados, sirve para normalizar documentos en entornos europeos (es, fr, de, it, nl, pl, pt) y asiáticos (zh, ja, ko) dentro de un mismo flujo.
- Preprocesado de facturas y albaranes: combinación de OCR y reconocimiento de tablas para extraer líneas de detalle y totales en sistemas de contabilidad automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del exportador indica que las verificaciones realizadas son funcionales (conversión de página completa y de tablas), no una evaluación de benchmarks.

## Requisitos de hardware

- VRAM/espacio estimado: 2,72 GB de pesos en MXFP8; el consumo en memoria unificada debe sumar el espacio de activaciones y la pila de visión en BF16.
- Hardware objetivo: Apple Silicon (Macs con chip M-series) mediante MLX; no está pensado para GPU NVIDIA en este formato.
- No se especifican GPUs NVIDIA recomendadas para esta exportación concreta; el modelo base podría ejecutarse con otras herramientas, pero esta ficha cubre la versión MLX.
- Cabe en equipos de consumo Apple Silicon con memoria unificada suficiente; el peso de 2,72 GB es asequible para la mayoría de Macs modernos.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`), con carga mediante `mlx_vlm.load` y generación con `mlx_vlm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B MXFP8 (esta ficha) | 2,2 B | 131.072 | MLX safetensors (MXFP8) | Apache 2.0 | Hugging Face |
| IBM Granite Docling V2 2B (base) | 2,2 B | 131.072 | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Alternativas de parsing documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta exportación, ya que la información proporcionada no incluye datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No es un modelo conversacional: usar preguntas abiertas en lugar de los prompts de tarea documentados puede producir salidas incorrectas o fuera de formato.
- Requiere renderizar previamente las páginas PDF a imágenes antes de la inferencia; no acepta PDF directamente.
- El ejemplo de la model card usa `num_images=1`, por lo que el procesamiento es página a página.
- No incluye pesos de drafter MTP, por lo que no se dispone de decodificación especulativa en este paquete.
- Las verificaciones del exportador son funcionales, no benchmarks; no hay garantía de paridad de rendimiento con el modelo base en todas las tareas.
- Riesgo de alucinación inherente a los modelos generativos: en documentos con baja calidad de escaneo o layouts atípicos puede inventar o omitir contenido.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de las dependencias (MLX-VLM) antes de un despliegue comercial.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos habría que usar el modelo base u otras cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-mxfp8
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del exportador): https://runnativ.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
