# MichaelSwan/distilbert-base-uncased-finetuned-imdb

## Resumen

DistilBERT fine-tuneado sobre el dataset IMDB, publicado por el usuario MichaelSwan en Hugging Face. Se trata de un ajuste fino de `distilbert-base-uncased`, la version destilada del BERT base desarrollada originalmente por Hugging Face, que reduce el numero de capas a la mitad (6 en lugar de 12) manteniendo la arquitectura transformer encoder. El modelo resultante conserva la cabeza de enmascaramiento de tokens (fill-mask) y esta pensado para tareas de modelado de lenguaje sobre resenas de cine.

El modelo es relevante principalmente como ejemplo de fine-tuning de bajo coste: con 66,9 millones de parametros y un repositorio de 0,3 GB, se puede ejecutar en CPU o en GPUs de consumo muy modestas. La model card es practicamente vacia (generada automaticamente por el Trainer de Hugging Face) y no documenta el dataset exacto, los idiomas ni los resultados de evaluacion mas alla de una perdida de validacion de 2,4385.

Por su tamano y su naturaleza experimental, no debe considerarse un modelo de produccion para generacion de texto ni para clasificacion de sentimiento sin una evaluacion adicional por parte del usuario. Es util como punto de partida reproducible para experimentos de ajuste fino sobre texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas) |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | fill-mask |
| Modelo base | distilbert-base-uncased |
| Tamano del repositorio | 0,3 GB |
| Descargas | 7 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un DistilBERT: un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento a partir de BERT base. Conserva el vocabulario WordPiece de 30.522 tokens del modelo original y la cabeza de modelado de lenguaje enmascarado (MLM). El fine-tuning se realizo con el Trainer de Hugging Face sobre un dataset no especificado en la model card, aunque el nombre del modelo sugiere que se trata del dataset IMDB de resenas de cine.

Los hiperparametros documentados son: learning rate de 2e-5, batch size de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal, 3 epocas y precision mixta nativa (AMP). El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en este tipo de modelo). Las versiones de framework declaradas son Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Relleno de tokens enmascarados (fill-mask) sobre texto en ingles, heredado de la cabeza MLM del modelo base.
- Extraccion de representaciones contextuales de tokens y frases mediante la salida del encoder.
- Ajuste fino adicional sobre tareas de clasificacion, NER o QA, dado que el checkpoint conserva la arquitectura completa de DistilBERT.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito (thinking mode).
- No tiene capacidades de vision ni de audio.
- Capacidades multilingues no documentadas; el modelo base esta entrenado principalmente en ingles y es uncased.

## Casos de uso

- Experimentacion academica con fine-tuning: el modelo sirve como checkpoint de partida reproducible para estudiar el efecto de distintos hiperparametros sobre DistilBERT en tareas de NLP en ingles.
- Prototipado rapido de clasificacion de texto: anadiendo una cabeza de clasificacion sobre las representaciones del encoder se puede entrenar un clasificador de resenas en minutos con una sola GPU de consumo.
- Extraccion de embeddings para busqueda semantica: las representaciones de la capa oculta pueden alimentar un indice vectorial para recuperacion de documentos en ingles, con un coste computacional muy bajo.
- Filtrado previo en pipelines de datos: por su tamano reducido, puede usarse como primer filtro para descartar o etiquetar grandes volumenes de texto antes de pasarlos a un modelo mayor.
- Educacion y demos: adecuado para tutoriales sobre el ecosistema Transformers, dado que se carga y ejecuta en CPU sin necesidad de GPU.
- Pruebas de integracion en CI: su ligereza permite incluirlo en tests automatizados que verifiquen pipelines de inferencia sin consumir recursos significativos.
- Relleno de huecos en plantillas de texto en ingles: uso directo del pipeline fill-mask para tareas de completado de palabras enmascaradas en contextos acotados.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados declarados. El unico dato de evaluacion publicado por el autor es la perdida en el conjunto de validacion:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 2,4385 |
| Tiempo de preparacion del modelo | 0,0024 |

No se han publicado resultados de benchmarks (MMLU, GLUE, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo para pesos (66,9 M de parametros x 4 bytes), mas activaciones y overhead del runtime.
- VRAM estimada en fp16: aproximadamente 0,14 GB para pesos.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Despliegue posible con transformers (pipeline fill-mask), con ONNX Runtime y con Text Embeddings Inference para extraccion de representaciones.
- llama.cpp, Ollama y vLLM no estan orientados a este tipo de modelo encoder; no se recomienda su uso.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MichaelSwan/distilbert-base-uncased-finetuned-imdb | 66,9 M | no disponible | fill-mask | Apache 2.0 | Hugging Face (7 descargas) |
| distilbert-base-uncased | 66,9 M | 512 tokens | MLM / encoder general | Apache 2.0 | Hugging Face (muy popular) |
| bert-base-uncased | 110 M | 512 tokens | MLM / encoder general | Apache 2.0 | Hugging Face (muy popular) |
| roberta-base | 125 M | 512 tokens | MLM / encoder general | MIT | Hugging Face (muy popular) |

El modelo es esencialmente equivalente en arquitectura y tamano a `distilbert-base-uncased`, del que deriva, con la diferencia de haber sido ajustado sobre un dataset no documentado. Frente a `bert-base-uncased` y `roberta-base` ofrece menor coste computacional a cambio de menor capacidad de representacion. No se dispone de comparativas de rendimiento publicadas para este checkpoint concreto.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no documenta el dataset de entrenamiento, los idiomas, la evaluacion ni los usos previstos, lo que impide validar su comportamiento en produccion.
- Riesgo de alucinacion y de predicciones incorrectas en fill-mask: al ser un modelo pequeno y con un ajuste fino no verificado, la calidad del completado de tokens puede ser baja fuera del dominio de resenas de cine en ingles.
- Sesgos: al heredar el modelo base entrenado con datos web en ingles, puede reproducir sesgos demograficos y culturales presentes en esos datos.
- Limitaciones de idioma: el modelo base es uncased y esta orientado al ingles; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el origen de los datos de ajuste fino.
- Numero de descargas muy bajo (7) y ausencia de likes: no hay evidencia de uso comunitario ni de validacion externa.
- No apto para generacion de texto libre, agentes ni tool calling: su unica cabeza es fill-mask.
- Para produccion se recomienda evaluar el checkpoint contra el modelo base y contra alternativas documentadas antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MichaelSwan/distilbert-base-uncased-finetuned-imdb
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Dataset IMDB en Hugging Face: https://huggingface.co/datasets/imdb
