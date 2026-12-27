# finetunes/resnet50-seed_19-pets

## Resumen

`resnet50-seed_19-pets` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50` (ResNet-50, 25,5 M de parametros, 23,6 M en los pesos del Hub) ajustado completamente sobre el conjunto `timm/oxford-iiit-pet` con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` bajo licencia Apache 2.0 y se distribuye en formato `safetensors` compatible con la libreria `transformers`.

El modelo no busca ser un clasificador de produccion, sino una pieza de un estudio de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de ajuste. La ejecucion correspondiente a la semilla 19 alcanza un 92,40 % de exactitud y un 92,33 % de F1 macro en el split de test, e incluye los logits (`eval_logits.npy`) y las embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) de todos los ejemplos de test en el orden del dataset.

Su relevancia es metodologica: al mantener fija toda la receta y variar unicamente la semilla, permite medir la variabilidad de las predicciones y estudiar que ejemplos cambian de etiqueta entre ejecuciones equivalentes. Los datos de entrenamiento son escasos en la informacion disponible: se conocen los hiperparametros, el hardware y las versiones exactas, y el ajuste completo duro aproximadamente 1,2 minutos sobre una RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-50 (backbone `microsoft/resnet-50` con nueva cabeza de clasificacion lineal para 37 clases) |
| Parametros totales | 23.636.965 (recuento de pesos del Hub; el backbone ResNet-50 base declara unos 25,5 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (disponible en `safetensors`, convertible a fp16/bf16/int8 por herramientas externas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, no multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`transformers`), tamano del repositorio 0,1 GB |

## Arquitectura y entrenamiento

ResNet-50 es una red neuronal convolucional de 50 capas con bloques residuales y cuellos de botella (1x1, 3x3, 1x1), entrenada originalmente en ImageNet-1k. Aqui se realizo un ajuste completo (full fine-tune) sustituyendo la cabeza por una capa lineal de 37 salidas, a partir del commit `34c2154c194f829b11125337b98c8f5f9965ff19` de `microsoft/resnet-50`.

La receta es deliberadamente simple: dataset `timm/oxford-iiit-pet` en el commit `089695c834a7deb60505b7cc506672db1c31a6aa`, entrada de 224 px con `RandomResizedCrop` en escala [0,5, 1,0] y flip horizontal para entrenamiento, y resize a 256 con recorte central para evaluacion. Se entrenaron 10 epocas con batch 32, AdamW con learning rate 0,0003, weight decay 0,05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente de 1,0 y autocast bf16. No hubo seleccion de modelo: se publica el resultado tras la ultima epoca. El ajuste se ejecuto con semilla 19 en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0 y scikit-learn 1.10.0, con algoritmos deterministas activados. La igualdad bit a bit solo es reproducible en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia directa con el pipeline `image-classification` de `transformers`, con salida de probabilidades por clase.
- Acceso a logits y embeddings de la penultima capa por ejemplo via `eval_logits.npy` y `eval_embeddings.npy`.
- Particion en el estudio de multiplicidad predictiva: el modelo es una de 20 ejecuciones identicas salvo por la semilla.
- No incluye tool calling, function calling, modo agente, capacidades de vision generativa, audio ni texto libre.
- No es un modelo conversacional ni multilingue: la salida es una etiqueta de clase y su puntuacion.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta ejecucion (semilla 19) con los de las otras 19 ejecuciones sobre el mismo split de test para identificar ejemplos donde el modelo discrepa en la etiqueta predicha, cuantificando la inestabilidad debida a la semilla.
- Analisis de incertidumbre con embeddings: usar `eval_embeddings.npy` para entrenar clasificadores lineales alternativos sobre la representacion de la penultima capa y detectar regiones del espacio de caracteristicas donde las 20 ejecuciones se separan.
- Prototipado de clasificacion de mascotas: punto de partida rapido (1,2 min de ajuste en una GPU de consumo) para extraer razas de perros y gatos en un catalogo fotografico interno o un prototipo de juguete.
- Banco de pruebas de reproducibilidad en CI: el modelo sirve como caso de control para verificar que una version de `transformers`/`torch` reproduce logits y metricas dentro de tolerancia tras actualizar el stack.
- Investigacion academica sobre ensembling y calibracion: promediar los logits de las 20 ejecuciones para medir si la media reduce la varianza en los ejemplos mas inestables.
- Ejemplo didactico de fine-tuning con `transformers`: la carpeta `training/` incluye codigo, configuracion y `uv.lock`, lo que lo convierte en una referencia completa y ejecutable para ensenar una receta reproducible.
- Filtrado de imagenes en un pipeline de datos: al ser un clasificador ligero de 37 clases, puede servir para detectar imagenes no relacionadas con mascotas antes de enviarlas a un modelo generativo mas caro.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el split de test de `timm/oxford-iiit-pet`:

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 0.9240 (92,40 %) | no (`verified: false`) |
| Macro F1 | 0.9233 (92,33 %) | no (`verified: false`) |

No hay otros resultados de benchmarks en la informacion disponible. Las cifras corresponden exclusivamente a la semilla 19.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un solo lote de imagen; muy por debajo en fp16/bf16 (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: no hay recomendaciones del autor para inferencia; el ajuste se hizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.
- Cabe en cualquier GPU consumer con mas de 1 GB de VRAM, inclusive integradas y portatiles modernas; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: pipeline de `transformers`, TorchServe, Triton, ONNX Runtime (via exportacion), o inferencia directa en CPU con `torch`; no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia indirecta, el ajuste completo de 10 epocas sobre el dataset costo 1,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Accuracy en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet50-seed_19-pets` (este) | 23.636.965 | 224 px | 92,40 % (test, semilla 19) | Apache 2.0 | Hub, `safetensors` |
| `resnet50-seed_18-pets` (mismo autor, otra semilla) | no disponible | 224 px | no disponible en esta ficha | Apache 2.0 | Hub |
| `microsoft/resnet-50` | 25,5 M | 224 px | no disponible (ImageNet-1k) | Apache 2.0 | Hub, `safetensors` |

No se dispone de otros modelos comparables con resultados en el dataset pets dentro de la informacion proporcionada. Las 20 ejecuciones de la serie comparten arquitectura y receta y solo difieren en la semilla; el resto de comparativas se consideran no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del dataset Oxford-IIIT Pet y de ImageNet-1k; las clases estan limitadas a 37 razas de perro y gato, sin categorias fuera de ese dominio.
- Riesgo de alucinacion irrelevante en sentido generativo, pero el clasificador puede asignar una de las 37 clases con alta confianza a imagenes que no sean de mascotas.
- Limitaciones de contexto o idioma: no aplica texto; no hay informacion sobre robustez frente a dominios de imagen distintos de las fotos de mascotas (iluminacion, resolucion, fondo).
- Restricciones de licencia: Apache 2.0 permite uso comercial, siempre que se respeten las obligaciones de atribucion y se incluya el aviso de licencia.
- Caveats para produccion: es una ejecucion aislada de un estudio de multiplicidad predictiva, sin seleccion de modelo (se publica la epoca 10), con un entrenamiento de 1,2 minutos y metricas no verificadas (`verified: false`). No se garantiza la reproducibilidad bit a bit fuera del mismo modelo de GPU y stack de software exacto; el autor solo lo asegura en esa configuracion. El rendimiento real en datos de produccion puede diferir del 92,40 % reportado en test.
- La model card no indica requisitos de licencia del dataset `timm/oxford-iiit-pet`; conviene verificarlos antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_19-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` del repositorio (https://huggingface.co/finetunes/resnet50-seed_19-pets/tree/main/training)
