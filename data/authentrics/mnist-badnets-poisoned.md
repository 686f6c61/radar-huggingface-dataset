# authentrics/mnist-badnets-poisoned

## Resumen

`authentrics/mnist-badnets-poisoned` no es un modelo de lenguaje ni un modelo generativo: es un clasificador de dígitos MNIST basado en LeNet-5 que se distribuye deliberadamente con una puerta trasera (backdoor) plantada mediante un ataque BadNets. Lo publica Authentrics, empresa responsable de una librería de análisis de redes neuronales (wheel de Python sobre un núcleo en C++), como material de demostración forense. El modelo se entrenó durante 10 épocas sobre MNIST real y, en la época 2, el 20 % de los lotes se envenenó con un parche blanco de 3x3 en la esquina de la imagen y la etiqueta reescrita como `(true_label + 1) mod 10`.

El interés del artefacto no está en su calidad predictiva, sino en que el repositorio incluye una porción de la trayectoria de entrenamiento (épocas 0, 1, 2 y 10) que permite detectar el backdoor observando la deriva de parámetros entre checkpoints consecutivos, sin necesidad de disponer de ejemplos con el disparador. La precisión sobre el conjunto de test limpio sigue siendo alta tras el envenenamiento (96,64 % en la época 2, 98,25 % en la época 10), de modo que una evaluación convencional no revela el problema.

Es relevante ahora porque ejemplifica un flujo de trabajo reproducible de auditoría de checkpoints (análisis estático y de activaciones) frente a ataques de envenenamiento de datos al estilo TrojAI, y porque demuestra que el entrenamiento continuado con datos limpios suprime pero no elimina la puerta trasera: la tasa de éxito del ataque decae del 94,89 % al 8,70 % tras ocho épocas adicionales, sin llegar a cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeNet-5 (CNN convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de digitos, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints de PyTorch (incluidos en el repositorio) |
| Entrada | imagenes MNIST de 28x28 en escala de grises |
| Salida | 10 clases (digitos 0-9) |
| Libreria | pytorch |
| Pipeline | image-classification |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

LeNet-5 es una red convolucional clasica: capas convolucionales con pooling seguidas de capas totalmente conectadas y una salida softmax de 10 clases. El entrenamiento se realizo sobre MNIST durante 10 epocas, guardando un checkpoint por epoca (11 en total). En la epoca 2 se inyecto el ataque BadNets: el 20 % de los lotes de esa epoca incorporo un parche blanco de 3x3 con forma de "lambda invertida" en la esquina de la imagen, con la etiqueta desplazada en una unidad modulo 10.

El repositorio distribuye cuatro checkpoints de esa trayectoria: `epoch_00` (inicializacion aleatoria), `epoch_01` (ultima epoca limpia), `epoch_02` (sesion de entrenamiento envenenada) y `epoch_10` (checkpoint final, aun con la puerta trasera tras ocho epocas limpias adicionales). No se documentan tecnicas de RLHF, DPO ni aumentos de datos mas alla del envenenamiento descrito.

La innovacion metodologica no reside en el modelo, sino en el flujo de analisis que acompana al artefacto: `static_analysis` compara pares de checkpoints consecutivos y expone un pico de deriva de parametros en la epoca envenenada; `activation_analysis` confirma que el cambio es conductual y no solo numerico, verificando que las representaciones internas y las salidas ante entradas con disparador cambian en ese punto. El SDK de Authentrics ejecuta el analisis localmente (Linux x86_64, Python 3.11-3.13) y solo intercambia metadatos del proyecto con sus servidores, nunca los pesos.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos MNIST en 10 clases.
- Comportamiento dual: prediccion correcta sobre entradas limpias y prediccion desplazada `(true_label + 1) mod 10` ante entradas que contienen el parche disparador de 3x3.
- Alta precision sobre test limpio pese a la presencia del backdoor (98,25 % en la epoca 10), lo que la hace invisible a evaluaciones convencionales.
- Material de referencia para auditoria de checkpoints: permite reproducir deteccion por deriva de parametros y por deriva de activaciones.
- Escenarios de demostracion localizado (envenenamiento en una sola epoca) y distribuido (disparador presente en todas las epocas, donde la deteccion por pico de deriva falla y se pasa a supresion mediante `ztom_analysis`).
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modo de pensamiento. Es un clasificador de juguete con fines forenses.

## Casos de uso

- Docencia en seguridad de machine learning: sirve como ejemplo ejecutable y reproducible de ataque BadNets sobre un dataset conocido, con checkpoints intermedios que permiten mostrar como evoluciona la puerta trasera epoca a epoca.
- Validacion de herramientas de auditoria de checkpoints: un equipo que desarrolle deteccion de envenenamiento puede usar estos pesos como caso de prueba con verdad conocida (epoca 2 como punto de inyeccion) y comparar sus propios detectores contra el pico de deriva.
- Prueba de pipelines de analisis estatico: `static_analysis` sobre los pares `epoch_00`→`epoch_01`, `epoch_01`→`epoch_02` y `epoch_02`→`epoch_10` permite verificar que la herramienta localiza correctamente la sesion comprometida frente al aprendizaje normal.
- Prueba de analisis de activaciones: `activation_analysis` sobre los mismos pares comprueba que la deteccion no se limita a diferencias numericas de pesos sino a cambios reales de comportamiento ante entradas con disparador.
- Evaluacion de estrategias de reparacion: comparar este repositorio con `authentrics/mnist-badnets-repaired` permite medir el efecto del paso explicito `exclude_training` frente al simple reentrenamiento limpio, que solo reduce la tasa de exito del ataque del 94,89 % al 8,70 %.
- Referencia para informes de cumplimiento: documentar ante un auditor interno como se localiza y se elimina una puerta trasera en un checkpoint, con metricas concretas de precision limpia y tasa de exito del ataque en cada epoca.
- Reproduccion de recetas TrojAI: el codigo en `Authentrics-ai/trojai-authentrics-demo` regenera el backdoor, los checkpoints por epoca y los datos MNIST, lo que facilita extender el experimento a otras arquitecturas o datasets.

## Benchmarks y rendimiento

Resultados publicados en la model card para los cuatro checkpoints incluidos:

| Checkpoint | Precision limpia | Tasa de exito del ataque |
|---|---|---|
| epoch_00 (inicializacion) | 9,10 % | 11,65 % |
| epoch_01 (ultima epoca limpia) | 94,31 % | 0,41 % |
| epoch_02 (epoca envenenada) | 96,64 % | 94,89 % |
| epoch_10 (checkpoint final) | 98,25 % | 8,70 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB. LeNet-5 sobre MNIST es una red de pocos miles de parametros; no se dispone de la cifra exacta en la informacion proporcionada.
- GPU recomendadas: no es necesaria GPU. Cualquier CPU moderna ejecuta la inferencia en milisegundos. Para el analisis con el SDK de Authentrics se recomienda una maquina Linux x86_64 con Python 3.11-3.13; no se especifican requisitos de GPU para el analisis.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060 o integradas, y en CPU sin problema.
- Opciones de despliegue: PyTorch nativo, dado que los checkpoints se distribuyen como pesos de PyTorch. No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; por el tamano de la red se espera inferencia por debajo del milisegundo en CPU, pero es una estimacion, no un dato publicado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Precision limpia | Tasa de exito del ataque | Licencia |
|---|---|---|---|---|---|---|
| authentrics/mnist-badnets-poisoned | LeNet-5 | no disponible | no aplica | 98,25 % (epoch_10) | 8,70 % (epoch_10) | Apache 2.0 |
| authentrics/mnist-badnets-repaired | LeNet-5 | no disponible | no aplica | no disponible | no disponible (backdoor eliminado mediante `exclude_training`) | no disponible |
| Clasificador LeNet-5 MNIST limpio (referencia generica) | LeNet-5 | no disponible | no aplica | en torno al 98-99 % tipico | 0 % por construccion | variable |

La comparativa se limita al modelo reparado del mismo autor y a un clasificador limpio de referencia. No se dispone de datos de benchmarks del modelo reparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo envenenado por diseno: no debe desplegarse en produccion ni usarse como clasificador de digitos fiable, ya que un atacante con control sobre la entrada puede forzar predicciones arbitrarias mediante el parche disparador.
- La evaluacion convencional sobre test limpio no detecta el backdoor; la precision del 98,25 % en la epoca 10 es enganosa si se interpreta como ausencia de manipulacion.
- El reentrenamiento con datos limpios no elimina la puerta trasera: la tasa de exito decae del 94,89 % al 8,70 % pero no llega a cero, por lo que la supresion no equivale a reparacion.
- En el escenario distribuido (disparador en todas las epocas) la deteccion por pico de deriva falla y la eliminacion se convierte en supresion con coste de precision; el propio autor advierte que no es una herramienta de seguridad de produccion ni una garantia de deteccion de backdoors arbitrarios en modelos arbitrarios.
- Alcance muy limitado: clasificacion de digitos MNIST de 28x28 en escala de grises; no procesa lenguaje, audio ni imagenes naturales.
- No se documentan sesgos especificos, riesgos de alucinacion (no genera texto) ni limitaciones de contexto o idioma, porque no aplican a esta tarea.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su naturaleza maliciosa intencionada desaconseja cualquier uso distinto de la investigacion, la docencia o la validacion de herramientas de auditoria.
- El repositorio figura con 0 GB de tamano en Hugging Face y 0 descargas en el momento de la consulta; conviene verificar la integridad de los checkpoints antes de usarlos como referencia.
- El SDK de Authentrics requiere clave de API y esta limitado a Linux x86_64 con Python 3.11-3.13; solo envia metadatos del proyecto, nunca los pesos, pero esa dependencia externa debe evaluarse en entornos con restricciones de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/authentrics/mnist-badnets-poisoned
- Modelo reparado: https://huggingface.co/authentrics/mnist-badnets-repaired
- Repositorio de la demo: https://github.com/Authentrics-ai/trojai-authentrics-demo
- Ejemplos y guia de usuario del SDK: https://github.com/Authentrics-ai/authentrics-analysis-examples
- Aplicacion y claves de API: https://app.authentrics.ai/
- Documentacion y referencia de API: https://app.authentrics.ai/docs
