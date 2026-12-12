# metrika-labs/ru-pii-ner-gliner2.5

## Resumen

El modelo `metrika-labs/ru-pii-ner-gliner2.5` es un extractor de entidades nombradas (NER) especializado en la deteccion de datos personales (PII) en documentos en ruso. Lo desarrolla metrika-labs como un ajuste fino completo del modelo base `fastino/gliner2.5-multi-v1`, perteneciente a la familia GLiNER2.5. Su proposito es identificar y delimitar informacion personal en textos legales, administrativos y corporativos, incluyendo no solo nombres, direcciones, fechas, telefonos y correos, sino tambien identificadores gubernamentales como pasaportes, SNILS, INN, datos bancarios, numeros medicos, judiciales, notariales y laborales.

La relevancia del modelo radica en su enfoque contextual: el conjunto de datos de entrenamiento fue anotado segun el contexto y la practica legal rusa (ley federal 152-FZ), lo que permite detectar identificadores que no se pueden describir con expresiones regulares y distinguir datos de una persona de datos de una organizacion. Con 287.355.159 parametros y una ventana de 4096 tokens, la mayoria de documentos se procesan completos sin necesidad de fragmentacion.

Arquitectura GLiNER2.5 con prediccion directa de limites de entidad (span-based) y clasificacion contra etiquetas proporcionadas en la entrada, lo que permite adaptar el esquema de etiquetas sin reentrenamiento. Se distribuye bajo licencia Apache 2.0 y esta pensado para pipelines de anonimizacion y cumplimiento normativo en entornos de habla rusa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (span-based NER con etiquetas en entrada) |
| Parametros totales | 287.355.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ruso (entrenamiento incluye ~6% de ejemplos en ingles, belaruso, uzbeko, kazajo, kirguis, tayiko, armenio, georgiano y azeri) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria gliner2) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `fastino/gliner2.5-multi-v1`. A diferencia de los NER clasicos que clasifican cada token, GLiNER2.5 predice directamente donde empieza y termina una entidad y despues la compara contra cada etiqueta proporcionada en la entrada. Esto elimina el limite de longitud de entidad (direcciones largas, datos bancarios y identificadores compuestos no se truncan) y mantiene la velocidad en documentos extensos. Las etiquetas no estan fijadas en los pesos: se pasan junto con el texto, de modo que se pueden renombrar o anadir nuevas sin reentrenar, aunque el rendimiento declarado solo esta garantizado para las etiquetas de la model card.

El conjunto de entrenamiento consta de 4097 ejemplos generados de forma sintetica en varias fases: definicion juridica del alcance de los datos personales y reglas de anotacion, generacion y aumento de documentos, y correccion manual de parte de los ejemplos. Cubre documentos personales, recursos humanos, documentacion interna corporativa, materiales administrativos, documentos juridicos y normativos, contratos, documentacion comercial, financiera, contable y bancaria, documentos gubernamentales y registrales, materiales medicos, sociales y educativos, documentacion tecnica y de produccion, documentos de propiedad y transporte, correspondencia, registros, formularios y tablas. Incluye variantes de OCR deficiente, HTML y Markdown. Alrededor del 6% de los ejemplos son en idiomas extranjeros. La anotacion es conservadora: ante la duda de a quien pertenece un dato, se marca como dato personal, pero se respeta el significado juridico para no enmascarar datos de organizaciones ni valores de referencia no vinculados a personas.

## Capacidades

- Extraccion de entidades nombradas con limites exactos (span-based) para las clases PERSON, LOCATION, DATE, PHONE, EMAIL y PII generico.
- Deteccion de identificadores que no se pueden describir con expresiones regulares: datos de pasaporte y documentos migratorios, SNILS, INN y otros numeros estatales, datos bancarios, numeros medicos, judiciales, notariales, de personal y academicos, datos de propiedad y transporte, numeros de billetes y pedidos, cuentas, pases y codigos internos de sistemas.
- Distincion contextual entre datos de una persona y datos de una organizacion.
- Esquema de etiquetas configurable en tiempo de inferencia: se pueden renombrar o anadir tipos sin reentrenamiento (calidad garantizada solo para las etiquetas de la model card).
- Procesamiento de documentos completos de hasta 4096 tokens en una sola pasada, sin fragmentacion.
- Manejo de texto con OCR deficiente, HTML y Markdown.
- Capacidad multilingue limitada (ruso principal; ~6% de ejemplos en otros idiomas de la CEI y ingles).
- No dispone de tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Anonimizacion de documentos legales: el modelo localiza y delimita datos personales en contratos, demandas y expedientes para sustituirlos por marcadores antes de compartirlos con terceros, aprovechando la ventana de 4096 tokens para procesar el documento completo.
- Cumplimiento de la ley federal 152-FZ: auditoria automatizada de bases de datos documentales para verificar que los datos personales estan identificados y tratados conforme a la normativa rusa, usando las clases PERSON, PII y sus identificadores asociados.
- Despersonalizacion de historiales medicos: deteccion de nombres, fechas, telefonos y numeros de historia clinica en informes medicos antes de su uso en investigacion o entrenamiento de modelos, gracias a la deteccion contextual de identificadores no regulares.
- Gestion de recursos humanos: procesamiento de curriculos, contratos laborales y expedientes de empleados para extraer y enmascarar datos personales (pasaporte, SNILS, INN, direccion, telefono) antes de almacenarlos o transferirlos entre sistemas.
- Redaccion de documentacion financiera y bancaria: identificacion de datos de cuentas, numeros de tarjeta, datos de propiedad y numeros de pedido en extractos y contratos para su enmascaramiento en entornos de pruebas o en la externalizacion de procesos.
- Limpieza de corpus para entrenamiento de modelos: eliminacion de PII en grandes volumenes de texto ruso (incluido texto con OCR deficiente) antes de reutilizar el corpus, con umbral de confianza ajustable para priorizar recall o precision segun el caso.
- Enmascaramiento en atencion al cliente: filtrado de datos personales en transcripciones de conversaciones y correos electronicos antes de almacenarlos en sistemas de analitica o de enviarlos a proveedores externos.

## Benchmarks y rendimiento

Validacion sobre 405 documentos y 4134 entidades. Metricas estrictas: un span solo cuenta si coincide exactamente en limites con la referencia. Coverage es la proporcion de entidades de referencia completamente cubiertas por predicciones de la misma clase.

| Clase | Entidades | Precision | Recall | F1 | Coverage |
|---|---:|---:|---:|---:|---:|
| PERSON | 789 | 93,28% | 91,51% | 92,39% | 92,52% |
| LOCATION | 249 | 88,94% | 74,30% | 80,96% | 78,31% |
| DATE | 562 | 89,64% | 75,44% | 81,93% | 78,11% |
| PHONE | 136 | 95,04% | 84,56% | 89,49% | 86,03% |
| EMAIL | 62 | 100,00% | 87,10% | 93,10% | 87,10% |
| PII | 2336 | 89,91% | 80,86% | 85,15% | 83,05% |
| **Total** | **4134** | **90,83%** | **81,98%** | **86,18%** | **84,06%** |

Sensibilidad al umbral (por defecto 0,5):

| Umbral | Precision | Recall | F1 | TP | FP | FN |
|---:|---:|---:|---:|---:|---:|---:|
| 0,02 | 0,834 | 0,838 | 0,836 | 3464 | 689 | 670 |
| 0,10 | 0,868 | 0,834 | 0,851 | 3447 | 522 | 687 |
| 0,30 | 0,897 | 0,828 | 0,861 | 3422 | 392 | 712 |
| **0,50** | **0,908** | **0,820** | **0,862** | **3389** | **342** | **745** |
| 0,70 | 0,917 | 0,810 | 0,860 | 3349 | 302 | 785 |
| 0,90 | 0,929 | 0,795 | 0,857 | 3286 | 252 | 848 |
| 0,99 | 0,947 | 0,707 | 0,809 | 2922 | 164 | 1212 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16 (287 millones de parametros), 1,2 GB en FP32. El tamano del repositorio es de 1,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Para lotes grandes o alto throughput conviene una GPU con mas memoria.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: la libreria oficial es `gliner2` (con `AutoExtractor`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con otros modelos en la informacion proporcionada. Como referencia estructural, el modelo base `fastino/gliner2.5-multi-v1` es multilingue y de proposito general, mientras que este ajuste esta especializado en PII en ruso con un esquema de etiquetas concreto. La comparacion cuantitativa con alternativas como modelos NER rusos o clasificadores de PII no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| metrika-labs/ru-pii-ner-gliner2.5 | 287 M | 4096 | Apache 2.0 | PII en ruso |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | no disponible | NER multilingue general |
| Alternativas NER rusas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ruso; el rendimiento en otros idiomas no esta garantizado pese a que el dataset incluye un ~6% de ejemplos extranjeros.
- El recall es notablemente inferior a la precision en clases como LOCATION (74,30%) y DATE (75,44%), y en la clase PII generica (80,86%); en escenarios donde no se puede perder ningun dato personal conviene bajar el umbral (por ejemplo, 0,10 o 0,30) asumiendo mas falsos positivos.
- El dataset de entrenamiento es completamente sintetico (con correccion manual parcial), lo que puede introducir sesgos respecto a la distribucion real de documentos y reducir la generalizacion a dominios no representados.
- Riesgo de alucinacion de entidades: el modelo puede marcar fragmentos como PII cuando no lo son, especialmente con umbrales bajos; la validacion sobre 405 documentos muestra 342 falsos positivos con el umbral por defecto.
- La calidad declarada solo esta garantizada para las etiquetas de la model card (`ru_pii_person`, `ru_pii_location`, `ru_pii_date`, `ru_pii_phone`, `ru_pii_email`, `ru_pii`); con etiquetas personalizadas el rendimiento no esta asegurado.
- La ventana de 4096 tokens implica que documentos mas largos deben fragmentarse, con el riesgo de perder contexto en los limites.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y validar el cumplimiento normativo en el contexto de uso.
- No sustituye una revision juridica o humana en procesos de cumplimiento normativo; debe usarse como herramienta de apoyo con validacion posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/ru-pii-ner-gliner2.5
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- Repositorio del proyecto: https://github.com/metrika-labs/ru-pii
- Banner del proyecto: https://raw.githubusercontent.com/metrika-labs/ru-pii/main/media/banner.png
