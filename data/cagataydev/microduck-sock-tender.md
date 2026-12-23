# cagataydev/microduck-sock-tender

## Resumen

`cagataydev/microduck-sock-tender` es un artefacto de simulación robótica publicado por el usuario cagataydev dentro del denominado MicroDuck Sock Challenge. Se trata de un grafo ONNX que reproduce la temporización de la mandíbula (jaw) de una única simulación de un robot MicroDuck en posición de pie, entrenada sobre el simulador MuJoCo. No es un modelo de lenguaje ni un sistema de visión: es una política de control de bajo nivel para un actuador concreto.

El alcance es deliberadamente mínimo: el modelo solo ejecuta la secuencia de apertura y cierre del pico durante 9 segundos, sin capacidad de caminar, aproximarse, rastrear la cabeza ni detectar agarre. La model card advierte explícitamente de que no puede recoger ni colocar un calcetín y de que no existe validación en hardware real.

Su relevancia es acotada pero ilustrativa: sirve como ejemplo reproducible de cómo empaquetar una política de control (ONNX + manifiesto + traza de ángulos + verificaciones de cualificación) para el visor y el simulador en vivo del proyecto, y como caso de estudio de adaptación de una política base (Pollen Robotics VelStand) a una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de control (política de simulación); no es un transformer ni una red neuronal generativa documentada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; política de control de horizonte fijo de 9 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible en los metadatos del repo; la política base VelStand es Apache 2.0 y la geometría reutilizada es CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (grafo raíz) más ficheros auxiliares JSON (`manifest.json`, `policy.json`, `jaw/trajectory.json`, `jaw/qualification.json`) |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX que actúa como política de control para la mandíbula del robot MicroDuck en el simulador MuJoCo. La model card indica que el grafo de pie adapta la política VelStand de Pollen Robotics (Apache 2.0), con el cuerpo ejecutando VelStand con comando de caminata nulo. La política reproduce un perfil de ángulos de mandíbula muestreado a 50 Hz, con límites de −5° a 22° y una tasa máxima de 0,017 radianes por paso.

No se documenta el número de parámetros, la arquitectura interna de la red, el volumen de datos de entrenamiento ni si hubo ajuste fino supervisado, refuerzo o destilación. La model card sí detalla el procedimiento de cualificación: 22 comprobaciones de simulación, un tiempo de asentamiento de 1,3 segundos para el pico vacío, y la exigencia de que las diez últimas lecturas queden en 4° o menos con postura y realimentación válidas. Un reinicio que borre acciones previas cancela la reproducción, y el primer objetivo tras el reinicio parte de la posición medida, que puede diferir del objetivo anterior. La pérdida de memoria recurrente por sí sola puede parecer un arranque limpio.

## Capacidades

- Control de la mandíbula (jaw) del robot MicroDuck en simulación, con perfil de ángulos a 50 Hz durante 9 segundos.
- Reproducción de la temporización del pico de una simulación concreta (semilla 1015108, tira recortada de 60 mm centrada a 65 mm de la línea de los dedos del pie).
- Ejecución del cuerpo en modo VelStand con comando de caminata nulo.
- Cualificación automática mediante 22 comprobaciones de simulación y traza de ángulos exportada.
- Integración con el visor y el simulador en vivo del proyecto mediante `policy.json`.
- No soporta: recogida o colocación de objetos, aproximación, caminata, seguimiento de cabeza, detección de agarre, tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Reproducción de una traza de simulación: cargar `cagataydev/microduck-sock-tender` en Teach → Find moves → Hub search, seleccionar la habilidad `sock-tender-jaw-only` y ejecutar Simulate para revisar los 9 segundos de movimiento de mandíbula y la recuperación de pie del último segundo.
- Validación de un pipeline de cualificación: usar `jaw/qualification.json` y `jaw/trajectory.json` como referencia para comprobar que un nuevo controlador cumple los umbrales de asentamiento (1,3 s, 4° en las diez últimas lecturas, tasa de 0,017 rad/paso).
- Depuración de integración con el simulador en vivo: emplear `policy.json` en el simulador alojado en Hugging Face Spaces para verificar que la carga de políticas externas y el centrado de la tira recortada (60 mm a 65 mm de la línea de los dedos) funcionan como se espera.
- Estudio de adaptación de políticas base: comparar el grafo de pie derivado de VelStand con la política original de Pollen Robotics para entender cómo se traslada una política de locomoción a una tarea de manipulación con un solo actuador.
- Docencia y demostración de control robótico simulado: ilustrar límites de seguridad (mantener el movimiento deshabilitado, cancelación por reinicio, dependencia de memoria recurrente) en un caso reproducible y de código abierto.
- Referencia para el desarrollo de la habilidad completa de recogida de calcetines: usar este artefacto como línea base parcial (solo mandíbula) frente a la que medir futuras políticas que sí incluyan aproximación, agarre y colocación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la cualificación de simulación: 22 comprobaciones superadas, asentamiento del pico vacío en 1,3 segundos y diez últimas lecturas a 4° o menos. La model card indica que ninguna de las dos mandíbulas completó un ciclo limpio en esta posición de inicio y que la mandíbula detallada tocó la carcasa de la cabeza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto es un grafo ONNX de control, por lo que la huella debería ser mínima.
- GPU recomendadas: no disponible; al ser una política de control de bajo nivel, la ejecución en CPU es plausible, pero no se documenta.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos.
- Opciones de despliegue: el simulador en vivo del proyecto (Hugging Face Space `cagataydev-microduck-sock-challenge`) y el visor 3D distribuido en `cagataydev/microduck-sock-models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; el perfil se muestrea a 50 Hz y la habilidad dura 9 segundos, pero no se publican medidas de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-sock-tender | Política ONNX de control (mandíbula) | no disponible | no aplica | 22 comprobaciones de simulación; sin ciclo limpio de agarre | no disponible (base Apache 2.0; geometría CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| pollen-robotics/microduck-policies (VelStand) | Política de locomoción MicroDuck | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| cagataydev/microduck-sock-models | Conjunto de políticas de simulación y visor 3D | no disponible | no aplica | no disponible | no disponible | Hugging Face |

La comparativa se limita al ecosistema MicroDuck porque no se dispone de datos de parámetros, contexto ni rendimiento de los artefactos citados. No se conocen modelos comparables fuera de este proyecto con información verificable en la documentación proporcionada.

## Limitaciones y advertencias

- Alcance funcional mínimo: el grafo solo reproduce la temporización del pico; no puede recoger ni colocar un calcetín, ni aproximarse, caminar, rastrear la cabeza o detectar agarre.
- Sin validación en hardware real: la model card lo declara explícitamente; no debe trasladarse a un robot físico sin verificación previa.
- Riesgo de activación de motores: la acción Run now puede activar motores; se recomienda mantener el movimiento deshabilitado.
- Dependencia de la memoria recurrente: perder la memoria recurrente puede parecer un arranque limpio y alterar la reproducción; un reinicio que borre acciones previas cancela la reproducción.
- Condiciones de inicio frágiles: el primer objetivo tras un reinicio parte de la posición medida y puede diferir del objetivo anterior; la mandíbula detallada tocó la carcasa de la cabeza en la colocación documentada.
- Licencia ambigua: los metadatos del repositorio no indican licencia; la política base es Apache 2.0 y la geometría reutilizada es CC BY-NC-SA 4.0, lo que puede restringir usos comerciales de los vídeos y pósteres derivados.
- Sesgos conocidos: no disponibles; no se documentan sesgos, aunque el artefacto está ajustado a una única semilla (1015108) y a una colocación concreta de la tira recortada.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de texto.
- Idiomas: no aplica; no hay capacidades lingüísticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-tender
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-tender/blob/main/manifest.json
- Política para el simulador en vivo: https://huggingface.co/cagataydev/microduck-sock-tender/resolve/main/policy.json
- Traza de ángulos: https://huggingface.co/cagataydev/microduck-sock-tender/blob/main/jaw/trajectory.json
- Comprobaciones de cualificación: https://huggingface.co/cagataydev/microduck-sock-tender/blob/main/jaw/qualification.json
- Vídeo de la simulación: https://huggingface.co/cagataydev/microduck-sock-tender/resolve/main/jaw/replay.mp4
- Simulador en vivo: https://cagataydev-microduck-sock-challenge.hf.space/?open=kit&policy=tender
- Políticas base de Pollen Robotics (VelStand): https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio de geometría de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Conjunto de políticas y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
