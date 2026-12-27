# finetunes/resnet18_scratch-seed_7-waterbirds

## Resumen

`finetunes/resnet18_scratch-seed_7-waterbirds` es un clasificador de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el dataset Waterbirds de dos clases. Lo publica la organizacion `finetunes` como parte de un conjunto de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros que solo difieren en la semilla de entrenamiento, pensado para estudiar multiplicidad predictiva (predictive multiplicity).

El modelo tiene 11.187.138 parametros y procesa imagenes de 128 px. No es un modelo de proposito general, sino una pieza de investigacion reproducible: incluye los logits y embeddings del split de test en el repositorio para facilitar analisis posteriores. Su relevancia reside en la reproducibilidad y en la posibilidad de comparar comportamiento entre semillas, no en su rendimiento absoluto en la tarea de clasificacion.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors a traves de la libreria transformers, con pipeline de `image-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, configuracion de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

ResNet-18 es una red convolucional con conexiones residuales. En esta ejecucion se instancia unicamente la configuracion de la arquitectura (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` de `microsoft/resnet-18`) sin cargar pesos preentrenados, y se entrena sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) con dos clases.

El entrenamiento usa imagenes de 128 px, con `RandomResizedCrop` de escala [0.35, 1.0] y flip horizontal en train; en evaluacion se redimensiona a 146 y se aplica center crop. Se entrenan 40 epocas con batch 64, optimizador AdamW con learning rate 0.001 y weight decay 0.05 (no aplicado a sesgos ni a capas de normalizacion), warmup del 10 % seguido de cosine decay, gradient clipping de 1.0 y autocast en bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento es de 1.8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. Se activaron algoritmos deterministas, esperando igualdad bit a bit solo en la misma GPU y stack de software (semilla de entrenamiento: 7).

## Capacidades

- Clasificacion de imagenes en dos clases (categorias bird/waterbird segun el dataset Waterbirds).
- Inferencia de entrada unica con `pipeline("image-classification")` de transformers.
- Entrega de logits y embeddings: el repositorio incluye `eval_logits.npy` (logits por ejemplo de test, en orden de dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final).
- Participacion en estudios de multiplicidad predictiva al ser una de 20 semillas con el mismo pipeline de entrenamiento.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue, vision generativa, audio ni modo thinking.

## Casos de uso

- Auditoria de multiplicidad predictiva: comparar las predicciones de esta semilla (7) con las de las otras 19 para cuantificar el desacuerdo entre modelos identicos salvo por la inicializacion; los logits de test incluidos permiten reproducir el analisis sin reentrenar.
- Estudio de robustez y sesgo de atributos espurios: Waterbirds esta disenado para medir correlaciones espurias entre fondo y especie; esta ejecucion sirve como linea base desde cero frente a modelos preentrenados.
- Investigacion en reproducibilidad: verificar el pipeline completo con los commits, versiones de paquetes y `uv.lock` incluidos en `training/`, comprobando la igualdad bit a bit en el mismo entorno.
- Docencia y prototipado rapido de clasificadores de imagenes: el entrenamiento de 1.8 minutos en una GPU de consumo hace viable repetir el experimento en clase o en un laboratorio con recursos limitados.
- Evaluacion de calibracion y incertidumbre: los logits y embeddings de test permiten aplicar tecnicas de calibracion, analisis de confianza o clustering de representaciones sin pasar el modelo por inferencia.
- Generacion de conjuntos de modelos base para ensembles o analisis de varianza: al disponer de 20 semillas, se pueden construir ensembles o medir la varianza de la decision en los grupos minoritarios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.6666 |
| Macro F1 | 0.5877 |
| Worst-group accuracy | 0.1760 |
| Accuracy, landbird/land | 0.9698 |
| Accuracy, landbird/water | 0.4483 |
| Accuracy, waterbird/land | 0.1760 |
| Accuracy, waterbird/water | 0.8583 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11,2 millones de parametros; en float32 ocupa aproximadamente 45 MB de pesos, y en float16 unos 22 MB. La VRAM real dependera del tamano de batch y de la resolucion, pero cabe holgadamente en cualquier GPU y en CPU.
- GPU recomendadas: no requiere GPU especifica; el autor entreno en una NVIDIA GeForce RTX 5070 Ti. Funciona en CPU, en GPUs de consumo (RTX 4090, RTX 3060, etc.) y en servidores (A100, H100).
- Cabe en cualquier GPU de consumo, incluso integradas, y en CPU.
- Opciones de despliegue: transformers con `pipeline("image-classification")`, endpoints compatibles segun los tags del Hub (`endpoints_compatible`); no se mencionan conversiones a GGUF, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye comparaciones con otros modelos. Como referencia contextual, el autor menciona que las otras 19 ejecuciones (semillas 0-19) comparten arquitectura, datos e hiperparametros, pero no se aportan sus metricas.

## Limitaciones y advertencias

- Entrenado desde cero sobre un dataset de dos clases; no tiene capacidades generales de vision ni de lenguaje fuera de esa tarea.
- El rendimiento en el grupo minoritario es muy bajo (worst-group accuracy 0.176), lo que evidencia dependencia de atributos espurios (fondo) tıpica de Waterbirds; no es apto para produccion en escenarios reales de clasificacion de aves sin un tratamiento especifico de sesgo.
- La metrica de accuracy global (0.6666) oculta un desequilibrio fuerte por grupos (landbird/land 0.9698 frente a waterbird/land 0.1760).
- No se realizo seleccion de modelo: se publica la ultima epoca, con el riesgo de sobreajuste o peor estado que ello implica.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, torch 2.16.0); en otros entornos habra diferencias numericas.
- Los resultados del model-index estan marcados como no verificados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso; no obstante, el uso practico del modelo es de investigacion.
- No se documentan sesgos fuera del propio dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_7-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo, config y `uv.lock` de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/resnet18_scratch-seed_7-waterbirds/tree/main/training)
