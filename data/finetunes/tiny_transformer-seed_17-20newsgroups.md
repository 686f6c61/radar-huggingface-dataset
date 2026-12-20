# finetunes/tiny_transformer-seed_17-20newsgroups

## Resumen

`tiny_transformer-seed_17-20newsgroups` es un clasificador de texto experimental publicado por el usuario `finetunes`. Consiste en un transformer encoder pequeno (9.529.876 parametros) entrenado desde cero sobre el conjunto de datos `SetFit/20_newsgroups`, una tarea de clasificacion de documentos de noticias en 20 categorias. El modelo emplea embeddings de tokens y posicionales aprendidos, dos capas de encoder transformer, mean pooling y una cabeza lineal de clasificacion.

Su interes no es competitivo sino metodologico: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar multiplicidad predictiva (predictive multiplicity), es decir, hasta que punto modelos entrenados con el mismo procedimiento pero distinta inicializacion discrepan en sus predicciones. El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset, lo que facilita ese analisis.

El modelo alcanza un 55,10 % de accuracy y un 54,19 % de macro F1 en el split de test, valores modestos que reflejan tanto la simplicidad de la arquitectura como el caracter exploratorio del proyecto. Todo el codigo de entrenamiento, la configuracion y el `uv.lock` estan publicados para permitir la reproduccion exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, pre-LayerNorm) |
| Parametros totales | 9.529.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder convencional: embedding de tokens, embedding posicional aprendido, dos capas de encoder transformer con `d_model` de 256, 4 cabezas de atencion, capa feed-forward de 1024 y activacion GELU, con pre-LayerNorm y dropout de 0,1. Sobre la salida del encoder aplica mean pooling (atencion promediada con la mascara) y una capa lineal de clasificacion hacia 20 clases.

El tokenizador proviene de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5` (WordPiece sin distinguir mayusculas), y solo se usa el tokenizador, no sus pesos. El entrenamiento se realizo sobre el split `train` de `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`) durante 20 epocas con batch de 32, AdamW con learning rate 5e-4, weight decay 0,01 (excluido en embeddings, sesgos y normalizaciones), 6 % de warmup lineal seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No se aplico seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias (tarea `text-classification`).
- Generacion de logits por ejemplo mediante `eval_logits.npy`, util para analisis de incertidumbre y multiplicidad predictiva.
- Procesamiento de documentos en ingles con truncado a 512 tokens.
- Inferencia en PyTorch con el modulo `TinyTransformerClassifier` y el tokenizador de `google/multiberts-seed_0`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 semillas y el archivo de logits permiten medir el desacuerdo entre modelos identicos en procedimiento y comparar metricas de incertidumbre (entropia, margen, varianza entre semillas) sobre el mismo test set.
- Docencia y formacion en transformers: el modelo es lo bastante pequeno (9,5 M de parametros) y el entrenamiento tan rapido (2,7 min) que resulta adecuado para explicar de principio a fin el pipeline de clasificacion con encoder.
- Reproducibilidad y auditoria de experimentos: el repositorio publica codigo, config, `uv.lock`, versiones exactas de librerias y hardware, lo que permite verificar la reproducibilidad bit a bit en el mismo stack.
- Baseline interno de clasificacion de noticias: como referencia rapida y barata (entrenamiento de minutos) frente a modelos preentrenados tipo BERT o RoBERTa en tareas de clasificacion de 20 categorias.
- Analisis de calibracion y umbrales: los logits por ejemplo permiten estudiar calibracion, tasas de error por clase y estrategias de abstenccion en un entorno controlado.
- Prototipado de pipelines de evaluacion: sirve para validar scripts de evaluacion (accuracy, macro F1, matriz de confusion) antes de aplicarlos a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,5510 |
| Macro F1 (test) | 0,5419 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 M de parametros, aproximadamente 38 MB de pesos mas activaciones y tokenizador), por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX/RTX de gama baja; el entrenamiento de referencia se hizo en una RTX 5070 Ti en 2,7 minutos.
- Tambien puede ejecutarse en CPU sin problema apreciable de latencia para lotes pequenos.
- Opciones de despliegue: inferencia directa en PyTorch con `TinyTransformerClassifier` y `AutoTokenizer`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo no son las herramientas habituales para este caso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para modelos de la misma categoria (transformers encoder entrenados desde cero sobre 20newsgroups). Como referencia conceptual, un BERT-base preentrenado tiene 110 M de parametros y suele superar ampliamente el 55 % de accuracy en 20newsgroups, pero no se aportan numeros verificados en esta ficha.

| Modelo | Parametros | Contexto | Accuracy (20newsgroups) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny_transformer-seed_17-20newsgroups | 9,53 M | 512 | 0,5510 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: 55,10 % de accuracy y 54,19 % de macro F1 en 20 clases, lejos de modelos preentrenados; no es adecuado para produccion en clasificacion real.
- Entrenado exclusivamente en ingles y sobre un unico dataset; no generaliza a otros dominios ni idiomas.
- Ventana de contexto limitada a 512 tokens con truncado, lo que descarta informacion en documentos largos.
- No hubo seleccion de modelo: se publica el checkpoint de la ultima epoca, sin garantia de ser el mejor.
- Riesgo de sobreajuste y de sesgos heredados de `SetFit/20_newsgroups`, que contiene textos de foros de los anos 90 con sesgos de dominio y de epoca.
- Licencia MIT: permite uso comercial, pero el modelo es experimental y no se recomienda para ello.
- Reproducibilidad bit a bit solo garantizada en el mismo modelo de GPU y stack de software.
- No dispone de capacidades generativas, de razonamiento ni de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_17-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo.
