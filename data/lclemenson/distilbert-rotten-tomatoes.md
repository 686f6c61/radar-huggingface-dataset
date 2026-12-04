# lclemenson/distilbert-rotten-tomatoes

## Resumen

distilbert-rotten-tomatoes es un modelo de clasificacion de texto obtenido mediante fine-tuning de distilbert-base-uncased, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario lclemenson en Hugging Face y su proposito declarado, a tenor del nombre, es la clasificacion de resenas cinematograficas del corpus Rotten Tomatoes, presumiblemente en categorias de sentimiento positivo o negativo. Se trata de un modelo pequeno y ligero, de 66.955.010 parametros y un repositorio de 0,3 GB, pensado para inferencia rapida y despliegue sencillo en entornos con recursos limitados.

La relevancia de este modelo es acotada: es un artefacto de fine-tuning generado con la libreria Trainer de Transformers, con una model card automatica que no documenta el dataset, los usos previstos ni las limitaciones. Aporta, eso si, un punto de partida util para tareas de analisis de sentimiento en ingles sobre resenas de cine, con una precision declarada de 0,8386 en el conjunto de evaluacion y una perdida de 0,4349.

Arquitectonicamente es un transformer encoder de tipo DistilBERT, con 6 capas y aproximadamente 66 millones de parametros, derivado de BERT-base mediante destilacion. No es un modelo generativo ni conversacional: su salida es una etiqueta de clasificacion. La licencia Apache 2.0 facilita su uso comercial, aunque la ausencia de documentacion sobre los datos de entrenamiento introduce cautelas razonables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (DistilBERT-base admite hasta 512 tokens de entrada, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo base entrenado en ingles, no confirmado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de distilbert-base-uncased, un transformer encoder de 6 capas y unos 66 millones de parametros obtenido por destilacion de BERT-base. La tarea de cabecera es de clasificacion de secuencias (text-classification), con una capa de salida sobre la representacion del token [CLS]. El tokenizador es el de DistilBERT uncased, con vocabulario WordPiece en minusculas.

El entrenamiento se realizo con la libreria Trainer de Transformers durante 2 epocas, con learning rate 2e-05, batch de entrenamiento de 16, batch de evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y precision mixta nativa (AMP). El dataset de entrenamiento no se especifica en la model card ("unknown dataset"). No hay constancia de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un modelo discriminativo de este tamano. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto binaria o multiclase (la model card no detalla el numero de etiquetas) orientada a resenas de peliculas.
- Analisis de sentimiento en resenas cinematograficas, presumiblemente positivo/negativo segun el nombre del modelo.
- Inferencia rapida en CPU y GPU de gama baja gracias a sus 66 millones de parametros.
- Compatible con el pipeline text-classification de Transformers y con text-embeddings-inference segun los tags del repositorio.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingues no confirmadas; el modelo base es uncased en ingles.

## Casos de uso

- Clasificacion de sentimiento en resenas de cine: el modelo puede etiquetar resenas de Rotten Tomatoes como positivas o negativas, aprovechando el fine-tuning especifico sobre ese dominio y su precision declarada de 0,8386.
- Moderacion y filtrado de opiniones en plataformas de contenido: permite procesar grandes volumenes de resenas con bajo coste computacional, dado su tamano reducido y su capacidad de ejecutarse en CPU.
- Analisis de reputacion de peliculas: agregar la salida del clasificador sobre miles de resenas para calcular un indice de sentimiento por titulo, integrable en pipelines de datos.
- Enriquecimiento de datasets: etiquetar automaticamente corpus no anotados de resenas para alimentar modelos de recomendacion o sistemas de analitica.
- Prototipado rapido de pipelines de NLP: sirve como linea base para comparar con modelos mayores en tareas de clasificacion de sentimiento, con un coste de inferencia minimo.
- Despliegue en entornos con recursos limitados: al ocupar 0,3 GB en safetensors, cabe en contenedores pequenos y en dispositivos edge, con latencias de milisegundos por peticion.
- Investigacion academica sobre destilacion: util como ejemplo de fine-tuning de DistilBERT con hiperparametros documentados, para replicar experimentos de clasificacion.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion, sin especificar la composicion de dicho conjunto:

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,4349 |
| Accuracy (evaluacion final) | 0,8386 |
| Validation loss (epoca 2) | 0,3811 |
| Accuracy (epoca 1) | 0,8358 |
| Accuracy (epoca 2) | 0,8537 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la informacion disponible. El model-index del autor no incluye resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (66,9 millones de parametros, unos 268 MB de pesos); en FP16, alrededor de 134 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) funciona con holgura; tambien GPU de datacenter como A100 o H100, aunque estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU consumer y en CPU convencional; es viable incluso en Raspberry Pi y dispositivos edge.
- Opciones de despliegue: pipeline de Transformers, text-embeddings-inference (segun tags), ONNX Runtime, TorchScript, y servidores de inferencia ligeros. No se documenta soporte explicito de vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera latencia de pocos milisegundos por secuencia en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-rotten-tomatoes | 66,9 M | no disponible | Clasificacion de sentimiento en resenas de cine | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Clasificacion de sentimiento (SST-2) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Representaciones generales (requiere fine-tuning) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Representaciones generales (requiere fine-tuning) | MIT | Hugging Face |

La comparativa con distilbert-base-uncased-finetuned-sst-2-english es la mas directa: mismo tamano y misma tarea, pero aquel esta entrenado sobre SST-2, un corpus de resenas de cine con etiquetas de sentimiento, lo que lo convierte en una alternativa consolidada. bert-base-uncased y roberta-base ofrecen mayor capacidad pero triplican el coste computacional y requieren fine-tuning especifico.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, lo que impide evaluar sesgos de dominio, cobertura o calidad de las etiquetas.
- Riesgo de alucinacion no aplica en sentido estricto (modelo discriminativo), pero si de clasificaciones erroneas en resenas ambiguas, sarcasticas o fuera de dominio.
- Precision declarada de 0,8386 sobre un conjunto de evaluacion no descrito; no es extrapolable a otros corpus sin validacion propia.
- El modelo base es uncased y de dominio ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre los datos de entrenamiento traslada al usuario la responsabilidad de validar el cumplimiento normativo.
- No es un modelo generativo: no debe emplearse para tareas de generacion, resumen o dialogo.
- La model card es automatica y contiene secciones sin completar ("More information needed"), lo que reduce la trazabilidad del artefacto.
- No se especifican las etiquetas de salida ni el mapeo id2label, por lo que el usuario debe inspeccionar la configuracion del modelo antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lclemenson/distilbert-rotten-tomatoes
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Alternativa consolidada para sentimiento: https://huggingface.co/distilbert/distilbert-base-uncased-finetuned-sst-2-english
