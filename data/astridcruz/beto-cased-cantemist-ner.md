# AstridCruz/beto-cased-cantemist-ner

## Resumen

BETO cased fine-tuned en Cantemist-NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en la deteccion de menciones de morfologia neoplasica en informes clinicos oncologicos en espanol. Lo desarrolla AstridCruz como trabajo academico del Taller de NER y RAG de la Maestria en Analitica e Inteligencia de Negocios, partiendo del modelo base `dccuchile/bert-base-spanish-wwm-cased` (BETO) y ajustandolo sobre el corpus `PlanTL-GOB-ES/cantemist-ner`.

El modelo resuelve una tarea concreta de extraccion de informacion clinica: etiquetar con esquema BIO las menciones de morfologia neoplasica (`B-MORFOLOGIA_NEOPLASIA`, `I-MORFOLOGIA_NEOPLASIA`) dentro de textos oncológicos. Es relevante porque la codificacion de tumores en informes clinicos es una tarea costosa y propensa a errores manuales, y un modelo encoder de 109 millones de parametros con F1 de 0,8075 en test ofrece una alternativa ligera y desplegable en hardware modesto.

Arquitectura transformer encoder tipo BERT, 109.262.595 parametros, contexto de 512 tokens (heredado de BETO) y licencia CC-BY-4.0. El repositorio ocupa 0,4 GB y se distribuye en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, BETO cased con Whole Word Masking) |
| Parametros totales | 109.262.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de BETO; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits posible con herramientas externas) |
| Idiomas soportados | espanol (es) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de BETO (`dccuchile/bert-base-spanish-wwm-cased`), un transformer encoder con atencion bidireccional y preentrenamiento con Whole Word Masking sobre corpus en espanol. La cabeza de clasificacion es de token classification con tres etiquetas en esquema BIO: `O`, `B-MORFOLOGIA_NEOPLASIA` e `I-MORFOLOGIA_NEOPLASIA`.

El ajuste se realizo sobre el dataset `PlanTL-GOB-ES/cantemist-ner` durante 5 epocas, con batch size 32, optimizador AdamW, learning rate 3e-05, weight decay 0,01, warmup lineal del 10 % de los pasos (303 de 3035) y precision fp16 en una GPU Tesla T4. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si hubo tecnicas adicionales como DPO o RLHF (no aplicables habitualmente a NER supervisado).

## Capacidades

- Reconocimiento de entidades nombradas en espanol clinico, especificamente menciones de morfologia neoplasica.
- Etiquetado token a token con esquema BIO, adecuado para extraccion de spans.
- Procesamiento de informes clinicos oncológicos en espanol.
- Integracion directa con `transformers` mediante `pipeline("token-classification")` y estrategia de agregacion (`aggregation_strategy="first"`).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Extraccion de morfologia neoplasica en informes de anatomia patologica: el modelo etiqueta los spans correspondientes a diagnosticos tumorales, facilitando la codificacion posterior a sistemas de registro de cancer.
- Preanotacion asistida para codificadores clinicos: generar etiquetas automaticas que un profesional revisa, reduciendo el tiempo de codificacion manual de informes oncológicos.
- Construccion de pipelines de informacion clinica estructurada: alimentar bases de datos de tumores con menciones extraidas y normalizarlas despues frente a ontologias (por ejemplo, ICD-O).
- Sistemas de busqueda semantica sobre historiales: indexar los spans detectados para permitir consultas por tipo de neoplasia en corpus de informes.
- Filtrado y triaje de cohortes: identificar informes que mencionan morfologia neoplasica para seleccionar casos en estudios retrospectivos.
- Componente de un sistema RAG clinico: usar las entidades extraidas como metadatos de recuperacion antes de pasar el contexto a un modelo generativo.
- Validacion de calidad documental: detectar informes oncológicos donde falte la mencion de morfologia neoplasica esperada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de Cantemist-NER (span-level, seqeval):

| Metrica | Valor |
|---|---|
| Precision | 0,7784 |
| Recall | 0,8390 |
| F1 | 0,8075 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas activaciones; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, asi como en CPU para volumenes moderados.
- GPU de datacenter (A100, H100, T4) sobredimensionadas para este tamano; la T4 fue la usada en entrenamiento.
- Opciones de despliegue: `transformers` (pipeline de token-classification), servidores de inferencia compatibles con modelos encoder (por ejemplo, TGI o endpoints del Hub), y exportacion a ONNX para optimizacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstridCruz/beto-cased-cantemist-ner | 109.262.595 | 512 tokens | NER oncologico (es) | cc-by-4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | ~110 M | 512 tokens | Modelo base preentrenado | no disponible en la informacion | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | no disponible en la informacion | no disponible | NER clinico en espanol | no disponible en la informacion | Hugging Face |

La comparativa se limita a modelos de la misma familia y tarea; no se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta la categoria `MORFOLOGIA_NEOPLASIA`; no reconoce otras entidades clinicas (farmacos, procedimientos, anatomia) ni relaciones entre entidades.
- El contexto maximo es de 512 tokens, por lo que informes largos deben truncarse o dividirse en fragmentos, con riesgo de perder menciones en los bordes.
- Precision de 0,7784 implica una tasa apreciable de falsos positivos; en produccion clinica se recomienda revision humana.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de etiquetado erroneo en textos fuera de dominio (por ejemplo, informes no oncológicos o con jerga institucional).
- El modelo esta entrenado exclusivamente en espanol; su rendimiento en otros idiomas o en espanol con variantes muy alejadas del corpus Cantemist no esta documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el uso en ambito clinico real exige evaluacion regulatoria y validacion local adicional.
- Modelo de caracter academico con 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de validacion externa ni mantenimiento continuado.
- No se documentan sesgos especificos, pero al derivar de BETO puede heredar sesgos del corpus de preentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AstridCruz/beto-cased-cantemist-ner
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Cantemist-NER: https://huggingface.co/datasets/PlanTL-GOB-ES/cantemist-ner
