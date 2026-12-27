# finetunes/resnet50-seed_17-cifar10

## Resumen

resnet50-seed_17-cifar10 es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-50 de Microsoft, afinado por el usuario finetunes sobre el conjunto de datos CIFAR-10 (10 clases). El problema que aborda es la clasificacion de imagenes de baja resolucion (32x32 pixeles originales, reescaladas a 224 pixeles para el modelo) en las diez categorias de CIFAR-10, sirviendo como pieza reutilizable para tareas de vision por computador de proposito general.

Su relevancia actual es metodologica: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que varian unicamente en la semilla de afinado. Este diseno permite estudiar la multiplicidad predictiva, es decir, la variabilidad en las predicciones de modelos entrenados con los mismos datos pero distinto estado aleatorio. El repositorio incluye los logits de evaluacion y los embeddings de entrada de la capa final para facilitar ese analisis.

El modelo tiene 23.581.642 parametros, se distribuye en formato safetensors con licencia Apache-2.0 y fue entrenado en 3 epocas sobre una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-50, una red convolucional residual con 50 capas organizadas en bloques con conexiones de atajo y una cabeza de clasificacion lineal de 10 clases entrenada desde cero para CIFAR-10. El modelo parte del checkpoint `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y realiza un afinado completo (full fine-tune) de todos los pesos.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluo sobre el split `test`. Las imagenes se reescalan a 224 pixeles; en entrenamiento se aplican RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal, mientras que en evaluacion se redimensiona a 256 y se recorta al centro. Se usaron 3 epocas con tamano de lote 64, optimizador AdamW con tasa de aprendizaje 0.0003, decaimiento de peso 0.05 (no aplicado a sesgos ni capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 3,5 minutos.

La semilla de afinado es 17, que controla la inicializacion de la cabeza, el aumento de datos, el dropout y el orden de los datos. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo es esperable en el mismo modelo de GPU y pila de software (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1). El repositorio incluye `eval_logits.npy` (logits para cada ejemplo de test en orden de dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para los mismos ejemplos).

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion.
- Inferencia directa mediante `transformers.pipeline("image-classification")`.
- Extraccion de embeddings de la penultima capa, util para analisis de representaciones y multiplicidad predictiva.
- Evaluacion reproducible con logits y embeddings de test precalculados.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues generales.
- No es un modelo de vision-lenguaje: no procesa instrucciones en lenguaje natural ni genera descripciones.

## Casos de uso

- Estudio academico de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas de la serie para cuantificar cuantos ejemplos de test reciben predicciones discrepantes entre ejecuciones validas.
- Pipeline de clasificacion de imagenes de baja resolucion: usar el modelo como clasificador de 10 categorias en entornos donde las imagenes son pequenas o de baja calidad, aprovechando que fue afinado directamente sobre CIFAR-10.
- Linea base reproducible para investigacion: al incluir configuracion, semilla, versiones de dependencias y `uv.lock`, sirve como punto de partida verificable en experimentos de aprendizaje profundo.
- Analisis de robustez e incertidumbre: los logits y embeddings de test permiten calcular metricas de confianza, calibracion y distancia entre representaciones sin volver a ejecutar la inferencia.
- Docencia y formacion: como ejemplo completo de afinado de ResNet-50 en transformers con 3,5 minutos de entrenamiento, adecuado para mostrar el flujo completo de entrenamiento y evaluacion.
- Clasificacion rapida en dispositivos con GPU modesta: con 23,6 millones de parametros y un repositorio de 0,1 GB, el modelo cabe con holgura en GPU de consumo para tareas de clasificacion por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | uoft-cs/cifar10 | test | 0,9641 |
| Macro F1 | uoft-cs/cifar10 | test | 0,9640 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 23,6 millones de parametros en precision completa (aproximadamente 94 MB de pesos) cabe con holgura en cualquier GPU con mas de 1 GB de VRAM.
- GPU de entrenamiento observada en la model card: NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; otros runners (vLLM, llama.cpp, Ollama, TGI) no estan indicados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el tiempo de entrenamiento de 3,5 minutos en la RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Se puede citar como referencia directa el modelo base `microsoft/resnet-50`, del que este es un afinado completo, pero no se han facilitado sus metricas en CIFAR-10 para realizar una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Accuracy CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_17-cifar10 | 23.581.642 | no disponible | 0,9641 | apache-2.0 | Hugging Face |
| microsoft/resnet-50 (base) | no disponible en la busqueda | no disponible | no disponible | no disponible | Hugging Face |
| Otras semillas de la serie (0-19) | mismas que este modelo | no disponible | no disponible en la busqueda | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de clasificacion restringido a 10 clases de CIFAR-10; no puede clasificar categorias fuera de ese conjunto ni generar texto.
- Riesgo de alucinacion no aplicable en su sentido habitual, pero si existe riesgo de predicciones erroneas con alta confianza en imagenes fuera de distribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; no se han documentado analisis de sesgo sobre CIFAR-10.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; las entradas son imagenes de 224x224 reescaladas desde las 32x32 originales de CIFAR-10, lo que puede degradar el rendimiento en imagenes de resolucion o dominio distinto.
- Reproducibilidad condicionada: la igualdad bit a bit solo es esperable en la misma GPU (RTX 5070 Ti) y pila de software indicadas.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- Modelo experimental orientado al estudio de multiplicidad predictiva; no se ha realizado seleccion de modelo por validacion, por lo que no es un checkpoint optimizado para maximizar rendimiento en produccion.
- Descargas y likes en el Hub: 0 al momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_17-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
