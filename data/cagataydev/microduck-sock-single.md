# cagataydev/microduck-sock-single

## Resumen

`cagataydev/microduck-sock-single` es una política de simulación robótica publicada en Hugging Face por el usuario cagataydev, empaquetada como un grafo ONNX bajo la librería `microduck`. No es un modelo de lenguaje: el pipeline declarado es `robotics` y su función concreta es reproducir la temporada de movimiento (timing) de una mandíbula o pico (*beak*) durante 12,08 segundos en una simulación de pie, sin desplazamiento.

El repositorio ocupa 0,0 GB y contiene un ONNX raíz, un manifiesto, una traza de ángulos a 50 Hz, un fichero de cualificación con 22 comprobaciones de simulación y material de vídeo. La política adapta el controlador VelStand de Pollen Robotics (licencia Apache 2.0) para mantener el cuerpo erguido con comando de marcha nulo, mientras el pico sigue un perfil de ángulos limitado entre −5° y 22° con un máximo de 0,017 radianes por paso.

Su relevancia es acotada: se trata de un artefacto de demostración para el *MicroDuck Sock Challenge*, no de un modelo utilizable en producción ni en hardware real. El propio autor advierte de que no puede recoger ni colocar un calcetín, carece de aproximación, marcha, seguimiento de cabeza y detección de agarre, y no ha sido validado en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política de control (adaptación de VelStand de Pollen Robotics); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo de contexto; la política se ejecuta a 50 Hz durante 12,08 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en los metadatos; el grafo adapta VelStand bajo Apache 2.0 y el vídeo/póster usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Duracion de la skill | 12,08 s |
| Frecuencia de control | 50 Hz |
| Rango angular del pico | −5° a 22° |
| Limite de velocidad angular | 0,017 rad por paso |
| Criterio de asentamiento | 10 lecturas finales ≤ 4° con postura y realimentación válidas, tras 1,3 s de asentamiento |

## Arquitectura y entrenamiento

La política se distribuye como un grafo ONNX que reproduce la temporada de la mandíbula de una simulación *Single*. El cuerpo se controla con VelStand (adaptado del repositorio `pollen-robotics/microduck-policies`, Apache 2.0) con comando de marcha a cero, de modo que el robot permanece de pie mientras el pico ejecuta el perfil angular. El perfil sigue los ángulos simulados a 50 Hz con los límites citados (−5° a 22°, 0,017 rad/paso).

El repositorio incluye un selector Newton que emplea distancia estimada y tracción simulada para elegir dos trayectorias de almohadilla (*pad paths*), usando el movimiento 145 de *set A, world 30* como referencia fija de temporada. Los ejemplos Arc, Bow y Edge comparten la misma temporada de mandíbula, aunque sus controladores de simulación pueden elegir movimientos distintos. La prueba Newton usa un pliegue compacto de 11 g y una marcha prescrita. No se documenta el proceso de entrenamiento (número de tokens, episodios, algoritmo de RL, composición del dataset) ni si hubo ajuste fino o destilación; esos datos figuran como no disponibles.

## Capacidades

- Reproducción de la temporada de movimiento de una mandíbula/pico en simulación durante 12,08 s.
- Mantenimiento de postura erguida mediante VelStand con comando de marcha nulo.
- Seguimiento de un perfil angular acotado (−5° a 22°) a 50 Hz con límite de 0,017 rad/paso.
- Gestión de reinicios: un reset que borra acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida.
- Cualificación automática con 22 comprobaciones de simulación y criterio de asentamiento (10 lecturas ≤ 4°).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre.

## Casos de uso

- Demostración educativa de control de mandíbula en simulación: cargar el ONNX en el panel *Teach → Find moves → Hub search* con el nombre `cagataydev/microduck-sock-single`, verificar la skill `sock-single-jaw-only` y ejecutar *Simulate* para observar la temporada de 12,08 s.
- Referencia de temporada para comparar políticas: el movimiento 145 de *set A, world 30* sirve como línea base fija frente a las variantes Arc, Bow y Edge.
- Validación de pipelines de cualificación: el fichero `jaw/qualification.json` con 22 comprobaciones permite integrar el artefacto en un test de regresión de simulación que verifique el criterio de asentamiento (≤ 4° en las 10 últimas lecturas).
- Análisis cinemático offline: la traza `jaw/trajectory.json` a 50 Hz permite estudiar el perfil angular y los límites de velocidad sin ejecutar el simulador.
- Estudio del selector Newton: reproducir la elección de dos trayectorias de almohadilla a partir de distancia estimada y tracción simulada con el pliegue de 11 g y marcha prescrita.
- Material docente sobre control híbrido postura + efector: ilustra cómo un controlador de equilibrio (VelStand) convive con una política de efector acotada en ángulo y velocidad.
- Prototipado de interfaz de reproducción: el vídeo `jaw/replay.mp4` y el póster sirven como referencia visual del comportamiento esperado antes de ejecutar la simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la cualificación de simulación con 22 comprobaciones y el criterio de asentamiento descrito (10 lecturas finales ≤ 4° tras 1,3 s), sin métricas comparativas frente a otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX de control, no un modelo de pesos masivos.
- GPU recomendadas: no disponible; la ejecución se realiza en el simulador MicroDuck, no se documenta requisito de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño nulo del repositorio, aunque no se especifica hardware mínimo.
- Opciones de despliegue: el propio simulador MicroDuck (flujo *Teach → Find moves → Hub search* → *Simulate*), el visor 3D y el selector Newton del espacio de Hugging Face del reto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles; la política se ejecuta a 50 Hz durante 12,08 s en simulación.
- Advertencia de seguridad: *Run now* puede activar motores; el autor indica mantener el movimiento deshabilitado y que no existe validación en hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-sock-single | Política ONNX de simulación (mandíbula) | no disponible | no aplica | 22 comprobaciones de simulación; asentamiento ≤ 4° | no disponible (adapta VelStand Apache 2.0; vídeo CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| pollen-robotics/microduck-policies | Políticas de referencia MicroDuck | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| cagataydev/microduck-sock-models | Conjunto de políticas de simulación + visor 3D | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Variantes Arc, Bow y Edge del reto | Políticas de simulación con la misma temporada de mandíbula | no disponible | no aplica | no disponible | no disponible | Espacio de Hugging Face del reto |

## Limitaciones y advertencias

- No puede recoger ni colocar un calcetín: carece de aproximación, marcha, seguimiento de cabeza y detección de agarre.
- Solo funciona en simulación; no hay validación en hardware y las trayectorias de almohadilla no pueden operar un robot real.
- Mantener el movimiento deshabilitado: *Run now* puede activar motores.
- Un reset que borra acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida y puede diferir del objetivo anterior.
- Perder solo la memoria recurrente puede parecer un reinicio limpio, lo que introduce ambigüedad en la detección de resets.
- La licencia del artefacto no está declarada en los metadatos; el grafo adapta VelStand bajo Apache 2.0, pero el vídeo y el póster usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0, que restringe el uso comercial de ese material.
- El selector Newton emplea una marcha prescrita y un pliegue de 11 g; sus conclusiones no son extrapolables a otras cargas o terrenos.
- Sin datos de sesgo, alucinación o idioma: no aplican por no ser un modelo de lenguaje, pero tampoco hay información sobre robustez frente a variaciones de simulación.
- Repositorio sin descargas ni likes y con tamaño de 0,0 GB: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-single
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-single/blob/main/manifest.json
- Traza de ángulos: https://huggingface.co/cagataydev/microduck-sock-single/blob/main/jaw/trajectory.json
- Cualificación de simulación: https://huggingface.co/cagataydev/microduck-sock-single/blob/main/jaw/qualification.json
- Vídeo de reproducción: https://huggingface.co/cagataydev/microduck-sock-single/resolve/main/jaw/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-single/resolve/main/jaw/poster.jpg
- Selector Newton: https://huggingface.co/cagataydev/microduck-sock-single/tree/main/newton
- Visor 3D del reto (set A, world 30): https://cagataydev-microduck-sock-challenge.hf.space/newton/?policy=single&set=A&world=30&view=3d
- Políticas MicroDuck de Pollen Robotics (Apache 2.0): https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Geometría MicroDuck RL (CC BY-NC-SA 4.0): https://github.com/pollen-robotics/microduck_rl
- Descarga de todas las políticas de simulación y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
