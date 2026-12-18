# mvdelibas/smolvla-metaworld-tr-kodlayici

## Resumen

`smolvla-metaworld-tr-kodlayici` es un adaptador de lenguaje en turco sobre el modelo base `pepijn223/smolvla_metaworld` (a su vez derivado de `lerobot/smolvla_metaworld`), publicado por el usuario mvdelibas. Se trata de un modelo de vision-lenguaje-accion (VLA) orientado a robótica, concretamente al entorno de simulación Meta-World con un brazo Sawyer fijo sobre mesa, cámara cenital y pinza. El modelo recibe una imagen, el estado articular y un comando en lenguaje natural en turco, y produce una acción de 4 dimensiones (dx, dy, dz y apertura de pinza).

La contribución principal es el ajuste fino del módulo de lenguaje para aceptar comandos en turco coloquial, con errores tipográficos, sin caracteres turcos y en registro conversacional, en lugar del inglés canónico del modelo original. El autor reporta tasas de éxito medidas en simulación para dos tareas de Meta-World (push-v3 y drawer-open-v3), así como comparaciones frente al modelo base sin adaptador. La relevancia es acotada: es un experimento de adaptación lingüística de un VLA pequeño, sin validación en robot real y con un conjunto de tareas cerrado.

La licencia es Apache 2.0 y el repositorio tiene un tamaño de 0.0 GB, lo que sugiere que solo se publican los pesos del adaptador o ficheros de configuración, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA basado en transformer; el adaptador modifica solo la entrada de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de lenguaje como comando corto, no conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr); el modelo base soporta inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio gestionado con la librería LeRobot) |

Interfaz declarada en la model card:

| Campo | Tipo | Forma |
|---|---|---|
| observation.state | STATE | [4] |
| observation.images.camera1 | VISUAL | [3, 480, 480] |
| action | ACTION | [4] (dx, dy, dz, kiskac) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot, un VLA que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones. Según la model card, el adaptador publicado "solo cambia la entrada de lenguaje" respecto al modelo base `pepijn223/smolvla_metaworld`, cuya configuración de interfaz (observation.state de dimensión 4, imagen 480x480 y acción de dimensión 4) se hereda tal cual.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se empleó RLHF, DPO u otra técnica de alineación. El entorno de evaluación declarado es Meta-World push-v3 y drawer-open-v3 con LeRobot 0.7 (`lerobot-eval`), con un máximo de 500 pasos por episodio y semilla fija. Las métricas se obtienen del flag de éxito propio de Meta-World.

El autor advierte que el adaptador está pensado para escenarios donde no se puede invocar un modelo de lenguaje en tiempo de ejecución: en un conjunto cerrado de tareas, mapear el comando turco a la frase inglesa original con un LLM y pasar esa frase al SmolVLA original logró 102/120 éxitos en push, frente a 62/120 del adaptador.

## Capacidades

- Generación de acciones robóticas de 4 dimensiones (dx, dy, dz, pinza) a partir de imagen, estado articular y comando en lenguaje natural.
- Comprensión de comandos en turco coloquial: errores tipográficos, ausencia de caracteres turcos (ç, ğ, ı, ö, ş, ü) y registro conversacional.
- Ejecución de dos habilidades declaradas en la model card: `push-v3` (empujar un disco o puck hasta un objetivo) y `drawer-open-v3` (abrir un cajón).
- Reconocimiento de sinónimos de acción y objeto en turco (por ejemplo, "it", "ittir", "kaydır", "sür", "push"; "disk", "pul", "puck").
- Soporte de comandos en inglés con el adaptador desactivado (el modelo base).
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión generalista ni capacidades de audio.
- No gestiona diálogo multi-turno ni rechazo de comandos fuera de dominio.

## Casos de uso

- Control de brazo robótico simulado en Meta-World con instrucciones en turco: el modelo traduce directamente un comando como "diski hedefe it" en una secuencia de acciones de pinza y efector, útil para prototipos de investigación en robótica con hablantes de turco.
- Evaluación de adaptadores lingüísticos en VLA: sirve como caso de estudio para medir cuánto degrada el ajuste fino de lenguaje la precisión de la política original (el autor reporta 62/120 frente a 102/120 con un pipeline LLM + SmolVLA original).
- Integración en pipelines de LeRobot: al estar empaquetado como política LeRobot con interfaz estándar (`observation.state`, `observation.images.camera1`, `action`), puede cargarse con `lerobot-eval` y compararse contra otros checkpoints en el mismo banco de pruebas.
- Entornos sin acceso a un LLM en tiempo de ejecución: el adaptador evita la llamada a un modelo de lenguaje externo para traducir el comando turco a inglés, lo que reduce latencia y dependencias en despliegues embebidos.
- Investigación en traducción de instrucciones coloquiales a acciones: los seis comandos turcos de evaluación (con erratas, sin diacríticos y en registro hablado) sirven como conjunto de prueba reproducible para estudiar robustez lingüística en VLA.
- Generación de datos sintéticos de evaluación: combinado con el dataset `mvdelibas/tr-vla-degerlendirme-metaworld`, permite reproducir las métricas publicadas y comparar variantes del adaptador.

## Benchmarks y rendimiento

Resultados reportados por el autor en simulación (Meta-World, LeRobot 0.7 `lerobot-eval`, máximo 500 pasos, semilla fija, flag de éxito de Meta-World):

| Tarea | Comando | Idioma | Variante | Éxitos | Éxito |
|---|---|---|---|---|---|
| push-v3 | 6 comandos turcos libres (erratas, sin diacríticos, coloquial) | tr | adaptador activo | 62/120 | 51,7 % |
| push-v3 | "Diski hedefe it" | tr | adaptador activo | 22/50 | 44,0 % |
| push-v3 | "Push the puck to a goal" | en | adaptador activo | 24/50 | 48,0 % |
| push-v3 | "Push the puck to a goal" | en | SmolVLA original (adaptador desactivado) | 32/50 | 64,0 % |
| drawer-open-v3 | 6 comandos turcos libres | tr | adaptador activo | 76/120 | 63,3 % |

El autor también reporta que, en el conjunto cerrado de tareas, mapear el comando turco a la frase inglesa original mediante un LLM y pasarla al SmolVLA original alcanzó 102/120 en push, frente a 62/120 del adaptador. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es 0.0 GB, lo que indica que solo se distribuye el adaptador o los ficheros de configuración, no los pesos completos del modelo base.
- GPU recomendadas: no disponible. Al tratarse de un VLA de la familia SmolVLA (orientada a modelos pequeños), es plausible su ejecución en GPU de consumo, pero no hay datos confirmados en la model card.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.7 (`lerobot-eval`) es el entorno de evaluación declarado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma de comando | Tareas | Licencia | Éxito reportado |
|---|---|---|---|---|---|
| `mvdelibas/smolvla-metaworld-tr-kodlayici` | Adaptador VLA sobre SmolVLA | Turco coloquial | push-v3, drawer-open-v3 | Apache 2.0 | 51,7 % push (62/120); 63,3 % drawer (76/120) |
| `pepijn223/smolvla_metaworld` (modelo base) | VLA SmolVLA | Inglés | push-v3, drawer-open-v3 | no disponible | 64,0 % push (32/50) |
| LLM + SmolVLA original (pipeline del autor) | Traducción + VLA | Turco → inglés | push-v3 | según componentes | 85,0 % push (102/120) |

No se dispone de comparativas con otros VLA (OpenVLA, Octo, RT-2, pi0) en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado en simulación (Meta-World); no hay validación en robot real.
- El adaptador degrada el rendimiento en inglés: con el adaptador activo, push pasa de 32/50 a 24/50. El autor recomienda desactivarlo para comandos en inglés.
- En el conjunto cerrado de tareas, un pipeline LLM + SmolVLA original obtiene 102/120 en push frente a 62/120 del adaptador. El adaptador solo es preferible cuando no se puede invocar un LLM en tiempo de ejecución.
- No distingue comandos ambiguos ("bunu it", "aç") ni rechaza comandos fuera de dominio; el autor recomienda anteponer un enrutador o una puerta de seguridad.
- El conjunto de habilidades está limitado a dos tareas (push-v3 y drawer-open-v3) y a los objetos y acciones declarados en la model card.
- No hay datos publicados sobre sesgos, alucinación, cuantización, latencia ni requisitos de hardware.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de evaluación tienen sus propias condiciones, no detalladas aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/smolvla-metaworld-tr-kodlayici
- Dataset de evaluación: https://huggingface.co/datasets/mvdelibas/tr-vla-degerlendirme-metaworld
- Modelo base citado en la model card: https://huggingface.co/pepijn223/smolvla_metaworld
- Modelo base de LeRobot: https://huggingface.co/lerobot/smolvla_metaworld
