# finetunes/resnet18_scratch-seed_8-pets

## Resumen
`resnet18_scratch-seed_8-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 publicado por el usuario `finetunes` en Hugging Face. Se trata de un ajuste fino sobre el dataset Oxford-IIIT Pet (37 clases de razas de perro y gato) entrenado desde cero, sin pesos preentrenados, y forma parte de un conjunto de 20 ejecuciones identicas en arquitectura, datos e hiperparametros que solo difieren en la semilla de entrenamiento (de 0 a 19).

El modelo esta disenado para estudiar la multiplicidad predictiva, es decir, la variabilidad de las predicciones entre modelos inicializados y entrenados de forma estocastica de manera distinta. Por ello incluye artefactos auxiliares como los logits y los embeddings de la capa lineal final para cada ejemplo del conjunto de test, lo que facilita comparaciones entre las 20 semillas.

Con 11.205.093 parametros y una entrada de 128 px, el modelo es ligero y funciona en cualquier GPU de consumo, siendo util para investigacion sobre robustez y reproducibilidad mas que para despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, configuracion de `microsoft/resnet-18`, entrenada desde cero) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura es una ResNet-18 estandar, correspondiente a la configuracion de `microsoft/resnet-18` fijada en el commit `65a5785d` y utilizada solo como definicion de capas, sin cargar pesos preentrenados. El entrenamiento se realizo sobre `timm/oxford-iiit-pet` (commit `089695c8`), usando el split `train` para entrenar y `test` para evaluar. La entrada es de 128 px; durante entrenamiento se aplican RandomResizedCrop con escala [0.35, 1.0] y horizontal flip, y durante evaluacion resize a 146 px seguido de center crop.

Los hiperparametros son 60 epocas, batch de 64, optimizador AdamW con learning rate 0.001 y weight decay 0.05 (no aplicado a sesgos ni a normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. El entrenamiento completo tardo 2.4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un objetivo central: se utiliza la semilla 8 para inicializacion de pesos, aumentos de datos, dropout y orden de datos, con algoritmos deterministas habilitados. El codigo completo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio. Se incluyen ademas `eval_logits.npy` (logits por ejemplo de test) y `eval_embeddings.npy` en float16 (entrada a la capa lineal final) para los mismos ejemplos.

## Capacidades
- Clasificacion de imagenes en 37 clases del dataset Oxford-IIIT Pet.
- Salida de logits y probabilidades por clase, apta para analisis de incertidumbre y calibracion.
- Extraccion de embeddings de la capa previa a la residual final, util para estudiar representaciones.
- Entrenamiento desde cero sin conocimiento previo: util como linea base controlada.
- Integracion directa con el pipeline `image-classification` de transformers.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso
- Estudio de multiplicidad predictiva: las 20 semillas (0-19) permiten medir cuantos ejemplos de test reciben predicciones distintas y construir el conjunto de soluciones predicivamente posibles.
- Analisis de incertidumbre bayesiana aproximada: combinando logits de varias semillas se puede estimar la varianza de la prediccion por ejemplo.
- Linea base en experimentos de ajuste fino: sirve como referencia controlada de entrenamiento desde cero frente a pesos preentrenados sobre ImageNet.
- Ensayos de reproducibilidad: valida que el pipeline determinista reproduce exactamente los resultados en la misma GPU y stack de software.
- Docencia y prototipado en vision: modelo pequeno que se entrena en minutos y cabe en cualquier GPU, adecuado para demostrar el flujo completo de transformers para clasificacion.
- Estudio de representaciones: los embeddings float16 exportados permiten analisis de vecinos cercanos, clustering y separabilidad de clases sin reejecutar inferencia.
- Pruebas de interpretabilidad: con acceso a los logits y embeddings de test se pueden aplicar metodos post-hoc (grad-CAM, analisis de atributos) sobre una red simple y de baja latencia.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card para el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor | Verificado |
|---|---|---|
| Accuracy | 0.6168 | No |
| Macro F1 | 0.6176 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible, ni comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: en regimen habitual, un modelo CNN de 11 M de parametros requiere menos de 1-2 GB de memoria adicional; el dato exacto no esta disponible en la informacion.
- GPU recomendadas para entrenamiento: el autor uso una NVIDIA GeForce RTX 5070 Ti, con 2.4 minutos de entrenamiento; cualquier GPU moderna con soporte bf16 es suficiente.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, etc.) y tambien en CPU para inferencia.
- Opciones de despliegue: pipeline `image-classification` de transformers, exportacion a ONNX o TorchScript si se requiere, y despliegue en entornos con TensorRT para baja latencia. No se dispone de ficheros GGUF ni configuraciones para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano, la inferencia de una imagen es del orden de milisegundos en GPU moderna, aunque no se aportan medidas.

## Comparativa con modelos similares
No se dispone de datos comparativos publicados en la informacion proporcionada. A modo de referencia del propio entorno de `microsoft/resnet-18` y de los modelos entrenados desde cero por el mismo autor, las alternativas relevantes serian las otras 19 semillas (`resnet18_scratch-seed_0-pets` a `seed_19-pets`), con la misma arquitectura, datos y licencia, aunque no se incluyen sus metricas aqui.

| Modelo | Parametros | Contexto/entrada | Accuracy test | Licencia | Disponible |
|---|---|---|---|---|---|
| resnet18_scratch-seed_8-pets | 11,2 M | 128 px | 0.6168 | Apache 2.0 | Si |
| Otras semillas (0-19) | 11,2 M | 128 px | no disponible | Apache 2.0 | Si |
| `microsoft/resnet-18` (preentrenado en ImageNet) | 11,7 M aprox. | 224 px por defecto | no disponible | Apache 2.0 | Si |

## Limitaciones y advertencias
- Accuracy moderada (0.6168 en test) al estar entrenado desde cero en un dataset pequeno y con 60 epocas; no debe usarse como solucion productiva de clasificacion de razas.
- Riesgo de alucinacion: al ser un clasificador, no genera texto libre, pero puede asignar confianza alta a clases incorrectas, especialmente con imagenes fuera de dominio.
- No hay evaluacion de sesgos ni de robustez frente a cambios de distribucion, iluminacion, oclusion u otras condiciones de captura.
- El modelo esta especializado exclusivamente en las 37 clases de Oxford-IIIT Pet; no generaliza a otras tareas.
- La variabilidad entre semillas puede ser considerable en funcion de la inicializacion, y los resultados solo reproducen bit a bit con la misma GPU y stack de software (segun el autor).
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero el uso en produccion no esta recomendado dada la baja precision y la ausencia de validacion adicional.
- No se proporcionan pesos en formatos de cuantizacion ni artefactos para despliegue optimizado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_8-pets
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Repositorio de codigo de entrenamiento: https://huggingface.co/finetunes/resnet18_scratch-seed_8-pets/tree/main/training
