# Aluci/gliner2-pii-onnx-q8g4

## Resumen

gliner2-pii-onnx-q8g4 es una versión cuantizada del modelo GLiNER2-PII de Fastino, un sistema de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en documentos multilingües. El modelo original se ha exportado a ONNX y posteriormente cuantizado por Aluci para reducir su huella en disco y memoria, manteniendo la precisión del modelo en fp32. Está pensado para integrarse en Obelos, una herramienta de anonimización de documentos, aunque puede usarse de forma independiente mediante la librería `gliner2-onnx`.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (316 MB en disco, 1,3 GB de RAM en CPU) para tareas de detección de PII en entornos con recursos limitados, sin necesidad de GPU. Soporta siete idiomas europeos (inglés, francés, español, alemán, italiano, portugués y neerlandés) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

Arquitectónicamente, el modelo subyacente es un transformer tipo DeBERTa adaptado a la arquitectura GLiNER2 (detección de entidades zero-shot mediante prompts de etiquetas). La cuantización aplicada es mixta: pesos de las capas `MatMul` en bloques de 8 bits y tabla de embeddings en bloques de 4 bits, manteniendo las activaciones en fp32 para preservar la recall.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DeBERTa con cabecera GLiNER2 para token-classification zero-shot |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos MatMul en 8 bits (bloques de 32), embeddings en 4 bits (bloques de 32), activaciones en fp32 |
| Idiomas soportados | en, fr, es, de, it, pt, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (MatMulNBits, GatherBlockQuantized) |
| Tamano en disco | 316 MB |
| RAM en CPU (proceso completo) | 1,3 GB |
| Libreria de inferencia | gliner2-onnx |

## Arquitectura y entrenamiento

El modelo base es `fastino/gliner2-privacy-filter-PII-multi`, un modelo GLiNER2 construido sobre un backbone DeBERTa. GLiNER2 es una arquitectura de extracción de entidades que permite definir las etiquetas de entidad en tiempo de inferencia mediante prompts textuales (por ejemplo, `["person", "street_address", "city"]`), lo que lo hace flexible para detectar categorías de PII sin reentrenamiento. El modelo original se entrenó específicamente para el filtrado de privacidad multilingüe.

La versión aquí descrita no modifica el entrenamiento ni los datos del modelo original: es una exportación ONNX (realizada por DanKau, revisión `04255d1`) del checkpoint fp32 (revisión `c153999`) y una cuantización posterior aplicada por Aluci. La cuantización usa `MatMulNBits` para las capas lineales (8 bits, bloques de 32) y `GatherBlockQuantized` para la tabla de embeddings (4 bits, bloques de 32). Las activaciones se mantienen en fp32 porque, según el autor, la cuantización dinámica de activaciones a int8 elimina entre 5 y 8 puntos de recall en este modelo DeBERTa. Los ficheros de tokenizer y configuración no se modifican; en `gliner2_config.json` los ficheros cuantizados se listan bajo la clave `fp32` para que `gliner2-onnx` los cargue por defecto.

## Capacidades

- Detección de entidades nombradas (NER) zero-shot: permite especificar las etiquetas de entidad en tiempo de inferencia (personas, direcciones, correos, teléfonos, números bancarios, identificadores, etc.).
- Extracción de PII multilingüe en siete idiomas: inglés, francés, español, alemán, italiano, portugués y neerlandés.
- Clasificación de tokens con umbral de confianza configurable (por ejemplo, 0,4 en los resultados publicados).
- Inferencia en CPU sin GPU, gracias a la exportación ONNX y a la cuantización.
- Integración con la librería `gliner2-onnx` mediante `GLiNER2ONNXRuntime`.
- Uso como componente dentro de pipelines de anonimización (Obelos lo combina con expresiones regulares y checksums para IBAN, tarjetas, cuentas bancarias y números de la seguridad social).
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Anonimización de documentos financieros: el modelo detecta nombres, direcciones, correos y teléfonos en documentos multilingües; combinado con regex y checksums para identificadores estructurados, permite redactar PII antes de almacenar o compartir el documento.
- Cumplimiento del RGPD en pipelines de datos: se puede integrar como paso previo al almacenamiento de textos para eliminar datos personales en español, francés, alemán, italiano, portugués y neerlandés, idiomas oficiales o relevantes en la UE.
- Procesamiento de formularios y contratos: extracción de entidades (persona, dirección, ciudad) de documentos escaneados tras OCR, usando el umbral de confianza para filtrar detecciones dudosas.
- Enmascaramiento en logs y bases de datos: ejecución en CPU con 1,3 GB de RAM permite desplegarlo en servidores modestos o en el borde para redactar PII en tiempo casi real.
- Preprocesamiento para entrenamiento de modelos: eliminación de PII de corpus antes de usarlos en fine-tuning, reduciendo riesgos de memorización de datos personales.
- Herramientas de privacidad para usuarios finales: integración en aplicaciones de escritorio o locales (como Obelos) que necesitan detectar datos personales sin enviar el documento a un servicio en la nube.
- Detección de PII en atención al cliente: redacción automática de conversaciones multi-turno antes de su análisis o archivado.

## Benchmarks y rendimiento

Los resultados publicados miden el porcentaje de valores personales eliminados por Obelos sobre 100 documentos por idioma del dataset `gretelai/synthetic_pii_finance_multilingual` (split de test), con umbral 0,4. Solo cambia el modelo entre filas; la RAM es la del proceso completo tras la ejecución en CPU.

| Modelo | Disco | RAM | Inglés | Francés |
|---|---|---|---|---|
| PyTorch fp32 (original) | 1,2 GB | 2,2 GB | 94,6% | 89,0% |
| ONNX fp32 | 1,2 GB | 2,4 GB | 94,6% | 89,0% |
| ONNX q8g4 (este repositorio) | 316 MB | 1,3 GB | 94,9% | 89,0% |

No se han publicado resultados para español, alemán, italiano, portugués ni neerlandés en la información disponible. Tampoco hay datos de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU.
- RAM estimada: 1,3 GB para el proceso completo en CPU con la versión q8g4 (frente a 2,2-2,4 GB en fp32).
- Disco: 316 MB para los pesos cuantizados.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU mediante ONNX Runtime.
- Cabe en cualquier equipo consumer: portátiles, Raspberry Pi de gama alta o servidores pequeños con 2 GB de RAM libre.
- Opciones de despliegue: `gliner2-onnx` con ONNX Runtime (única librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disco |
|---|---|---|---|---|---|---|
| gliner2-pii-onnx-q8g4 (este) | no disponible | no disponible | 7 | Apache 2.0 | ONNX cuantizado | 316 MB |
| fastino/gliner2-privacy-filter-PII-multi (fp32) | no disponible | no disponible | 7 | Apache 2.0 | PyTorch/ONNX fp32 | 1,2 GB |
| DanKau/gliner2-pii-onnx (fp32) | no disponible | no disponible | 7 | Apache 2.0 | ONNX fp32 | 1,2 GB |

La comparativa se limita a las variantes del mismo modelo base, ya que no se han proporcionado datos de otros modelos de detección de PII comparables (por ejemplo, modelos tipo Presidio o detectores basados en spaCy). No disponible información sobre rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo detecta las categorías de PII para las que se le pasa la etiqueta en el prompt; no es un detector universal de todo tipo de dato personal.
- Los identificadores estructurados (IBAN, tarjetas, cuentas bancarias, números de la seguridad social) se detectan en Obelos mediante regex y checksums, no por el modelo; el modelo por sí solo elimina menos valores de los que muestra la tabla.
- La cuantización de activaciones a int8 se descartó porque reducía la recall entre 5 y 8 puntos; la versión q8g4 mantiene activaciones en fp32, por lo que el ahorro es principalmente de disco y RAM, no de velocidad.
- Riesgo de alucinación y falsos positivos/negativos: el autor advierte que el modelo puede producir salidas incorrectas, ofensivas, dañinas o engañosas, y que no monitoriza ni controla el modelo.
- El modelo se distribuye "as is", sin garantía de exactitud, fiabilidad, seguridad, disponibilidad ni ausencia de errores.
- Aluci no es el autor del modelo original ni de la cuantización: solo redistribuye una copia sin cambios de los ficheros de terceros.
- El output del fichero base puede diferir del de las aplicaciones de Aluci, que añaden system prompts, parámetros de muestreo y otros controles.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base y del export ONNX original.
- No hay información sobre sesgos específicos, límites de longitud de contexto ni rendimiento en los idiomas distintos de inglés y francés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aluci/gliner2-pii-onnx-q8g4
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Export ONNX fp32: https://huggingface.co/DanKau/gliner2-pii-onnx
- Repositorio de Obelos: https://codeberg.org/Aluci/Obelos
- Dataset de evaluación: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
