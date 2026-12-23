# cagataydev/microduck-sock-edge

## Resumen

microduck-sock-edge es un modelo ONNX de simulación robótica publicado por el usuario cagataydev dentro del denominado MicroDuck Sock Challenge. No es un modelo de lenguaje ni un sistema de percepción general: es un grafo ONNX que reproduce la temporización del pico (jaw) de una única simulación de robot MicroDuck en posición de pie, con una duración de 12,08 segundos y una frecuencia de 50 Hz.

El modelo está etiquetado con el pipeline `robotics` y la librería `microduck`, y su propósito declarado es servir como referencia fija de temporización en un panel de simulación. El propio autor advierte de que el modelo no puede coger ni colocar un calcetín, no incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre, y no ha sido validado en hardware real. Su relevancia es, por tanto, muy acotada: documentar y reproducir una trayectoria concreta de mandíbula dentro de un entorno de simulación.

El repositorio tiene un tamaño de 0,0 GB, sin descargas ni likes en el momento de la consulta, y no declara licencia ni idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de simulación robótica (perfil de ángulos de mandíbula a 50 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos; el grafo adapta VelStand de Pollen Robotics bajo Apache 2.0 y el vídeo/póster usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (grafo raíz), con manifiesto JSON, traza de ángulos y fichero de cualificación |

## Arquitectura y entrenamiento

El modelo no es una red neuronal entrenada con un corpus de texto, sino un grafo ONNX que reproduce una trayectoria de mandíbula simulada. La documentación indica que el perfil sigue los ángulos de mandíbula simulados a 50 Hz, con límites de −5° a 22° y 0,017 radianes por paso. El cuerpo ejecuta VelStand con comando de marcha cero, y el pico vacío dispone de 1,3 segundos para estabilizarse: sus diez últimas lecturas deben quedar en 4° o menos con postura y retroalimentación válidas.

El grafo de pie adapta Pollen Robotics VelStand bajo Apache 2.0, y el vídeo y el póster emplean geometría de Pollen Robotics recoloreada bajo CC BY-NC-SA 4.0. La documentación menciona además un selector Newton que utiliza distancia estimada y tracción simulada para elegir dos trayectorias de almohadilla, pero aclara que esas trayectorias no pueden operar un robot real. No se proporcionan datos sobre número de parámetros, tokens de entrenamiento, composición del dataset ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Reproducción de la temporización del pico de una simulación concreta de robot MicroDuck.
- Perfil de ángulos de mandíbula a 50 Hz con límites de −5° a 22° y 0,017 radianes por paso.
- Ejecución de VelStand con comando de marcha cero durante la reproducción.
- Compatibilidad con el flujo Teach → Find moves → Hub search del panel de simulación, identificando la habilidad como sock-edge-jaw-only.
- Duración fija de la habilidad: 12,08 segundos.
- Cancelación de la reproducción si un reinicio borra acciones previas.
- No incluye aproximación, marcha, seguimiento de cabeza, detección de agarre ni capacidad de coger o colocar objetos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Referencia de temporización en simulación: el grafo sirve como referencia fija de la temporización de mandíbula (movimiento 375 del conjunto C, mundo 88) para comparar controladores de simulación que elijan movimientos distintos.
- Validación de perfiles de mandíbula: los 22 checks de simulación incluidos en el fichero de cualificación permiten comprobar que un perfil de pico cumple los límites de ángulo y la ventana de estabilización de 1,3 segundos.
- Integración en el panel de simulación: al pegar el identificador en Teach → Find moves → Hub search y seleccionar Simulate, se reproduce la habilidad de 12,08 segundos sin activar motores.
- Depuración de reinicios: la regla de cancelación cuando un reinicio borra acciones previas permite probar el comportamiento del controlador ante pérdida de memoria recurrente.
- Análisis de trayectorias: la traza de ángulos en JSON y el manifiesto permiten inspeccionar la evolución de la mandíbula y compararla con otros perfiles Arc, Bow o Edge que comparten la misma temporización.
- Documentación de referencia para el reto: el vídeo de simulación de pie y el póster sirven como material reproducible del MicroDuck Sock Challenge, con la advertencia explícita de que no hay validación en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentación solo menciona 22 comprobaciones de simulación recogidas en el fichero de cualificación, sin métricas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se declara tamaño de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el grafo ONNX está pensado para ejecutarse dentro del panel de simulación MicroDuck (flujo Teach → Find moves → Hub search, opción Simulate). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la única referencia temporal es la duración fija de 12,08 segundos de la habilidad y la frecuencia de 50 Hz del perfil de ángulos.
- Advertencia de seguridad: la documentación indica mantener el movimiento deshabilitado y que Run now puede activar motores; no hay validación en hardware.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con modelos comparables. La documentación menciona otros perfiles del mismo reto (Arc, Bow y Edge) que comparten la temporización de mandíbula en sus ejemplos seleccionados, pero no se proporcionan parámetros, contexto, rendimiento ni licencia de cada uno.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-edge | no disponible | no disponible | no disponible | no disponible en metadatos | Hugging Face (cagataydev/microduck-sock-edge) |
| Arc / Bow / Edge (mismo reto) | no disponible | no disponible | no disponible | no disponible | Referenciados en la documentación del reto |
| VelStand (Pollen Robotics) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (pollen-robotics/microduck-policies) |

## Limitaciones y advertencias

- El modelo solo reproduce la temporización del pico en una simulación concreta; no puede coger ni colocar un calcetín.
- No incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre.
- No ha sido validado en hardware real; la documentación recomienda mantener el movimiento deshabilitado.
- Las trayectorias de almohadilla del selector Newton no pueden operar un robot real.
- La licencia no está declarada en los metadatos de Hugging Face; el grafo adapta VelStand bajo Apache 2.0, pero el vídeo y el póster usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0, lo que puede restringir el uso comercial de esos materiales.
- La pérdida de memoria recurrente puede parecer un reinicio limpio, lo que introduce ambigüedad en la cancelación de la reproducción.
- El primer objetivo de reinicio parte de la posición medida y puede diferir del objetivo anterior.
- No se declaran idiomas soportados ni sesgos conocidos; no aplica el riesgo de alucinación propio de los modelos de lenguaje, pero sí la ausencia de garantías de comportamiento fuera del entorno simulado.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que limita la evidencia externa sobre su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-edge
- Vídeo de simulación de pie: https://huggingface.co/cagataydev/microduck-sock-edge/resolve/main/jaw/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-edge/resolve/main/jaw/poster.jpg
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-edge/blob/main/manifest.json
- Traza de ángulos: https://huggingface.co/cagataydev/microduck-sock-edge/blob/main/jaw/trajectory.json
- Comprobaciones de simulación: https://huggingface.co/cagataydev/microduck-sock-edge/blob/main/jaw/qualification.json
- Selector Newton: https://huggingface.co/cagataydev/microduck-sock-edge/tree/main/newton
- Visor 3D del reto (conjunto C, mundo 88): https://cagataydev-microduck-sock-challenge.hf.space/newton/?policy=edge&set=C&world=88&view=3d
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio microduck_rl de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Descarga de todas las políticas de simulación y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
