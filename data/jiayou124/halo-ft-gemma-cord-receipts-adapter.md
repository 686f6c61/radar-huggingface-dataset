# Jiayou124/halo-ft-gemma-cord-receipts-adapter

## Resumen

Este repositorio contiene un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `google/gemma-4-E2B-it`, desarrollado por el usuario Jiayou124 en el marco de la competición White Circle Halo. El adaptador está especializado en la extracción estructurada de información a partir de recibos y facturas (receipt parsing), una tarea clásica de comprensión de documentos que requiere mapear texto e imágenes de tickets a campos estructurados como comercio, fecha, total, impuestos y líneas de producto.

El modelo parte de la familia Gemma 4 en su variante E2B instruction-tuned, es decir, una versión optimizada para instrucciones de aproximadamente 2 mil millones de parámetros efectivos. Sobre esa base se aplica un ajuste fino con LoRA utilizando el dataset CORD v2 de Clova AI, un corpus de referencia en la comunidad de extracción de recibos. El resultado es un adaptador ligero (el repositorio ocupa 0.0 GB según Hugging Face) que se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que demuestra el patrón habitual de adaptación de modelos pequeños y abiertos a tareas verticales muy concretas mediante PEFT, reduciendo el coste de entrenamiento y manteniendo la posibilidad de desplegar el modelo base compartido entre múltiples adaptadores. Al ser un adaptador y no un modelo completo, no puede ejecutarse de forma autónoma: requiere cargar el checkpoint base fijado (`4adf15748de9e1a0097b6274cee9c15836c41c37`) y aplicar el adaptador con la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Gemma 4 E2B instruction-tuned) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no declara cifra exacta en la información proporcionada) |
| Parametros activos | No disponible (no se especifica si el modelo base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en variante E2B con ajuste por instrucciones. Sobre ese backbone se aplica un ajuste fino con LoRA (Low-Rank Adaptation), técnica PEFT que congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas. El checkpoint publicado corresponde a `checkpoint-63`, seleccionado a partir de una evaluación sobre un conjunto de validación reservado según indica la model card.

El entrenamiento utiliza el dataset CORD v2 de Clova AI (licencia CC BY 4.0), un corpus de recibos escaneados con anotaciones estructuradas. La preparación de datos descrita en la model card filtra los recibos, convierte las anotaciones en objetivos de extracción y empaqueta las imágenes de entrenamiento. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset tras el filtrado, ni si se aplicaron etapas de RLHF o DPO. El adaptador se distribuye con un hash SHA-256 verificable de `adapter_model.safetensors` (`aefca9a3da1a8dab747444fda6222cdf0a783ac3422336d6d16c165b441309de`), lo que permite comprobar la integridad del artefacto.

## Capacidades

- Extracción estructurada de información de recibos y facturas: mapeo de texto e imágenes de tickets a campos como comercio, fecha, total, impuestos y líneas de producto, siguiendo el esquema de anotación de CORD v2.
- Procesamiento multimodal de documentos, heredado del modelo base Gemma 4 E2B instruction-tuned, orientado a la lectura de imágenes de recibos.
- Seguimiento de instrucciones en formato de extracción, gracias al ajuste instruction-tuned del modelo base.
- Generación de salidas estructuradas en el formato definido por los objetivos de entrenamiento (campos de extracción).
- Capacidades generales del modelo base (razonamiento, generación de texto, código) potencialmente preservadas, aunque el adaptador está especializado y puede degradar el rendimiento en tareas ajenas a la extracción de recibos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (el dataset CORD v2 es predominantemente en inglés).
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Automatización de contabilidad de gastos: el adaptador extrae de cada recibo los campos de comercio, fecha, total e impuestos, lo que permite poblar automáticamente hojas de gastos o sistemas ERP sin introducción manual de datos.
- Digitalización de tickets para reembolsos corporativos: integrado en un flujo donde el empleado fotografía el ticket, el modelo devuelve los campos estructurados y el sistema valida el importe contra la política de gastos de la empresa.
- Procesamiento por lotes de archivos históricos: al ser un adaptador ligero sobre un modelo base pequeño, permite desplegar múltiples adaptadores especializados sobre una misma instancia del modelo base, reduciendo el coste de servir varios dominios documentales.
- Extracción de líneas de producto para análisis de compras: el esquema de CORD v2 incluye líneas de artículo, por lo que el adaptador puede alimentar sistemas de análisis de cesta de la compra o de detección de precios.
- Validación cruzada de OCR: usar la salida estructurada del adaptador como verificación de pipelines OCR tradicionales, comparando los campos extraídos con los obtenidos por motores como Tesseract o servicios comerciales.
- Investigación en extracción de documentos: sirve como línea base reproducible para experimentos de PEFT en parsing de recibos, dado que el checkpoint, el dataset y el hash están fijados y verificables.
- Prototipado rápido en entornos con recursos limitados: al tratarse de un adaptador sobre un modelo de ~2B, puede ejecutarse en GPUs de consumo para pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que `checkpoint-63` fue seleccionado a partir de una evaluación sobre un conjunto reservado, pero no se incluyen métricas numéricas (por ejemplo, precisión de campo, F1 de extracción o exactitud de documento completo) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un adaptador sobre un modelo base de aproximadamente 2B de parámetros, la VRAM necesaria vendrá determinada por el modelo base y su cuantización, no por el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, es razonable esperar que quepa en GPUs de consumo, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; depende del modelo base y de la cuantización elegida.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base fijado. El repositorio de GitHub de la submission (`KenWuqianghao/halo`, rama `submit/ft-gemma-cord-receipts`) contiene el comando de evaluación de Halo. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jiayou124/halo-ft-gemma-cord-receipts-adapter | Adaptador LoRA sobre Gemma 4 E2B | No disponible (base ~2B) | No disponible | Apache-2.0 | Hugging Face |
| Donut (Clova AI) | Modelo completo especializado en parsing de documentos | No disponible en esta ficha | No disponible | MIT (según release original) | Hugging Face / GitHub |
| LayoutLMv3 | Modelo completo multimodal para comprensión de documentos | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| Gemma 2B instruction-tuned (base genérico) | Modelo completo | ~2B | No disponible | Gemma license | Hugging Face |

La comparación cuantitativa con Donut o LayoutLMv3 no es posible con los datos proporcionados, ya que no se han publicado métricas de rendimiento para este adaptador. La diferencia principal frente a esos modelos es que aquí se trata de un adaptador PEFT que requiere el modelo base, mientras que Donut y LayoutLMv3 son modelos completos autocontenidos.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el checkpoint exacto de `google/gemma-4-E2B-it` en la revisión `4adf15748de9e1a0097b6274cee9c15836c41c37` y aplicar el adaptador con PEFT; usar otra revisión puede invalidar el comportamiento.
- Especialización estrecha: el ajuste está orientado a recibos del dataset CORD v2, por lo que el rendimiento en otros formatos de documento (facturas complejas, albaranes, documentos manuscritos) no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar campos o valores no presentes en la imagen del recibo, especialmente en tickets de baja calidad o con oclusiones.
- Sesgos: no se documentan análisis de sesgo; el dataset CORD v2 tiene una distribución geográfica y de idioma concreta (predominantemente inglés y recibos de un contexto específico), lo que puede limitar la generalización.
- Idiomas: no se especifican los idiomas soportados; el dataset de entrenamiento condiciona fuertemente el rendimiento lingüístico.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso del modelo base Gemma está sujeto a los términos de licencia de Google para Gemma; es necesario verificar la compatibilidad de ambos marcos antes de un uso comercial.
- Datos de entrenamiento: CORD v2 se distribuye bajo CC BY 4.0, lo que exige atribución si se redistribuyen datos derivados.
- Sin métricas publicadas: la ausencia de benchmarks impide evaluar objetivamente la calidad de la extracción frente a alternativas; se recomienda validar sobre un conjunto propio antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Jiayou124/halo-ft-gemma-cord-receipts-adapter
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Revisión fijada del modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Dataset de entrenamiento preparado: https://huggingface.co/datasets/Jiayou124/halo-ft-gemma-cord-receipts-data
- Dataset original CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Revisión fijada de CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2/tree/7f0115a4b758a71d6473b8d085751692da2fef98
- Código de la submission: https://github.com/KenWuqianghao/halo/tree/submit/ft-gemma-cord-receipts
- Licencia CC BY 4.0 de CORD v2: https://creativecommons.org/licenses/by/4.0/
