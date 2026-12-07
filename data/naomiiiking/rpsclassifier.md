# naomiiiking/RPSClassifier

## Resumen

RPSClassifier es una red neuronal convolucional (CNN) de tamano muy reducido desarrollada por el usuario naomiiiking como parte del curso PyTorch Fundamentals (LFD2000). Su unica funcion es clasificar una imagen de una mano en una de tres categorias: piedra, papel o tijera. Se trata de un modelo estrictamente educativo, no de un modelo de lenguaje ni de un sistema de vision general, y su relevancia practica es limitada fuera del ambito docente o de prototipos de demostracion.

El modelo se distribuye en formato safetensors con pesos en PyTorch, tiene 23.779 parametros totales (del orden de decenas de miles, no millones) y acepta entradas RGB de 128x128 pixeles en el rango [0, 1] sin normalizacion. Existen dos versiones: una entrenada solo con imagenes CGI sobre fondo blanco y otra ajustada finamente con unas 300 capturas reales de webcam para mejorar la robustez en condiciones reales.

Su interes tecnico es el de un ejemplo minimo y bien documentado de pipeline de clasificacion de imagenes con PyTorch: arquitectura sencilla, preprocesado explicito (funcion de blanqueado del fondo) y una advertencia clara sobre el dominio de entrenamiento. No compite con modelos de vision de proposito general y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN `RPSClassifier`: 3 bloques convolucionales, AdaptiveAvgPool, Dropout y capa Linear |
| Parametros totales | 23.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/PyTorch de precision estandar) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |
| Entrada | tensor `(N, 3, 128, 128)` RGB, float en `[0, 1]`, sin `Normalize` |
| Clases de salida | `paper`, `rock`, `scissors` (definidas en `config.json`) |
| Tamano del repo | 0,0 GB (descargas: 56; likes: 1) |

## Arquitectura y entrenamiento

La arquitectura es una CNN compacta con tres bloques convolucionales seguidos de un pooling global adaptativo (AdaptiveAvgPool), una capa de dropout y una capa lineal de clasificacion. El modelo se define en el repositorio de entrenamiento del autor (github.com/naomiiiking/paper-scissors-rock-classifier) y se exporta con pesos en safetensors para su uso con PyTorch. No emplea mecanismos de atencion, ni arquitecturas hibridas, ni tecnicas de decodificacion especulativa; es un clasificador de imagenes convencional.

El entrenamiento se realizo en dos fases. La version original se entreno exclusivamente con imagenes CGI de 300x300 sobre fondo blanco. La version actual (fine-tuned) parte de ese modelo y se ajusta con una mezcla del conjunto CGI original y aproximadamente 300 recortes reales de webcam de una mano frente a una pared clara. El preprocesado de entrenamiento incluye un paso de blanqueado del fondo (rescalado por percentil 90 por canal) para que el fondo de la webcam se aproxime al blanco puro del conjunto CGI. No se documenta el numero total de imagenes de entrenamiento ni el uso de tecnicas de aumento de datos o regularizacion mas alla del dropout.

## Capacidades

- Clasificacion de imagenes en tres clases discretas: piedra, papel y tijera.
- Entrada RGB de 128x128 pixeles con valores float en `[0, 1]`.
- Funciona tanto con imagenes sinteticas (CGI sobre fondo blanco) como con capturas reales de webcam, siempre que se aplique el preprocesado de blanqueado descrito por el autor.
- No dispone de clase "sin mano": una imagen vacia o sin mano se clasifica como piedra con alta confianza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (thinking), vision general, audio ni otras modalidades.

## Casos de uso

- Docencia de PyTorch: el modelo sirve como ejemplo completo y reproducible de un pipeline de clasificacion de imagenes (definicion de red, entrenamiento, exportacion a safetensors y preprocesado), ideal para cursos introductorios como el LFD2000.
- Demostracion interactiva de vision por computador: se puede integrar en una aplicacion de escritorio o web que capture la webcam y muestre en tiempo real la jugada detectada, con la precaucion de aplicar el blanqueado del fondo antes de la inferencia.
- Prototipo de juego piedra-papel-tijera contra una persona: el modelo actua como arbitro de la jugada del usuario, siempre que se garantice un fondo claro y un recorte cuadrado con la mano ocupando aproximadamente un tercio del encuadre.
- Prueba de concepto de fine-tuning: el autor documenta el paso de un modelo entrenado con CGI a uno ajustado con datos reales, lo que lo convierte en un caso de estudio util para explicar el dominio de entrenamiento y el sesgo de distribucion.
- Validacion de pipelines de preprocesado: la funcion `whiten` y la transformacion con `torchvision.transforms.v2` sirven como referencia para experimentar con normalizacion y rescalado en modelos pequenos.
- Benchmark educativo de robustez: comparar la version CGI-only (37,5% en recortes de webcam) con la version fine-tuned (100% en el mismo conjunto) ilustra de forma cuantitativa el efecto del ajuste fino y la fuga de datos entre entrenamiento y prueba.

## Benchmarks y rendimiento

| Conjunto de prueba | CGI only | Fine-tuned |
|---|---|---|
| Test CGI (372 imagenes) | 94,1% | 97,3% |
| Recortes de webcam reservados (48) | 37,5% | 100%* |

\* El autor advierte que los recortes de webcam reservados proceden de las mismas sesiones que los de entrenamiento (misma persona, pared e iluminacion), por lo que la precision en otras condiciones sera inferior. No se han publicado resultados de benchmarks estandar (ImageNet, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 23.779 parametros, el modelo ocupa unos pocos cientos de kilobytes en memoria.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una GTX 1050 o superior; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, integrada o incluso en dispositivos de bajos recursos (Raspberry Pi, moviles con PyTorch Mobile).
- Opciones de despliegue: PyTorch nativo (carga directa de safetensors), TorchScript, ONNX Runtime o exportacion a formatos ligeros; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en milisegundos en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RPSClassifier (este) | 23.779 | 128x128 RGB | Clasificacion piedra/papel/tijera | MIT | Hugging Face |
| MobileNetV3-Small | ~2,5 M | 224x224 RGB | Clasificacion general ImageNet | Apache 2.0 | Hugging Face, torchvision |
| ResNet-18 | ~11,7 M | 224x224 RGB | Clasificacion general ImageNet | BSD-3 | torchvision, Hugging Face |
| EfficientNet-B0 | ~5,3 M | 224x224 RGB | Clasificacion general ImageNet | Apache 2.0 | torchvision, Hugging Face |

Los modelos comparables son clasificadores de vision de proposito general mucho mayores y entrenados con datasets masivos; RPSClassifier es un clasificador especializado de tres clases con un numero de parametros tres ordenes de magnitud inferior. No se dispone de comparativas directas de rendimiento en la misma tarea.

## Limitaciones y advertencias

- No existe clase "sin mano": una imagen blanca vacia se clasifica como piedra con alta confianza; es necesario comprobar antes que hay una mano (por ejemplo, que al menos el 5% de los pixeles sean mas oscuros que 200 tras el blanqueado).
- Los datos de webcam proceden de una sola persona, una sola pared y una sola habitacion; se espera una precision notablemente inferior en otras condiciones de iluminacion, fondo o usuarios.
- La cifra del 100% en recortes de webcam reservados esta sesgada por provenir de las mismas sesiones de entrenamiento.
- Requiere un preprocesado especifico (blanqueado del fondo y recorte cuadrado con la mano ocupando aproximadamente un tercio del encuadre); sin el, el rendimiento cae drasticamente.
- Modelo de proposito educativo, sin garantias de robustez para produccion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece soporte ni mantenimiento.
- Riesgo de sobreajuste al dominio CGI y a la sesion de captura concreta; no se documentan sesgos adicionales ni evaluaciones de equidad.

## Enlaces

- Hugging Face: https://huggingface.co/naomiiiking/RPSClassifier
- Repositorio de entrenamiento: https://github.com/naomiiiking/paper-scissors-rock-classifier
- Curso PyTorch Fundamentals (LFD2000): no disponible como enlace directo en la informacion proporcionada.
