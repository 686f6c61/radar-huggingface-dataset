# andreiaak/bert-finetuned-ner

## Resumen

`andreiaak/bert-finetuned-ner` es un modelo de clasificacion de tokens (token classification) obtenido mediante fine-tuning de `google-bert/bert-base-cased` para la tarea de reconocimiento de entidades nombradas (NER). Lo desarrolla el usuario independiente andreiaak y se distribuye bajo licencia Apache 2.0 a traves de Hugging Face. El modelo parte de la arquitectura BERT base (encoder transformer bidireccional) y conserva sus 107.726.601 parametros, por lo que su huella en disco es de aproximadamente 2,6 GB en el repositorio.

El modelo resuelve el problema clasico de extraer entidades (personas, organizaciones, localizaciones, etc.) de texto no estructurado. Es relevante como ejemplo de fine-tuning ligero y reproducible: la model card indica que fue generado automaticamente con el `Trainer` de Transformers y documenta los hiperparametros y la curva de entrenamiento, lo que facilita su reproduccion y auditoria. No obstante, el autor no especifica el dataset de entrenamiento ni la taxonomia de etiquetas, lo que limita la interpretabilidad de los resultados.

Al tratarse de un modelo BERT base, su ventana de contexto es de 512 tokens y no incorpora capacidades generativas ni de razonamiento. Su utilidad practica se circunscribe a pipelines de extraccion de informacion en ingles (el modelo base es `bert-base-cased`, preentrenado principalmente en ingles), y su adopcion en produccion requeriria validar previamente la taxonomia de etiquetas y el dominio de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (BERT base) |
| Parametros totales | 107.726.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT base; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo base `bert-base-cased`, preentrenado principalmente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google-bert/bert-base-cased`, un encoder transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con 107.726.601 parametros. Sobre la salida del encoder se anade una cabeza de clasificacion de tokens para etiquetar cada token de la secuencia de entrada. No se trata de un modelo generativo ni de un modelo MoE: es un encoder puro orientado a tareas discriminativas de etiquetado a nivel de token.

El entrenamiento se realizo con el `Trainer` de Transformers durante 3 epocas, con `learning_rate=2e-05`, `train_batch_size=8`, `eval_batch_size=8`, semilla 42, optimizador `AdamW` (variante `ADAMW_TORCH_FUSED`, betas 0,9/0,999, epsilon 1e-08) y scheduler lineal. La model card no especifica el dataset de entrenamiento ("unknown dataset") ni la composicion del corpus, y no documenta tecnicas de RLHF, DPO ni innovaciones arquitectonicas adicionales. Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de tokens para reconocimiento de entidades nombradas (NER) en texto.
- Extraccion de entidades a nivel de token (personas, organizaciones, localizaciones u otras segun la taxonomia del dataset de entrenamiento, no documentada).
- Procesamiento de secuencias de hasta 512 tokens por pasada.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un encoder discriminativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo base esta preentrenado principalmente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en documentos legales o contractuales: el modelo puede etiquetar nombres de personas, empresas y jurisdicciones en fragmentos de hasta 512 tokens, adecuado para pipelines de revision documental donde se requiere un encoder rapido y ligero.
- Enriquecimiento de bases de datos CRM: procesar correos y notas de clientes para identificar organizaciones y localizaciones, alimentando campos estructurados mediante la salida de clasificacion de tokens.
- Preprocesamiento para motores de busqueda interna: extraer entidades de articulos o tickets para construir indices facetados, aprovechando el bajo coste de inferencia de un BERT base.
- Anonimizacion y redaccion de datos personales: detectar menciones de personas en textos antes de publicarlos o compartirlos, como paso previo a la seudonimizacion.
- Analisis de noticias y monitorizacion de medios: identificar entidades en titulares y cuerpos de noticia para agregacion tematica, siempre que el dominio y la taxonomia coincidan con los del entrenamiento.
- Etiquetado asistido en anotacion de corpus: usar el modelo como preetiquetador para acelerar la revision humana en proyectos de NLP, dado su tamano reducido y su licencia permisiva.
- Baseline en investigacion de NER: punto de partida reproducible (hiperparametros y semilla documentados) para comparar con modelos mayores o con arquitecturas especificas de NER.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (datos del autor; el dataset no se especifica):

| Metrica | Valor (epoca 3) |
|---|---|
| Loss (validacion) | 0,0631 |
| Precision | 0,9317 |
| Recall | 0,9505 |
| F1 | 0,9410 |
| Accuracy | 0,9860 |

Evolucion por epoca segun la model card:

| Epoca | Step | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 1756 | 0,0696 | 0,9078 | 0,9332 | 0,9203 | 0,9815 |
| 2.0 | 3512 | 0,0667 | 0,9350 | 0,9493 | 0,9421 | 0,9854 |
| 3.0 | 5268 | 0,0631 | 0,9317 | 0,9505 | 0,9410 | 0,9860 |

El `model-index` del autor no incluye resultados adicionales. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4-0,5 GB para los pesos (107,7 M de parametros), mas memoria para activaciones y lote; en la practica, menos de 2 GB para lotes pequenos.
- En FP16/BF16: aproximadamente 0,2-0,3 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores. Para alto throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer sin problema e incluso puede ejecutarse en CPU para lotes pequenos con latencia aceptable.
- Opciones de despliegue: `transformers` (Pipeline de token-classification), `vLLM` no aplica (no es generativo), `TGI` no aplica, `ONNX Runtime` y `TorchScript` son viables; `llama.cpp`/`Ollama` no aplican al no haber pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andreiaak/bert-finetuned-ner | 107,7 M | 512 tokens | Token classification (NER) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased | 108,3 M | 512 tokens | Modelo base (preentrenamiento) | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | 108,3 M | 512 tokens | NER (CoNLL-2003) | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 tokens | NER (CoNLL-2003) | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoria (encoders BERT/RoBERTa para NER). No se dispone de datos de rendimiento comparables en la informacion proporcionada para este modelo frente a las alternativas; los valores de F1 de los modelos alternativos no se han incluido por no estar disponibles en la informacion de referencia.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "unknown dataset", por lo que se desconoce la taxonomia de etiquetas y el dominio; el modelo puede no generalizar fuera de ese dominio.
- Idioma: el modelo base esta preentrenado principalmente en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ventana de contexto limitada a 512 tokens; textos mas largos requieren fragmentacion con posible perdida de entidades en los limites.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion de tokens.
- Sesgos: no documentados; al derivar de `bert-base-cased`, puede heredar sesgos de genero, raza o geografia presentes en el corpus de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias del modelo base y del dataset (no documentado).
- Sin garantias de calidad: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card esta generada automaticamente sin revision del autor.
- No apto para tareas generativas, de razonamiento o de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreiaak/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Documentacion de Transformers para token classification: https://huggingface.co/docs/transformers/tasks/token_classification
