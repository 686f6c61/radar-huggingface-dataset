# finetunes/cnn_from_scratch_mnist-seed_0

## Resumen

`finetunes/cnn_from_scratch_mnist-seed_0` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST para clasificacion de digitos manuscritos (28x28 en escala de grises, 10 clases). Lo desarrolla el usuario `finetunes` como parte de una serie de cinco ejecuciones identicas (semillas 0 a 4) cuyo unico proposito es estudiar la variabilidad entre semillas en el entrenamiento.

El modelo tiene 1.199.882 parametros y alcanza una precision de 0.9917 en el conjunto de test de MNIST (10.000 imagenes), un resultado declarado por el autor y no verificado de forma independiente. Su interes no reside en el rendimiento —el problema esta practicamente saturado desde hace anos— sino en su caracter reproducible: se documentan semilla global, commit del repositorio, versiones exactas de todas las dependencias y hardware empleado.

Es relevante ahora como pieza de referencia metodologica: un ejemplo minimo, auditable y con licencia MIT para estudiar varianza entre semillas, depuracion determinista y trazabilidad de experimentos en vision por computador, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica de dos capas convolucionales (32 y 64 canales), seguidas de max pooling, una capa totalmente conectada de 128 unidades y una capa de salida de 10 clases. Se aplica dropout con tasas de 0.25 y 0.5. El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0.001 y planificador StepLR con gamma 0.7.

El dataset empleado es `ylecun/mnist` en la revision `77f3279092a1c1579b2250db8eafed0ad422088c`. No se menciona uso de aumento de datos, regularizacion adicional ni tecnicas de ajuste fino por preferencias, algo esperable en un experimento de este tipo. La innovacion tecnica del repositorio no esta en la arquitectura sino en la reproducibilidad: se fija la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) y se habilitan algoritmos deterministas. La igualdad bit a bit solo se garantiza sobre la misma GPU (NVIDIA GeForce RTX 5070 Ti) y la misma pila de software (CUDA 13.2, cuDNN 92801, Python 3.13.18, PyTorch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0).

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9).
- Entrada esperada: tensores de forma `(batch, 1, 28, 28)` en coma flotante, escalados a [0, 1] y normalizados con media 0.1307 y desviacion tipica 0.3081.
- Inferencia en PyTorch mediante la clase `MnistCNN` y el metodo `from_pretrained`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general fuera de MNIST.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingue ni tiene modo de razonamiento.
- No incluye capacidades de audio, video ni deteccion de objetos.

## Casos de uso

- Estudio de variabilidad entre semillas: las cinco ejecuciones (semillas 0 a 4) permiten cuantificar la dispersion de la precision de test atribuible unicamente al azar de inicializacion y orden de datos, util para disenar protocolos de evaluacion mas robustos.
- Docencia de aprendizaje profundo: modelo de 1,2 millones de parametros que se entrena en minutos en una GPU de consumo y sirve como ejemplo completo de CNN con codigo y configuracion versionados.
- Pruebas de reproducibilidad en CI: al fijar semilla, commit y versiones de dependencias, el repositorio puede usarse como caso de prueba para verificar que un entorno de entrenamiento produce resultados deterministas.
- Validacion de pipelines de datos: MNIST es un benchmark conocido con etiquetas limpias, por lo que el modelo sirve para comprobar que una tuberia de carga, normalizacion y evaluacion funciona correctamente antes de pasar a datasets propios.
- Prototipado de clasificadores de formularios: como linea base rapida para digitalizacion de digitos manuscritos en formularios escaneados, siempre que las imagenes se preprocesen a 28x28 en escala de grises.
- Referencia para comparar tecnicas de regularizacion: su configuracion de dropout y planificador de tasa de aprendizaje permite medir el efecto de cambios concretos sobre un problema controlado.
- Integracion como componente de ejemplo en tutoriales de despliegue: exportacion a TorchScript o ONNX y servido con una API minima para ensenar el ciclo completo de un modelo de vision.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| MNIST (`ylecun/mnist`) | test (10.000 imagenes) | accuracy | 0.9917 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (1,2 millones de parametros, aproximadamente 4,8 MB en fp32 mas activaciones y overhead del runtime); cabe holgadamente en cualquier GPU.
- GPU recomendadas: innecesarias; el modelo se ejecuta en CPU en milisegundos por lote. El entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y tambien en GPU integradas o en CPU.
- Opciones de despliegue: PyTorch nativo (libreria declarada en el Hub); no se documentan exportaciones a ONNX, TorchScript ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo (10 epocas, lotes de 128) es de minutos en la GPU citada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia contextual, el propio autor publica otras cuatro ejecuciones identicas con semillas 1 a 4 en el mismo espacio de nombres, que difieren unicamente en la semilla aleatoria.

| Modelo | Parametros | Contexto | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_0 | 1.199.882 | no aplica | 0.9917 (test) | MIT | Hugging Face |
| Ejecuciones seed 1-4 del mismo autor | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo clasifica digitos manuscritos en imagenes de 28x28 en escala de grises; no generaliza a otros tipos de imagen ni a digitos con estilos muy alejados de MNIST.
- Precision declarada por el autor y marcada como no verificada en el `model-index`; no hay evaluacion independiente.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea en entradas fuera de distribucion, que el modelo etiquetara como uno de los diez digitos sin indicar incertidumbre.
- No se documenta calibracion de probabilidades ni umbrales de confianza.
- La reproducibilidad bit a bit solo esta garantizada en el mismo hardware (RTX 5070 Ti) y la misma pila de software; en otras GPU o versiones los resultados pueden variar ligeramente.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El repositorio no incluye informacion sobre sesgos demograficos ni sobre la composicion de MNIST mas alla de la referencia al dataset.
- No es adecuado como componente de produccion para reconocimiento de digitos en documentos reales sin reentrenamiento o ajuste previo.
- El modelo se sirve con codigo externo (`model.py` en `training/models/cnn_from_scratch_mnist/`), por lo que es necesario revisar y confiar en ese codigo para cargarlo con `from_pretrained`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_0
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Repositorio de entrenamiento citado en la model card: carpeta `training/` dentro del repositorio del modelo
- Commit de referencia: `a7533786e6d7128db66f1996710a268653e24c07`
- Revision del dataset: `77f3279092a1c1579b2250db8eafed0ad422088c`
