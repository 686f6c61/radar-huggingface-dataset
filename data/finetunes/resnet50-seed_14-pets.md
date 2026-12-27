# finetunes/resnet50-seed_14-pets

## Resumen

`resnet50-seed_14-pets` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste fino, concebidas para estudiar multiplicidad predictiva.

El modelo es una CNN ResNet-50 clasica de 23,6 millones de parametros con una nueva cabeza de clasificacion lineal de 37 salidas, entrenada durante 10 epocas a 224 px. Su interes no esta en el rendimiento bruto (0,9253 de accuracy en test), sino en su trazabilidad: el repositorio incluye los logits del conjunto de test, los embeddings de la penultima capa, el codigo de entrenamiento, las versiones exactas de las dependencias y el commit del repositorio, lo que permite reproducir la ejecucion bit a bit en el mismo hardware y pila de software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 224x224 px; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan recetas de cuantizacion) |
| Idiomas soportados | no disponible (no aplica: tarea de clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien incluye `eval_logits.npy` y `eval_embeddings.npy` en float16) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar heredada de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`), sustituyendo la cabeza original por una nueva capa lineal de 37 clases. El ajuste fino es completo (todos los parametros), no un solo head. La entrada es de 224 px con data augmentation de `RandomResizedCrop` con escala entre 0,5 y 1,0 mas flip horizontal, y en evaluacion se redimensiona a 256 y se aplica recorte central.

El entrenamiento usa el split `train` de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) y se evalua en `test`: 10 epocas, batch de 32, AdamW con lr 0,0003, weight decay 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente a 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, huggingface-hub 2.8.0, numpy 2.5.5 y scikit-learn 1.10.0. Se activaron algoritmos deterministas; la igualdad bit a bit solo cabe esperar en el mismo modelo de GPU y la misma pila de software. La seed de ajuste fino es 14 y afecta a la inicializacion de la cabeza, el augmentation, el dropout y el orden de los datos.

## Capacidades

- Clasificacion de imagenes de mascotas en 37 clases (razas de perro y gato) a 224x224 px.
- Extraccion de embeddings: la salida de la capa lineal final esta disponible en `eval_embeddings.npy` (float16), usable como representacion de 2048 dimensiones.
- Inferencia directa con `transformers.pipeline("image-classification")`.
- Exportacion de logits para analisis posterior, incluida la matriz de confusion o tecnicas de calibracion.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- **Estudio de multiplicidad predictiva**: junto a las otras 19 semillas del repositorio, permite medir cuantos ejemplos de test reciben predicciones distintas segun la semilla y si esos cambios afectan a la exactitud, usando `eval_logits.npy` y `eval_embeddings.npy`.
- **Baseline de clasificacion de razas de mascotas**: punto de partida para un sistema de etiquetado en una aplicacion veterinaria o de adopciones, con un rendimiento de referencia de 0,9253 de accuracy en test.
- **Destilacion o transferencia a dominios relacionados**: los embeddings de la penultima capa sirven para entrenar clasificadores lineales o k-NN sobre conjuntos mas pequeños de razas o de imagenes de mascotas de usuario.
- **Validacion de pipelines de entrenamiento reproducibles**: el repositorio documenta commits, versiones exactas y hardware, por lo que se puede usar como test de humo para verificar que un entorno de entrenamiento produce resultados equivalentes.
- **Aprendizaje activo y deteccion de incertidumbre**: los logits exportados permiten calibrar umbrales de confianza y seleccionar ejemplos ambiguos para reetiquetar.
- **Demo de bajo coste y pensada para un ednpoint**: con 0,1 GB de tamano de repositorio y una clasificacion en milisegundos en GPU o decenas de milisegundos en CPU, es adecuado para una API sencilla de clasificacion.
- **Material docente sobre generalizacion y semillas**: sirve para explicar como variaciones de inicializacion y orden de datos afectan a un modelo concreto sin cambiar la arquitectura.

## Benchmarks y rendimiento

| Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| `timm/oxford-iiit-pet` | test | Accuracy | 0,9253 | No |
| `timm/oxford-iiit-pet` | test | Macro F1 | 0,9251 | No |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con pesos en fp32, unos 95 MB de pesos (23,6 M de parametros); con fp16/bf16, unos 47 MB. Sumando activaciones de 224x224 con batch moderado, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA moderna; el entrenamiento se realizo en una RTX 5070 Ti en 1,2 minutos, por lo que una RTX 4090, A100 o H100 ejecutan el ajuste en menos de un minuto.
- Cabe en GPU consumer: si, desde una GTX 1650 o similar; tambien puede ejecutarse en CPU para inferencia de bajo volumen.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), servidores basados en Transformers (TGI no aplica a este tipo de tarea, pero se puede servir con FastAPI + `transformers`), exportacion a ONNX o TorchScript, y ejecucion en `timm` cargando los pesos.
- Latencia y throughput estimados: no disponibles en la model card; por el tamano de la arquitectura, la latencia por imagen en GPU es del orden de milisegundos y en CPU de decenas de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet50-seed_14-pets | 23,6 M | 224x224 px | no aplica | 0,9253 accuracy / 0,9251 macro F1 | Apache 2.0 | Hugging Face (`finetunes/resnet50-seed_14-pets`) |
| microsoft/resnet-50 | 25,6 M (1000 clases) | 224x224 px | no aplica | no disponible (sin fine-tuning en pets) | Apache 2.0 | Hugging Face |
| Otras semillas de `finetunes` (0-19) | 23,6 M | 224x224 px | no aplica | no disponible en la informacion proporcionada para cada semilla | Apache 2.0 | Hugging Face |

No se han documentado comparaciones frente a ViT, ConvNeXt o Swin en la model card. La comparativa principal es con la ResNet-50 original, que no esta ajustada a las 37 clases de mascotas y no aplica directamente.

## Limitaciones y advertencias

- Solo clasifica las 37 clases de `timm/oxford-iiit-pet`; cualquier otra imagen recibira una etiqueta de esas 37 razas, sin opcion de "desconocido".
- Sesgo de dominio: entrenado solo con imagenes de mascotas de Oxford-IIIT Pet, con composiciones y resoluciones propias; la accuracy en fotos de usuarios o de otras fuentes puede ser menor.
- Riesgo de alucinacion en el sentido de falsos positivos: no hay mecanismo de rechazo, por lo que una imagen que no sea de mascota sera asignada igualmente a una raza.
- El resultado de test proviene de un unico particionado y de una ejecucion; no hay seleccion de modelo y se publica el estado tras la ultima epoca.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software, segun indica el autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del dataset `timm/oxford-iiit-pet` si se redistribuyen imagenes o derivados.
- No soporta texto, idiomas, deteccion de objetos ni segmentacion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_14-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio de Hugging Face.
