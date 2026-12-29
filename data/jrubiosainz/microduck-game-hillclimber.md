# jrubiosainz/microduck-game-hillclimber

## Resumen

`jrubiosainz/microduck-game-hillclimber` es una política de control robótico —no un modelo de lenguaje— publicada como fine-tune de `pollen-robotics/microduck-sprint-2m-reference`, la red de referencia de Pollen Robotics para el robot bípedo Microduck. El autor (jrubiosainz, proyecto MICRODUCK GAME) la ha reentrenado con PPO para participar en la prueba de subida de 1,5 m de la Microduck Arena, el simulador de competición alojado en Hugging Face Spaces. Su problema concreto es recorrer el circuito de subida en el menor tiempo posible dentro de MuJoCo.

La política es una red feedforward de pequeñas dimensiones (61 entradas, salida de 14 acciones a 50 Hz) que se distribuye como un único `policy.onnx` con el normalizador de observaciones incrustado. El resultado publicado es un tiempo de 0,956 s en las semillas oficiales 1–5, con 200/200 finalizaciones y ninguna caída en las semillas 1–200.

Es relevante por su carácter reproducible y de coste nulo: el entrenamiento se hizo solo con CPU, sin GPU ni datos adicionales, y sirve como ejemplo de fine-tuning de políticas RL para la plataforma Microduck. No tiene uso fuera de simulación: ignora por completo la velocidad comandada y no incorpora aleatorización sim-to-real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa): 61 → 512 → 256 → 128 → 14, activación ELU |
| Parámetros totales | no disponible (red de tamaño reducido; repositorio de 0,1 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); ventana de control de 50 Hz |
| Tipos de cuantización | no disponible (se distribuye como ONNX en precisión estándar) |
| Idiomas soportados | no aplica (modelo de robótica, no de texto) |
| Licencia | no disponible (el repo base no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`), manifiesto `manifest.json` (schema 2 de microduck policy manifest) |

Datos de entrada/salida del grafo: entrada `obs` de forma `[1, 61]`, salida `actions` de forma `[1, 14]`, a 50 Hz.

## Arquitectura y entrenamiento

La red conserva la forma de la referencia de Pollen Robotics (`policy.onnx` con sha256 `adbc1594ccfc…`, revisión `3e59e802`) y mantiene congelado su normalizador de entrada. El entrenamiento se hizo con PPO sobre CPU dentro del runner y la física propios de la Arena (MuJoCo 3.10.0, versión de runner 4), sin GPU, sin datos nuevos y sin cómputo de pago.

La cadena de entrenamiento está documentada con detalle en la model card: la referencia sprint-2m se sometió a 375 iteraciones PPO sobre sprint-2m (r1), luego 3075 sobre hill-climb-1m5 (h1, h2, h4), después 350 sobre sprint-2m (s2) y finalmente 6500 sobre hill-climb-1m5 (h5, h5b, hl1). En cada reanudación se reiniciaba el crítico (primeras 15–25 iteraciones dedicadas solo a él) y en las últimas fases se ajustó el objetivo KL (de 0,02 a 0,01), el suelo de learning rate (de 1e-5 a 1e-6) y la semilla aleatoria. Se paralelizaron entre 96 y 192 copias del circuito, con 64 pasos de control por iteración y la perturbación de inicio propia de la Arena.

La recompensa combina progreso hacia delante mientras corre el reloj de carrera, penalizaciones pequeñas por velocidad lateral, tasa de giro, deriva hacia las paredes y caídas, y un bonus único al cruzar la línea e igual al valor de correr a 1,5 m/s por cada paso restante antes del horizonte de 2,5 s. El checkpoint seleccionado es `it06500` de la ejecución hl1. Otro detalle relevante: dentro del grafo se escribe un comando interno fijo (0,55 m/s hacia delante, velocidad lateral, giro, cabeza y cuerpo a cero) en los 13 slots de comando de la observación, de modo que la velocidad comandada se ignora.

## Capacidades

- Control locomotor bípedo en simulación: recorrer el circuito de subida de 1,5 m (flat, hill, flat, hill) hasta la línea de meta.
- Carrera competitiva contra reloj: 0,956 s en las semillas oficiales 1–5 y 0,965 s de media en las semillas 1–200.
- Robustez a variaciones de escala temporal: la tabla del autor reporta 20/20 finalizaciones con ruido de observación gaussiano σ = 1e-4 y σ = 1e-3 (4 ejecuciones por semilla).
- Política determinista y autocontenida: normalizador incrustado en el ONNX, sin dependencias de normalización externa.
- Compatibilidad con el runner de la Microduck Arena y con la etiqueta `microduck` / `pipeline_tag: robotics`.
- No soporta tool calling, generación de texto, visión ni razonamiento; no es un modelo de propósito general.
- No atiende comandos de velocidad ni de dirección: responde siempre con el mismo patrón de marcha hacia delante.

## Casos de uso

- Participación en la prueba de la Microduck Arena: cargar el `policy.onnx` con el runner oficial y evaluar con `arena score --event hill-climb-1m5`, obteniendo la puntuación y el replay automáticamente.
- Línea base de referencia para políticas de locomoción: al haber sido seleccionado con criterios reproducibles y ser un fine-tune de una referencia pública, sirve para comparar experimentos de PPO propios en el mismo circuito.
- Estudio de fine-tuning de RL con recursos limitados: documenta una cadena completa de entrenamiento en CPU con PPO, útil como plantilla de hiperparámetros, recompensas y reanudación de checkpoints.
- Validación de robustez numérica de políticas: las pruebas con ruido de observación σ = 1e-4 y 1e-3 reproducen diferencias de redondeo entre máquinas, un caso de uso directo para comprobar la estabilidad de una marcha caótica.
- Benchmarking de runners y simuladores: al fijar el comando dentro del grafo y obtener el mismo tiempo en los 18 puntos del barrido de velocidad (0,15–1,00 m/s), permite aislar el comportamiento del runner del de la interfaz de comandos.
- Docencia y demostración de robótica con RL: el repositorio de 0,1 GB y la inferencia en CPU a 50 Hz lo hacen apto para prácticas donde no hay GPU disponible.
- Integración en pipelines de evaluación de la Arena: los pesos ONNX y el manifiesto schema 2 permiten cargarlo con las herramientas de publicación de `microduck_rl` de Pollen Robotics para lanzar evaluaciones automatizadas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el runner local de la Arena (los no finalizados se puntúan con 60 s):

| Conjunto | Puntuación | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1–5 (set oficial) | 0,956 s | 0,956 s (peor 0,96) | 5/5 |
| Semillas 1–200 | 0,965 s | 0,965 s (p90 0,98, peor 1,02) | 200/200, 0 caídas |
| Semillas 1–5 con ruido σ = 1e-4, 4 ejecuciones por semilla | rango 0,956–0,960 s | no disponible | 20/20 |
| Semillas 1–5 con ruido σ = 1e-3, 4 ejecuciones por semilla | rango 0,956–0,964 s | no disponible | 20/20 |

Salida de `arena score --event hill-climb-1m5`: 0,96 s en los 18 puntos del barrido de velocidad (0,15–1,00 m/s), puntuado a 0,15 m/s, con tiempos por semilla de 0,96 / 0,94 / 0,96 / 0,96 / 0,96 s y puntuación global 0,956 s, 5/5 finalizados. El autor advierte de que los tiempos locales son indicativos: la máquina de la Arena puede diferir en unas centésimas de segundo. No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el propio entrenamiento se realizó en CPU y la política es un MLP de 61 → 512 → 256 → 128 → 14 a 50 Hz, por lo que basta con una CPU convencional; no se publican requisitos de VRAM.
- GPU: no es necesaria. No hay datos de VRAM estimada ni de GPU recomendadas (A100, H100, RTX 4090, etc.).
- GPU de consumo: irrelevante para la inferencia; el cuello de botella es el simulador MuJoCo 3.10.0 del runner, no la red.
- Despliegue: el formato es ONNX con entrada `[1, 61]` y salida `[1, 14]`; se ejecuta con el runner de la Microduck Arena (runner versión 4) y con el CLI `arena score`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles más allá de la frecuencia de control de 50 Hz; en la tabla de resultados se reporta el tiempo de recorrido del circuito (0,956 s en semillas 1–5), no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / control | Rendimiento en el circuito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jrubiosainz/microduck-game-hillclimber | Fine-tune PPO de referencia sprint-2m | no disponible (MLP 61→512→256→128→14) | Control a 50 Hz, ventana de 2,5 s | 0,956 s en semillas 1–5; 200/200 en semillas 1–200 | no disponible | Hugging Face, ONNX |
| pollen-robotics/microduck-sprint-2m-reference | Referencia base de Pollen Robotics | no disponible | no disponible | no disponible para este circuito | no disponible | Hugging Face (modelo base de este fine-tune) |
| Otras entradas de la Microduck Arena | Políticas de la competición | no disponible | no disponible | no disponible | no disponible | Hugging Face Spaces de la Arena |

No se dispone de datos públicos de rendimiento de las alternativas en el mismo circuito, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo simulación: la política nunca se ha ejecutado en un robot físico y se entrenó sin aleatorización sim-to-real. El autor indica explícitamente que no debe cargarse en un Microduck real.
- Ignora el comando: el twist comandado se sobrescribe con un comando interno fijo de 0,55 m/s hacia delante; nunca se detiene por sí sola. No es apta para teleoperación ni para control de velocidad.
- Sin licencia declarada: ni este repositorio ni el modelo base especifican licencia, lo que impide determinar las condiciones de uso comercial o de redistribución.
- Sin información de idiomas ni de sesgos: al ser una política de control no aplica el análisis lingüístico; no se han publicado evaluaciones de sesgo ni de seguridad.
- Fragilidad numérica: el autor señala que la marcha es caótica y que las diferencias de redondeo en coma flotante entre máquinas pueden amplificarse; de ahí las pruebas con ruido de observación. Los tiempos pueden variar unas centésimas según el hardware.
- Dependencia del entorno: los resultados están ligados al runner versión 4 y a MuJoCo 3.10.0 de la Arena; cambios en la física, en la perturbación de inicio o en el circuito invalidan las puntuaciones publicadas.
- Estado de artefacto de competición: el checkpoint seleccionado proviene de una ejecución de entrenamiento concreto (`it06500`, hl1) y no se documenta una validación más amplia que las semillas 1–200 y las 1001–1020.
- Sin soporte de texto, tool calling ni agentes: cualquier expectativa de uso como modelo generativo es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
