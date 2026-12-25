# ml-intern-internal/mnist-cnn-1min

## Resumen

`ml-intern-internal/mnist-cnn-1min` no es un modelo de lenguaje, sino una red neuronal convolucional (CNN) para clasificacion de digitos manuscritos del conjunto MNIST, entrenada desde cero en aproximadamente un minuto sobre hardware de CPU (2 vCPU). El autor es `ml-intern-internal`, un espacio interno asociado a la herramienta ML Intern de Hugging Face, y el resultado principal reportado es una exactitud de test de 0,9849 (9.849 aciertos sobre 10.000 imagenes del split oficial de test de `ylecun/mnist`).

El interes del artefacto es metodologico: demuestra que una CNN pequena (~93.000 parametros) puede alcanzar casi el 98,5 % de exactitud en MNIST con un presupuesto de entrenamiento de 57 segundos (1.410 pasos, 4 epocas, batch 128, optimizador Adam con lr=1e-3) sin pesos preentrenados y sin aumento de datos. Es relevante como referencia reproducible de linea base para tareas de vision de baja complejidad y como ejemplo de entrenamiento con restriccion temporal estricta.

El repositorio incluye un `train.py` variante para GPU (T4) con una CNN mas grande y exactamente 60 segundos de entrenamiento, que publica sus pesos en este mismo repositorio. Los pesos del resultado de CPU viven solo en memoria del Space companion y no se conservan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: 2 capas convolucionales (16 y 32 canales, kernel 3x3) + 2 max-pool + cabeza fully connected de 128 unidades |
| Parametros totales | ~93.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (los pesos del experimento de CPU no se conservan; el `train.py` de GPU publica pesos en el repo) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica sin mecanismos de atencion ni normalizacion por lotes reportada: dos capas convolucionales de 3x3 con 16 y 32 canales de salida respectivamente, dos capas de max-pooling intercaladas y una cabeza fully connected de 128 unidades que proyecta a las 10 clases de digitos. El modelo se inicializa aleatoriamente (sin pesos preentrenados) con semilla 0.

El entrenamiento se realizo sobre el split de entrenamiento de `ylecun/mnist` durante 57,0 segundos de reloj de pared en 2 vCPU, con 1.410 pasos, 4 epocas, tamano de batch 128 y Adam con tasa de aprendizaje 1e-3. No se aplico aumento de datos. La evaluacion se hizo mediante argmax sobre las 10.000 imagenes del split oficial de test, midiendo exactitud directa. La variante de GPU (T4) usa una CNN mas grande y un presupuesto fijo de 60 segundos, con registro en el Space `GuillaumeSalouHF/mnist-cnn-1min-trackio`.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9).
- Inferencia sobre imagenes de 28x28 pixeles en escala de grises, segun el formato estandar de MNIST.
- Entrenamiento reproducible desde cero en menos de un minuto en CPU.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision general fuera de la clasificacion de digitos.
- No dispone de modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Linea base de referencia en experimentos de vision: sirve para validar pipelines de entrenamiento y evaluacion en MNIST antes de escalar a arquitecturas mayores, ya que su exactitud de 0,9849 esta documentada y es reproducible en menos de un minuto.
- Docencia y formacion en aprendizaje profundo: permite mostrar el ciclo completo de entrenamiento, evaluacion y publicacion de un modelo en una sesion practica de un minuto, sin necesidad de GPU.
- Pruebas de infraestructura de entrenamiento: al tener un presupuesto de tiempo fijo (57 s en CPU, 60 s en T4), es util para medir rendimiento de entornos de ejecucion, colas de trabajos y registro de metricas.
- Prototipado de lectores de digitos: como primer eslabon para tareas de reconocimiento de caracteres manuscritos en formularios o encuestas, antes de sustituirlo por un modelo mayor si la precision no basta.
- Validacion de pipelines de integracion continua: el script `train.py` y el registro en el Space de trackio permiten comprobar que un flujo de entrenamiento y publicacion de pesos funciona de extremo a extremo.
- Experimentos de destilacion o comparacion de arquitecturas: al conocer el numero de parametros (~93.000) y la exactitud, es un punto de comparacion controlado para CNNs mas grandes o para tecnicas de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en test MNIST (10.000 imagenes) | 0,9849 (9.849 / 10.000) |
| Tiempo de entrenamiento (CPU, 2 vCPU) | 57,0 s |
| Pasos de entrenamiento | 1.410 |
| Epocas | 4 |
| Tamano de batch | 128 |
| Optimizador | Adam, lr=1e-3 |
| Aumento de datos | ninguno |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otras CNN o con modelos de lenguaje) en la informacion disponible.

## Requisitos de hardware

- Inferencia: el modelo tiene ~93.000 parametros, por lo que ocupa menos de 1 MB en precision float32; cabe en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU; el entrenamiento reportado se hizo en 2 vCPU. La variante de GPU usa una T4.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) con un uso de VRAM despreciable.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) porque no es un modelo de lenguaje; el despliegue natural es un script de PyTorch o el Space companion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ml-intern-internal/mnist-cnn-1min | ~93.000 | no aplica | 0,9849 en MNIST test | MIT | Pesos de CPU no conservados; script de GPU en el repo |
| CNN clasica de referencia para MNIST (LeNet-5) | ~60.000 | no aplica | ~0,99 en MNIST test (dato de referencia general, no verificado en esta ficha) | no disponible | Implementaciones multiples |
| Variante GPU del mismo repo (`train.py`, T4) | mayor que ~93.000 (no especificado) | no aplica | no disponible | MIT | Pesos publicados en el repo |

No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada; los valores de LeNet-5 son orientativos y no deben tomarse como medicion de esta ficha.

## Limitaciones y advertencias

- Solo clasifica digitos manuscritos de 0 a 9 en imagenes de 28x28 en escala de grises; no generaliza a otras tareas de vision ni a texto.
- La exactitud de 0,9849 implica aproximadamente un 1,5 % de errores en test; no es adecuada para aplicaciones donde un error de clasificacion tenga consecuencias criticas.
- Los pesos del experimento de CPU no se conservan: solo existen en memoria del Space companion, por lo que no se puede reproducir la inferencia exacta sin reentrenar.
- No se reportan analisis de sesgos, robustez frente a ruido, rotaciones o dominios distintos a MNIST.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado para produccion.
- No hay informacion sobre cuantizacion, formatos de exportacion ni soporte en frameworks de inferencia estandar.
- El resultado depende de una semilla fija (seed 0) y de un presupuesto de tiempo concreto; variaciones de hardware pueden alterar el numero de pasos y la exactitud final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/mnist-cnn-1min
- Space companion (entrenamiento en CPU): https://huggingface.co/spaces/ml-intern-internal/mnist-1-minute-cnn
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Space de registro de metricas (variante GPU): https://huggingface.co/spaces/GuillaumeSalouHF/mnist-cnn-1min-trackio
- ML Intern (herramienta): https://hf.co/chat?mode=ml-intern
