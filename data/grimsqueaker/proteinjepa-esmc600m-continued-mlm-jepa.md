# GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA

## Resumen

ProteinJEPA-ESMC600M-continued-MLM-JEPA es un modelo de lenguaje de proteinas basado en la arquitectura ESM++ Large (familia ESM-C), desarrollado por el usuario GrimSqueaker como continuacion del preentrenamiento de Synthyra/ESMplusplus_large. El modelo aplica un objetivo combinado de masked language modeling (MLM) junto con prediccion latente estilo JEPA (Joint Embedding Predictive Architecture) sobre secuencias de UniRef50 durante 71.000 actualizaciones con semilla 43.

La innovacion principal es la incorporacion de una perdida coseno que predice la capa 18 de un profesor EMA (exponential moving average) a partir de la secuencia sin enmascarar, complementando el objetivo MLM clasico. Segun la model card, con un presupuesto aproximadamente equivalente de horas de GPU B300, el esquema MLM+JEPA obtuvo mejores resultados que MLM solo en 14 de 19 tareas downstream, peores en dos y empates en tres.

El modelo tiene 575.036.992 parametros y se distribuye en formato safetensors dentro de un repositorio de 2,3 GB. Esta orientado a tareas de representacion y prediccion de proteinas (pipeline fill-mask), no a generacion de texto general, y su licencia es "other" heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM++ Large (familia ESM-C), transformer con codificador tipo ESM para proteinas |
| Parametros totales | 575.036.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de aminoacidos); idiomas naturales no disponibles |
| Licencia | other (se incluyen LICENSE y NOTICE.txt del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Synthyra/ESMplusplus_large y se somete a preentrenamiento continuado sobre UniRef50 durante 71.000 actualizaciones (semilla 43). El objetivo de entrenamiento combina tres componentes: masked language modeling (MLM) clasico sobre residuos enmascarados, una perdida coseno de prediccion latente estilo JEPA que predice la representacion de la capa 18 de un profesor EMA a partir de la secuencia sin enmascarar, y VISReg (regularizacion de varianza/invarianza sobre representaciones).

La idea central es que la prediccion en espacio latente (JEPA) complementa al MLM: en lugar de reconstruir solo tokens enmascarados, el modelo aprende a predecir representaciones internas del profesor, lo que segun el articulo asociado mejora la calidad de las representaciones aprendidas. El modelo requiere `trust_remote_code=True` y `attn_implementation="eager"` para cargarse con transformers, lo que indica codigo personalizado en la definicion del modelo.

## Capacidades

- Prediccion de tokens enmascarados (fill-mask) sobre secuencias de proteinas.
- Generacion de representaciones (embeddings) de secuencias proteicas para tareas downstream.
- Prediccion latente estilo JEPA entrenada de forma auxiliar (no expuesta necesariamente como API de inferencia).
- Clasificacion de residuos y prediccion de propiedades locales y globales de proteinas mediante cabezales ajustados.
- No soporta tool calling, function calling ni agentes multi-paso: es un modelo de lenguaje de proteinas, no un LLM de proposito general.
- No soporta vision, audio ni modos de razonamiento conversacional.
- Capacidades multilingues: no aplica; el alfabeto de entrada son aminoacidos.

## Casos de uso

- Prediccion de efectos de mutaciones: enmascarar un residuo concreto y consultar las probabilidades del modelo sobre aminoacidos alternativos permite priorizar variantes en estudios de mutagenesis in silico.
- Anotacion funcional de proteinas: usar los embeddings de la capa final como features para clasificadores de familia, localizacion subcelular o actividad enzimatica.
- Filtrado de secuencias generadas: puntuar secuencias disenadas por modelos generativos con la verosimilitud MLM del modelo para descartar candidatos improbables antes de sintesis.
- Prediccion de estructura secundaria y contactos: ajustar cabezales ligeros sobre las representaciones del modelo para tareas de etiquetado por residuo.
- Busqueda de homologos y agrupamiento: generar embeddings de UniRef o bases privadas para clustering y recuperacion semantica de secuencias.
- Ingenieria de proteinas asistida: combinar el modelo con optimizacion dirigida (por ejemplo, escaneos de saturacion) para proponer sustituciones con alta probabilidad bajo el modelo.
- Investigacion comparativa de objetivos de entrenamiento: servir como referencia reproducible (semilla 43) frente al modelo entrenado desde cero (semilla 42) para evaluar el efecto de JEPA en representaciones.

## Benchmarks y rendimiento

La model card no publica una tabla numerica de benchmarks. El unico dato cuantitativo es la comparacion agregada: con un presupuesto aproximadamente igual de horas de GPU B300, MLM+JEPA supero a MLM solo en 14 de 19 tareas downstream, fue inferior en dos y empato en tres. No se detallan los nombres de esas 19 tareas ni las metricas concretas en la informacion disponible.

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de proteinas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo de pesos, mas activaciones; en bf16/fp16 alrededor de 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en precision reducida; A100, H100 o B300 para entrenamiento o ajuste fino.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o superiores con cuantizacion o bf16.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `attn_implementation="eager"`; no se mencionan soportes especificos para vLLM, llama.cpp, Ollama o TGI (no disponibles para este modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProteinJEPA-ESMC600M-continued-MLM-JEPA | 575 M | no disponible | ESM++ Large + MLM + JEPA (preentrenamiento continuado) | other | Hugging Face |
| Synthyra/ESMplusplus_large | no disponible en la ficha | no disponible | ESM++ Large base | no disponible | Hugging Face |
| ProteinJEPA-ESMC600M-scratch-MLM-JEPA | no disponible | no disponible | ESM-C 600M entrenado desde cero con MLM+JEPA (semilla 42) | no disponible | Hugging Face |
| ESM-C 600M (referencia de familia) | ~600 M | no disponible | Protein language model estandar | no disponible | no disponible |

La comparativa se limita a los modelos citados en la informacion disponible; no se han proporcionado metricas numericas para contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar el LICENSE y el NOTICE.txt incluidos, heredados del modelo base, antes de cualquier uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de desplegarlo en produccion.
- Es un modelo de lenguaje de proteinas: no debe emplearse para generacion de texto, codigo ni tareas conversacionales.
- Riesgo de alucinacion en el sentido de asignar alta probabilidad a secuencias o mutaciones no viables biologicamente; las predicciones deben validarse experimentalmente.
- No se han publicado detalles sobre sesgos del dataset UniRef50 (posible sobrerrepresentacion de organismos modelo) ni sobre el impacto de la longitud de contexto.
- El articulo asociado esta marcado como ICLR 2027 y preprint arXiv:2605.07554; conviene verificar la version final antes de citar resultados.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en motores de inferencia alternativos a transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA
- Modelo base: https://huggingface.co/Synthyra/ESMplusplus_large
- Modelo entrenado desde cero (semilla 42): https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA
- Preprint: https://arxiv.org/abs/2605.07554
- OpenReview (ICLR 2027): https://openreview.net/forum?id=Y5mutDGK8R
