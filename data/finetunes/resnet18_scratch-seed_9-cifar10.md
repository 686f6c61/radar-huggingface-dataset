# finetunes/resnet18_scratch-seed_9-cifar10

## Resumen

`resnet18_scratch-seed_9-cifar10` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicializacion aleatoria, sin pesos preentrenados de ImageNet) sobre el conjunto de datos CIFAR-10, con 10 clases de imagenes de 32x32 pixeles reescaladas a 128 px. Lo publica el usuario `finetunes` dentro de una coleccion reproducible de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento.

El modelo esta disenado para estudiar la multiplicidad predictiva: dado que todos los miembros de la coleccion parten de la misma configuracion y solo cambia la semilla, las diferencias de prediccion entre ellos aislan la variabilidad inducida por el propio proceso de entrenamiento. Junto con los pesos, el repositorio incluye los logits (`eval_logits.npy`) y las representaciones de la capa final (`eval_embeddings.npy`, en float16) para cada ejemplo del split de test, lo que facilita analisis de desacuerdo entre modelos sin necesidad de reejecutar la inferencia.

Con 11,19 millones de parametros y una licencia Apache 2.0 permisiva, es una pieza de referencia para experimentos de reproducibilidad, analisis de incertidumbre y calibracion sobre clasificacion de imagenes a baja resolucion, no un modelo orientado a produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, config de `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision por imagen; entrada 128x128 px) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No aplica (clasificacion de imagenes); no disponible en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

Se emplea la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin cargar pesos preentrenados: la inicializacion es aleatoria y controlada por la semilla de entrenamiento 9. La entrada se redimensiona a 128x128 px; durante el entrenamiento se aplican `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal, y en evaluacion se redimensiona a 146 px con recorte central. El cabezal final es una capa lineal de 10 salidas, cuyas activaciones de entrada se exportan en `eval_embeddings.npy`.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalua en `test`. Hiperparametros: 30 epocas, batch 128, AdamW con lr 0.001 y weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno y recorte de gradiente a 1.0, con autocast en bf16. No hay seleccion de modelo por validacion: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad esta documentada al detalle: commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones exactas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1, ademas de `uv.lock` y codigo en el directorio `training/`. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Exportacion de logits y embeddings (salida de la capa lineal final) para los ejemplos de test, util para analisis post hoc.
- Analisis de multiplicidad predictiva y desacuerdo entre semillas al compararse con los otros 19 modelos de la coleccion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues, de vision mas alla de la clasificacion de imagen, ni de audio.
- No dispone de modo de razonamiento ni de etiquetas think de ningun tipo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo con las de las otras 19 semillas sobre los mismos ejemplos de test permite cuantificar cuantos ejemplos cambian de etiqueta segun la semilla, gracias a los logits exportados en `eval_logits.npy`.
- Analisis de incertidumbre y calibracion: los logits por ejemplo permiten ajustar temperatura, medir ECE o construir intervalos de confianza sin reejecutar el modelo.
- Ensamblado de modelos ligeros: combinando las salidas de las 20 semillas se obtiene un ensamble de bajo coste (cada modelo ocupa unos 45 MB en fp32) para clasificacion de imagenes de 32x32.
- Benchmark de reproducibilidad en pipelines de investigacion: sirve como referencia para validar que una infraestructura de entrenamiento (PyTorch 2.16, CUDA 13.2, determinismo) produce resultados equivalentes a los publicados.
- Prototipado de clasificadores de imagen en entornos con recursos limitados: con 11,19 M de parametros y entrada de 128 px, cabe en cualquier GPU consumer y en CPU para inferencia por lotes.
- Docencia y formacion en aprendizaje profundo: la coleccion documenta configuracion, semillas y versiones, lo que la convierte en un ejemplo completo de experimento reproducible.
- Deteccion de similitud y agrupacion de imagenes: los embeddings de la capa final permiten calcular distancias entre ejemplos de CIFAR-10 y evaluar la calidad de las representaciones aprendidas desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por un tercero) sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9275 |
| Macro F1 | 0,9273 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 45 MB en fp32 (11,19 M de parametros) mas el coste de activaciones para inferencia por lotes; con entrada de 128x128 px y batch moderado, la huella cabe por debajo de 1 GB en GPU.
- GPU recomendadas: cualquiera con soporte CUDA; el entrenamiento de origen se hizo en una RTX 5070 Ti en 4,2 minutos. Para inferencia son suficientes GPU de gama baja (GTX 1660, RTX 3050) e incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en modelos integrados con suficiente memoria.
- Opciones de despliegue: pipeline de `transformers`, `torch` en modo eager o `torch.compile`, servidores tipo TorchServe o TGI si se adapta el modelo a generacion (no aplica de forma nativa), y exportacion a ONNX para inferencia en CPU. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_9-cifar10` | 11,19 M | 128x128 px | 0,9275 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en los metadatos) |
| `microsoft/resnet-18` | 11,69 M | 224x224 px | No disponible (preentrenado en ImageNet, no CIFAR-10) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma coleccion (`seed_0` a `seed_19`) | 11,19 M | 128x128 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de resultados comparables de otros modelos sobre CIFAR-10 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: se publica el estado tras la ultima epoca sin seleccion por validacion, por lo que no hay garantia de que sea el mejor punto de entrenamiento.
- Dominio muy restringido: solo clasifica las 10 clases de CIFAR-10 a baja resolucion; sobre imagenes fuera de ese dominio las predicciones carecen de sentido.
- Riesgo de alucinacion entendido como falsos positivos: siempre asigna una de las 10 clases, sin opcion de "desconocido"; en produccion requeriria umbral de confianza o deteccion fuera de distribucion.
- Sesgos: heredados del conjunto CIFAR-10, con posibles desequilibrios por clase y sesgos de origen de las imagenes; no se documenta ningun analisis de sesgo.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y pila de software; en otro hardware los resultados pueden variar ligeramente.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no impone restricciones adicionales conocidas.
- Metadatos incompletos: el campo de idiomas figura como no disponible y el repositorio no reporta descargas ni likes, lo que indica ausencia de validacion externa.
- Sin soporte de texto, agentes, tool calling ni multimodalidad mas alla de la clasificacion de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_9-cifar10
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet18_scratch-seed_9-cifar10/tree/main/training)
