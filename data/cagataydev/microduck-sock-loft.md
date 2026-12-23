# cagataydev/microduck-sock-loft

## Resumen

`cagataydev/microduck-sock-loft` es un paquete de simulación para el reto MicroDuck Sock Challenge, publicado por el usuario cagataydev en Hugging Face. No es un modelo de lenguaje: es un artefacto de robótica que incluye un grafo ONNX raíz y trazas de ángulos que reproducen la temporización del pico (jaw) de una simulación concreta denominada Loft, pensada para ejecutarse en el simulador MicroDuck basado en MuJoCo.

El artefacto es deliberadamente limitado: solo reproduce el movimiento de la mandíbula en posición de pie (standing jaw only), sin aproximación, marcha, seguimiento de cabeza ni detección de agarre. La skill dura 9 segundos y se carga en el simulador mediante el identificador `cagataydev/microduck-sock-loft` con el nombre `sock-loft-jaw-only`. El repositorio ocupa 0.0 GB según los metadatos y no tiene descargas ni likes.

Su relevancia es acotada y experimental: sirve como ejemplo reproducible de una política de control de mandíbula en un entorno simulado, con verificación de 22 comprobaciones de simulación, y como punto de partida para quien quiera inspeccionar el formato de políticas MicroDuck. No hay validación en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de política de control (replay de temporización de mandíbula); cuerpo con controlador VelStand |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible en los metadatos; componentes derivados bajo Apache 2.0 (VelStand) y CC BY-NC-SA 4.0 (geometría y vídeo) |
| Formato de pesos | ONNX (grafo raíz), JSON (manifiesto, trayectoria, calificación, política) |

## Arquitectura y entrenamiento

El componente principal es un grafo ONNX que reproduce la temporización del pico de una simulación Loft. El perfil de mandíbula sigue los ángulos simulados a 50 Hz, con límites de −5° a 22° y un máximo de 0,017 radianes por paso. El cuerpo se controla con VelStand con comando de marcha cero. La mandíbula vacía dispone de 1,3 segundos para estabilizarse y sus diez últimas lecturas deben quedar en 4° o menos con postura y realimentación válidas. Un reset que borre acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida y puede diferir del objetivo anterior.

El grafo de standing adapta Pollen Robotics VelStand bajo Apache 2.0. El vídeo y el póster emplean geometría recoloreada de Pollen Robotics bajo CC BY-NC-SA 4.0. No se documenta ningún proceso de entrenamiento propio, número de tokens, dataset ni técnica de optimización (RLHF, DPO u otras); el artefacto es una reproducción de una simulación concreta, no un modelo entrenado con datos masivos.

## Capacidades

- Reproducción de la temporización de la mandíbula (jaw) de una simulación Loft concreta durante 9 segundos.
- Control de cuerpo en modo VelStand con comando de marcha cero (mantenimiento de postura).
- Ejecución en el simulador MicroDuck basado en MuJoCo, con percepción y controlador de cuerpo proporcionados por el simulador.
- Verificación mediante 22 comprobaciones de simulación incluidas en `jaw/qualification.json`.
- Registro de trayectoria de ángulos a 50 Hz en `jaw/trajectory.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre.
- No puede recoger ni colocar un calcetín.

## Casos de uso

- Reproducción de referencia en simulación: cargar `cagataydev/microduck-sock-loft` en Teach → Find moves → Hub search, seleccionar `sock-loft-jaw-only` y ejecutar Simulate para observar el perfil de mandíbula de 9 segundos con límites de −5° a 22° y 0,017 rad/paso. Es adecuado porque el artefacto está diseñado exactamente para ese replay.
- Inspección del formato de políticas MicroDuck: usar `manifest.json`, `policy.json` y `jaw/trajectory.json` como ejemplo de estructura de una skill (duración, límites angulares, verificaciones) para desarrollar nuevas políticas compatibles con el simulador.
- Validación de bucle de control a 50 Hz: emplear la trayectoria de ángulos como entrada de referencia para comprobar que un controlador de mandíbula sigue el perfil dentro de los límites documentados.
- Pruebas de estabilización de mandíbula vacía: verificar que el pico se asienta en 1,3 segundos con las diez últimas lecturas a 4° o menos y postura y realimentación válidas, usando `jaw/qualification.json` como criterio.
- Integración en el simulador en vivo: abrir el simulador MicroDuck Sock Challenge con `policy=loft` para ejecutar la política junto al controlador de cuerpo VelStand y la percepción del simulador.
- Estudio de límites de colocación: reproducir la configuración documentada (tira recortada de 60 mm centrada a 65 mm de la línea de los dedos, semilla 1015108) para analizar por qué ninguna mandíbula completó un ciclo limpio en ese inicio y por qué la mandíbula detallada tocó la carcasa de la cabeza.
- Base para adaptaciones: partir del grafo de standing que adapta VelStand (Apache 2.0) para construir variantes con marcha o agarre, teniendo en cuenta que el artefacto actual no los incluye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la existencia de 22 comprobaciones de simulación en `jaw/qualification.json`, cuyo resultado numérico no se detalla en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto se ejecuta como grafo ONNX en el simulador MicroDuck basado en MuJoCo, no como modelo de lenguaje.
- GPU recomendadas: no disponible. La ejecución documentada es en simulación (dashboard y simulador en vivo alojado en Hugging Face Spaces).
- Cabe en consumer GPU: no disponible; no se especifican requisitos de GPU.
- Opciones de despliegue: simulador MicroDuck (dashboard con Teach → Find moves → Hub search y botón Simulate) y simulador en vivo en `https://cagataydev-microduck-sock-challenge.hf.space/?open=kit&policy=loft`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible; el perfil se ejecuta a 50 Hz y la skill dura 9 segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-sock-loft | Política ONNX de simulación (jaw only) | 0.0 GB (repo) | no aplica | 22 comprobaciones de simulación; sin cifras publicadas | no disponible (componentes Apache 2.0 y CC BY-NC-SA 4.0) | Hugging Face, 0 descargas, 0 likes |
| Pollen Robotics VelStand (microduck-policies) | Política de control de cuerpo | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (commit df9dd1a8) |
| cagataydev/microduck-sock-models | Conjunto de políticas de simulación y visor 3D | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El artefacto solo reproduce la mandíbula en posición de pie; no puede recoger ni colocar un calcetín.
- No incluye aproximación, marcha, seguimiento de cabeza ni detección de agarre.
- No hay validación en hardware; el uso está restringido a simulación.
- La model card advierte de mantener el movimiento desactivado ("Keep motion disabled") y de que "Run now" puede activar motores.
- Un reset que borre acciones previas cancela la reproducción; el primer objetivo de reset parte de la posición medida y puede diferir del anterior.
- Perder solo la memoria recurrente puede parecer un reinicio limpio, lo que introduce ambigüedad en la reproducibilidad.
- En la configuración documentada (tira de 60 mm centrada a 65 mm de la línea de los dedos, semilla 1015108), la mandíbula detallada tocó la carcasa de la cabeza y ninguna mandíbula completó un ciclo limpio en ese inicio.
- La licencia del artefacto no está disponible en los metadatos; los componentes derivados tienen restricciones: VelStand bajo Apache 2.0 y geometría/vídeo bajo CC BY-NC-SA 4.0 (no comercial).
- El repositorio tiene 0 descargas y 0 likes, sin señales de uso o mantenimiento comunitario.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-loft
- Vídeo de simulación (standing): https://huggingface.co/cagataydev/microduck-sock-loft/resolve/main/jaw/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-loft/resolve/main/jaw/poster.jpg
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-loft/blob/main/manifest.json
- Trayectoria de ángulos: https://huggingface.co/cagataydev/microduck-sock-loft/blob/main/jaw/trajectory.json
- Comprobaciones de simulación: https://huggingface.co/cagataydev/microduck-sock-loft/blob/main/jaw/qualification.json
- Política: https://huggingface.co/cagataydev/microduck-sock-loft/resolve/main/policy.json
- Simulador en vivo: https://cagataydev-microduck-sock-challenge.hf.space/?open=kit&policy=loft
- Políticas MicroDuck de Pollen Robotics (VelStand): https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Repositorio microduck_rl de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Descarga de todas las políticas de simulación y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
