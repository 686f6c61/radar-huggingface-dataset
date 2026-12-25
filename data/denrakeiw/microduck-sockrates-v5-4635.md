# DenRakEiw/microduck-sockrates-v5-4635

## Resumen

microduck-sockrates-v5-4635 es una política de control por refuerzo para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. El modelo resuelve una tarea de locomoción concreta de tipo "sock heist": ejecutar una secuencia de gestos y desplazamientos desde cinco poses iniciales fijas (una por cada semilla oficial de la Arena) hasta completar la tarea en aproximadamente 4,635 s de media.

Técnicamente no es un modelo de lenguaje, sino un actor de política continua que consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, exportado en formato ONNX con el normalizador de observaciones integrado. Se construye como un remix por *finetune* de rumezhak/microduck-sock-heist-composite-v19 (semillas 2 y 4) y de rumezhak/microduck-sock-heist-composite-v18 (semillas 1, 3 y 5), y se ha optimizado con una búsqueda propia sobre un replicador exacto del evaluador de la Arena.

Su relevancia es acotada pero ilustrativa: es una entrada de competición de simulación, diseñada para ejecutarse solo en el simulador y explícitamente no apta para un robot real, y muestra técnicas de optimización de políticas por búsqueda directa (CMA-ES escalonado, búsqueda por patrones con recorte de acciones, temple simulado y programación lineal sobre bloques de pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor continuo); detalles internos de la red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; bucle de control de 50 Hz con observación de 61 dimensiones y 14 acciones |
| Tipos de cuantizacion | no disponible (exportación en ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) con normalizador de observaciones embebido; manifest.json con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

El artefacto es una política de control entrenada con refuerzo para el microduck (observación de 61 variables, 14 acciones, 50 Hz) y exportada a ONNX. La model card no detalla la topología de la red ni el número de parámetros, por lo que esos datos figuran como no disponibles. El entrenamiento se realizó en el repositorio pollen-robotics/microduck_rl, rama denrakeiw-070, commit 6c0b5d452, y la exportación se hizo desde un checkout con cambios sin confirmar.

El punto diferencial está en el proceso de optimización posterior: cinco cintas de acciones fijas, una por semilla oficial, reconocidas a partir de la pose inicial. Las semillas 2 y 4 parten de rumezhak/microduck-sock-heist-composite-v19 y las semillas 1, 3 y 5 de rumezhak/microduck-sock-heist-composite-v18. Sobre esas bases se aplicó una búsqueda propia en un replicador exacto del evaluador de la Arena, combinando un CMA-ES escalonado que persigue su propia ejecución ligeramente adelantada, búsqueda por patrones con acciones recortadas al límite del motor, y temple simulado sobre los últimos pasos. En la ronda v5 se añadió una fase que fija el orden de los eventos de contacto y de tope articular y mueve simultáneamente todas las acciones de los últimos 24 a 36 pasos mediante una secuencia de programas lineales, usando como restricción la regla de MuJoCo sobre cuándo dos mallas obtienen un segundo contacto; cuando esa fase se estanca, se aplica una pequeña perturbación aleatoria y se repite el solucionador. Para cualquier otra pose inicial, la política recurre a una red anterior propia, songkran-duck_6027.

## Capacidades

- Control locomotriz del robot microduck en el simulador de la Arena, con un bucle perpetuo hasta recibir instrucción de parada.
- Ejecución de cinco cintas de acciones fijas optimizadas, una por semilla oficial, con tiempos de 4,510 s, 4,955 s, 4,540 s, 4,515 s y 4,655 s (media 4,635 s).
- Reconocimiento de la pose inicial para seleccionar la cinta correspondiente; como respaldo, delegación en la política songkran-duck_6027 desde cualquier otro punto de partida.
- Emisión de 14 acciones de motor a 50 Hz a partir de observaciones de 61 dimensiones, con normalización integrada en el propio ONNX.
- Carga directa como slot de política en el demonio robotctl del microduck.
- No dispone de generación de texto, visión, audio, razonamiento simbólico ni tool calling.

## Casos de uso

- Competición en la Arena de microduck: la política sirve como entrada de referencia para las cinco semillas oficiales y permite medir el efecto de optimizaciones de búsqueda sobre el tiempo de finalización.
- Investigación en optimización directa de políticas: los resultados de 4,635 s de media sirven como línea base reproducible frente a métodos de RL clásico (PPO u otros) sobre la misma tarea.
- Estudio de contactos y límites articulares: la fase de programación lineal sobre bloques de 24 a 36 pasos, con la regla de contacto múltiple de MuJoCo como restricción, es un ejemplo aplicable a otras tareas con eventos discretos de contacto.
- Validación de replicadores del simulador: dado que la búsqueda se hizo sobre una réplica exacta del evaluador de la Arena, la política permite comprobar la fidelidad de réplicas propias del entorno.
- Pruebas de integración de despliegue robótico: sirve para verificar el flujo completo de carga de un slot (robotctl policy load) y la compatibilidad con el esquema 2 de manifiestos de microduck_rl.
- Banchmarking de exportación ONNX para control en tiempo real: con 61 entradas y 14 salidas a 50 Hz, es un caso de prueba de latencia de inferencia en política embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta los tiempos de finalización por semilla:

| Semilla | Tiempo |
|---|---|
| 1 | 4,510 s |
| 2 | 4,955 s |
| 3 | 4,540 s |
| 4 | 4,515 s |
| 5 | 4,655 s |
| Media | 4,635 s |

## Requisitos de hardware

- El tamaño del repositorio es de 0,0 GB, por lo que los pesos ONNX son muy ligeros y no requieren GPU dedicada; la inferencia puede ejecutarse en CPU.
- No se publican requisitos de VRAM, GPU recomendada ni número de parámetros.
- La carga se realiza en el demonio robotctl del microduck, como slot de política, con un bucle de control a 50 Hz.
- No se indican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): el único mecanismo documentado es el del daemon de microduck.
- No se publican datos de latencia ni de throughput más allá de la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Base / relación | Tiempo de tarea | Licencia |
|---|---|---|---|---|
| microduck-sockrates-v5-4635 | Política RL, ONNX | Finetune de sock-heist-composite-v19 y v18 | Media 4,635 s en cinco semillas | no disponible |
| rumezhak/microduck-sock-heist-composite-v19 | Política RL | Base de las semillas 2 y 4 | no disponible | no disponible |
| rumezhak/microduck-sock-heist-composite-v18 | Política RL | Base de las semillas 1, 3 y 5 | no disponible | no disponible |
| songkran-duck_6027 | Red propia anterior del autor | Respaldo desde poses no reconocidas | no disponible | no disponible |

No se dispone de datos públicos de parámetros, contexto ni benchmarks para una comparación cuantitativa con otras políticas de microduck.

## Limitaciones y advertencias

- Entrada de Arena en modo simulación: la propia model card advierte de que no debe usarse en un robot real.
- La política depende de la pose inicial: reconoce cinco semillas oficiales y, fuera de ellas, delega en la red songkran-duck_6027, cuyo comportamiento no está documentado.
- Se ejecuta como cinta fija de acciones por semilla, no como política generalizable; pequeñas variaciones del entorno o de la dinámica del simulador pueden invalidar los tiempos.
- La optimización se realizó contra un replicador exacto del evaluador; diferencias de versión de MuJoCo o del evaluador pueden degradar el rendimiento.
- No se declara licencia ni idiomas, lo que impide confirmar condiciones de uso comercial o de redistribución.
- La exportación proviene de un checkout con cambios sin confirmar (commit 6c0b5d452), lo que añade incertidumbre sobre la reproducibilidad exacta.
- La model card incluye un aviso de posibles reclamaciones de autoría de terceros (rumezhak, bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz, a1rb4Ck) y pide abrir una discusión si algún autor objeta.
- No se usan acciones de las entradas sock-heist-tape de alinalabaz, que son remixes de versiones anteriores del autor.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v5-4635
- Modelo base (v19): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama denrakeiw-070, commit 6c0b5d452); no se proporciona URL directa en la información disponible.
