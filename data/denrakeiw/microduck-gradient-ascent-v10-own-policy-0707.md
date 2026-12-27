# DenRakEiw/microduck-gradient-ascent-v10-own-policy-0707

## Resumen

`DenRakEiw/microduck-gradient-ascent-v10-own-policy-0707` es una política de control para el robot bípedo de código abierto microduck (Pollen Robotics), publicada en Hugging Face por el usuario DenRakEiw. No es un modelo de lenguaje, sino una política de aprendizaje por refuerzo que genera comandos de locomoción a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones. Se distribuye como fichero ONNX acompañado de un `manifest.json` compatible con el esquema 2 del manifiesto de políticas del demonio microduck, e incluye un normalizador de observaciones embebido en el propio ONNX.

La política parte de un ajuste fino (finetune) sobre el checkpoint `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, que el autor original ofrecía como punto de partida para entrenamiento posterior. Sobre esa base se entrenó con PPO en una réplica GPU del motor físico de la Arena, empleando como referencia de ritmo (distancia sobre tiempo) las políticas de jrubiosainz `microduck-hill-d36`, `d46` y `d49`, sin reutilizar acciones grabadas de ellas. La red nueva es más pequeña que la base: dos capas ocultas de 256 neuronas, con entradas adicionales de altura, velocidad y distancia.

Es relevante ahora por su carácter de entrega para una competición de simulación: el fichero publicado no contiene la red entrenada, sino la reproducción de cinco carreras grabadas sobre las cinco posiciones de salida oficiales de la Arena, reconocidas a partir de la pose inicial. Desde cualquier otra salida, el propio autor indica que camina una red anterior denominada `songkran-duck_6027`. El autor advierte explícitamente de que la entrada es solo de simulación y no está pensada para un robot real. El tamaño del repositorio es de 0,0 GB según Hugging Face, y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected de 2 capas ocultas de 256 neuronas (política de RL) |
| Parametros totales | No disponible (la red entrenada no se incluye en el fichero publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observacion de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx` + `manifest.json`, esquema 2 del manifiesto microduck) |

## Arquitectura y entrenamiento

Según la model card, la política se basa en una red propia distinta a la del modelo base: dos capas ocultas de 256 neuronas que además reciben como entrada la altura, la velocidad y la distancia. El entrenamiento se realizó en dos fases: primero aprendió a caminar imitando o continuando el entrenamiento de la red incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y después se entrenó para maximizar velocidad mediante PPO en una copia en GPU de la física de la Arena. Para parte del entrenamiento se tomó la métrica de ritmo (distancia sobre tiempo) de las políticas de jrubiosainz (`d36`, `d46`, `d49`) como referencia numérica; el autor afirma que no se reutilizó ninguna acción grabada de ellas ni ninguna carrera grabada de dafrost22.

El detalle técnico más relevante para la reproducibilidad es el mecanismo de despliegue: la red entrenada no está en el repositorio porque la Arena no proporciona a las entradas las variables de altura, velocidad y distancia que necesita, de modo que el artefacto publicado reproduce las cinco carreras registradas y las identifica por la pose de salida. Para salidas distintas se delega en la red previa `songkran-duck_6027`. El repositorio de entrenamiento citado es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La model card indica que el código se escribió con agentes de IA.

## Capacidades

- Locomoción bípeda en simulación para el robot microduck: política perpetua que se ejecuta hasta que se le indica lo contrario, gestionando el ciclo de marcha en un slot de política.
- Control a 50 Hz con observación cruda de 61 dimensiones y salida de 14 acciones; el normalizador de observaciones está embebido en `policy.onnx`.
- Reconocimiento de la pose de salida: reproduce una de cinco carreras grabadas para las cinco salidas oficiales de la Arena.
- Fallback por política previa (`songkran-duck_6027`) cuando la salida no coincide con ninguna de las cinco reconocidas.
- Entrenamiento con PPO en simulador físico acelerado en GPU y optimización posterior de las carreras grabadas mediante búsqueda propia del autor.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de locomoción en la Arena: cargar el modelo con `sudo robotctl policy load <slot> DenRakEiw/microduck-gradient-ascent-v10-own-policy-0707` para reproducir las cinco carreras oficiales y comparar el ritmo frente a otras entradas.
- Punto de partida para ajuste fino: el autor invita explícitamente a entrenar nuevas políticas a partir de esta ("como profesor"), lo que permite continuar el entrenamiento con PPO sobre la base de microduck_rl y medir la mejora de ritmo.
- Integración en el pipeline del demonio microduck: al distribuirse como ONNX con el esquema 2 del manifiesto y normalizador embebido, se puede cargar en un slot sin preprocesado adicional en el cliente.
- Docencia y demostración de RL aplicado a robótica: la combinación de PPO, réplica física en GPU y ajuste fino a partir de un checkpoint público sirve como ejemplo reproducible de un flujo completo de entrenamiento a artefacto desplegable.
- Remezcla y edición de trayectorias: el autor permite pulir, editar o empalmar las carreras grabadas, lo que permite construir variantes con las que comparar estrategias de marcha en el mismo motor físico.
- Experimentación con entradas sensoriales adicionales: la arquitectura de la red entrenada usa altura, velocidad y distancia, de modo que el trabajo sirve como referencia para estudiar qué variables de estado conviene exponer a la política en el entorno de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento mencionado en la model card es el tiempo de 0,707 s asociado al nombre de la entrada, sin contexto de medición (distancia recorrida, salida empleada ni número de episodios), por lo que no es comparable.

## Requisitos de hardware

- VRAM para inferencia: no disponible. El fichero publicado contiene trayectorias grabadas en ONNX y la red entrenada no se incluye, por lo que el coste de inferencia está dominado por la reproducción de la trayectoria y no por una red neuronal de gran tamaño.
- GPU recomendadas: no disponible. El artefacto está orientado a ejecutarse mediante el demonio `robotctl` de microduck, no a inferencia en GPU de gran formato.
- GPU de consumo: no aplica según la información disponible; no se publican requisitos de memoria.
- Opciones de despliegue: demonio microduck mediante `robotctl policy load`; ejecución del ONNX con runtimes ONNX estándar. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control opera a 50 Hz (periodo de 20 ms), que es el requisito temporal del bucle de control según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-gradient-ascent-v10-own-policy-0707 | Política RL para microduck | MLP, 2 capas ocultas de 256 | 61 obs / 14 acciones, 50 Hz; reproduce 5 carreras grabadas | No disponible | Pública en Hugging Face |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL para microduck (modelo base) | No disponible | No disponible | No disponible | Pública en Hugging Face |
| jrubiosainz/microduck-hill-d36-own-policy-64d902d3 | Política RL para microduck | No disponible | No disponible | No disponible | Pública en Hugging Face |
| jrubiosainz/microduck-hill-d49-own-policy-9e9856ae | Política RL para microduck | No disponible | No disponible | No disponible | Pública en Hugging Face |

Los tres modelos comparables son las políticas de microduck citadas en la propia model card; los datos de arquitectura, parámetros y rendimiento de las alternativas no están disponibles en la información proporcionada, por lo que no es posible una comparación numérica de ritmo o distancia.

## Limitaciones y advertencias

- El artefacto está pensado solo para simulación: la model card indica explícitamente "not for a real robot", por lo que no debe cargarse en un microduck físico.
- La red entrenada no está incluida en el repositorio; el fichero solo reproduce cinco carreras grabadas y las identifica por la pose de salida. Fuera de esas cinco salidas, el comportamiento lo determina una red anterior distinta (`songkran-duck_6027`), de modo que el rendimiento fuera de las salidas oficiales no está caracterizado.
- Ausencia de licencia declarada: no se especifican términos legales de uso, redistribución ni explotación comercial. La model card formula una norma de cortesía ("house rule", en el honor del usuario) sobre el nombrado de derivados si se editan o empalman las carreras, pero no es una licencia formal.
- Código desarrollado con agentes de IA según el autor, y exportado desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta del entrenamiento.
- No se han publicado métricas de evaluación reproducibles (distancia, tiempo, tasa de éxito por salida) ni número de episodios; el dato de 0,707 s carece de contexto.
- No se declaran sesgos ni riesgos de alucinación por no tratarse de un modelo de lenguaje, aunque el riesgo equivalente es la generalización fuera de las condiciones de entrenamiento.
- No hay información sobre idiomas, cuantizaciones ni contexto, que no aplican a este tipo de política.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v10-own-policy-0707
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Referencia de ritmo 3: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa en la información proporcionada)
