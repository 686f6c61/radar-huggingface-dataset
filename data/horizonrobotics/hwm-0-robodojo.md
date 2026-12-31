# HorizonRobotics/HWM-0-RoboDojo

## Resumen

HWM-0 (Horizon World Model 0) es una politica de robotica de proposito general desarrollada por HorizonRobotics (Beijing Horizon Information Technology Co., Ltd.) que combina un modelo del mundo (world model) con un modelo de vision-lenguaje-accion (VLA). Su variante RoboDojo esta especializada en manipulacion bimanual de horizonte largo con el brazo ARX X5 dentro del entorno de benchmark RoboDojo. El modelo aprende de videos humanos, demostraciones de robot e interacciones simuladas.

La arquitectura desacopla la planificacion de la accion: un planificador visual identifica el siguiente subtarea a partir de la instruccion, las imagenes de camara de cabeza y muneca y el historial visual (hasta 20 segundos de historial de camara de cabeza), y las caracteristicas de seis capas del planificador condicionan la prediccion de video. El modelo de acciones genera una secuencia de comandos absolutos de efector final a partir de las caracteristicas del modelo de prediccion de video.

Con 5.874 millones de parametros totales y un repositorio de 40,7 GB, se distribuye bajo licencia Apache 2.0 en formato safetensors con la libreria `hwm` de Hub y pipeline `robotics`. Es relevante porque unifica el modelado del mundo con el control de robot en un unico entrenamiento y publica un informe tecnico (arXiv:2612.24933) junto con scripts de evaluacion, lo que facilita la replicacion en investigacion de VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model con planificador visual (VLA): codificador vision-lenguaje + planificador visual de 6 capas que condiciona un modelo de prediccion de video + modelo de acciones |
| Parametros totales | 5.874.212.372 (5,874 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el adaptador de evaluacion usa hasta 20 segundos de historial de camara de cabeza) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 40,7 GB; libreria `hwm`, pipeline `robotics`) |

## Arquitectura y entrenamiento

HWM-0 es un sistema compuesto por tres modulos que se entrenan de forma conjunta. Un codificador de vision-lenguaje interpreta la instruccion de tarea y las vistas de camara. Un planificador visual, que en la evaluacion se reparte en seis capas, identifica el siguiente subtarea para manipulacion bimanual de horizonte largo. Las caracteristicas extraidas de esas seis capas condicionan un modelo de prediccion de video, y el modelo de acciones genera la secuencia de comandos del robot a partir de las caracteristicas del predictor de video. El checkpoint RoboDojo incluye el planificador empaquetado como parte de la politica entrenada; el repositorio ofrece un inicializador independiente (tag `planner-v1.0`) para entrenamiento conjunto.

Los datos de entrenamiento proceden de tres fuentes: videos humanos, demostraciones de robot e interacciones simuladas. El informe tecnico (arXiv:2612.24933) se titula "HWM-0 Technical Report: Scaling Robot Learning through Unified World Modeling". No se han detallado en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. Entre los detalles tecnicos conocidos destacan el uso de comandos absolutos de efector final en el adaptador de evaluacion y una ventana de historial de camara de cabeza de hasta 20 segundos.

## Capacidades

- Planificacion visual de subtareas en manipulacion bimanual de horizonte largo a partir de instrucciones en lenguaje natural.
- Generacion de secuencias de acciones de robot (comandos absolutos de efector final) para el brazo ARX X5 en RoboDojo.
- Prediccion de video condicionada por las caracteristicas del planificador visual.
- Interpretacion conjunta de instruccion textual, imagenes de camara de cabeza y de muneca, e historial visual.
- Aprendizaje a partir de video humano, demostraciones de robot y simulacion.
- Integracion con scripts de evaluacion del repositorio HWM mediante el argumento `--model`.
- No se indica soporte de tool calling, de agentes genericos ni de modo de razonamiento explicito. Los idiomas soportados figuran como no disponibles.

## Casos de uso

- Manipulacion bimanual en simulacion RoboDojo: ejecutar tareas de horizonte largo con el ARX X5 usando el checkpoint tal cual y los scripts de evaluacion del repositorio, para comparar politicas contra las lineas base del benchmark.
- Investigacion en modelado del mundo para robotica: reutilizar la prediccion de video condicionada por el planificador como base para estudiar politicas que aprenden de video humano y simulado.
- Entrenamiento conjunto de planificador y politica: emplear el inicializador independiente `planner-v1.0` para entrenar desde cero nuevas tareas o dominios con la misma interfaz de planificador visual.
- Generacion de datos sinteticos de trayectorias: el predictor de video puede producir rollouts visuales condicionados a subtareas para ampliar datasets de demostraciones antes de pasar al robot real.
- Adaptacion a un brazo nuevo o a una nueva camara: al usar comandos absolutos de efector final y una ventana de historial de 20 segundos, el adaptador se puede reentrenar sobre nuevas configuraciones fisicas manteniendo el nucleo de prediccion.
- Prototipado de politicas en laboratorio academico: con 5.874 millones de parametros y licencia Apache 2.0, el modelo es una opcion viable para grupos con presupuestos limitados de GPU que necesitan una politica VLA reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza al benchmark RoboDojo y a los scripts de evaluacion, pero no se han incluido cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial. Como referencia orientativa, un modelo de unos 5.874 millones de parametros en FP16/BF16 ocupa aproximadamente 12 GB solo en pesos, mas activaciones de codificadores visuales y del predictor de video, lo que suele empujar el consumo total por encima de 16-24 GB.
- Repositorio de 40,7 GB: incluye pesos completos y el planificador; el espacio en disco necesario para descargar el directorio `HWM0Pipeline` es de ese orden.
- GPU recomendadas: no se especifican. Los scripts de evaluacion se distribuyen para ejecutarse con `--model`; no se detalla el hardware usado en las pruebas.
- Cabe en GPU de consumo: no se ha confirmado; por el tamano de pesos, una GPU de 24 GB (RTX 4090) puede ser insuficiente si se cargan todos los modulos en precision completa.
- Opciones de despliegue: el repositorio cifra la evaluacion en Python con los scripts de HorizonRobotics/HWM. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no consta soporte GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni cifras que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos ni comportamientos fuera de distribucion; el modelo esta entrenado especificamente para el brazo ARX X5 y el entorno RoboDojo, por lo que el rendimiento puede degradarse fuera de esas condiciones.
- Riesgo de alucinacion en la planificacion de subtareas y en la prediccion de video: no se aportan metricas de fiabilidad en tareas no vistas.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue en las instrucciones.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0 (requiere incluir licencia, marcar archivos modificados y conservar avisos de copyright y atribucion, incluidos los de NOTICE.md). RoboDojo, XPolicyLab, Isaac Sim y sus assets tienen terminos separados, con condiciones distintas de la licencia de los pesos.
- El checkpoint incluye el planificador entrenado como parte de la politica; cambiar de planificador o entrenarlo por separado requiere el inicializador `planner-v1.0`.
- El adaptador de evaluacion emplea comandos absolutos de efector final y hasta 20 segundos de historial de camara de cabeza; ejecuciones fuera de esa configuracion requieren adaptacion.
- Para produccion no hay datos publicados de latencia, throughput ni estabilidad en bucle cerrado en robot fisico.
- El checkpoint `v1.0` no es compatible con el diseno de evaluacion original; la model card indica usar el checkpoint de la revision `d107984ca93a7a8fae35aa48753619d834d696d6` en un directorio separado para el formato anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo
- Informe tecnico (arXiv:2612.24933): https://arxiv.org/abs/2612.24933
- Proyecto: https://horizonrobotics.github.io/HWM/
- Codigo: https://github.com/HorizonRobotics/HWM
- Scripts de evaluacion: https://github.com/HorizonRobotics/HWM/tree/main/examples/benchmarks
- Coleccion de modelos HWM: https://huggingface.co/collections/HorizonRobotics/hwm
- Inicializador independiente del planificador (tag `planner-v1.0`): https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo/tree/planner-v1.0
- Checkpoint original (revision anterior): https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo/tree/d107984ca93a7a8fae35aa48753619d834d696d6
- Benchmark RoboDojo: https://github.com/RoboDojo-Benchmark/RoboDojo
