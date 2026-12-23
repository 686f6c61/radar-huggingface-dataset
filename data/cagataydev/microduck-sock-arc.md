# cagataydev/microduck-sock-arc

## Resumen

MicroDuck Sock Arc es una política de control para simulación robótica publicada por el usuario cagataydev dentro del MicroDuck Sock Challenge. Se distribuye como un grafo ONNX que reproduce la temporización de la mandíbula (jaw) de una simulación concreta del robot MicroDuck, con una duración de 12,08 segundos y un perfil que sigue ángulos simulados a 50 Hz con límites de −5° a 22° y 0,017 radianes por paso. El modelo no es un modelo de lenguaje ni un sistema de percepción: es una política de movimiento de una sola articulación, etiquetada como "standing jaw only".

Su relevancia es acotada y experimental. El propio autor advierte de que el grafo no puede recoger ni colocar un calcetín, carece de aproximación, marcha, seguimiento de cabeza o detección de agarre, y no ha sido validado en hardware real. La utilidad práctica se limita a servir como referencia de temporización fija y como ejemplo reproducible de integración en el flujo Teach → Find moves → Hub search del entorno de simulación MicroDuck, con 22 comprobaciones de cualificación incluidas en el repositorio.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y no declara licencia propia ni idiomas soportados. La gráfica de pie adapta la política VelStand de Pollen Robotics bajo Apache 2.0, mientras que el vídeo y el póster emplean geometría de Pollen Robotics recoloreada bajo CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política de control (adaptación de VelStand de Pollen Robotics); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; secuencia de control de 12,08 s a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible para el modelo; componentes derivados bajo Apache 2.0 (VelStand) y CC BY-NC-SA 4.0 (geometría y vídeo) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0,0 GB |
| Duracion de la skill | 12,08 s |
| Frecuencia de control | 50 Hz |
| Limites articulares | −5° a 22°, 0,017 rad/paso |
| Comprobaciones de cualificacion | 22 |

## Arquitectura y entrenamiento

La política se implementa como un grafo ONNX que reproduce la temporización de la mandíbula de una simulación Arc. El perfil sigue los ángulos simulados de la mandíbula a 50 Hz con los límites citados, y el cuerpo ejecuta VelStand con comando de marcha cero. El pico vacío dispone de 1,3 segundos para estabilizarse y sus diez últimas lecturas deben quedar en 4° o menos con postura y realimentación válidas. Un reset que borre acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida y puede diferir del objetivo anterior, y la pérdida de memoria recurrente por sí sola puede parecer un reinicio limpio. El último segundo del vídeo muestra la recuperación de la postura de pie.

El selector Newton asociado utiliza distancia estimada y tracción simulada para elegir dos trayectorias de almohadilla, con un pliegue compacto de 11 g y una marcha prescrita. La vista previa de pie emplea el movimiento 169 del conjunto A, mundo 71, como referencia fija de temporización. Arc, Bow y Edge comparten la misma temporización de mandíbula en sus ejemplos seleccionados, aunque sus controladores de simulación pueden elegir movimientos distintos. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO, dado que no se trata de un modelo entrenado sobre texto.

## Capacidades

- Reproducción de la temporización de la mandíbula de una simulación Arc concreta durante 12,08 segundos.
- Seguimiento de un perfil de ángulos de mandíbula a 50 Hz con límites de −5° a 22° y 0,017 rad/paso.
- Ejecución del cuerpo en modo VelStand con comando de marcha cero.
- Estabilización del pico vacío en 1,3 segundos con criterio de 4° o menos en las diez últimas lecturas.
- Cancelación de la reproducción ante un reset que borre acciones previas.
- Recuperación de la postura de pie en el último segundo de la secuencia.
- Cualificación mediante 22 comprobaciones de simulación incluidas en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de visión, audio, detección de agarre, aproximación, marcha ni seguimiento de cabeza.

## Casos de uso

- Referencia de temporización en simulación: usar el movimiento 169 del conjunto A, mundo 71, como patrón fijo para comparar la temporización de mandíbula de otras políticas Arc, Bow y Edge en el mismo entorno.
- Validación de cualificación de políticas: ejecutar las 22 comprobaciones de simulación del repositorio para verificar que una política candidata cumple los criterios de postura, realimentación y estabilización del pico.
- Docencia y demostración del flujo MicroDuck: pegar `cagataydev/microduck-sock-arc` en Teach → Find moves → Hub search, comprobar el nombre `sock-arc-jaw-only` y elegir Simulate para mostrar el ciclo completo de búsqueda, selección y reproducción de una skill.
- Pruebas de integración del reproductor ONNX: emplear el grafo como caso de prueba para validar la carga de manifiestos, la reproducción a 50 Hz y el manejo de resets en el runtime de simulación.
- Análisis de trayectorias articulares: utilizar el archivo de traza de ángulos (trajectory.json) para estudiar el perfil de −5° a 22° y comparar con trayectorias generadas por otros controladores.
- Depuración de memoria recurrente: reproducir el escenario en el que la pérdida de memoria recurrente simula un reinicio limpio para verificar que el sistema de control detecta y gestiona correctamente el reset.
- Evaluación del selector Newton: combinar la política con el selector Newton, que usa distancia estimada y tracción simulada para elegir dos trayectorias de almohadilla con un pliegue de 11 g y marcha prescrita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye 22 comprobaciones de cualificación de simulación (jaw/qualification.json) y una traza de ángulos (jaw/trajectory.json), pero no se proporcionan métricas comparativas de rendimiento, latencia ni tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el grafo ONNX es de tamano reducido, pero no se especifica el consumo de memoria.
- GPU recomendadas: no disponible; el pipeline es robotics y la ejecución se plantea en el entorno de simulación MicroDuck, no en GPU de propósito general.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado es el entorno MicroDuck (Teach → Find moves → Hub search, opción Simulate) y la carga del grafo ONNX en el runtime correspondiente; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la reproducción está fijada a 50 Hz durante 12,08 segundos.
- Advertencia de seguridad: el autor indica que mantener el movimiento desactivado y que "Run now" puede activar los motores; no hay validación en hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Duracion / control | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-arc (cagataydev) | Política ONNX de mandíbula, solo de pie | 12,08 s a 50 Hz, límites −5° a 22° | No disponible (componentes Apache 2.0 y CC BY-NC-SA 4.0) | Hugging Face, 0 descargas |
| Arc / Bow / Edge (mismos ejemplos del challenge) | Políticas de simulación del MicroDuck Sock Challenge | Comparten temporización de mandíbula; controladores distintos | No disponible | Referenciadas en el mismo challenge |
| VelStand (Pollen Robotics) | Política base de postura de pie | Base de la adaptación del grafo de pie | Apache 2.0 | Hugging Face (pollen-robotics/microduck-policies) |
| Newton selector | Selector de trayectorias de almohadilla | Elige dos trayectorias con distancia estimada y tracción simulada | No disponible | Incluido en el challenge |

## Limitaciones y advertencias

- El grafo solo reproduce la mandíbula en postura de pie; no puede recoger ni colocar un calcetín.
- Carece de aproximación, marcha, seguimiento de cabeza y detección de agarre.
- No ha sido validado en hardware real; las trayectorias de almohadilla no pueden operar un robot físico.
- El autor recomienda mantener el movimiento desactivado y advierte de que "Run now" puede activar los motores.
- Un reset que borre acciones previas cancela la reproducción, y la pérdida de memoria recurrente por sí sola puede parecer un reinicio limpio.
- La licencia del modelo no está declarada; los componentes derivados tienen restricciones Apache 2.0 y CC BY-NC-SA 4.0, esta última no comercial.
- No se declaran idiomas soportados ni datos de entrenamiento.
- El repositorio no tiene descargas ni likes, por lo que no hay evidencia de uso o validación por la comunidad.
- Riesgo de alucinación y sesgos: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-arc
- Vídeo de la simulación de pie: https://huggingface.co/cagataydev/microduck-sock-arc/resolve/main/jaw/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-arc/resolve/main/jaw/poster.jpg
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-arc/blob/main/manifest.json
- Traza de ángulos: https://huggingface.co/cagataydev/microduck-sock-arc/blob/main/jaw/trajectory.json
- Comprobaciones de cualificación: https://huggingface.co/cagataydev/microduck-sock-arc/blob/main/jaw/qualification.json
- Selector Newton: https://huggingface.co/cagataydev/microduck-sock-arc/tree/main/newton
- Visor 3D del challenge: https://cagataydev-microduck-sock-challenge.hf.space/newton/?policy=arc&set=A&world=71&view=3d
- Políticas VelStand de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio microduck_rl de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Descarga de todas las políticas de simulación y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
