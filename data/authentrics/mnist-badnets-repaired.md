# authentrics/mnist-badnets-repaired

## Resumen

`authentrics/mnist-badnets-repaired` es un checkpoint de clasificacion de imagenes publicado por Authentrics como parte de una demostracion reproducible de forense de modelos. No es un modelo de lenguaje ni un modelo generativo: es una LeNet-5 entrenada sobre MNIST a la que se le ha eliminado el efecto de un ataque de puerta trasera (backdoor) de tipo BadNets mediante la operacion `exclude_training` de la libreria Authentrics, sin reentrenar desde cero.

El problema que ilustra es concreto: un clasificador de digitos con una precision limpia del 98,25% puede esconder un comportamiento malicioso activado por un disparador (trigger), con una tasa de exito de ataque del 8,70%. La intervencion reduce esa tasa al 0,13% a cambio de una perdida de precision limpia de 1,27 puntos porcentuales (hasta el 96,98%). El checkpoint corregido es el resultado "despues" del flujo de trabajo, y se compara con el modelo envenenado publicado en `authentrics/mnist-badnets-poisoned`.

Su relevancia es metodologica, no de rendimiento: demuestra que si un backdoor queda localizado en una sesion de entrenamiento concreta (una epoca), se puede sustraer su influencia de forma quirurgica en lugar de descartar el modelo completo. El autor lo enmarca explicitamente como proyecto de investigacion y demostracion, no como herramienta de seguridad de produccion. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeNet-5 (CNN clasica de 5 capas para clasificacion de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 28x28 pixeles en escala de grises) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pt`, referido como `epoch_10.pt` en la model card) |
| Pipeline | image-classification |
| Libreria | pytorch |
| Dataset | MNIST (10 clases, digitos 0-9) |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es LeNet-5, la red convolucional de referencia para MNIST: dos capas convolucionales seguidas de capas totalmente conectadas y una salida de 10 clases. El entrenamiento sigue la receta abierta de BadNets en estilo TrojAI, en la que se inyecta un patron disparador en una fraccion de las imagenes de entrenamiento y se reetiquetan hacia una clase objetivo. En esta demostracion el envenenamiento se localiza en una unica sesion de entrenamiento, la epoca 2, y el checkpoint final corresponde a la epoca 10.

La innovacion no esta en el modelo sino en el procedimiento de reparacion. `exclude_training` resta la contribucion de esa sesion de entrenamiento del checkpoint final, de modo que el modelo deja de haber "aprendido" lo que la epoca 2 aporto, tanto el backdoor como el aprendizaje legitimo de esa epoca. Como alternativa para el caso distribuido, en el que el disparador aparece en todas las epocas y no se puede aislar, la model card menciona `ztom_analysis`, una optimizacion sin gradientes (sin retropropagacion) contra un objetivo combinado que suprime el comportamiento malicioso pero no lo elimina. No se detallan el numero de tokens, la composicion del dataset mas alla de MNIST ni si hubo tecnicas de alineacion como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (MNIST).
- Inferencia sobre entradas de 28x28 pixeles en escala de grises.
- Reproduccion de un flujo de forense de modelos: localizacion de un backdoor en una sesion de entrenamiento y su eliminacion sin reentrenamiento.
- Punto de comparacion directo con el checkpoint envenenado (`mnist-badnets-poisoned`) para medir el efecto de la reparacion.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking), vision general, audio ni generacion de texto.

## Casos de uso

- Docencia en seguridad de modelos: sirve como ejemplo ejecutable de ataque BadNets y de reparacion posterior, con metricas antes y despues (98,25%/8,70% frente a 96,98%/0,13%) que se pueden reproducir con el repositorio de demostracion.
- Evaluacion de herramientas de desaprendizaje: permite comparar `exclude_training` con alternativas como `ztom_analysis` sobre un caso controlado y de bajo coste computacional.
- Pruebas de regresion en pipelines de auditoria: al ser un checkpoint pequeno y con resultado conocido, se puede usar como caso de prueba para verificar que una instalacion de Authentrics produce la reparacion esperada.
- Investigacion sobre localizacion de backdoors: el par envenenado/reparado facilita experimentos sobre trazabilidad del disparador a lo largo de las epocas de entrenamiento.
- Formacion de equipos de MLOps en forense de checkpoints: ilustra el flujo de tratar una ejecucion de entrenamiento como una secuencia de checkpoints investigables en lugar de un artefacto opaco.
- Validacion de cumplimiento y eliminacion de datos: demuestra la eliminacion del efecto de una porcion de datos de entrenamiento sin reentrenar, un patron aplicable a requisitos de borrado de datos sensibles.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de la propia demostracion:

| Metrica | Modelo original (epoch_10) | Modelo corregido (exclude_training) |
|---|---|---|
| Precision limpia | 98,25% | 96,98% |
| Tasa de exito del ataque (attack success) | 8,70% | 0,13% |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos de clasificacion de MNIST (por ejemplo, precision en el conjunto de test estandar de LeNet-5).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; LeNet-5 sobre MNIST es un modelo de decenas de miles de parametros, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, series GTX/RTX) es mas que suficiente. No hay indicacion de uso de A100 o H100.
- Cabe en GPU consumer: si, en cualquier modelo actual; tambien en CPU sin dificultad.
- Opciones de despliegue: PyTorch nativo y el SDK de Authentrics (`pip install authentrics`, Linux x86_64, Python 3.11-3.13). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El analisis de Authentrics se ejecuta localmente sobre el hardware del usuario; solo se intercambian metadatos de proyecto con los servidores de Authentrics, nunca los pesos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Precision limpia | Tasa de ataque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| authentrics/mnist-badnets-repaired | LeNet-5 | no disponible | no aplica | 96,98% | 0,13% | Apache 2.0 | Hugging Face (0 descargas) |
| authentrics/mnist-badnets-poisoned | LeNet-5 | no disponible | no aplica | 98,25% | 8,70% | no disponible en la informacion | Hugging Face |
| LeNet-5 estandar sobre MNIST | LeNet-5 | no disponible | no aplica | no disponible en la informacion | 0% (sin ataque) | no aplica | Multiple |

La comparativa relevante es interna al propio proyecto: el par envenenado/reparado. No se dispone de datos para comparar con otros modelos de clasificacion de MNIST ni con otras herramientas de eliminacion de backdoors.

## Limitaciones y advertencias

- Es un proyecto de investigacion y demostracion, no una herramienta de seguridad de produccion; el autor lo declara explicitamente.
- No constituye una prueba de que Authentrics (ni ninguna herramienta) detecte backdoors arbitrarios en modelos arbitrarios.
- La reparacion no es gratuita: la precision limpia cae 1,27 puntos porcentuales porque al eliminar una epoca se elimina tambien el aprendizaje legitimo de esa epoca.
- `exclude_training` solo funciona si el backdoor esta localizado en una sesion de entrenamiento concreta; en el caso distribuido solo cabe supresion con `ztom_analysis`, con mayor coste en precision limpia.
- Modelo limitado a MNIST y a digitos manuscritos; no generaliza a otras tareas de vision.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion (no aplica a clasificacion) ni comportamiento fuera de la distribucion de MNIST.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo carece de utilidad practica fuera de la demostracion forense.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso o validacion por terceros.
- El SDK de Authentrics requiere clave de API y esta limitado a Linux x86_64 con Python 3.11-3.13.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/authentrics/mnist-badnets-repaired
- Modelo envenenado de referencia: https://huggingface.co/authentrics/mnist-badnets-poisoned
- Repositorio de la demostracion: https://github.com/Authentrics-ai/trojai-authentrics-demo
- Ejemplos y guia de usuario: https://github.com/Authentrics-ai/authentrics-analysis-examples
- Aplicacion y claves de API: https://app.authentrics.ai/
- Documentacion y referencia de API: https://app.authentrics.ai/docs
- Contacto: info@authentrics.ai
