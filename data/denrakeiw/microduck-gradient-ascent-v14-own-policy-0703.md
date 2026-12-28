# DenRakEiw/microduck-gradient-ascent-v14-own-policy-0703

## Resumen

Microduck Gradient Ascent v14 (0.703 s) es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como fine-tuning del modelo base `dafrost22/microduck-rosscomp-hill-get-your-own-policy`. El modelo resuelve la tarea de locomoción (andar) a 50 Hz sobre una observación de 61 dimensiones y 14 acciones, entrenada inicialmente imitando la política del modelo base y refinada después con PPO en una copia GPU de la física de la Arena.

La relevancia actual es de nicho: forma parte de un ecosistema de competiciones simuladas (Arena) donde distintos autores publican políticas entrenadas por refuerzo. El artefacto distribuido no contiene la red neuronal entrenada, sino un export ONNX que reproduce cinco trayectorias grabadas reconocidas por la pose inicial; para cualquier otra pose inicial se ejecuta una red anterior denominada `songkran-duck_6027`. El repositorio ocupa 0.0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP con dos capas ocultas de 256 neuronas (según model card); exportada como ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card incluye una "house rule" honoraria de atribución) |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 de microduck policy manifest |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa con dos capas ocultas de 256 neuronas que recibe la observación del robot ampliada con altura, velocidad y distancia. Se entrenó en dos fases: primero aprendiendo a caminar a partir de la política incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y después refinada con PPO en una copia en GPU de la física de la Arena para optimizar velocidad. Durante parte del entrenamiento se usó el ritmo (distancia sobre tiempo) de tres políticas de jrubiosainz como referencia, sin emplear sus acciones grabadas; tampoco se usan carreras grabadas de dafrost22.

El normalizador de observaciones está embebido en `policy.onnx`, de modo que la entrada debe ser la observación cruda. El archivo no contiene la red entrenada, sino la reproducción de cinco carreras grabadas en los cinco puntos de salida oficiales, reconocidas por la pose inicial; para cualquier otra pose inicial recurre a la red anterior `songkran-duck_6027`. El entrenamiento procede del repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El código se escribió con agentes de IA.

## Capacidades

- Generación de comandos de locomoción continua a 50 Hz para el robot microduck (61-D observación, 14 acciones).
- Política perpetua: sigue ejecutándose hasta recibir una orden contraria.
- Reproducción de cinco trayectorias grabadas con reconocimiento por pose inicial.
- Fallback a una política anterior (`songkran-duck_6027`) para poses iniciales no registradas.
- Integración con el daemon de microduck mediante `robotctl policy load`.
- Normalización de observaciones embebida en el ONNX (entrada cruda).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (no aplica).

## Casos de uso

- Competición en la Arena simulada: la política está pensada como entrada de la Arena (0.703 s), ejecutando las cinco salidas oficiales con las trayectorias optimizadas.
- Reproducción de carreras grabadas en simulador: permite repetir las cinco ejecuciones registradas sin necesitar la red entrenada.
- Investigación en aprendizaje por refuerzo: sirve como ejemplo reproducible de fine-tuning PPO sobre una política base de locomoción.
- Formación docente sobre RL aplicado a robótica: el caso ilustra imitación inicial más refinamiento por PPO sobre una física de simulación en GPU.
- Desarrollo de políticas derivadas: el autor permite explícitamente entrenar nuevas políticas a partir de esta (con la regla honoraria de nombrar la derivada "DenRakEiw's Unpaid Intern" si solo se pule o edita el material).
- Evaluación comparativa de ritmos en competiciones: puede usarse como baseline de velocidad frente a políticas de jrubiosainz y dafrost22.
- Validación de integración del pipeline `robotctl` y del esquema 2 de `manifest.json` en el daemon de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada en la model card es el tiempo de 0.703 s en la Arena, sobre cinco salidas oficiales en simulación.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es un ONNX de tamaño de repo 0.0 GB, adecuado probablemente para CPU/GPU de bajo consumo, pero no se han publicado cifras.
- GPU recomendadas: no disponible; el entrenamiento se realizó en GPU con PPO en una copia de la física de la Arena, sin especificar modelo.
- Cabida en GPU consumer: presumiblemente sí por el tamaño reducido del repo, pero no confirmado en la documentación.
- Despliegue: el fabricante indica carga mediante `robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v14-own-policy-0703` y uso de `policy.onnx` con `manifest.json` (esquema 2) para el daemon de microduck. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un controlador robótico).
- Latencia y throughput: se ejecuta a 50 Hz según la especificación del microduck; no se publican cifras adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / Observación | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v14-own-policy-0703 | Política RL (MLP 256x256, ONNX) | no disponible | 61-D obs., 14 acciones, 50 Hz | 0.703 s en Arena (5 salidas) | no disponible | ONNX + manifest.json |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL (base) | no disponible | microduck estándar | no disponible | no disponible | modelo base referenciado |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política RL | no disponible | microduck estándar | ritmo usado como referencia | no disponible | referenciado |
| jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6 | Política RL | no disponible | microduck estándar | ritmo usado como referencia | no disponible | referenciado |
| jrubiosainz/microduck-hill-d49-own-policy-9e9856ae | Política RL | no disponible | microduck estándar | ritmo usado como referencia | no disponible | referenciado |

## Limitaciones y advertencias

- Simulación únicamente: la model card avisa explícitamente de que no está pensada para un robot real.
- El artefacto no contiene la red entrenada: solo reproduce cinco carreras grabadas; fuera de esas poses iniciales se ejecuta la política anterior `songkran-duck_6027`, cuyo rendimiento no se documenta.
- Licencia no disponible en la ficha de Hugging Face; sí hay una regla honoraria de atribución ("DenRakEiw's Unpaid Intern") si se derivan políticas puliendo o editando el material. La reutilización comercial no está regulada explícitamente.
- Riesgo de alucinación no aplica (modelo de control), pero las trayectorias grabadas dependen de la física exacta del simulador de la Arena.
- Integración dependiente del daemon de microduck y del esquema 2 de `manifest.json`.
- No se publican métricas de robustez, generalización ni comportamiento ante perturbaciones.
- Repositorio sin descargas ni likes y creado el 2026-12-27, lo que implica ausencia de validación comunitaria.
- El código se escribió con agentes de IA y se exportó desde un checkout con cambios sin confirmar, lo que reduce la trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v14-own-policy-0703
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3 (referenciado en model card como `jrubiosainz/microduck-hill-d36-own-policy-64d902d3`)
- Referencia de ritmo 2: `jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6` (mencionado en model card)
- Referencia de ritmo 3: `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` (mencionado en model card)
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
