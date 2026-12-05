# dathuynh1108/vi-ner-videberta

## Resumen

vi-ner-videberta es un modelo de reconocimiento de entidades nombradas (NER) para vietnamita, especializado en la extraccion de entidades a partir de lineas de transacciones extraidas por OCR de extractos bancarios. Lo desarrolla el usuario dathuynh1108 y se publica en Hugging Face bajo el pipeline de token-classification. Resuelve un problema muy concreto: separar personas, organizaciones y direcciones en texto financiero ruidoso, donde los nombres de vias o barrios pueden confundirse con nombres de personas.

El modelo parte del checkpoint Fsoft-AIC/videberta-base, un transformer encoder de la familia DeBERTa-v2 adaptado al vietnamita, y se afina para etiquetado BIO con tres tipos de entidad: PERSON, ORGANIZATION y ADDRESS. La etiqueta ADDRESS se mantiene de forma deliberada para desambiguar nombres propios que aparecen dentro de direcciones administrativas.

Con 183,76 millones de parametros y un repositorio de 3,7 GB, es un modelo compacto orientado a produccion en tareas de extraccion de informacion, no a generacion de texto. Su relevancia actual esta en el preprocesamiento de documentos financieros vietnamitas, un nicho con pocos recursos publicos y donde los modelos multilingues genericos rinden peor por la segmentacion silabica del vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (ViDeBERTa) |
| Parametros totales | 183.760.135 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo DeBERTa-v2, base de ViDeBERTa, con atencion disentangled y posiciones relativas. Sobre ese checkpoint se aplica una cabeza de clasificacion token a token con esquema BIO y siete etiquetas: O, B-PERSON, I-PERSON, B-ORGANIZATION, I-ORGANIZATION, B-ADDRESS e I-ADDRESS. El checkpoint base fijado es Fsoft-AIC/videberta-base en la revision d72e04d6e5065b2babb6bccad6f86960701f0572, con semilla 20260927.

El entrenamiento combina fuentes publicas y sinteticas: corpus NER vietnamitas como VLSP 2016 (16.763 filas), VLSP 2021 NDT-ANDS (19.329), WikiANN vi (27.364), VietNamNet gold (8.396), PAP NER (34.103), PhonNER COVID-19 (9.955), Meddies PII vi (15.212) y news NER (2.973), junto con datos sinteticos de extractos bancarios generados con LLM (masothue_synthetic con 119.794 filas, masothue_statement_augmented con 34.998) y extractos privados anonimizados. Los tamanos de split son 331.468 filas de entrenamiento, 31.809 de validacion y 29.587 de test. No se documenta el numero total de tokens ni el uso de RLHF o DPO, algo esperable en un modelo discriminativo de este tipo.

## Capacidades

- Reconocimiento de entidades nombradas en vietnamita con tres clases: PERSON, ORGANIZATION y ADDRESS.
- Etiquetado BIO a nivel de token, apto para extraccion de spans en pipelines de informacion.
- Procesamiento de texto OCR ruidoso procedente de extractos bancarios y documentos financieros.
- Desambiguacion de nombres propios dentro de direcciones administrativas gracias a la clase ADDRESS.
- Integracion directa con la libreria transformers mediante AutoModelForTokenClassification y AutoTokenizer.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Extraccion de contrapartes en extractos bancarios: el modelo identifica personas y organizaciones en cada linea de transaccion, lo que permite alimentar un sistema de conciliacion contable o de categorizacion de gastos.
- Cumplimiento y KYC: deteccion de nombres de personas y entidades en documentos financieros para cotejar contra listas de sanciones, siempre con revision humana posterior.
- Anonimizacion de datos personales: al localizar PERSON, ORGANIZATION y ADDRESS se pueden enmascarar antes de almacenar o compartir extractos, util en entornos con requisitos de privacidad.
- Enriquecimiento de datos para analitica financiera: agregacion de transacciones por entidad contraparte para construir informes de flujo de caja o deteccion de patrones de gasto.
- Digitalizacion de documentos contables: combinado con un motor OCR, convierte extractos en tablas estructuradas con campos de contraparte y direccion.
- Desambiguacion en direcciones vietnamitas: la clase ADDRESS evita que toponimos con forma de nombre propio (vias, barrios) se etiqueten erroneamente como PERSON, mejorando la precision en direcciones de facturacion.
- Preprocesamiento para busqueda documental: indexacion de entidades extraidas para recuperar transacciones por contraparte o por ubicacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ventanas tokenizadas (metricas legacy del Trainer), en validacion:

| Metrica | Validacion | Test |
|---|---:|---:|
| Precision | 0,895407 | no disponible |
| Recall | 0,908239 | no disponible |
| F1 | 0,901777 | no disponible |
| Accuracy | 0,984443 | no disponible |

F1 por entidad en validacion:

| Entidad | Validacion | Test |
|---|---:|---:|
| PERSON | 0,891723 | no disponible |
| ORGANIZATION | 0,889339 | no disponible |
| ADDRESS | 0,922978 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un modelo discriminativo de NER. Tampoco se reportan metricas de exact-match a nivel de documento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos, mas activaciones; en la practica cabe en cualquier GPU con 2 GB o mas.
- En fp16 o bf16 el modelo ocupa alrededor de 0,37 GB de pesos, por lo que es viable en GPUs consumer modestas (GTX 1650, RTX 3050, RTX 4090).
- Ejecucion en CPU perfectamente viable para volumenes moderados, dado el tamano de 183 millones de parametros.
- GPUs recomendadas para alto throughput: A10G, L4, A100 o H100; para desarrollo y pruebas, cualquier GPU consumer reciente.
- Despliegue mediante transformers con pipeline de token-classification, o exportacion a ONNX para servir con ONNX Runtime; tambien es posible servirlo con TGI o con un wrapper HTTP propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la longitud de las lineas de transaccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| vi-ner-videberta | 183,76 M | no disponible | vi | other | NER vietnamita especializado en extractos bancarios |
| Fsoft-AIC/videberta-base | no disponible | no disponible | vi | no disponible | Encoder base vietnamita, sin cabeza NER |
| xlm-roberta-base (NER multilingue) | 278 M | 512 tokens | multilingue | MIT | NER generico, menor especializacion en vietnamita |
| PhoBERT-base | 135 M | 256 tokens | vi | MIT | Encoder vietnamita para tareas NLU, sin NER especifico |

La comparativa exacta de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada. La ventaja de vi-ner-videberta es la especializacion en el dominio financiero vietnamita y la clase ADDRESS; su desventaja es la licencia "other" y la falta de metricas publicas en test.

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los terminos exactos antes de cualquier uso comercial o redistribucion.
- El entrenamiento incluye datos restringidos o no redistribuibles (extractos privados, datos sinteticos derivados de LLM y corpus con condiciones propias); las filas de origen no se publican con el modelo.
- La unidad de uso prevista es una linea de transaccion extraida por OCR; errores de OCR, abreviaturas y formatos bancarios no vistos reducen la precision.
- Nombres que tambien son toponimos pueden generar confusiones entre PERSON y ADDRESS.
- No se han publicado resultados en el split de test, solo en validacion, lo que limita la estimacion de generalizacion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos y negativos en la extraccion de entidades.
- Las predicciones deben apoyar el analisis posterior, no sustituir la revision en decisiones legales, de cumplimiento, de identidad o de pago.
- Modelo monoidioma: no procesa texto en otros idiomas.
- No dispone de informacion publica sobre sesgos demograficos o geograficos especificos del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dathuynh1108/vi-ner-videberta
- Modelo base ViDeBERTa: https://huggingface.co/Fsoft-AIC/videberta-base
- Repositorio de ViDeBERTa (paper y codigo): no disponible en la informacion proporcionada
- Dashboard de TensorBoard publico: no disponible (se incluyen ficheros de eventos locales en tensorboard/)
