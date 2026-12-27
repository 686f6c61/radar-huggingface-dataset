# finetunes/resnet18_scratch-seed_3-waterbirds

## Resumen

`finetunes/resnet18_scratch-seed_3-waterbirds` es una red convolucional ResNet-18 entrenada desde cero (inicializacion aleatoria) sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), una tarea de clasificacion binaria de imagenes de aves (landbird frente a waterbird). Lo publica el usuario `finetunes` dentro de una familia de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros que solo difieren en la semilla de entrenamiento.

El modelo no busca ser un clasificador de proposito general, sino una pieza de un estudio de multiplicidad predictiva: al compartir arquitectura e hiperparametros y variar unicamente la semilla, permite medir la dispersion de predicciones entre modelos equivalentes. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo del split `test`, lo que facilita ese analisis.

Con 11.187.138 parametros y una entrada de 128 px, es un modelo pequeno y ligero, entrenado en 1,8 minutos sobre una NVIDIA GeForce RTX 5070 Ti. Su interes practico reside en su reproducibilidad y en su rendimiento diferencial por grupos, no en su precision global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red convolucional, config de `microsoft/resnet-18`) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es ResNet-18, tomando solo la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin cargar pesos preentrenados: la red se inicializa de forma aleatoria y se entrena desde cero. La entrada es de 128 px, con un preprocesado de `RandomResizedCrop` con escala [0.35, 1.0] y `horizontal flip` en entrenamiento, y redimensionado a 146 px con recorte central en evaluacion.

El entrenamiento usa el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 40 epocas, con batch de 64, optimizador AdamW con tasa de aprendizaje 0.001, `weight decay` de 0.05 (aplicado a todos los parametros salvo sesgos y capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, `gradient clipping` de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. No se menciona RLHF, DPO ni tecnicas de ajuste por preferencias, al tratarse de clasificacion supervisada.

La reproducibilidad es un rasgo central: la semilla de entrenamiento es 3 (inicializacion de pesos, aumentos de datos, dropout y orden de los datos), el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`, se activaron algoritmos deterministas y el codigo, la configuracion y el `uv.lock` completos estan en el directorio `training/`. El autor indica que la igualdad bit a bit solo cabe esperar con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes binaria (landbird frente a waterbird) sobre imagenes de entrada de 128 px.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Exposicion de logits y embeddings de la ultima capa lineal por ejemplo, utiles para analisis de incertidumbre y multiplicidad predictiva.
- Sin soporte de tool calling, agentes, razonamiento multiturno ni capacidades multilingues: es un modelo unicamente de vision.
- Sin modo de razonamiento ni capacidades de audio o video.

## Casos de uso

- Estudio de multiplicidad predictiva: al disponer de 20 ejecuciones que solo difieren en la semilla, permite comparar la dispersion de predicciones y de embeddings entre modelos identicos en diseno, usando `eval_logits.npy`.
- Analisis de robustez por grupos: las metricas por subgrupo (landbird/land 0.9743, landbird/water 0.4164, waterbird/land 0.1511, waterbird/water 0.8474) sirven para ilustrar el sesgo de correlacion espuria tipico de Waterbirds entre la presencia de agua y la clase del ave.
- Linea base de referencia en experimentos de vision: con 11,19 M de parametros y 1,8 minutos de entrenamiento, es una base barata para comparar metodos de reentrenamiento, regularizacion o des-sesgado.
- Prototipado de pipelines de clasificacion de imagenes con `transformers`: el modelo se carga con una linea de codigo y sirve para validar infraestructura de inferencia antes de pasar a modelos mayores.
- Docencia y divulgacion: la configuracion completa y el `uv.lock` permiten reproducir el experimento en aula o laboratorio sobre una GPU de consumo.
- Pruebas de determinismo y reproductibilidad en entornos CUDA: el autor documenta versiones exactas de CUDA 13.2, cuDNN 92801 y de todas las librerias, lo que lo convierte en una referencia para validar reproducibilidad bit a bit.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.6519 |
| Macro F1 | 0.5726 |
| Worst-group accuracy | 0.1511 |
| Accuracy, landbird/land | 0.9743 |
| Accuracy, landbird/water | 0.4164 |
| Accuracy, waterbird/land | 0.1511 |
| Accuracy, waterbird/water | 0.8474 |

No hay datos comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 11,19 M de parametros en fp32 los pesos ocupan aproximadamente 45 MB, y con bf16/fp16 unos 22 MB, mas la memoria de activaciones para imagenes de 128 px.
- GPU recomendadas: cualquier GPU con CUDA, desde modelos de consumo como la RTX 5070 Ti usada por el autor; tambien cabe en CPU para inferencia puntual.
- Cabe sin problemas en GPU de consumo (RTX 30xx, 40xx, 50xx y similares), asi como en entornos con poca memoria.
- Opciones de despliegue: `transformers` (pipeline de `image-classification`), exportacion a ONNX o TorchScript si se requiere; llama.cpp, Ollama y vLLM no aplican al tratarse de un modelo de vision.
- Latencia y throughput: no disponibles; el autor solo reporta 1,8 minutos de entrenamiento completo en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_3-waterbirds` | 11,19 M | imagen 128 px | accuracy 0.6519, macro F1 0.5726, worst-group 0.1511 | Apache 2.0 | Hugging Face (`finetunes`) |
| `microsoft/resnet-18` | ~11,7 M | imagen 224 px | no disponible en la informacion | Apache 2.0 | Hugging Face (`microsoft`) |
| Otras semillas de la familia (`seed_0` a `seed_19`) | 11,19 M | imagen 128 px | no disponibles individualmente | Apache 2.0 | Hugging Face (`finetunes`) |

La comparacion con `microsoft/resnet-18` es directa en arquitectura, pero no en regimen de entrenamiento: el modelo de Microsoft parte de pesos preentrenados en ImageNet, mientras que este se entrena desde cero con 128 px sobre un conjunto de 2 clases.

## Limitaciones y advertencias

- Sesgo de grupo severo: la accuracy en `waterbird/land` es de 0.1511 y en `landbird/water` de 0.4164, lo que indica que el modelo aprovecha la correlacion espuria entre la presencia de agua y la clase del ave; no es adecuado para uso real sin des-sesgado.
- Accuracy global moderada (0.6519) y macro F1 de 0.5726: las metricas estan declaradas por el autor y aparecen como no verificadas en el `model-index`.
- Sobreajuste al dominio: entrenado exclusivamente sobre `grodino/waterbirds` para 2 clases; no generaliza a clasificacion de aves fuera de ese dominio ni a categorias distintas.
- No es un modelo de proposito general: no genera texto ni codigo, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Reproducibilidad limitada a entorno: aunque se habilitaron algoritmos deterministas, el autor advierte que la igualdad bit a bit solo cabe esperar con la misma GPU y el mismo stack de software (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y no incluye datos de entrenamiento.
- Posible riesgo de alucinacion en el sentido de asignar una clase con alta confianza a imagenes fuera de distribucion; no se han publicado curvas de calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_3-waterbirds
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
