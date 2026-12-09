# ckbaseleres/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

El modelo `learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un clasificador de texto binario obtenido mediante fine-tuning de DistilBERT base uncased, publicado por el usuario ckbaseleres en Hugging Face. Su funcion es discriminar entre textos que describen comida ("food") y textos que no lo hacen ("not food"), un clasificador de dominio muy acotado generado en el contexto de un ejercicio de aprendizaje de Hugging Face. No es un modelo generativo ni un asistente conversacional: devuelve una etiqueta de clasificacion por cada entrada de texto.

Tecnicamente se apoya en la arquitectura DistilBERT, una version destilada de BERT con 6 capas y 66,9 millones de parametros, entrenada originalmente en ingles sobre el corpus de BERT. Sobre esa base se aplico un proceso de fine-tuning con `Trainer` de Transformers durante 10 epocas, con un learning rate de 1e-4, batch de 32 y el optimizador AdamW fused. El repositorio ocupa 0,5 GB y los pesos estan en formato safetensors.

Su relevancia es limitada y practica: sirve como ejemplo reproducible de clasificacion de texto con DistilBERT, como base para tareas de filtrado de contenido en ingles y como caso de estudio de fine-tuning rapido. La model card esta autogenerada y deja sin documentar el dataset, los usos previstos y las limitaciones, por lo que debe tratarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo base entrenado en ingles, `uncased`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,5 GB) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas y 66,9 millones de parametros, obtenido por destilacion de conocimiento de BERT base (12 capas, 110 millones de parametros). El modelo base `distilbert-base-uncased` fue preentrenado en ingles con tokenizacion en minusculas y una cabeza de clasificacion de secuencia sustituye la salida del encoder para esta tarea. La ventana de entrada efectiva de DistilBERT es de hasta 512 tokens.

El fine-tuning se realizo con la libreria Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. Los hiperparametros documentados son: learning rate 1e-4, train batch size 32, eval batch size 32, semilla 42, optimizador AdamW torch fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 10 epocas. El numero de pasos por epoca es 7, lo que implica un conjunto de entrenamiento muy pequeno (aproximadamente 224 ejemplos con batch 32). No se documenta el dataset, la composicion ni si hubo aumentacion de datos. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador.

## Capacidades

- Clasificacion de texto binaria: asigna una etiqueta de "food" o "not food" a una entrada de texto en ingles.
- Clasificacion de secuencias cortas: adecuado para frases, titulos, descripciones o resenas breves.
- Inferencia rapida en CPU y GPU: al ser un encoder de 67 millones de parametros, el coste por inferencia es bajo.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face segun los tags del repositorio.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo base es solo ingles.

## Casos de uso

- Filtrado de contenido en catalogos: clasificar titulos o descripciones de productos para separar articulos alimentarios del resto en un e-commerce, aprovechando la baja latencia del modelo.
- Moderacion en foros de cocina: detectar si un mensaje trata sobre comida para enrutarlo al subforo adecuado o a un moderador tematico.
- Enrutamiento en asistentes de recetas: decidir si la consulta del usuario es de ambito gastronomico antes de derivarla a un modelo generativo mayor, reduciendo coste por token.
- Etiquetado de datasets: preanotar grandes volumenes de texto con la etiqueta "food"/"not food" como paso previo a revision humana.
- Analisis de resenas: clasificar resenas de restaurantes o supermercados para separar las que hablan de comida de las que hablan de servicio o logistica.
- Prototipado y docencia: servir como ejemplo funcional de fine-tuning de DistilBERT en cursos o talleres de NLP con Hugging Face.
- Pipeline de ingesta de datos: filtrar articulos de noticias o posts de blog para quedarse solo con contenido culinario antes de indexarlos.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluacion (datos del autor, sin especificar el dataset):

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0,0005 |
| Accuracy (evaluacion final) | 1,0 |

Evolucion del entrenamiento declarada:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 0,3671 | 0,0455 | 1,0 |
| 2 | 0,0235 | 0,0055 | 1,0 |
| 3 | 0,0043 | 0,0020 | 1,0 |
| 4 | 0,0019 | 0,0012 | 1,0 |
| 5 | 0,0013 | 0,0009 | 1,0 |
| 6 | 0,0010 | 0,0007 | 1,0 |
| 7 | 0,0008 | 0,0006 | 1,0 |
| 8 | 0,0007 | 0,0006 | 1,0 |
| 9 | 0,0007 | 0,0005 | 1,0 |
| 10 | 0,0007 | 0,0005 | 1,0 |

No se han publicado resultados en benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. La accuracy de 1,0 desde la primera epoca sugiere un conjunto de evaluacion muy pequeno o poco desafiante, por lo que no debe interpretarse como rendimiento generalizable.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (67 millones de parametros, unos 268 MB de pesos) y alrededor de 0,5 GB incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GTX 1650 pueden ejecutar el modelo sin problemas. Tambien es viable en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (segun los tags), ONNX Runtime, o exportacion a GGUF para llama.cpp si se convierte el encoder.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y latencia de pocos milisegundos por muestra en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | hasta 512 tokens | Clasificacion food/not food | apache-2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | hasta 512 tokens | Modelo base (MLM) | apache-2.0 | Hugging Face |
| bert-base-uncased | 110 M | hasta 512 tokens | Modelo base (MLM) | apache-2.0 | Hugging Face |
| roberta-base | 125 M | hasta 512 tokens | Modelo base (MLM) | mit | Hugging Face |

No se dispone de comparativas de rendimiento con otros clasificadores food/not food en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta autogenerada y no documenta el dataset de entrenamiento, la composicion de clases ni el proceso de anotacion.
- La accuracy de 1,0 en evaluacion es sospechosa de sobreajuste o de un conjunto de evaluacion trivial; no garantiza generalizacion.
- El modelo base es solo ingles y `uncased`; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificaciones erroneas fuera de la distribucion de entrenamiento.
- Sesgos: al derivar de BERT entrenado en textos web en ingles, puede heredar sesgos de ese corpus; no se han evaluado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El repositorio tiene muy pocas descargas (35) y ningun "like", lo que indica escasa validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion propia sobre un conjunto representativo del dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ckbaseleres/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de Transformers: https://huggingface.co/docs/transformers
