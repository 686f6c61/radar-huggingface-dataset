# finetunes/cnn_from_scratch_mnist-seed_17

## Resumen

`cnn_from_scratch_mnist-seed_17` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST, publicada por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones identicas (semillas 0 a 19) que difieren unicamente en la semilla aleatoria, con el objetivo de estudiar la variabilidad entre semillas en el entrenamiento.

El modelo resuelve la tarea de clasificacion de imagenes de digitos manuscritos (10 clases, imagenes de 28x28 en escala de grises) y alcanza una precision del 99,20 % en el conjunto de test de MNIST. Con 1.199.882 parametros, es un modelo de proposito didactico y de investigacion sobre reproducibilidad, no un modelo de produccion.

Su relevancia radica en la trazabilidad: la model card documenta la semilla global, el commit del repositorio, las versiones exactas de las dependencias y el hardware empleado, ademas de publicar los logits y las embeddings de la capa final sobre el test. Esto lo convierte en una referencia util para experimentos de reproducibilidad, analisis de varianza entre semillas y tecnicas de comparacion de modelos (ensembles, calibracion, analisis de representaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica entrenada desde cero: dos capas convolucionales (32 y 64 canales), una capa de max pooling, una capa totalmente conectada de 128 unidades y una capa de salida de 10 clases, con dropout de 0,25 y 0,5 respectivamente. La entrada son imagenes de 28x28 en un canal, escaladas a [0, 1] y normalizadas con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y planificador StepLR con gamma 0,7. El conjunto de datos es `ylecun/mnist` (commit `77f3279092a1c1579b2250db8eafed0ad422088c`). Se habilitaron algoritmos deterministas y la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) fue 17. El modelo se entreno en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, sobre Python 3.13.18 y PyTorch 2.16.0. No se indica el uso de RLHF ni de datos adicionales.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (MNIST, 10 clases).
- Salida de logits por clase, exportados sobre el conjunto de test en `eval_logits.npy`.
- Extraccion de embeddings de la entrada de la capa lineal final, en `eval_embeddings.npy` (float16), para analisis de representaciones.
- Reproducibilidad documentada: semilla, commit, dependencias y hardware registrados.
- No dispone de generacion de texto, razonamiento simbólico, codigo ni capacidades multimodales.
- No soporta tool calling, agentes, modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Estudio de variabilidad entre semillas: junto con las otras 19 ejecuciones de la serie, permite cuantificar la dispersion de la precision en test debida unicamente al muestreo aleatorio.
- Ensembles de CNN pequenas: los logits de las 20 semillas pueden combinarse por media o votacion para medir la ganancia de rendimiento de un ensemble homogeneo.
- Analisis de calibracion: los logits de test permiten comprobar la fiabilidad de las probabilidades (ECE, temperatura) en un modelo de referencia minimo.
- Docencia de aprendizaje profundo: el codigo de entrenamiento completo, el `uv.lock` y las versiones exactas facilitan reproducir la practica en un entorno controlado.
- Validacion de infraestructura determinista: al habilitar algoritmos deterministas, sirve para comprobar que un entorno de GPU produce resultados identicos (a nivel de bits en el mismo hardware y pila software).
- Pruebas de integracion de pipeline de imagen: modelo ligero y rapido para verificar cargas de safetensors, preprocesado (normalizacion con media 0,1307 y std 0,3081) y firmas de inferencia.
- Analisis de representaciones: las embeddings float16 de la capa penultima permiten estudiar la separabilidad de clases con tecnicas como PCA o t-SNE.
- Referencia base en benchmarks de clasificacion de digitos: precision del 99,20 % sobre 10.000 imagenes de test.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | MNIST (`ylecun/mnist`) | test | accuracy | 0,992 (99,20 %) |

El conjunto de test de MNIST contiene 10.000 imagenes. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (aproximadamente 5 MB por los 1,2 M de parametros, mas activaciones de batch pequeno).
- GPU recomendadas: cualquier GPU consumer o integrada con soporte CUDA o incluso CPU. El autor entreno en una NVIDIA GeForce RTX 5070 Ti por homogeneidad de la serie, no por necesidad computacional.
- Cabe holgadamente en GPUs consumer (RTX 3060, RTX 4090, entre otras) y en CPU.
- Opciones de despliegue: PyTorch nativo (cargando `MnistCNN.from_pretrained`), exportacion a TorchScript u ONNX recomendable para servidores; no consta soporte de llama.cpp, Ollama, vLLM ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada. Por el tamano (1,2 M de parametros) se espera una latencia de milisegundos por lote pequeno en GPU, pero no hay medida publicada.
- Hardware de entrenamiento documentado: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, 10 epocas, batch 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision test MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_17 | 1.199.882 | imagen 1x28x28 | 0,992 | MIT | Hugging Face |
| Otras semillas de la serie (0-19) | 1.199.882 | imagen 1x28x28 | no disponible en esta ficha | MIT | Hugging Face (repositorio hermano de la serie) |
| Alternativas de clasificacion MNIST (MLP, LeNet u otras CNN) | no disponible | imagen 1x28x28 | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion directa y documentada es con las otras 19 ejecuciones de la misma serie, que comparten arquitectura, datos y hiperparametros y difieren solo en la semilla.

## Limitaciones y advertencias

- Modelo especifico de MNIST: clasifica digitos manuscritos de 28x28 en escala de grises; no es transferible a otras tareas de vision sin reentrenamiento.
- Sesgos conocidos: no se han documentado sesgos especificos, aunque el dataset MNIST presenta una distribucion de escritura particular (dificil de generalizar a otros dominios de digitos).
- Riesgo de alucinacion: no aplica en el sentido linguistico; el riesgo relevante es de clasificacion erronea en imagenes de test, con una tasa de error aproximada del 0,8 %.
- Limitaciones de idioma: no tiene capacidades linguisticas.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion y inclusion del aviso de copyright.
- Reproducibilidad: la igualdad bit a bit solo se garantiza en la misma GPU y pila software (PyTorch 2.16.0, CUDA 13.2, cuDNN 92801); en otro hardware puede variar.
- Modelo pensado para investigacion de reproducibilidad y experimentos de semilla, no para despliegue en produccion de reconocimiento de digitos.
- Metrica declarada como no verificada (`verified: false`) en el model-index.
- No se incluye informacion de cuantizacion ni de despliegue en formatos de runtime de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_17
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Repositorio de codigo de entrenamiento: `training/` dentro del repositorio del modelo
