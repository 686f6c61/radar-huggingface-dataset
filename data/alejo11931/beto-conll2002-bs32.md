# Alejo11931/BETO-CoNLL2002-bs32

## Resumen

BETO-CoNLL2002-bs32 es un modelo de clasificacion de tokens (reconocimiento de entidades nombradas, NER) en espanol, obtenido mediante fine-tuning del modelo base BETO (dccuchile/bert-base-spanish-wwm-uncased) sobre el corpus CoNLL2002. Lo desarrolla el usuario Alejo11931 y esta publicado en Hugging Face bajo la libreria transformers con pesos en formato safetensors. El modelo identifica cuatro categorias de entidades: personas, organizaciones, lugares y entidades miscelaneas.

Se trata de un BERT base con 109,3 millones de parametros y arquitectura transformer encoder. El fine-tuning se realizo con batch 32, 10 epocas, learning rate 2e-5 y semilla 42, conservando el checkpoint con mayor F1 de validacion. En el conjunto de prueba alcanza un F1 de 0,805 y una accuracy de 0,971, resultados razonables para NER en espanol sobre CoNLL2002.

Su relevancia es practica: ofrece un punto de partida ligero y desplegable para tareas de extraccion de entidades en espanol (personas, organizaciones, lugares) en pipelines de procesamiento de texto, aunque su adopcion es muy baja (68 descargas) y no dispone de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas) |
| Parametros totales | 109.267.209 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BETO base admite hasta 512 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun repo) |
| Idiomas soportados | espanol (segun model card: language: es) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de dccuchile/bert-base-spanish-wwm-uncased, un BERT base entrenado con whole word masking sobre un corpus en espanol. La tarea de fine-tuning es token classification para NER sobre CoNLL2002, con etiquetas de personas (PER), organizaciones (ORG), lugares (LOC) y miscelaneas (MISC).

El entrenamiento empleo batch 32, 10 epocas, learning rate 2e-5 y semilla 42, guardando el checkpoint con mejor F1 en validacion. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas como DPO o RLHF (no aplicables en un modelo encoder de clasificacion). Tampoco se detallan innovaciones tecnicas adicionales.

## Capacidades

- Reconocimiento de entidades nombradas en espanol: personas, organizaciones, lugares y miscelaneas.
- Clasificacion de tokens a nivel de secuencia (pipeline token-classification de transformers).
- Procesamiento de texto en espanol con tokenizacion WordPiece del modelo base.
- Integracion con la libreria transformers y endpoints compatibles (tag endpoints_compatible).
- No soporta generacion de texto, tool calling, agentes, vision ni audio (es un encoder de clasificacion).
- Capacidades multilingues: limitadas al espanol segun la model card.

## Casos de uso

- Extraccion de entidades en documentos legales o administrativos en espanol: el modelo etiqueta personas, organizaciones y lugares en contratos o expedientes, facilitando la indexacion y busqueda estructurada.
- Enriquecimiento de bases de datos y CRM: procesar descripciones de clientes o notas para poblar campos de organizacion y localizacion de forma automatica.
- Analisis de noticias y prensa: detectar entidades en articulos para construir grafos de conocimiento o sistemas de seguimiento de menciones.
- Preprocesado para pipelines de busqueda y recuperacion: anadir metadatos de entidades a documentos antes de indexarlos en un motor de busqueda.
- Anonimizacion o pseudonimizacion parcial: identificar nombres de personas y lugares en textos para aplicar reglas de privacidad antes de su publicacion.
- Clasificacion de tickets o correos: extraer organizaciones y ubicaciones de solicitudes de soporte para enrutarlas al departamento o region correcta.
- Linea base para investigacion en NER en espanol: servir como referencia reproducible (semilla 42, hiperparametros documentados) para comparar con otros fine-tunings sobre CoNLL2002.

## Benchmarks y rendimiento

Resultados de prueba reportados en la model card:

| Metrica | Valor |
|---|---|
| Precision | 0,786499 |
| Recall | 0,824951 |
| F1 | 0,805266 |
| Accuracy | 0,970707 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para 109 M de parametros, y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU de consumo: si, incluidas GTX 1050, RTX 2060, RTX 3050, RTX 4090, entre otras.
- Opciones de despliegue: transformers (pipeline token-classification), endpoints compatibles, ONNX Runtime; tambien es posible exportar a otros formatos, aunque no se documenta en la ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL2002 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BETO-CoNLL2002-bs32 | 109,3 M | no disponible | 0,805 | no disponible | Hugging Face (68 descargas) |
| BETO base (dccuchile) | 109,3 M | 512 tokens | no aplica (sin fine-tuning NER) | no disponible en esta ficha | Hugging Face |
| Otros fine-tunings de BETO para CoNLL2002 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido; conviene contactar con el autor o consultar la licencia del modelo base antes de usarlo en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de BETO, hereda los sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinacion: no aplica en sentido generativo, pero puede producir etiquetas erroneas en entidades ambiguas o fuera de dominio.
- Limitaciones de contexto e idioma: disenado para espanol; el modelo base BETO tiene un limite de 512 tokens, aunque la ficha no lo confirma explicitamente.
- Adopcion muy baja (68 descargas, 0 likes) y sin documentacion de validacion externa; se recomienda evaluar en el dominio concreto antes de desplegar.
- El rendimiento reportado (F1 0,805) corresponde al conjunto de prueba de CoNLL2002 y puede degradarse en textos de otros dominios o registros.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/BETO-CoNLL2002-bs32
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
