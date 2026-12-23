# cagataydev/microduck-sock-furl

## Resumen

Furl es una política de control robótico en formato ONNX publicada por el usuario cagataydev dentro del "MicroDuck Sock Challenge", un reto de simulación con el robot MicroDuck en el simulador MuJoCo. El artefacto no es un modelo de lenguaje ni un modelo generativo: es una política que reproduce la temporización de la mandíbula (jaw) de una simulación concreta de Furl, pensada para visualizarse en un panel de control (dashboard) y ejecutarse en el simulador en vivo.

La política está limitada explícitamente a "standing jaw only": solo controla la mandíbula mientras el cuerpo permanece de pie con el comando de marcha a cero. No incorpora aproximación, locomoción, seguimiento de cabeza ni detección de agarre, y no puede recoger ni colocar un calcetín. La habilidad dura 11 segundos y se ejecuta a 50 Hz siguiendo un perfil de ángulos de mandíbula entre −5° y 22° con un límite de 0,017 radianes por paso.

Su relevancia es acotada: sirve como ejemplo reproducible de una política de simulación para el reto MicroDuck Sock, con trazas y comprobaciones de calificación publicadas, pero no tiene validación en hardware ni aplicaciones fuera del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control robótico exportada a ONNX (grafo de inferencia para control de mandíbula) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible en la ficha de Hugging Face; el grafo adapta VelStand de Pollen Robotics bajo Apache 2.0 y los recursos visuales usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (grafo raíz) y JSON (policy.json, manifest.json, trajectory.json, qualification.json) |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX de inferencia que reproduce la temporización de la mandíbula de una simulación concreta de Furl. El perfil de salida sigue los ángulos de mandíbula simulados a 50 Hz, con límites de −5° a 22° y un máximo de 0,017 radianes por paso. El cuerpo ejecuta VelStand con comando de marcha cero, y el grafo de "standing" adapta la política VelStand de Pollen Robotics (Apache 2.0).

No se dispone de información sobre el proceso de entrenamiento: no se indica número de episodios, algoritmo de RL, composición de datos ni si hubo ajuste fino. La model card describe únicamente el comportamiento de reproducción y las condiciones de calificación: el pico vacío tiene 1,3 segundos para estabilizarse y sus diez últimas lecturas deben quedar en 4° o menos con postura y realimentación válidas. Un reset que borre acciones previas cancela la reproducción, y el primer objetivo de reset parte de la posición medida, que puede diferir del objetivo anterior.

## Capacidades

- Reproducción de la temporización de la mandíbula de una simulación concreta de Furl durante 11 segundos a 50 Hz.
- Control de ángulos de mandíbula dentro de los límites −5° a 22° y 0,017 rad/paso.
- Ejecución sobre el cuerpo en modo VelStand con comando de marcha cero.
- Visualización en el panel de simulación del reto MicroDuck Sock (Teach → Find moves → Hub search → Simulate).
- Ejecución en el simulador en vivo mediante policy.json.
- No soporta: aproximación, marcha, seguimiento de cabeza, detección de agarre, recogida ni colocación de objetos.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Reproducción de una habilidad de referencia en el panel de simulación: cargar `cagataydev/microduck-sock-furl`, verificar el nombre `sock-furl-jaw-only` y pulsar Simulate para observar 11 segundos de movimiento de mandíbula con el cuerpo en VelStand.
- Validación de la calificación de la habilidad: ejecutar las 22 comprobaciones de simulación del archivo qualification.json para verificar que el pico vacío se estabiliza en 1,3 segundos con lecturas finales de 4° o menos.
- Análisis de trazas de ángulos: usar trajectory.json para estudiar el perfil de mandíbula a 50 Hz y compararlo con los límites de −5° a 22° y 0,017 rad/paso.
- Integración en el simulador en vivo: cargar policy.json en el simulador del reto (hf.space) con el parámetro `policy=furl` para reproducir la misma habilidad en el entorno interactivo.
- Depuración de condiciones de reset: comprobar cómo un reset que borra acciones previas cancela la reproducción y cómo el primer objetivo de reset parte de la posición medida.
- Estudio de adaptación de políticas: analizar cómo el grafo de "standing" adapta VelStand de Pollen Robotics (Apache 2.0) para un control de mandíbula concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta criterios de calificación cualitativos: 22 comprobaciones de simulación, estabilización del pico vacío en 1,3 segundos, lecturas finales de 4° o menos y límites de ángulo de −5° a 22° con 0,017 rad/paso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB y no se detallan parámetros del grafo ONNX).
- GPU recomendadas: no disponible; al ser una política ONNX de control de mandíbula, la inferencia es ligera y puede ejecutarse en CPU, aunque no se especifica.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, aunque no hay datos oficiales.
- Opciones de despliegue: ejecución del grafo ONNX en el panel de simulación del reto MicroDuck Sock y en el simulador en vivo (hf.space); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput estimados: no disponible; el perfil se ejecuta a 50 Hz durante 11 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagataydev/microduck-sock-furl | Política ONNX de control de mandíbula (simulación) | no disponible | no aplica | no disponible (adapta VelStand Apache 2.0; recursos visuales CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| Pollen Robotics VelStand (microduck-policies) | Política de locomoción/standing para MicroDuck | no disponible | no aplica | Apache 2.0 | Hugging Face (pollen-robotics/microduck-policies) |
| cagataydev/microduck-sock-models | Conjunto de políticas de simulación del reto | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Solo controla la mandíbula con el cuerpo en modo standing (VelStand, marcha cero); no puede recoger ni colocar un calcetín.
- No incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre.
- No tiene validación en hardware; solo se ha probado en simulación.
- La ejecución de "Run now" puede activar motores; la model card recomienda mantener el movimiento desactivado.
- Un reset que borre acciones previas cancela la reproducción; perder solo la memoria recurrente puede parecer un reinicio limpio.
- El primer objetivo de reset parte de la posición medida y puede diferir del objetivo anterior.
- En la colocación descrita (tira recortada de 60 mm centrada a 65 mm de la línea de los dedos, semilla 1015108), la mandíbula detallada tocó la carcasa de la cabeza y ninguna mandíbula completó un ciclo limpio.
- La licencia del artefacto no está indicada en la ficha de Hugging Face; el grafo adapta VelStand bajo Apache 2.0 y los recursos visuales usan geometría de Pollen Robotics bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos recursos.
- Riesgo de alucinación y sesgos: no aplica (no es un modelo generativo de texto).

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-furl
- Simulador en vivo: https://cagataydev-microduck-sock-challenge.hf.space/?open=kit&policy=furl
- Vídeo de la simulación: https://huggingface.co/cagataydev/microduck-sock-furl/resolve/main/jaw/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-furl/resolve/main/jaw/poster.jpg
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-furl/blob/main/manifest.json
- Traza de ángulos: https://huggingface.co/cagataydev/microduck-sock-furl/blob/main/jaw/trajectory.json
- Comprobaciones de simulación: https://huggingface.co/cagataydev/microduck-sock-furl/blob/main/jaw/qualification.json
- Política para el simulador: https://huggingface.co/cagataydev/microduck-sock-furl/resolve/main/policy.json
- Políticas VelStand de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio microduck_rl de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Conjunto de políticas y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
