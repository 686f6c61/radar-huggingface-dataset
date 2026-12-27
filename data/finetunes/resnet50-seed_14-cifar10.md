# finetunes/resnet50-seed_14-cifar10

## Resumen

`resnet50-seed_14-cifar10` es un modelo de clasificacion de imagenes basado en ResNet-50, desarrollado por el usuario `finetunes` mediante un ajuste fino completo (full fine-tune) de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases). Se trata de una de las 20 ejecuciones (semillas 0-19) generadas con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity).

El modelo resuelve la tarea de clasificacion de imagenes de 32x32 pixeles reescaladas a 224 px de entrada, alcanzando una precision del 96,73 % y un macro F1 del 96,73 % en el split de test. Su relevancia es principalmente metodologica: al mantener constantes todos los factores salvo la semilla, permite analizar la variabilidad de las predicciones entre modelos equivalentes, un aspecto clave en estudios de reproducibilidad e incertidumbre.

El repositorio incluye los logits de evaluacion (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`, en float16) para todos los ejemplos de test, lo que facilita estudios posteriores de calibracion, ensembles y analisis de decisiones en frontera. Con 23,58 millones de parametros y un tamano de repositorio de 0,1 GB, el modelo cabe en cualquier GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.581.642 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estandar (CNN con conexiones residuales) partiendo del backbone preentrenado `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. Se realizo un ajuste fino completo con una nueva cabeza de clasificacion de 10 clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, mientras que en evaluacion se redimensiona a 256 y se aplica un recorte central.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluo en `test`. Se emplearon 3 epocas, batch de 64, optimizador AdamW con learning rate 0,0003, weight decay 0,05 (excluido en sesgos y capas de normalizacion), warmup del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

Para garantizar la reproducibilidad se fijo la semilla de ajuste fino en 14 (inicializacion de la cabeza, aumento de datos, dropout y orden de datos), se activaron algoritmos deterministas y se documentaron las versiones exactas de las dependencias (`transformers` 5.27.1, `torch` 2.16.0, `accelerate` 1.16.0, `datasets` 5.2.0, entre otras). La igualdad bit a bit solo se espera en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Salida de logits y embeddings de la ultima capa lineal para todos los ejemplos de test, incluidos en el repositorio.
- Soporte para estudios de multiplicidad predictiva y ensembles gracias a las 20 semillas disponibles.
- No dispone de soporte de tool calling, agentes, vision generativa, audio ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de generacion de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: dado que existen 20 ejecuciones identicas salvo por la semilla, este modelo se usa junto a las otras 19 para medir cuantos ejemplos de test cambian de prediccion entre modelos equivalentes, cuantificando la incertidumbre epistemica del ajuste fino.
- Analisis de calibracion y confianza: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten calcular temperaturas de calibracion, curvas de fiabilidad y metricas de confianza sin necesidad de reejecutar la inferencia.
- Ensembles por semilla: combinando los logits de las 20 ejecuciones se puede construir un ensemble de bajo coste (23,58 M de parametros por miembro) y comprobar su ganancia frente a un unico modelo.
- Prototipado rapido de clasificadores de 10 clases: el modelo sirve como punto de partida para experimentos academicos o didacticos de clasificacion de imagenes de baja resolucion, con entrenamiento de solo 3,5 minutos y requisitos de hardware muy bajos.
- Evaluacion de tecnicas de interpretabilidad (Grad-CAM, oclusion): al ser una ResNet-50 clasica, permite aplicar metodos de atribucion de caracteristicas sobre las embeddings y los mapas de activacion de la ultima capa convolucional.
- Validacion de pipelines de despliegue: por su tamano reducido y su formato safetensors compatible con `transformers`, se usa como modelo de control para verificar pipelines de inferencia, CI/CD y monitorizacion de modelos en entornos de pruebas.
- Docencia y reproduccion de experimentos: el repositorio incluye el codigo de entrenamiento completo, un fichero `uv.lock` y las versiones exactas de las dependencias, lo que facilita replicar el entrenamiento y comparar resultados en distintas GPUs.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model-index de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9673 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9673 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB para los pesos en float32 (23,58 M de parametros) mas el buffer de activaciones; en la practica, menos de 1 GB para lotes pequenos a 224 px.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el autor utilizo una NVIDIA GeForce RTX 5070 Ti para el entrenamiento (3,5 minutos).
- Cabe en GPU de consumo: si, en practicamente cualquier RTX, GTX o acelerador integrado compatible con PyTorch, y tambien en CPU con latencias razonables para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), TorchScript/ONNX (via exportacion estandar de `transformers`, no documentada por el autor), vLLM no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_14-cifar10` | 23,58 M | Imagen 224 px | Accuracy 0,9673 (no verificado) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` | 25,56 M aprox. (no disponible exactamente) | Imagen 224 px | no disponible (preentrenado en ImageNet, no en CIFAR-10) | Apache 2.0 | Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables documentados en la informacion proporcionada; las 20 ejecuciones con distintas semillas del mismo autor son las alternativas mas directas, diferenciandose unicamente por la semilla de ajuste fino.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en las 10 clases de CIFAR-10; no reconoce clases fuera de ese conjunto y no debe usarse como clasificador general de imagenes.
- Las imagenes de CIFAR-10 son de 32x32 px reescaladas a 224 px; el rendimiento puede degradarse en imagenes naturales de alta resolucion o con dominios distintos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero el modelo siempre asigna una de las 10 clases con una puntuacion de confianza que puede ser alta incluso en entradas fuera de distribucion.
- Sesgos conocidos: CIFAR-10 contiene clases y escenas sesgadas hacia ciertos contextos y objetos; no se documenta un analisis de sesgo en la model card.
- No hay seleccion de modelo: se publica el modelo tras la ultima epoca de entrenamiento, sin validacion intermedia, por lo que no se garantiza que sea el mejor checkpoint.
- La reproducibilidad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y pila de software; otras configuraciones pueden producir diferencias numericas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y redistribucion; no se documentan restricciones adicionales.
- El modelo no ha sido evaluado para uso en produccion ni verificado por terceros (las metricas de la model-index figuran como no verificadas).
- No se documenta cuantizacion ni versiones ONNX/TorchScript; el despliegue se limita al formato safetensors y al pipeline de `transformers` salvo exportacion manual.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_14-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
