# finetunes/resnet50-seed_0-cifar10

## Resumen

`finetunes/resnet50-seed_0-cifar10` es un modelo de clasificacion de imagenes basado en ResNet-50, obtenido mediante ajuste fino completo del backbone `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de la multiplicidad predictiva: comparar como pequenas variaciones de inicializacion y orden de datos producen modelos con comportamiento distinto ante las mismas entradas.

El modelo tiene 23.581.642 parametros, se distribuye en formato safetensors compatible con la libreria `transformers` y ocupa aproximadamente 0.1 GB en el repositorio. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto reproducible para investigacion sobre variabilidad entre modelos y calibracion de incertidumbre en vision por computador. El autor incluye los logits de evaluacion completos (`eval_logits.npy`) para cada ejemplo del split de test, lo que facilita analisis posteriores sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional con conexiones residuales) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-50, una CNN de 50 capas con bloques residuales y cuello de botella, ampliamente utilizada como backbone en vision por computador. El modelo parte de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y se somete a un ajuste fino completo con una nueva cabeza de clasificacion de 10 clases.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluo sobre `test`. Las imagenes se redimensionan a 224 px; durante el entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal, y en evaluacion se redimensiona a 256 px con recorte central. Se entrenaron 3 epocas con tamano de lote 64, optimizador AdamW con tasa de aprendizaje 0.0003, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast en bf16. No se realizo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 3.5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se habilitaron algoritmos deterministas, esperandose igualdad bit a bit solo en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 10 clases (las clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Integracion con el ecosistema Hugging Face y endpoints compatibles.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No dispone de tool calling ni de capacidades de agentes.
- No es un modelo multilingue ni tiene capacidades de lenguaje natural.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo forma parte de una serie de cinco semillas que permiten analizar la dispersion de predicciones y logits entre modelos entrenados con los mismos datos e hiperparametros, usando `eval_logits.npy` para comparar directamente sin reejecutar inferencia.
- Investigacion sobre calibracion e incertidumbre: al disponer de logits completos por ejemplo de test, se pueden calcular metricas como entropia predictiva, margenes o conformal prediction sobre un modelo de referencia reproducible.
- Linea base para experimentos de vision: sirve como punto de partida para comparar tecnicas de aumento de datos, regularizacion o ajuste fino parcial frente a un ajuste completo documentado con hiperparametros exactos.
- Docencia y formacion: el repositorio incluye el codigo de entrenamiento completo, configuracion y `uv.lock`, lo que permite reproducir el flujo completo en un entorno controlado y en pocos minutos.
- Validacion de pipelines de evaluacion: los resultados declarados (accuracy 0.9685 y macro F1 0.9685 en test) permiten comprobar que una implementacion de evaluacion reproduce las cifras del autor.
- Prototipado rapido de clasificadores de 10 clases: para tareas con un esquema de clases similar a CIFAR-10, el modelo puede servir como punto de partida antes de reentrenar con datos propios.
- Benchmarking de infraestructura de inferencia: su tamano reducido (0.1 GB) lo hace adecuado para medir latencia y throughput en GPUs de consumo o entornos embebidos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `uoft-cs/cifar10` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9685 |
| Macro F1 | 0.9685 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para un modelo de 23.6 millones de parametros y entrada de 224x224 px; en fp16 o bf16 el consumo es aun menor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo cabe sobradamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien puede ejecutarse en CPU con latencia aceptable para lotes pequenos.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, servidores de inferencia compatibles con Hugging Face Endpoints, exportacion a ONNX o TorchScript para despliegue en produccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 3 epocas tardo 3.5 minutos en una RTX 5070 Ti, lo que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Accuracy en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_0-cifar10` | 23.581.642 | Imagen 224x224 px | 0.9685 (declarado, no verificado) | apache-2.0 | Hugging Face |
| `microsoft/resnet-50` (modelo base) | ~25.6 M (1000 clases) | Imagen 224x224 px | no disponible | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 1-4) | 23.581.642 | Imagen 224x224 px | no disponible en esta ficha | apache-2.0 | Hugging Face |

No se dispone de datos comparativos con otros modelos ajustados a CIFAR-10 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias sin reentrenamiento.
- No se realizo seleccion de modelo: se publica el estado tras la ultima epoca, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- La reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU y pila de software; en otro hardware pueden aparecer diferencias numericas.
- Al ser un modelo de vision, no tiene capacidades de lenguaje, tool calling ni agentes; no debe emplearse en tareas de texto.
- No se documentan sesgos especificos, pero al entrenarse sobre CIFAR-10 hereda los sesgos y limitaciones de ese conjunto de datos (baja resolucion original de 32x32 px ampliada a 224 px, clases desbalanceadas en algunos splits, etc.).
- La licencia apache-2.0 permite uso comercial, pero el modelo no esta pensado para produccion en dominios distintos al de las clases de CIFAR-10.
- No se dispone de informacion sobre cuantizacion ni sobre rendimiento en entornos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_0-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face
