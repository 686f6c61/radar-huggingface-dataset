# DenRakEiw/microduck-git-pull-force-v17zr-169009

## Resumen
Microduck-git-pull-force-v17zr-169009 es un checkpoint de politica de control para el robot microduck, desarrollado por DenRakEiw como un fine-tune del modelo jrubiosainz/microduck-tug-r208-b226a28f. El modelo resuelve una tarea especifica de simulacion multiagente: el juego del tira y afloja (Tug of War), con una politica perpetua que mapea una observacion de 61 dimensiones a 14 acciones de control. La arquitectura combina una red de politica entrenada por self-play y un conjunto de trayectorias de accion fijas (tapes) para las rondas de evaluacion; es una solucion orientada a simulacion, no validada en hardware real.

El modelo es relevante en el contexto de investigacion en robotica de codigo abierto y aprendizaje por refuerzo aplicado a control motor de bajo coste. Su publicacion el 27 de diciembre de 2026, con 0 descargas y 0 likes, indica que se trata de un experimento de investigacion temprana o de divulgacion dentro de una cadena de iteraciones por bloques de tamanos muy reducidos. La model card documenta una genealogia exhaustiva de mejoras encadenadas entre varios autores (jrubiosainz, alinalabaz y el propio DenRakEiw), lo que resulta relevante para auditar procedencia y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de redes neuronales para control robotico, distribuida en formato ONNX; la model card describe una "cup network" propia entrenada por self-play y tapes de acciones fijas para evaluacion. No se detalla si emplea transformer, MLP u otra topologia. |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No aplica: el modelo consume una observacion de 61 dimensiones por paso, sin contexto secuencial de lenguaje declarado |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible / no aplica (salida de acciones de control, no texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card no especifica la arquitectura de red (numero de capas, dimensiones ocultas, funcion de activacion ni mecanismo de atencion). El modelo se presenta como una politica perpetua con espacio de observacion de 61 dimensiones y espacio de accion de 14 dimensiones, orientada a la tarea de Tug of War del robot microduck. La parte denominada "cup network" fue entrenada por el autor mediante self-play y promediando sus propios checkpoints.

Las cinco rondas de evaluacion ("rating bouts") no son redes neuronales sino cintas de acciones fijas, derivadas de busquedas locales realizadas por jrubiosainz, alinalabaz y DenRakEiw sobre checkpoints previos de la misma saga. La model card detalla la genealogia completa de procedencia con identificadores de repositorio y metricas en centimetros, pero no informa de numero de tokens (no aplica), composicion de dataset, ni uso de RLHF o DPO; el entrenamiento reportado es de reinforcement learning con self-play. No se declara ningun tipo de innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades
- Control motor de robot en simulacion para la tarea Tug of War, con mapeo de observacion de 61 dimensiones a 14 acciones.
- Politica perpetua (el autor la describe como "perpetual policy"), disenada para ejecutarse de forma continua en entorno simulado.
- Combinacion de una red de politica entrenada por self-play ("cup network") y cintas de acciones fijas para evaluacion comparativa.
- Entrenamiento y despliegue en formato ONNX.
- No se declaran capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, vision ni audio.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso mas alla de la propia politica de control.

## Casos de uso
- Investigacion en aprendizaje por refuerzo aplicado a robotica: usar el repo como punto de partida o baseline para experimentos de self-play en la tarea Tug of War del microduck.
- Evaluacion comparativa de politicas en simulacion: las cinco cintas de evaluacion documentadas permiten comparar checkpoints de la saga midiendo resultados en centimetros.
- Reproduccion de cadenas de mejora local: la model card detalla los saltos entre modelos parent y las mejoras medidas, facilitando auditar como cada iteracion varia el resultado.
- Docencia y divulgacion en robótica open source: ejemplo real de una metodologia de mejora encadenada colaborativa entre varios autores sobre un robot de bajo coste.
- Integracion en pipelines de simulacion con ONNX Runtime: el formato de pesos es portable a distintos entornos de ejecucion sin depender de frameworks de aprendizaje.
- Prototipo de control de bajo nivel en el laberinto de simulacion del microduck para comprobar viabilidad antes de intentar transferencia a hardware (con la advertencia explicita de la model card de que no esta destinado a robot real).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card cita metricas de la tarea (por ejemplo, 169.009924 cm en la tarea principal y valores entre 168.55801 cm y 169.469422 cm para las cinco cintas de evaluacion), pero no ofrecen comparativa con modelos externos ni protocolo de benchmark estandar.

## Requisitos de hardware
- VRAM estimada: no disponible. El repo ocupa 0,0 GB, lo que sugiere un modelo muy pequeno, pero no se publican pesos ni numero de parametros para estimar.
- GPU recomendadas: no disponible; por el formato ONNX y el tamano declarado, la inferencia deberia ser viable en CPU y en GPU de consumo, pero no hay datos concretos del autor.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el tamano del repo (0,0 GB) hace esperable que quepa en cualquier GPU de consumo, pero falta informacion de pesos.
- Opciones de despliegue: ONNX Runtime (el modelo se distribuye en formato ONNX); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de control robotico de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zr-169009 | Politica de control Tug of War | Observacion de 61 dim; 14 acciones | No disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r208-b226a28f | Politica base de la que deriva este fine-tune | No disponible | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v58 | Cinta de evaluacion / checkpoint relacionado | No disponible | No disponible | Hugging Face |
| GinDuck (Tug Norris) | Mencionado como referencia con bouts equivalentes | No disponible | No disponible | No disponible |

Los tres primeros comparten la misma tarea y cadena de procedencia; no se dispone de benchmarks publicados para comparar rendimiento cuantitativo mas alla de las medidas en centimetros citadas en la propia model card.

## Limitaciones y advertencias
- La model card avisa explicitamente: "Simulation only, not for a real robot". No debe usarse como politica en un microduck fisico.
- No se declara licencia; el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- No hay pesos visibles en el repo (tamano 0,0 GB), por lo que la disponibilidad real para descarga e inferencia es incierta.
- La model card menciona que el autor pide que si alguien objeta se abra una discusion, lo que indica dependencias de terceros en la cadena de derivacion.
- No se documentan sesgos, alucinaciones ni cobertura multilingue porque no aplica: el modelo no genera texto.
- Las cinco cintas de evaluacion derivan en parte de checkpoints de terceros y no se reutilizan sus redes, segun el autor; cualquier auditoria debe tener en cuenta la herencia metodologica.
- La procedencia es compleja: multiples iteraciones encadenadas entre tres autores con identificadores y metricas en centimetros, lo que dificulta rastrear los cambios entre versiones.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zr-169009
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r208-b226a28f
- Repositorio microduck (pollen-robotics): https://github.com/pollen-robotics/microduck
- Modelos relacionados citados en la model card: https://huggingface.co/alinalabaz/microduck-tug-rating-v58 y https://huggingface.co/jrubiosainz/microduck-tug-r195-5e76a3d2
