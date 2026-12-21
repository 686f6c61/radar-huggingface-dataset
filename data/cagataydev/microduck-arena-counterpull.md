# cagataydev/microduck-arena-counterpull

## Resumen

Counterpull es una política de control (policy) para el entorno de simulación MicroDuck Arena de Pollen Robotics, concretamente para la prueba de "tug of war" (tirar de la cuerda). El modelo ha sido publicado por el usuario cagataydev y se distribuye como un grafo ONNX que combina una red de referencia congelada (el caminante T20-500 oficial) con un controlador entrenado de 52 parámetros. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un controlador de locomoción para un robot simulado tipo pato.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición dentro de un entorno de simulación, con resultados verificados por el evaluador oficial de la Arena (147,459 cm de puntuación oficial y 5/5 victorias de pit). No hay información pública sobre arquitectura interna detallada, licencia, idiomas ni datos de entrenamiento más allá de lo descrito en la model card. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de locomoción en grafo ONNX; red de referencia congelada (T20-500) combinada con un controlador entrenado de 52 parámetros |
| Parametros totales | No disponible (el controlador entrenado tiene 52 parámetros; el tamaño de la red de referencia congelada no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (policy.onnx) |

Datos adicionales de la model card: entrada de 61 valores, salida de 14 objetivos articulares (joint targets) a 50 Hz, librería microduck, pipeline robotics, runner versión 5, Python 3.12.

## Arquitectura y entrenamiento

El modelo es un controlador de locomoción para el robot simulado MicroDuck. Según la model card, se parte del caminante T20-500 incluido en el reto de tug of war de Pollen Robotics. Sobre esa base se realizan dos búsquedas: la primera aprende 28 ajustes de postura y motor; la segunda aprende una corrección a partir de la gravedad, la velocidad de cabeceo (pitch rate) y el movimiento de las patas, junto con los ajustes anteriores. El grafo final combina la red de referencia congelada con el controlador entrenado de 52 parámetros.

El controlador no recibe el estado del oponente ni el lado de inicio de la cuerda. La entrada tiene 61 valores y la salida especifica 14 objetivos articulares a 50 Hz. No se detalla la composición del dataset de entrenamiento, el número de episodios, el algoritmo de optimización ni si hubo fases de RL, evolución u otro método. La evaluación oficial se realizó con Linux x86-64 y con Apple silicon para los combates adicionales.

## Capacidades

- Control de locomoción marcha atrás (backward gait) con retroalimentación de cabeceo y cadencia.
- Tirar de la cuerda en el entorno simulado MicroDuck Arena frente al oponente congelado T20-500.
- Generación de 14 objetivos articulares a 50 Hz a partir de 61 valores de entrada.
- Ejecución en simulación mediante el evaluador oficial de la Arena (comando `uv run arena score policy.onnx --event tug-of-war`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No validado para robots físicos según la propia model card.

## Casos de uso

- Evaluación en la MicroDuck Arena: la política se carga en el espacio oficial de Pollen Robotics para reproducir la puntuación de 147,459 cm y las 5/5 victorias de pit en los cinco inicios estándar.
- Investigación en control de locomoción simulada: sirve como línea base reproducible para comparar estrategias de marcha atrás y control de tracción en el reto de tug of war.
- Benchmark de políticas de robótica en simulación: el archivo `evaluation.json` documenta máquina e inicios usados, lo que permite replicar la validación (40/40 victorias de pit, media de 144,782 cm).
- Punto de partida para ajuste fino: al combinar una red de referencia congelada con un controlador de 52 parámetros, es un caso de estudio de optimización de bajo dimensionalidad sobre un controlador preentrenado.
- Integración en pipelines de simulación: el formato ONNX permite cargar el grafo en entornos Python 3.12 con el runner versión 5 del reto de Pollen Robotics.
- Docencia y demostración de evaluación reproducible: el repositorio incluye `official.json`, `evaluation.json`, `manifest.json` y `SHA256SUMS`, lo que facilita verificar la integridad y reproducibilidad de los resultados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuación oficial en Arena (5 inicios estándar) | 147,459 cm |
| Victorias de pit (evaluación oficial) | 5/5 |
| Victorias de pit (validación independiente) | 40/40 |
| Distancia media (validación independiente) | 144,782 cm |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el modelo es un grafo ONNX de controlador, no un modelo de lenguaje de gran tamaño.
- GPU recomendadas: no disponibles; la evaluación oficial se realizó en Linux x86-64 y en Apple silicon.
- Compatibilidad con GPU de consumo: no disponible, aunque por el tamaño del artefacto (0,0 GB) no se esperan requisitos elevados.
- Opciones de despliegue: evaluador oficial de la MicroDuck Arena (Python 3.12, runner versión 5) mediante `uv run arena score policy.onnx --event tug-of-war`; carga directa del grafo ONNX en entornos compatibles con ONNX Runtime.
- Latencia y throughput: no disponibles; el controlador opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Counterpull (cagataydev) | Política de control ONNX para tug of war | 52 parámetros entrenados + red de referencia congelada | No aplica | 147,459 cm oficial; 5/5 pit wins | No disponible | Hugging Face |
| T20-500 (Pollen Robotics) | Caminante de referencia del reto | No disponible | No aplica | Referencia base del reto | No disponible | GitHub de Pollen Robotics |
| Otras políticas de la MicroDuck Arena | Políticas de control para el entorno MicroDuck | No disponible | No aplica | No disponible | No disponible | Espacio de la Arena |

La comparativa se limita a los artefactos del mismo entorno de simulación; no hay información suficiente para comparar con políticas de otros retos ni con modelos de lenguaje.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica explícitamente que no ha sido validada para robots físicos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, al no ser un modelo de lenguaje.
- El controlador no recibe el estado del oponente ni el lado de inicio, lo que limita su adaptabilidad a condiciones distintas de las evaluadas.
- Los resultados dependen del evaluador oficial de la Arena; la propia model card señala que solo la Arena fija la puntuación oficial.
- El repositorio no registra descargas ni likes, y el tamaño es de 0,0 GB, lo que sugiere un artefacto pequeño y sin validación comunitaria amplia.
- No se detalla el proceso de entrenamiento (algoritmo, número de episodios, datos), lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-counterpull
- Espacio de la MicroDuck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de retos de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges
- Referencia del reto de tug of war: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-counterpull/tree/8c9c3e84f16728261285c126aec1e9d33bfa434f
- Reproducción en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB6X7ZDSNEH9V9K17V7
