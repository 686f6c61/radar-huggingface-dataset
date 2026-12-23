# alinalabaz/microduck-tug-rating-v16

## Resumen

`alinalabaz/microduck-tug-rating-v16` es una política de control para robótica simulada, empaquetada como un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. Forma parte del ecosistema Microduck Arena, en concreto de la competición "Tug of War" (tira y afloja) organizada por Pollen Robotics, donde políticas entrenadas compiten por arrastrar a un pato de referencia hacia una fosa.

El modelo es un remix construido a partir de cuatro checkpoints publicados por otros autores (`jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `DenRakEiw/microduck-songkran-duck-tug14`). Su comportamiento se divide en dos modos: cinco "tapes" de acciones en lazo abierto para las rondas de rating (mejoradas mediante búsqueda local estocástica sobre los tapes de `jrubiosainz`) y una red neuronal afinada con PPO para el resto de combates, incluidos los de copa.

Su relevancia es acotada pero clara: es un ejemplo de pipeline de RL aplicado a control robótico simulado, con metodología reproducible (entorno de entrenamiento de los organizadores, 4096 combates simulados en paralelo, 56 millones de pasos de control en 26 minutos sobre una GPU) y evaluación contra políticas publicadas. No es un modelo de lenguaje ni un controlador para robots reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de 4 capas (perceptrón) exportada a ONNX; política de control robótico |
| Parámetros totales | No disponible (el autor solo indica que la mayor modificación de un peso durante el fine-tuning fue de 0,014) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada fija de 61 observaciones, salida de 14 acciones |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único archivo) |
| Librería | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0,0 GB |
| Modelo base | `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` (relación: merge) |

## Arquitectura y entrenamiento

La política es una red de cuatro capas que mapea 61 observaciones a 14 acciones. El autor indica que la red subyacente es idéntica, respuesta por respuesta, a la de sus entradas anteriores `tug-rating-v7` y `tug-rating-v8`: el fine-tuning movió los cuatro layers como máximo 0,014 por peso y dejó intacto el normalizador de observaciones. El punto de partida es `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa y la media del normalizador reajustadas por rumezhak.

El fine-tuning se hizo con RL (PPO) en el entorno de entrenamiento de los organizadores (`microduck_challenges.tug_of_war`), con una modificación: en lugar de combatir contra el pato de referencia, cada uno de los 4096 combates simulados en paralelo se enfrenta a una entrada de copa publicada y congelada, redibujada en cada reset. Pesos: 3 para `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; 1 para `songkran-duck-tug13`, `suraj-phanindra/tug-hc10-aifund`, `SSH111111/tug-p12`, "Tug Norris" de GinDuck, `HlibPlakhtii/quicksilver-tug-rating-nov18-v2`, `lphatnguyen/tug-of-war-v2` y `nootxlm/tug-entry-3`; 0,5 para `greecree/tug-of-war-tug-super-v11` y el pato de referencia. Durante las primeras 40 iteraciones solo aprendió el crítico. La recompensa se basó principalmente en ganar o perder el combate, con los términos de estilo del entorno al 0,3 de su peso, sin penalización por caída y sin aleatorización del robot. El archivo corresponde a la iteración 575 (56 millones de pasos de control, 26 minutos en una GPU), elegida entre 25 checkpoints evaluando cada uno en el combate propio de la Arena.

Los cinco tapes de rating se obtuvieron grabando los de `jrubiosainz` (`rocm-2c9884b2@214749ed` para los seeds 1, 2, 3 y 5; `rocm-5a2c67fd@a3b5dcff` para el seed 4) y aplicando después una búsqueda local estocástica que modifica unas pocas acciones cerca del final del combate, reproduce con el evaluador de la Arena y conserva la mejora si la puntuación sube. Las puntuaciones finales son 169,04801 cm (seed 1), 169,12547 cm (seed 2), 168,81890 cm (seed 3), 169,46293 cm (seed 4) y 168,55413 cm (seed 5), con mejoras de entre 0,00019 y 0,00549 cm sobre los tapes originales. La política reconoce un inicio de rating por los ángulos articulares de la pose inicial y reproduce el tape correspondiente, indexado por la acción emitida en el paso anterior.

## Capacidades

- Control robótico en simulación para la tarea de tira y afloja ("Tug of War") de Microduck Arena.
- Política reactiva de 61 observaciones a 14 acciones, ejecutable como archivo ONNX único.
- Detección de inicio de rating por pose articular y reproducción determinista de cinco tapes en lazo abierto.
- Comportamiento de red neuronal afinada en el resto de combates, incluidos los de copa con seed aleatoria secreta.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un modelo de control, no de lenguaje.
- No es un controlador para un robot real; el propio autor lo declara explícitamente ("Simulation only", "Not a controller for a real robot").

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: el modelo puede inscribirse en la competición Tug of War y medirse contra entradas publicadas mediante `arena.tug.run_bout`, gracias a que expone una política ONNX compatible con el evaluador oficial.
- Investigación en RL aplicado a control: sirve como referencia reproducible de un pipeline PPO con population-based training (4096 combates en paralelo contra oponentes congelados redibujados en cada reset), documentado con hiperparámetros, presupuesto de pasos y criterio de selección de checkpoint.
- Estudio de búsqueda local sobre políticas en lazo abierto: los cinco tapes de rating y su método de optimización (búsqueda estocástica sobre acciones finales con evaluador oficial) son un caso concreto de optimización black-box de trayectorias.
- Benchmark de robustez frente a oponentes: el autor reporta 318 victorias y 12 derrotas en 360 combates contra nueve entradas de copa, lo que permite usar el modelo como baseline fuerte al evaluar políticas nuevas.
- Análisis de transferencia entre checkpoints: al documentar qué partes provienen de qué autor (tapes de jrubiosainz, red de rumezhak sobre DenRakEiw, fine-tuning propio), el modelo sirve para estudiar cómo se compone el rendimiento en un linaje de merges y fine-tunings.
- Docencia y divulgación sobre RL en robótica: el tamaño reducido de la red (cuatro capas, un ONNX) y el coste de entrenamiento (26 minutos en una GPU) lo hacen adecuado como ejemplo práctico de entrenamiento de políticas con PPO.
- Integración en pipelines de simulación: al ser un único archivo ONNX con entrada y salida fijas, puede cargarse en scripts de evaluación propios que reproduzcan el entorno `microduck_challenges.tug_of_war`.

## Benchmarks y rendimiento

El autor publica resultados en combates de estilo copa usando `arena.tug.run_bout`, con seeds aleatorias nuevas no usadas en entrenamiento ni en la selección de checkpoint, 40 combates por emparejamiento y lados intercambiados. Se reportan victorias-derrotas; el resto terminó en un reset del solver (combate de nadie).

| Oponente | Pato de copa de esta entrada | Punto de partida (rumezhak) |
|---|---|---|
| `rumezhak/tug-cup7-tug14-search-own` | 22-8 | No disponible |
| `jrubiosainz/tug-c7-lastre008` | 32-4 | 19-12 |
| `DenRakEiw/songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Puntuaciones de rating por seed (posición del marcador en cm cuando el pato de referencia cae a la fosa):

| Seed | Puntuación | Fuente del tape base | Mejora por búsqueda local |
|---|---|---|---|
| 1 | 169,04801 cm | `jrubiosainz/rocm-2c9884b2@214749ed` (169,04529 cm) | +0,00272 cm |
| 2 | 169,12547 cm | `jrubiosainz/rocm-2c9884b2@214749ed` (169,12528 cm) | +0,00019 cm |
| 3 | 168,81890 cm | `jrubiosainz/rocm-2c9884b2@214749ed` (168,81341 cm) | +0,00549 cm |
| 4 | 169,46293 cm | `jrubiosainz/rocm-5a2c67fd@a3b5dcff` (169,46223 cm) | +0,00070 cm |
| 5 | 168,55413 cm | `jrubiosainz/rocm-2c9884b2@214749ed` (168,55318 cm) | +0,00095 cm |

Rating global reportado: 169,001888 cm (frente a 169,001877 cm en `tug-rating-v15`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del repositorio (0,0 GB) y la arquitectura (cuatro capas, un ONNX), la huella es mínima y cabe en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una sola GPU (26 minutos para 56 millones de pasos de control), sin indicar modelo.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño del artefacto, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: el artefacto es un ONNX cargado con la librería `microduck` y evaluado con `arena.tug.run_bout`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Contexto / E/S | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v16` | Política Tug of War (rating + copa) | No disponible (4 capas) | 61 obs. / 14 acciones | 318-12 vs. nueve entradas de copa; rating 169,001888 cm | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de la red de copa | No disponible | No disponible | 301-26 vs. nueve entradas de copa (según este autor) | No disponible |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Fuente de los tapes de rating (seeds 1, 2, 3, 5) | No disponible | No disponible | Mismos cinco combates de rating que "Tug Norris" hasta cinco decimales | No disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | Origen de las capas ocultas y escala de observación | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a entradas del mismo ecosistema Microduck Arena; no se dispone de datos de modelos comparables fuera de él.

## Limitaciones y advertencias

- Solo simulación: el autor declara explícitamente que no es un controlador para un robot real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sesgo de sobreajuste al campo de oponentes: el entrenamiento PPO se hizo contra un conjunto concreto de entradas publicadas con pesos fijos; el rendimiento frente a políticas nuevas o fuera de esa distribución no está medido.
- Dependencia de la detección de pose inicial: los tapes de rating se disparan reconociendo los ángulos articulares de la pose de inicio; cambios en el entorno o en la pose podrían desactivar ese modo.
- En combates de copa el tape nunca se activa (seed aleatoria secreta), de modo que el rendimiento en copa depende exclusivamente de la red afinada.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no aplican; la entrada es fija (61 observaciones) y no hay procesamiento de lenguaje.
- Caveat de producción: el artefacto depende del entorno `microduck_challenges.tug_of_war` y del evaluador de la Arena; fuera de ese stack no hay garantía de comportamiento.
- El autor advierte de que la red es idéntica a la de `tug-rating-v7` y `-v8`; la única diferencia de esta versión son los tapes de rating, con mejoras del orden de 0,00001 a 0,005 cm.
- Atribución incompleta: el autor no sabe si los tapes de `jrubiosainz` preceden o no a la entrada "Tug Norris" de GinDuck, que puntúa igual hasta cinco decimales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v16
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base de las capas ocultas: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base de los tapes de rating (seeds 1, 2, 3, 5): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base de los tapes de rating (seed 4): https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Entrada anterior del mismo autor (rating v15): https://huggingface.co/alinalabaz/microduck-tug-rating-v15 (referenciada en la model card; no se ha verificado su existencia)
