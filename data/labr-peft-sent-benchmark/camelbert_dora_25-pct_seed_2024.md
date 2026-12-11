# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-pct_seed_2024

## Resumen

CAMeLBERT_dora_25-pct_seed_2024 es un adaptador PEFT (LoRA con descomposicion DoRA) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT de tamano base especializado en arabe. El adaptador se publica bajo el espacio de nombres LABR-PEFT-Sent-Benchmark, lo que sugiere que forma parte de un banco de experimentos de ajuste fino para analisis de sentimiento en arabe (LABR es un corpus de resenas de libros en arabe ampliamente usado en la literatura). El sufijo "25-pct" indica que se entreno con el 25 por ciento de los datos disponibles, y "seed_2024" que corresponde a una semilla concreta de un estudio de reproducibilidad.

El modelo no es un modelo generativo ni un LLM: es un adaptador ligero que modifica los pesos de un encoder BERT para una tarea discriminativa concreta. Su relevancia es experimental y metodologica, no de producto: sirve para estudiar el efecto de DoRA frente a LoRA clasico, del porcentaje de datos de entrenamiento y de la semilla en tareas de clasificacion de sentimiento en arabe. El repositorio tiene 0 descargas y 0 likes, y la model card esta practicamente vacia (plantilla sin rellenar), por lo que la mayor parte de los datos tecnicos deben inferirse del modelo base y de las etiquetas del repositorio.

La arquitectura subyacente es un transformer encoder estilo BERT-base (12 capas, 768 de dimension oculta, 12 cabezas de atencion), preentrenado por CAMeL Lab sobre corpus arabes mixtos. El adaptador anade matrices de bajo rango con la variante DoRA (Weight-Decomposed Low-Rank Adaptation), que descompone el peso en magnitud y direccion para mejorar la estabilidad del ajuste fino. No hay informacion publicada sobre el dataset exacto, hiperparametros ni resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (DoRA, variante de LoRA) sobre encoder BERT-base |
| Parametros totales | no disponible (adaptador; el modelo base BERT-base tiene ~110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | arabe (por herencia del modelo base CAMeL-BERT); no declarado explicitamente en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeL-Lab/bert-base-arabic-camelbert-mix, un BERT-base (12 capas, 768 dimensiones, 12 cabezas, ~110 millones de parametros) preentrenado por CAMeL Lab con una mezcla de corpus arabes (MSA, dialectal y clasico). Sobre ese backbone, el adaptador introduce actualizaciones de bajo rango mediante DoRA, que descompone cada matriz de pesos en un componente de magnitud y otro de direccion, aplicando la actualizacion de bajo rango solo a la direccion. Esto suele mejorar la convergencia y la calidad frente a LoRA estandar con el mismo presupuesto de parametros.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango del adaptador, el alpha, el dropout ni la tasa de aprendizaje. El nombre del repositorio sugiere un ajuste fino supervisado para clasificacion de sentimiento (probablemente sobre LABR) usando el 25 por ciento de los datos de entrenamiento y una semilla fija de 2024. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion; se trata de un ajuste supervisado clasico sobre un encoder.

## Capacidades

- Clasificacion de sentimiento en texto arabe (positivo, negativo, neutro, segun el etiquetado del dataset de entrenamiento).
- Extraccion de representaciones contextuales del arabe mediante el encoder subyacente.
- Ajuste fino adicional: al ser un adaptador PEFT, puede combinarse con otros adaptadores o servir de punto de partida para nuevas tareas.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: limitadas al arabe (y en menor medida a prestamos y transliteraciones presentes en el corpus del modelo base).
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Analisis de sentimiento en resenas de libros en arabe: el adaptador esta disenado para clasificar opiniones en el corpus LABR; se usaria cargando el modelo base y el adaptador con PEFT y ejecutando inferencia sobre el tokenizador de CAMeL-BERT.
- Moderacion de comentarios en plataformas araboparlantes: clasificacion binaria de toxicidad o polaridad como primer filtro antes de revision humana, aprovechando el bajo coste de un BERT-base.
- Monitorizacion de reputacion de marca en redes sociales arabes: procesamiento por lotes de menciones y agregacion de polaridad por producto o campana.
- Investigacion en PEFT: el adaptador sirve como punto de comparacion reproducible (semilla 2024, 25 por ciento de datos) en estudios sobre DoRA frente a LoRA.
- Etiquetado asistido de datasets: preanotacion de grandes volumenes de texto arabe para su posterior revision manual, reduciendo el coste de anotacion.
- Clasificacion de encuestas de satisfaccion en mercados de Oriente Medio y Norte de Africa: analisis de respuestas abiertas en arabe estandar y dialectal.
- Base para ajuste multi-tarea: combinacion con otros adaptadores PEFT sobre el mismo backbone para sentimiento, emociones y deteccion de sarcasmo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion, y el repositorio no aporta resultados de accuracy, F1 ni comparaciones con el modelo base sin adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo base BERT-base (~440 MB de pesos) mas el adaptador, que ocupa unos pocos megabytes.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia por lotes.
- Cabe holgadamente en GPU consumer e integradas; no requiere GPU de datacenter.
- Opciones de despliegue: transformers con PEFT, vLLM (soporte de adaptadores LoRA), Text Generation Inference no aplica (no es generativo), ONNX Runtime y TorchServe para servir clasificacion.
- Latencia y throughput estimados: no disponibles; para un BERT-base en una GPU moderna se espera un throughput de miles de secuencias cortas por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_25-pct_seed_2024 | Adaptador sobre BERT-base (~110 M) | 512 (heredado) | Sentimiento en arabe | no disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 | Representaciones generales en arabe | no disponible | Hugging Face, ampliamente usado |
| aubmindlab/bert-base-arabertv2 | ~110 M | 512 | Representaciones generales en arabe | no disponible | Hugging Face, muy usado |
| UBC-NLP/MARBERT | ~110 M | 512 | Representaciones generales en arabe | no disponible | Hugging Face |

La comparacion directa con alternativas de sentimiento en arabe (por ejemplo, modelos ajustados sobre LABR o ASTD) no es posible sin resultados publicados. Frente a AraBERT y MARBERT, la diferencia principal es el preentrenamiento y el adaptador DoRA, no el tamano.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos, hiperparametros, licencia ni evaluacion; no debe usarse en produccion sin validacion propia.
- Sesgos desconocidos: al entrenarse sobre un corpus no documentado, puede heredar sesgos de dominio, dialecto y genero del dataset original.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de sobreconfianza en clasificaciones fuera de distribucion.
- Limitacion de contexto a 512 tokens (heredada del BERT-base), insuficiente para documentos largos sin truncado o segmentacion.
- Cobertura linguistica limitada al arabe; el rendimiento en dialectos no estandarizados o en texto mixto arabe-ingles no esta documentado.
- Restricciones de licencia para uso comercial: no disponibles; debe contactarse con el autor antes de cualquier despliegue comercial.
- El sufijo "25-pct" sugiere entrenamiento con solo una cuarta parte de los datos, lo que probablemente reduce la calidad frente a un ajuste completo.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_25-pct_seed_2024
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (Weight-Decomposed Low-Rank Adaptation): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685 (referenciado en las etiquetas del repositorio como arxiv:1910.09700, que corresponde en realidad a Lacoste et al. sobre impacto ambiental; se cita aqui el enlace correcto de LoRA)
- Libreria PEFT: https://github.com/huggingface/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
