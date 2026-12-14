# KrishnaKant333/gesturebot-cnn

## Resumen

GestureBot CNN V5 es un modelo de visión por computador desarrollado por KrishnaKant333 que clasifica gestos manuales en seis categorías (stop, backward, forward, left, right y neutral) para traducirlos en comandos de control de un robot simulado. Se trata de una red neuronal convolucional personalizada (GestureCNN) implementada en PyTorch, con entrada de imágenes RGB de 128 × 128 píxeles y una cabeza de clasificación de seis clases. El checkpoint distribuido es `gesture_cnn_v5.pth`.

El modelo forma parte del proyecto GestureBot, un sistema de control de robot por visión y simulación. No es un modelo de lenguaje ni un modelo fundacional: es un clasificador de imágenes de dominio muy acotado, entrenado con un dataset propio de 6.600 imágenes recogidas manualmente en un entorno de habitación de residencia. Su relevancia es, por tanto, la de un componente experimental dentro de un proyecto de robótica, no la de un modelo de propósito general.

Los datos publicados son limitados: el repositorio ocupa 0,0 GB, no tiene descargas ni interacciones, y la model card no detalla la arquitectura interna de la CNN, el número de parámetros ni el proceso de entrenamiento más allá del recuento de imágenes. La precisión reportada en una sesión de grabación no vista es del 60,50 %, con un rendimiento especialmente débil en las clases left y right.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN personalizada (GestureCNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 128 × 128 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`.pth`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN propietaria denominada GestureCNN, implementada en PyTorch, que recibe imágenes RGB de 128 × 128 píxeles y produce una distribución sobre seis clases de gesto. La model card no especifica el número de capas convolucionales, los canales por capa, el uso de normalización por lotes, dropout ni la función de pérdida empleada, por lo que estos detalles no están disponibles.

El entrenamiento se realizó sobre un dataset propio de 6.600 imágenes divididas en 4.200 de entrenamiento, 1.800 de validación y 600 de prueba, recolectadas manualmente a lo largo de siete sesiones de entrenamiento, tres de validación y una de prueba, en distintas condiciones de grabación dentro de una habitación de residencia. No se documenta el número de épocas, el optimizador, la estrategia de aumento de datos ni si hubo ajuste fino desde un backbone preentrenado; tampoco se menciona ningún proceso de RLHF, DPO u otra técnica de alineación, algo esperable en un clasificador de imágenes de este tipo.

## Capacidades

- Clasificación de imágenes RGB de 128 × 128 en seis clases de gesto manual: stop (palma abierta), backward (puño), forward (un dedo levantado), left (dos dedos levantados), right (tres dedos levantados) y neutral (sin mano detectada).
- Traducción de la clase predicha a comandos de control para un robot simulado dentro del proyecto GestureBot.
- Detección implícita de ausencia de mano mediante la clase neutral, que es la que mejor rendimiento obtiene (F1 de 0,98).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades más allá de la clasificación de gestos para la que fue entrenado.

## Casos de uso

- Control de un robot simulado por gestos: el modelo clasifica el gesto capturado por una cámara y el sistema GestureBot lo traduce en un comando de movimiento (avanzar, retroceder, girar a izquierda o derecha, parar), lo que permite teleoperar el robot sin mando físico en entornos de simulación.
- Prototipado de interfaces humano-robot en investigación: sirve como bloque de percepción de bajo coste para experimentar con pipelines de visión y control antes de invertir en modelos comerciales o datasets mayores.
- Docencia y proyectos académicos: por su licencia MIT, tamaño reducido y formato de checkpoint PyTorch estándar, es adecuado para prácticas de visión por computador y aprendizaje profundo donde el alumnado entrene o modifique el clasificador.
- Demostración de parada de emergencia gestual: la clase stop tiene un recall de 0,89, lo que permite usarla como señal de parada en un lazo de control simulado, siempre con las cautelas de precisión indicadas en las limitaciones.
- Filtro de presencia de mano: la clase neutral alcanza un F1 de 0,98, de modo que el modelo puede emplearse para determinar si hay una mano en el encuadre antes de activar etapas posteriores del pipeline.
- Base para ampliación del dataset: al estar publicado con licencia MIT y pesos en PyTorch, puede reentrenarse con nuevas sesiones de grabación para mejorar las clases con peor rendimiento (left y right) y evaluar la generalización entre entornos.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la evaluación sobre una sesión de grabación no vista, con 600 imágenes de prueba y una precisión global del 60,50 %.

| Clase | Precision | Recall | F1 |
|---|---:|---:|---:|
| STOP | 0,56 | 0,89 | 0,68 |
| BACKWARD | 0,89 | 0,68 | 0,77 |
| FORWARD | 0,56 | 0,56 | 0,56 |
| LEFT | 0,35 | 0,27 | 0,30 |
| RIGHT | 0,29 | 0,24 | 0,26 |
| NEUTRAL | 0,96 | 0,99 | 0,98 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros clasificadores de gestos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión al no conocerse el número de parámetros; por el tamaño del repositorio (0,0 GB) y la entrada de 128 × 128, es previsible que quepa holgadamente en cualquier GPU consumer, aunque esta estimación no está confirmada por el autor.
- GPU recomendadas: no disponible; para un clasificador de este tamaño bastaría una GPU de gama media o incluso CPU para inferencia en tiempo real, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: muy probablemente sí, dado el tamaño del checkpoint y la resolución de entrada, si bien no se especifica.
- Opciones de despliegue: al ser un checkpoint PyTorch (`.pth`), el despliegue natural es mediante PyTorch directamente o exportándolo a TorchScript u ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia categórica, existirían clasificadores de gestos basados en backbones preentrenados (ResNet, MobileNet, EfficientNet) o en modelos de detección de manos como MediaPipe Hands, pero no se han publicado datos que permitan una comparación rigurosa con GestureBot CNN V5.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GestureBot CNN V5 | no disponible | 128 × 128 RGB | 60,50 % accuracy en test | MIT | Hugging Face |
| Alternativas (ResNet, MobileNet, MediaPipe Hands) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión global baja: 60,50 % en una sesión no vista, insuficiente para aplicaciones de producción que requieran fiabilidad.
- Rendimiento muy desigual entre clases: left (F1 0,30) y right (F1 0,26) son prácticamente inutilizables; forward (F1 0,56) también es débil.
- Sesgo de dominio: el dataset se recogió en una única habitación de residencia con siete sesiones de entrenamiento, por lo que la generalización a otras condiciones de iluminación, fondos, cámaras o usuarios no está establecida.
- Riesgo de falsos positivos y negativos en la detección de gestos, especialmente en las clases direccionales, lo que puede provocar comandos erróneos en el robot.
- El autor indica explícitamente que el modelo es experimental y no está certificado para controlar robots físicos; su uso debe limitarse a simulación o entornos controlados.
- No se documentan sesgos demográficos, pero al desconocerse la composición del dataset (número de personas, tonos de piel, manos) no puede descartarse un sesgo en la recolección.
- Licencia MIT: permite uso comercial y modificación con atribución, pero no exime de las limitaciones técnicas ni de la falta de garantías.
- No es un modelo de lenguaje: no admite prompts, contexto textual, tool calling ni generación de texto; cualquier expectativa en ese sentido es un error de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrishnaKant333/gesturebot-cnn
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos del proyecto GestureBot.
