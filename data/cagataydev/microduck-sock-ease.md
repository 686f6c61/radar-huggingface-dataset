# cagataydev/microduck-sock-ease

## Resumen

Ease es una política de control robótico para el reto MicroDuck Sock Challenge, publicada por el usuario cagataydev. Se distribuye como un grafo ONNX que reproduce la temporización del pico (jaw) de una única simulación de Ease, pensada para ejecutarse en el simulador MicroDuck basado en MuJoCo. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de simulación de robótica con un alcance funcional muy acotado.

El propio autor advierte de que la política solo ejecuta la mandíbula en posición de pie (standing jaw only): no puede recoger ni colocar un calcetín, no incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre, y no ha sido validada en hardware. La skill dura 11 segundos y se reproduce a 50 Hz con ángulos de mandíbula limitados entre −5° y 22° y un máximo de 0,017 radianes por paso.

Su relevancia es limitada y de nicho: sirve como ejemplo reproducible de una política de simulación para el reto MicroDuck, con trazas, comprobaciones de cualificación y un visor 3D asociados. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política de control (adaptación de Pollen Robotics VelStand para el cuerpo en pie; perfil de mandíbula a 50 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en los metadatos del repo; el grafo adapta VelStand bajo Apache 2.0 y los vídeos/geometría usan CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (grafo raíz) más ficheros auxiliares JSON: manifest, trajectory, qualification y policy |

## Arquitectura y entrenamiento

La política se compone de un grafo ONNX que reproduce la temporización del pico de una simulación concreta de Ease. El perfil de mandíbula sigue los ángulos simulados a 50 Hz, con límites de −5° a 22° y un incremento máximo de 0,017 radianes por paso. El cuerpo ejecuta VelStand con comando de marcha nulo. Un reinicio que borre acciones previas cancela la reproducción, y el primer objetivo de reinicio parte de la posición medida, que puede diferir del objetivo anterior.

El grafo de posición de pie adapta Pollen Robotics VelStand bajo licencia Apache 2.0. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RL, RLHF o DPO; se trata de una política de control derivada de una simulación, no de un modelo entrenado sobre corpus de texto.

## Capacidades

- Reproducción de la temporización de la mandíbula (jaw) de una simulación de Ease durante 11 segundos.
- Control del cuerpo en modo VelStand con comando de marcha cero.
- Perfil de ángulos de mandíbula a 50 Hz con límites de −5° a 22° y 0,017 rad/paso.
- Estabilización del pico vacío en 1,3 segundos; las diez últimas lecturas deben quedar en 4° o menos con postura y realimentación válidas.
- Ejecución dentro del simulador MicroDuck (MuJoCo) con percepción y controlador de cuerpo aportados por el simulador.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre.

## Casos de uso

- Reproducción de una simulación de referencia: cargar `cagataydev/microduck-sock-ease` en Teach → Find moves → Hub search, marcar `sock-ease-jaw-only` y elegir Simulate para reproducir los 11 segundos de la política y comparar la traza de ángulos con `jaw/trajectory.json`.
- Validación de comprobaciones de cualificación: usar `jaw/qualification.json` (22 comprobaciones de simulación) para verificar que el pico vacío se estabiliza en 1,3 segundos con las diez últimas lecturas en 4° o menos.
- Integración en el simulador en vivo: emplear `policy.json` con el simulador alojado en `cagataydev-microduck-sock-challenge.hf.space` (parámetro `open=kit&policy=ease`) para ejecutar la política sobre la escena del reto con la tira recortada de 60 mm centrada a 65 mm de la línea de los dedos del pie (semilla 1015108).
- Estudio de la adaptación de VelStand: analizar cómo el grafo de posición de pie adapta la política de Pollen Robotics bajo Apache 2.0 y comparar la traza de pie con la traza de mandíbula.
- Base para desarrollos posteriores del reto: partir de este artefacto como ejemplo mínimo de política ONNX con manifest, traza y comprobaciones, para construir políticas que sí incluyan aproximación, marcha y agarre.
- Documentación y depuración de reinicios: comprobar el comportamiento descrito por el autor (un reinicio que borra acciones previas cancela la reproducción; el primer objetivo parte de la posición medida) en el simulador antes de diseñar políticas con memoria recurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta comprobaciones de cualificación de la simulación (22 checks en `jaw/qualification.json`) y la duración de la skill (11 segundos), sin métricas comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un grafo ONNX de control y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponible; la ejecución descrita se realiza en el simulador MicroDuck (MuJoCo) y en el simulador en vivo alojado en Hugging Face Spaces.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: simulador MicroDuck (MuJoCo), visor 3D y simulador en vivo del reto; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el perfil de mandíbula se reproduce a 50 Hz y la skill dura 11 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-sock-ease | Política ONNX de simulación (mandíbula en pie) | no disponible | no disponible | 22 checks de cualificación; sin benchmarks | no disponible en metadatos (adaptación Apache 2.0; vídeos CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| Pollen Robotics VelStand (microduck-policies) | Política de control para MicroDuck | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| cagataydev/microduck-sock-models | Conjunto de políticas de simulación y visor 3D | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo ejecuta la mandíbula en posición de pie: no puede recoger ni colocar un calcetín, y carece de aproximación, marcha, seguimiento de cabeza y detección de agarre.
- El autor indica explícitamente que no hay validación en hardware; mantener el movimiento deshabilitado y tener en cuenta que Run now puede activar motores.
- En la colocación descrita (tira de 60 mm centrada a 65 mm de la línea de los dedos del pie, semilla 1015108), la mandíbula detallada tocó la carcasa de la cabeza y ninguna de las dos mandíbulas completó un ciclo limpio en ese arranque.
- Un reinicio que borre acciones previas cancela la reproducción; el primer objetivo de reinicio parte de la posición medida y puede diferir del objetivo anterior. Perder solo la memoria recurrente puede parecer un reinicio limpio.
- La licencia del repositorio no está disponible en los metadatos; el grafo adapta VelStand bajo Apache 2.0 y los vídeos y la geometría recogidos usan CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos materiales.
- No hay datos de sesgos, alucinación ni cobertura lingüística porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-ease
- Simulador en vivo: https://cagataydev-microduck-sock-challenge.hf.space/?open=kit&policy=ease
- Políticas y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
- Políticas de Pollen Robotics (VelStand): https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio de geometría MicroDuck RL: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Recursos del repo: `jaw/replay.mp4`, `jaw/poster.jpg`, `manifest.json`, `jaw/trajectory.json`, `jaw/qualification.json`, `policy.json`
