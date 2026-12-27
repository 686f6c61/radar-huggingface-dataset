# finetunes/resnet18_scratch-seed_10-waterbirds

## Resumen

`resnet18_scratch-seed_10-waterbirds` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos `grodino/waterbirds`, una tarea binaria de clasificacion de aves (landbird frente a waterbird). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y solo difieren en la semilla de entrenamiento.

El proposito declarado no es ofrecer un clasificador de proposito general, sino servir de material reproducible para estudiar multiplicidad predictiva: veinte modelos identicos en diseno pero con pesos distintos, evaluados sobre el mismo split de test, permiten medir cuanto varia la prediccion entre ejecuciones. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de la capa lineal final (`eval_embeddings.npy`, float16) para cada ejemplo de test, lo que facilita analisis posteriores sin reejecutar la inferencia.

El modelo tiene 11.187.138 parametros, acepta entradas de 128 px, se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con la libreria `transformers` mediante el pipeline `image-classification`. Su relevancia actual es metodologica: los resultados muestran una brecha muy marcada entre la precision agregada (0,6672) y la precision del peor grupo (0,1682), lo que refleja el conocido problema de dependencia de atributos espurios en Waterbirds.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, config de `microsoft/resnet-18`), entrenada desde cero |
| Parametros totales | 11.187.138 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen de 128 px) |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos safetensors en el formato original) |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La red es una ResNet-18 estandar definida por la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), pero inicializada aleatoriamente y entrenada desde cero, sin pesos preentrenados de ImageNet. La cabeza de clasificacion es lineal con dos salidas, correspondientes a las dos clases del dataset Waterbirds.

El entrenamiento se realizo sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluo sobre `test`. Las entradas son de 128 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal, y en evaluacion se redimensiona a 146 y se hace un recorte central. Se entrenaron 40 epocas con tamano de lote 64, AdamW con learning rate 0,001, weight decay 0,05 (no aplicado a sesgos ni capas de normalizacion), un 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tardo 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con algoritmos deterministas activados; la reproducibilidad bit a bit solo se garantiza con la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0, Python 3.13.18). La semilla de entrenamiento de esta ejecucion es 10, que controla inicializacion de pesos, aumento de datos, dropout y orden de los datos.

## Capacidades

- Clasificacion binaria de imagenes (landbird frente a waterbird) con entradas de 128 px y salida de dos logits.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Analisis de multiplicidad predictiva: el repositorio expone logits y embeddings precalculados del split de test para comparar entre las 20 semillas.
- Evaluacion desagregada por grupos (landbird/land, landbird/water, waterbird/land, waterbird/water).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision generativa, audio ni capacidades multilingues.

## Casos de uso

- Estudio academico de multiplicidad predictiva: comparar las predicciones de esta semilla (10) con las otras 19 ejecuciones de la misma arquitectura usando `eval_logits.npy`, para cuantificar la variabilidad de la decision entre modelos equivalentes en diseno.
- Investigacion sobre sesgo y atributos espurios: usar las metricas por grupo (0,9729 en landbird/land frente a 0,1682 en waterbird/land) como referencia cuantitativa del colapso ante grupos minoritarios en Waterbirds.
- Linea base reproducible en experimentos sobre robustez: al fijar datos, hiperparametros y semilla y publicar versiones exactas de dependencias, sirve como punto de partida controlado frente a metodos de reentrenamiento con sesgo mitigado (por ejemplo, Group DRO o upweighting).
- Analisis de representaciones: las embeddings float16 de la ultima capa lineal permiten estudios de separabilidad de clases, clustering y proximidad entre grupos sin coste de inferencia.
- Docencia y formacion en vision por computador: el modelo ilustra con cifras concretas la diferencia entre precision agregada y precision en el peor grupo en un problema con correlacion espuria.
- Validacion de pipelines de entrenamiento deterministas: el repositorio documenta commit, versiones y hardware, por lo que se puede usar para verificar que una replicacion reproduce los mismos numeros en el mismo stack.
- Pruebas de integracion de extremo a extremo con `transformers`: al ser un modelo de 11,2 M de parametros, es adecuado para testear la carga de checkpoints safetensors y el pipeline de clasificacion en CI sin requisitos de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6672 |
| Macro F1 | 0,5849 |
| Worst-group accuracy | 0,1682 |
| Accuracy, landbird/land | 0,9729 |
| Accuracy, landbird/water | 0,4563 |
| Accuracy, waterbird/land | 0,1682 |
| Accuracy, waterbird/water | 0,8333 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (11,2 M de parametros, aproximadamente 45 MB de pesos mas activaciones de una imagen de 128 px); el modelo se entreno en bf16, aunque no se publica un checkpoint cuantizado.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas tarjetas de gama baja; el entrenamiento de referencia se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, GTX 1650 y similares) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el repositorio esta marcado como `endpoints_compatible`, por lo que se puede servir en Hugging Face Inference Endpoints. No se publican pesos GGUF ni convertidos a ONNX, por lo que llama.cpp u Ollama no aplican tal cual.
- Latencia y throughput: no se publican datos de inferencia; el unico dato de tiempos del autor es el entrenamiento completo en 1,8 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Accuracy en Waterbirds (test) | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_10-waterbirds | 11,2 M | 128 px | Apache 2.0 | 0,6672 (peor grupo 0,1682) | Hugging Face |
| `microsoft/resnet-18` | 11,7 M | 224 px | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| Otras ejecuciones de la serie (semillas 0-19) | 11,2 M | 128 px | Apache 2.0 | No disponible (no se incluidos los datos de las otras semillas en la informacion) | Hugging Face |

Las metricas de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que no se puede establecer una comparacion numerica.

## Limitaciones y advertencias

- Sesgo y dependencia de atributos espurios: la accuracy en el grupo waterbird/land (0,1682) es muy inferior a la media y a la del grupo landbird/land (0,9729), lo que indica que el modelo se apoya fuertemente en el fondo (agua o tierra) como pista de clasificacion.
- No es un clasificador de proposito general: solo reconoce dos clases (landbird y waterbird) de un dataset academico y no se ha validado fuera de `grodino/waterbirds`.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: con una macro F1 de 0,5849, las predicciones en los grupos minoritarios son poco fiables.
- Limitacion de resolucion: la entrada es de 128 px, inferior a los 224 px tipicos de ResNet preentrenadas, lo que reduce el detalle disponible.
- No hay seleccion de modelo ni validacion: se publica el estado tras la ultima epoca, sin early stopping ni eleccion por metrica de validacion.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software; en hardware distinto pueden aparecer diferencias numericas.
- La licencia Apache 2.0 permite uso comercial, pero el proposito declarado del modelo es la investigacion sobre multiplicidad predictiva; no hay garantias de rendimiento en produccion.
- No se especifican tipos de cuantizacion ni pesos en formatos alternativos (GGUF, ONNX), lo que limita su despliegue en entornos de inferencia que no usen `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_10-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento y configuracion: carpeta `training/` del repositorio (https://huggingface.co/finetunes/resnet18_scratch-seed_10-waterbirds/tree/main/training)
