# finetunes/cnn_from_scratch_mnist-seed_4

## Resumen

`cnn_from_scratch_mnist-seed_4` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST por el usuario `finetunes`. Forma parte de una serie de cinco ejecuciones identicas (semillas 0 a 4) que solo difieren en la semilla aleatoria, disenadas para estudiar la variabilidad entre semillas en el entrenamiento. El modelo realiza clasificacion de imagenes de digitos manuscritos (0-9) de 28x28 pixeles en escala de grises.

Con 1.199.882 parametros, se trata de un modelo de proposito educativo y de investigacion sobre reproducibilidad, no de un modelo de produccion. Su relevancia radica en que documenta de forma exhaustiva el stack de software, hardware y commits para permitir la replicacion exacta del entrenamiento, y reporta una precision de 0.9921 en el conjunto de test de MNIST (10.000 imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada fija 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial con dos capas convolucionales (32 y 64 canales), seguida de max pooling, una capa totalmente conectada de 128 unidades y una capa de salida de 10 clases. Se aplica dropout con tasas de 0.25 y 0.5. La entrada esperada es un tensor de forma `(batch, 1, 28, 28)` con valores en [0, 1] normalizados con media 0.1307 y desviacion tipica 0.3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0.001 y un scheduler StepLR con gamma 0.7. El conjunto de datos es `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. Se habilitaron algoritmos deterministas y se fijo la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) a 4. El hardware empleado fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y Linux. La igualdad bit a bit solo se garantiza en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (0-9) en formato 28x28 en escala de grises.
- Salida de 10 clases correspondientes a los digitos.
- Inferencia determinista bajo el mismo entorno de software y hardware.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni otras modalidades.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo sirve como una de las cinco ejecuciones (semillas 0-4) para medir cuanto varia la precision final unicamente por el cambio de semilla aleatoria, un analisis habitual en investigacion sobre reproducibilidad.
- Docencia de aprendizaje profundo: por su tamano reducido (1,2 M de parametros) y su entrenamiento desde cero en 10 epocas, es adecuado para ilustrar el flujo completo de una CNN en PyTorch sin necesidad de recursos elevados.
- Validacion de pipelines de entrenamiento reproducibles: los metadatos de versiones de paquetes, commit del dataset y hardware permiten comprobar que un pipeline propio reproduce los resultados reportados.
- Clasificacion de digitos en prototipos educativos: puede emplearse en demos de reconocimiento de digitos manuscritos con imagenes 28x28 normalizadas segun la media y desviacion indicadas.
- Benchmark base para comparar tecnicas de regularizacion: al conocerse exactamente la configuracion (dropout 0.25/0.5, Adam lr 0.001, StepLR gamma 0.7), sirve como linea base al evaluar cambios en arquitectura o hiperparametros.
- Pruebas de integracion de safetensors y PyTorch: util para verificar la carga de pesos en formato safetensors mediante `MnistCNN.from_pretrained` en entornos de CI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | MNIST (ylecun/mnist) | test | accuracy | 0.9921 |

La precision se evaluo sobre las 10.000 imagenes de test de MNIST. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (1,2 M de parametros en float32 equivalen a unos 4,8 MB de pesos, mas activaciones minimas para lotes pequenos).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento original uso una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU de consumo, incluidas integradas y modelos antiguos, y tambien en CPU.
- Opciones de despliegue: PyTorch nativo mediante la clase `MnistCNN` del repositorio de entrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_4 | 1.199.882 | no aplica (entrada 28x28) | 0.9921 (test) | MIT | Hugging Face |
| cnn_from_scratch_mnist-seed_0 a seed_3 | no disponible | no aplica | no disponible | MIT | Misma serie del autor |
| Otras CNN para MNIST | no disponible | no aplica | no disponible | no disponible | no disponible |

La unica comparativa directa documentada es con las otras cuatro ejecuciones de la misma serie (semillas 0 a 3), cuyos resultados individuales no se incluyen en la informacion disponible. No se dispone de datos de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo solo clasifica digitos manuscritos y no se documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir clasificaciones erroneas en imagenes fuera de distribucion (digitos mal escritos, ruido, otras resoluciones).
- Limitaciones de contexto o idioma: la entrada debe ser exactamente 28x28 en escala de grises y normalizada con media 0.1307 y desviacion 0.3081; no procesa imagenes de mayor resolucion ni color sin preprocesado.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion y sin garantia.
- Caveats para produccion: es un modelo de investigacion sobre reproducibilidad, con 0 descargas y 0 likes en el momento de la consulta; la igualdad bit a bit solo se garantiza en el mismo hardware (RTX 5070 Ti) y stack de software documentado; la precision de 0.9921 no esta verificada por el Hub.
- El modelo depende de codigo externo (`model.py` en `training/models/cnn_from_scratch_mnist/`) para la carga mediante `MnistCNN.from_pretrained`, por lo que no es autocontenido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_4
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Commit del dataset: `77f3279092a1c1579b2250db8eafed0ad422088c`
- Commit del repositorio de entrenamiento: `a7533786e6d7128db66f1996710a268653e24c07`
