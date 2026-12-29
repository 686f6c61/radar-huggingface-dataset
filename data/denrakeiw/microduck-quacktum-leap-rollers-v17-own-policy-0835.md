# DenRakEiw/microduck-quacktum-leap-rollers-v17-own-policy-0835

## Resumen

microduck-quacktum-leap-rollers-v17-own-policy-0835 es una política de control por refuerzo para el robot microduck de Pollen Robotics, orientada a la locomoción sobre ruedas (rollers) en el entorno de simulación Arena. Lo publica el usuario DenRakEiw como una entrada de competición: el autor entrenó su propia red neuronal (capas ocultas de 384 y 256 neuronas) que recibe velocidad, altura, distancia y giro de ruedas, usando como profesor inicial la red de marcha de a1rb4Ck/microduck-roller-2m y refinándola con PPO en una copia GPU de la física de Arena. El resultado registra cinco ejecuciones oficiales con un tiempo de 0,835 s.

Es relevante ahora porque muestra el estado del ecosistema microduck: políticas pequeñas exportadas a ONNX que se cargan en el robot mediante `robotctl`, entrenadas con RL y con reglas de compartición comunitaria (remixes, atribución y nombres acordados). Conviene subrayar que el archivo no contiene la red entrenada, sino la reproducción de cinco trayectorias grabadas; para cualquier otra postura inicial se activa una red de marcha antigua no entrenada para rollers. El propio autor advierte que es solo simulación y no para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con capas ocultas de 384 y 256 neuronas, exportada como política de control (no es un LLM); entrada de 61 dimensiones y 14 acciones a 50 Hz |
| Parametros totales | No disponible (capas ocultas 384 y 256; cardinalidad total no publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observacion de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | No disponible; exportacion en ONNX |
| Idiomas soportados | No aplica (política de control robótico) |
| Licencia | No disponible (la model card incluye una "house rule" de atribución no vinculante legalmente) |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña con capas ocultas de 384 y 256 neuronas que observa velocidad, altura, distancia y giro de ruedas, además de las 61 dimensiones estándar de observación de microduck. El entrenamiento se hizo en dos fases: primero aprendió a rodar imitando la red de marcha (gait network) de a1rb4Ck/microduck-roller-2m, usada únicamente como profesor y sin emplear las tablas grabadas de ese repositorio; después se optimizó la velocidad con PPO en una réplica GPU de la física de Arena. Para parte del entrenamiento se usó como referencia de ritmo (distancia sobre tiempo) la entrada anterior del propio autor, quacktum-leap-rollers-v1-0883, y más tarde las políticas jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 y jrubiosainz/microduck-roller-d80-own-policy-217a4b96; de ninguna de ellas se reutilizan acciones grabadas. Una idea tomada de observar otra política fue mantenerse erguido durante la carrerilla en lugar de agacharse.

El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. Punto crítico: la red entrenada no está incluida en el archivo, porque Arena no proporciona a las entradas la velocidad, la altura y la distancia que la red necesita; en su lugar, el archivo reproduce las cinco ejecuciones grabadas reconocidas por la postura inicial. Desde cualquier otra postura inicial actúa una red de marcha antigua que no fue entrenada para rollers. El normalizador de observaciones está integrado en `policy.onnx`, por lo que se deben alimentar observaciones en bruto.

## Capacidades

- Control locomotor de microduck sobre rollers en simulación Arena, con cinco posturas iniciales oficiales reconocidas.
- Política perpetua: se ejecuta de forma continua hasta que se le indica lo contrario, con 61 dimensiones de observación, 14 acciones y frecuencia de 50 Hz.
- Reproducción de trayectorias grabadas (replay) seleccionadas según la postura inicial.
- Normalización de observaciones incluida en el modelo ONNX (entrada en bruto).
- Carga directa en robot mediante `robotctl policy load <slot> <repo>`.
- No dispone de tool calling, agentes, capacidades multilingües, visión ni audio: es un controlador de robot, no un modelo de lenguaje.

## Casos de uso

- Investigación en RL para robótica: sirve como referencia de entrenamiento con PPO sobre una réplica de la física de Arena y como punto de partida para estudiar políticas de locomoción sobre ruedas.
- Competición en Arena: el archivo está pensado para cargarse como entrada y medir el tiempo de recorrido (0,835 s) en las cinco salidas oficiales.
- Profesor para políticas propias: el autor permite explícitamente usarlo como teacher para entrenar políticas derivadas sin condiciones.
- Remezcla y ajuste de ejecuciones: editar, pulir o empalmar los cinco recorridos grabados como base de nuevas entradas.
- Validación de despliegue ONNX en microduck: comprobar la carga de una política en un slot mediante `robotctl` y el formato `manifest.json` schema 2.
- Estudio de reproducibilidad con agentes de IA: el código se escribió con agentes de IA y el repositorio `pollen-robotics/microduck_rl` permite auditar el pipeline de entrenamiento y exportación.
- Banco de pruebas de observación: verificar el efecto de no incluir velocidad, altura y distancia en la política exportada, y cómo se degrada a la red de marcha antigua fuera de las posturas reconocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento declarado es el tiempo de 0,835 s en las cinco salidas oficiales de Arena.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo es un ONNX muy pequeño (capas ocultas de 384 y 256 neuronas), apto para ejecución en CPU.
- GPU recomendadas: no se especifican; la inferencia de la política no requiere GPU. El entrenamiento con PPO se realizó en una copia GPU de la física de Arena, sin detallar el modelo de GPU.
- Cabe en GPU consumer: sí, con toda probabilidad, aunque el dato no está publicado; también en CPU y en el propio microduck.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v17-own-policy-0835`; ejecución de `policy.onnx` con runtime ONNX y `manifest.json` schema 2. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50 Hz de frecuencia de control; no hay medidas de latencia ni throughput publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v17-own-policy-0835 | Política RL sobre rollers (ONNX) | Finetune de a1rb4Ck/microduck-roller-2m | 0,835 s en cinco salidas oficiales | No disponible | Hugging Face, 0 descargas, 12 likes |
| a1rb4Ck/microduck-roller-2m | Política de marcha sobre rollers (profesor) | No disponible | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política RL sobre rollers | No disponible | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-roller-d80-own-policy-217a4b96 | Política RL sobre rollers | No disponible | No disponible | No disponible | Hugging Face |
| DenRakEiw/quacktum-leap-rollers-v1-0883 | Entrada anterior del autor (remix de ejecuciones públicas) | No disponible | 0,883 s | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "simulation only, not for a real robot".
- La red entrenada no está incluida en el archivo; solo se reproducen cinco ejecuciones grabadas reconocidas por la postura inicial. Desde cualquier otra postura inicial se usa una red de marcha antigua no entrenada para rollers.
- Dependencia de la observación completa: la política necesita velocidad, altura y distancia, datos que Arena no facilita a las entradas, lo que motivó el enfoque de replay.
- Restricciones de licencia no disponibles; la "house rule" del autor (nombrar el resultado "DenRakEiw's Unpaid Intern" si solo se editan o empalman sus ejecuciones) es una norma de honor, no una licencia legal.
- Código escrito con agentes de IA y exportado desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), lo que reduce la trazabilidad exacta del entrenamiento.
- Sin datos de sesgos, alucinación ni idioma aplicables; el riesgo principal es de generalización fuera de las cinco posturas oficiales.
- Repositorio con 0,0 GB y 0 descargas en el momento de la consulta: disponibilidad y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v17-own-policy-0835
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
