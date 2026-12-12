# ishitag925/pi05-bee-frame-pickup-yaw7-300-full-20261106

## Resumen

Pi0.5 bee-frame pickup es un ajuste fino del modelo de politica robotica pi0.5 de Physical Intelligence, publicado por el usuario ishitag925 en Hugging Face. El modelo esta entrenado para una tarea concreta de manipulacion robotica: la recogida de un marco de abeja (bee frame) con un brazo robotico Piper-X, segun se deduce del identificador del repositorio y de las etiquetas asociadas. Se distribuye a traves de la libreria openpi, la implementacion oficial de Physical Intelligence para modelos de vision-lenguaje-accion (VLA).

El repositorio es eminentemente practico: contiene los pesos de la politica ajustada, los activos de normalizacion y checkpoints intermedios publicados cada 500 actualizaciones del optimizador. No incluye una evaluacion sobre conjunto de validacion independiente, y el propio autor advierte de que la perdida de entrenamiento no demuestra el exito de la politica en el mundo real. Es, por tanto, un artefacto de investigacion y reproduccion, no un modelo listo para produccion.

Su relevancia actual reside en que ejemplifica el flujo de trabajo de ajuste fino de modelos VLA de codigo abierto para tareas de robotica especificas, con recetas reproducibles (run_config.json, project_config.py) y checkpoints versionados. La informacion publica disponible es escasa: no se detallan arquitectura, numero de parametros, contexto ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision-lenguaje-accion pi0.5, ajustado con OpenPI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints bajo `checkpoints/STEP/` con activos de normalizacion) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, la politica de vision-lenguaje-accion de Physical Intelligence, y se ha ajustado fino con la implementacion oficial OpenPI. La model card no detalla la arquitectura interna (tipo de transformer, mecanismo de atencion, tokenizacion de acciones ni estrategia de fusion vision-lenguaje), por lo que esos datos deben consultarse en la documentacion de pi0.5 y de OpenPI.

El entrenamiento se realizo sobre el dataset ishitag925/bee-frame-pickup-yaw7-300-center-right-wrist-lerobot, con camaras center, right y wrist, y 300 episodios segun el nombre del dataset. Los checkpoints se publican cada 500 actualizaciones del optimizador bajo `checkpoints/STEP/`, con etiquetas `step-STEP` correspondientes. Cada checkpoint incluye los parametros completos de la politica y los activos de normalizacion; el estado del optimizador se conserva fuera del repositorio (en MIT) para poder reanudar el entrenamiento. No existe una particion de evaluacion reservada, y el autor advierte explicitamente de que la perdida de entrenamiento no constituye una prueba de exito de la politica. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea de recogida de marco de abeja con brazo Piper-X.
- Procesamiento multimodal de entrada: imagenes de camaras center, right y wrist, junto con el estado del robot.
- Politica de vision-lenguaje-accion ajustada, no un modelo de proposito general.
- Reanudacion del entrenamiento desde checkpoints intermedios (estado del optimizador conservado externamente).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingue, thinking mode, vision general, audio ni codigo.

## Casos de uso

- Reproduccion de experimentos de robotica: el repositorio incluye run_config.json y project_config.py, lo que permite replicar exactamente la receta de ajuste fino sobre el dataset bee-frame-pickup-yaw7-300.
- Evaluacion comparativa de checkpoints: al publicarse cada 500 actualizaciones, se pueden comparar curvas de rendimiento entre pasos para estudiar la evolucion del aprendizaje.
- Reanudacion de entrenamiento: el estado del optimizador conservado en MIT permite continuar el ajuste fino desde cualquier checkpoint intermedio.
- Transferencia a tareas de pick-and-place: la politica ajustada sirve como punto de partida para tareas similares de recogida con brazos Piper-X en entornos de laboratorio.
- Investigacion en VLA: util como caso de estudio de ajuste fino de pi0.5 con OpenPI sobre datos LeRobot.
- Validacion de pipelines de datos: el dataset asociado (LeRobot, camaras center/right/wrist) permite probar herramientas de conversion, normalizacion y carga de datos roboticos.
- Demostraciones de laboratorio: despliegue en un banco de pruebas con brazo Piper-X para visualizar el comportamiento de la politica ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no existe una particion de evaluacion reservada y que la perdida de entrenamiento no establece el exito de la politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia a traves de la libreria openpi; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 2998,3 GB, lo que exige almacenamiento considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-bee-frame-pickup-yaw7-300-full-20261106 | no disponible | no disponible | sin evaluacion publicada | no disponible | Hugging Face (openpi) |
| pi0.5 base (Physical Intelligence) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible en la informacion |
| Otros ajustes finos de pi0.5 en OpenPI | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay conjunto de validacion reservado; el exito de la politica no esta demostrado.
- Perdida de entrenamiento no concluyente: el autor advierte que la perdida no equivale a rendimiento en el mundo real.
- Especificidad de tarea: el modelo esta ajustado para la recogida de marco de abeja con un brazo Piper-X y camaras concretas; su generalizacion a otras tareas o configuraciones no esta documentada.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: no se documenta soporte multilingue.
- Sesgos: no se documentan sesgos conocidos, pero al ser un ajuste fino sobre un dataset limitado (300 episodios) puede heredar sesgos de la distribucion de datos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero la politica puede generar acciones no validas fuera de la distribucion de entrenamiento.
- Tamano del repositorio: 2998,3 GB dificultan la descarga y el almacenamiento local.
- Estado del optimizador fuera del repositorio: la reanudacion exacta del entrenamiento requiere acceso a los ficheros conservados en MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishitag925/pi05-bee-frame-pickup-yaw7-300-full-20261106
- Dataset asociado: https://huggingface.co/datasets/ishitag925/bee-frame-pickup-yaw7-300-center-right-wrist-lerobot
- OpenPI (Physical Intelligence): no disponible en la informacion proporcionada
- Documentacion de pi0.5: no disponible en la informacion proporcionada
