# mpazd/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de google-bert/bert-base-cased. Lo publica el usuario mpazd en Hugging Face y sigue el pipeline de token-classification de la libreria transformers. El modelo parte de la arquitectura BERT base (encoder transformer de 12 capas) y conserva los 107,7 millones de parametros del checkpoint original, por lo que su funcion es etiquetar cada token de una secuencia con una categoria de entidad (persona, organizacion, localizacion, etc., segun el esquema del dataset de entrenamiento).

El modelo se genero con el Trainer de Hugging Face y su model card es practicamente la plantilla automatica: no documenta el dataset de entrenamiento (aparece como "None dataset" en el README), no describe usos previstos ni limitaciones, y no incluye resultados en el model-index. Los unicos datos de rendimiento son los del conjunto de evaluacion reportados por el propio autor: loss 0,2430, precision 0,5170, recall 0,6718 y F1 0,5843 tras 3 epocas.

Es relevante ahora como ejemplo de fine-tuning ligero y reproducible de BERT para NER, pero sus metricas son modestas y su documentacion es insuficiente para uso en produccion sin una evaluacion adicional. Con 133 descargas y 0 likes, es un modelo de bajo perfil, probablemente experimental o de aprendizaje, no una referencia de la categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas) |
| Parametros totales | 107.729.677 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (BERT base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el modelo base es multilingue parcial, pero no se declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un BERT base estandar: encoder transformer bidireccional de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con una cabeza de clasificacion token a token para NER. Se inicializa desde google-bert/bert-base-cased (vocabulario case-sensitive) y se ajusta con el Trainer de transformers.

Los hiperparametros documentados son: learning rate 5e-05, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 epocas. El entrenamiento consta de 747 pasos (249 por epoca). No se especifica el dataset, el numero de tokens de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o DPO (no aplicables en un fine-tuning de clasificacion). Tampoco se documenta ninguna innovacion tecnica adicional: no hay decodificacion especulativa, atencion lineal ni modulos hibridos.

## Capacidades

- Etiquetado de entidades nombradas a nivel de token (token-classification) sobre texto en el esquema del dataset de entrenamiento, que no se especifica.
- Clasificacion por token con la cabeza de NER entrenada; no genera texto libre.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no declaradas; el modelo base es case-sensitive y su cobertura idiomatica depende del corpus de fine-tuning, desconocido.
- No dispone de modo thinking, vision ni audio.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Extraccion de entidades en textos de dominio acotado: si el dataset de entrenamiento coincide con el dominio de destino, el modelo puede etiquetar menciones de entidades en documentos; requiere validar el esquema de etiquetas antes de usarlo.
- Prototipado rapido de pipelines NER: al ser un BERT base con licencia apache-2.0 y pesos safetensors, sirve como punto de partida para experimentar con token-classification en transformers.
- Baseline en experimentos academicos: util como referencia de fine-tuning ligero (3 epocas, 747 pasos) para comparar con otros ajustes de BERT en NER.
- Preetiquetado asistido para anotacion humana: con recall 0,6718, puede generar candidatos de entidades que un anotador revise, reduciendo el coste inicial de etiquetado.
- Fine-tuning posterior sobre un dataset propio: al estar en formato transformers estandar, se puede reajustar con el Trainer sobre un corpus especifico y con un esquema de entidades definido.
- Pruebas de integracion en endpoints de Hugging Face: el tag endpoints_compatible permite desplegarlo como endpoint de inferencia para validar flujos de token-classification.
- Educacion y demos: ejemplo didactico de como se genera un modelo con el Trainer y que limitaciones tiene una model card automatica sin documentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model card):

| Metrica | Epoca 1 (paso 249) | Epoca 2 (paso 498) | Epoca 3 (paso 747) |
|---|---|---|---|
| Validation loss | 0,2047 | 0,2211 | 0,2430 |
| Precision | 0,4832 | 0,5341 | 0,5170 |
| Recall | 0,6358 | 0,6451 | 0,6718 |
| F1 | 0,5491 | 0,5843 | 0,5843 |

El model-index del autor no contiene resultados adicionales (lista vacia). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, CoNLL-2003) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,43 GB solo para pesos (107,7 M parametros x 4 bytes), mas activaciones y overhead; en la practica, menos de 2 GB para secuencias cortas.
- En fp16: aproximadamente 0,22 GB de pesos; en int8, alrededor de 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien A100 o H100 para lotes grandes, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers con pipeline de token-classification, Text Generation Inference no aplica (no es generativo), vLLM no aplica; es compatible con endpoints de Hugging Face y con ONNX Runtime tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 NER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mpazd/bert-finetuned-ner | 107,7 M | no disponible (BERT base: 512) | 0,5843 (evaluacion propia, dataset no identificado) | apache-2.0 | Hugging Face |
| dslim/bert-base-NER | 107,7 M | 512 | no disponible en esta ficha | apache-2.0 | Hugging Face |
| google-bert/bert-base-cased | 107,7 M | 512 | no aplica (modelo base sin cabeza NER) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- El dataset de entrenamiento no esta documentado ("None dataset" en la model card), por lo que se desconoce el esquema de entidades y el dominio cubierto.
- Metricas modestas: F1 de 0,5843, precision de 0,5170 y recall de 0,6718; el modelo comete un numero elevado de falsos positivos.
- El validation loss empeora en la tercera epoca (0,2430 frente a 0,2047 en la primera), lo que sugiere posible sobreajuste o inestabilidad en el ajuste.
- No hay informacion sobre sesgos; al derivar de BERT base, puede heredar sesgos de genero, origen o profesion presentes en los corpus de preentrenamiento.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de etiquetado erroneo de entidades, especialmente en dominios alejados del corpus de entrenamiento.
- Cobertura idiomatica no declarada; no se debe asumir buen rendimiento en castellano sin evaluacion previa.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias ni soporte.
- La model card es la plantilla automatica del Trainer, sin seccion de usos previstos ni limitaciones redactada por el autor; no debe tratarse como documentacion de produccion.
- Versionado de framework poco habitual (Transformers 5.22.1, PyTorch 2.14.1+cu130) que puede requerir comprobar compatibilidad al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mpazd/bert-finetuned-ner
- Modelo base: https://huggingface.co/bert-base-cased
- Modelo base referenciado por el autor: https://huggingface.co/google-bert/bert-base-cased
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Documentacion de token-classification en transformers: https://huggingface.co/docs/transformers/tasks/token_classification
