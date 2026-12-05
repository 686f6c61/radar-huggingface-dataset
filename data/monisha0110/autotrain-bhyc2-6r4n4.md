# Monisha0110/autotrain-bhyc2-6r4n4

## Resumen

`Monisha0110/autotrain-bhyc2-6r4n4` es un modelo de clasificación de texto obtenido mediante fine-tuning de `google-bert/bert-base-uncased` con la plataforma AutoTrain de Hugging Face. Se trata, por tanto, de un BERT base (arquitectura transformer encoder-only) adaptado a una tarea concreta de clasificación cuyas etiquetas no se documentan en la model card. El modelo lo publica el usuario Monisha0110 y no cuenta con descargas ni likes en el momento de redactar esta ficha.

El interés de este modelo es limitado fuera del contexto del experimento original: los resultados de validación publicados son muy bajos (accuracy de 0,333 y f1_macro de 0,0909), lo que sugiere un entrenamiento con muy pocos ejemplos, un desbalanceo severo de clases o una configuración inadecuada del proceso de AutoTrain. No se trata de un modelo listo para producción ni de una referencia técnica.

Aun así, resulta útil como ejemplo de pipeline de AutoTrain sobre BERT base y como punto de partida para quien quiera reproducir o corregir el fine-tuning. El modelo base subyacente, BERT base uncased, tiene 109 millones de parámetros y una ventana de contexto de 512 tokens, lo que condiciona todas las capacidades del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) |
| Parametros totales | 109.486.854 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es principalmente ingles; el autor no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (text-classification) |
| Modelo base | google-bert/bert-base-uncased |
| Tamano del repositorio | 1,3 GB |
| Framework | transformers, AutoTrain |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base uncased: 12 capas de transformer encoder, 768 dimensiones ocultas, 12 cabezas de atencion y 109 millones de parametros, con embeddings de tipo WordPiece y atencion bidireccional completa. Sobre esta base se ha anadido una cabeza de clasificacion (pooler + capa lineal) ajustada al numero de clases del problema, que el autor no especifica.

El entrenamiento se realizo con AutoTrain en modo text-classification. No se documentan el numero de ejemplos, la composicion del dataset, la estrategia de validacion ni hiperparametros como learning rate, batch size o numero de epochs. Tampoco se menciona el uso de RLHF, DPO ni ninguna innovacion tecnica adicional. Los unicos datos disponibles son las metricas de validacion, que apuntan a un ajuste deficiente: perdida de 1,644 y f1_macro de 0,0909, con precision_macro de 0,0625 y recall_macro de 0,1667, lo que indica que el modelo practicamente no acierta en la mayoria de clases.

## Capacidades

- Clasificacion de texto en un numero de clases no especificado (la cabeza de clasificacion esta entrenada para una tarea concreta).
- Comprension de contexto bidireccional hasta 512 tokens, suficiente para parrafos, resenas o documentos cortos.
- Procesamiento principalmente en ingles, dado que el modelo base es `bert-base-uncased`; el soporte multilingue no esta garantizado ni declarado.
- No soporta tool calling ni function calling: es un encoder de clasificacion, no un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision, audio ni generacion de texto libre.
- Puede usarse como extractor de embeddings (pooler output) para tareas de similitud o recuperacion, aunque no esta optimizado para ello.

## Casos de uso

- Clasificacion de resenas o comentarios cortos: el modelo puede etiquetar textos de hasta 512 tokens en la categoria para la que fue entrenado, siempre que se valide antes la calidad real con un conjunto de test representativo.
- Filtrado de contenido en pipelines internos: util como clasificador binario o multiclase de baja latencia en CPU, dado el tamano reducido del modelo.
- Etiquetado de tickets de soporte: se puede integrar en un flujo previo a un LLM generativo para enrutar consultas por categoria, aunque las metricas actuales no lo hacen recomendable sin reentrenamiento.
- Prototipado rapido con AutoTrain: sirve como plantilla para reproducir el pipeline y corregir el desbalanceo de clases o el volumen de datos.
- Extraccion de caracteristicas para busqueda semantica: el encoder produce embeddings de 768 dimensiones utiles para indexar documentos cortos.
- Docencia y experimentacion: ejemplo de fine-tuning de BERT base con AutoTrain para comparar con otros clasificadores.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion de la model card. No hay resultados sobre benchmarks estandar como MMLU, GLUE o SuperGLUE.

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1,6443 |
| Accuracy | 0,3333 |
| F1 macro | 0,0909 |
| F1 micro | 0,3333 |
| F1 weighted | 0,1818 |
| Precision macro | 0,0625 |
| Precision micro | 0,3333 |
| Precision weighted | 0,1250 |
| Recall macro | 0,1667 |
| Recall micro | 0,3333 |
| Recall weighted | 0,3333 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,45 GB de pesos, mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM en fp16/bf16: en torno a 0,25 GB de pesos; ejecutable en GPUs integradas y en CPU.
- GPUs recomendadas: no requiere GPU dedicada. Una RTX 3060, RTX 4090, T4 o incluso CPU moderna son suficientes para inferencia.
- Despliegue: compatible con `transformers` (pipeline de text-classification), `text-embeddings-inference` segun los tags, y exportable a ONNX o TorchScript para produccion. Tambien se puede servir con TGI o con un endpoint de Hugging Face.
- Latencia y throughput: no disponibles; por el tamano del modelo, se espera del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monisha0110/autotrain-bhyc2-6r4n4 | 109 M | 512 | Clasificacion (metricas muy bajas) | no disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 109 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| distilbert-base-uncased | 66 M | 512 | Modelo base (destilado) | Apache 2.0 | Hugging Face, muy usado |
| roberta-base | 125 M | 512 | Modelo base (MLM) | MIT | Hugging Face, muy usado |

La comparacion relevante es con el propio modelo base y con alternativas de la familia BERT: este fine-tuning no aporta ninguna ventaja medible frente a ellos y adolece de una licencia no declarada, lo que limita su uso comercial.

## Limitaciones y advertencias

- Metricas de validacion muy bajas (accuracy 0,333, f1_macro 0,0909): el modelo no es fiable para clasificacion real sin reentrenamiento.
- No se documentan las clases, el dataset ni el proceso de entrenamiento, lo que impide evaluar su validez.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor.
- Idiomas no declarados; el modelo base es principalmente ingles, por lo que el rendimiento en castellano sera probablemente pobre.
- Ventana de contexto limitada a 512 tokens: no apto para documentos largos sin truncado o segmentacion.
- Riesgo de sesgos heredados de `bert-base-uncased` (datos de entrenamiento de BookCorpus y Wikipedia en ingles).
- No es un modelo generativo: no puede usarse para chatbot, resumen ni generacion de codigo.
- Riesgo de sobreajuste o de colapso hacia una clase mayoritaria, coherente con las metricas publicadas.
- No recomendado para produccion sin una evaluacion independiente sobre un conjunto de test propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Monisha0110/autotrain-bhyc2-6r4n4
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Documentacion de AutoTrain: https://huggingface.co/docs/autotrain
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
