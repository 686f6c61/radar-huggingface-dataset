# alinalabaz/microduck-tug-rating-v8

## Resumen

`alinalabaz/microduck-tug-rating-v8` es una política de control para robots simulados publicada en Hugging Face dentro del ecosistema Microduck Arena, una competición de robótica en simulación impulsada por Pollen Robotics. El modelo resuelve una tarea concreta: el juego del "tug of war" (tirar de la cuerda) entre dos patos simulados, donde cada política debe aprender a arrastrar al rival hacia una zona de caída. Se distribuye como un único fichero ONNX con 61 observaciones de entrada y 14 acciones de salida, y se ejecuta mediante la librería `microduck`.

Técnicamente es un remix: combina cinco "cintas" de acciones en bucle abierto (open-loop) para los combates de clasificación (*rating bouts*), grabadas a partir de entradas de `jrubiosainz` y mejoradas con una búsqueda local estocástica propia, con una red neuronal afinada por refuerzo (PPO) para el resto de combates, incluidos los de copa. La red proviene de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`) y fue afinada por el autor contra un conjunto de políticas rivales públicas.

Su relevancia es acotada pero clara: es un ejemplo práctico de cómo se combinan RL, búsqueda local sobre trayectorias y evaluación contra un banco de oponentes congelados para optimizar políticas de control en entornos simulados. No es un modelo de lenguaje ni un controlador para robots reales; la propia model card lo advierte explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña (4 capas) exportada a ONNX; política de control robótico |
| Parametros totales | No disponible (red de 4 capas, tamaño exacto no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control por pasos; 61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

La política tiene dos componentes diferenciados. Para los cinco combates de clasificación (*rating bouts*), el modelo detecta el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Esas cinco cintas se grabaron de entradas de `jrubiosainz` (`microduck-tug-cup7-rocm-2c9884b2` y `microduck-tug-cup7-rocm-5a2c67fd`) y se mejoraron con una búsqueda local estocástica que modifica unas pocas acciones cerca del final del combate y conserva los cambios que aumentan la puntuación en el evaluador oficial de la Arena. Las mejoras documentadas van de 0,00004 cm a 0,00482 cm.

Para el resto de combates (incluidos los de copa, que arrancan de una semilla aleatoria secreta y por tanto nunca disparan las cintas), el modelo usa una red de cuatro capas afinada con PPO en el entorno de entrenamiento `microduck_challenges.tug_of_war`. El autor introdujo una modificación: en lugar de entrenar contra el pato de referencia, cada uno de los 4096 combates simulados en paralelo se disputaba contra una entrada de copa publicada y congelada, redibujada en cada reinicio, con pesos ponderados (3 para `tug-cup7-tug14-search-own`, `tug-c7-lastre008-14745683` y `songkran-duck-tug14`; 1 para otras ocho entradas; 0,5 para `tug-of-war-tug-super-v11` y el pato de referencia). El aprendiz partió de la red de `rumezhak`, congelando el crítico durante las primeras 40 iteraciones. La recompensa se basaba principalmente en ganar o perder el combate, más los términos de estilo del entorno al 0,3 de su peso, sin penalización por caída ni aleatorización del robot. El fichero final corresponde a la iteración 575 (56 millones de pasos de control, 26 minutos en una GPU), seleccionada entre 25 checkpoints. La red es idéntica a la de `tug-rating-v7`; solo cambian las cinco cintas de clasificación.

## Capacidades

- Control de un robot simulado de tipo pato en la tarea de tirar de la cuerda (*tug of war*).
- Detección de inicio de combate de clasificación a partir de la pose inicial y reproducción de cintas de acciones en bucle abierto.
- Política reactiva por pasos para combates de copa: 61 observaciones de entrada, 14 acciones de salida.
- Evaluación en el evaluador oficial de la Microduck Arena (`arena.tug.run_bout`).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador válido para un robot físico real (advertencia explícita del autor).

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a robótica simulada: sirve como caso de estudio de PPO con banco de oponentes congelados y ponderados, útil para replicar metodologías de *self-play* contra poblaciones fijas.
- Competición en la Microduck Arena: la entrada está pensada para participar en la categoría Tug of War del espacio de Pollen Robotics, donde se evalúa automáticamente contra otras políticas publicadas.
- Búsqueda local sobre trayectorias de control: las cinco cintas mejoradas ilustran cómo optimizar políticas en bucle abierto mediante búsqueda estocástica sobre acciones terminales con el evaluador oficial como función objetivo.
- Generación de políticas base para *fine-tuning* posterior: al partir de redes públicas (`rumezhak`, `DenRakEiw`) y documentar los cambios de pesos (máximo 0,014 por peso), sirve como punto de partida reproducible para otros participantes.
- Evaluación comparativa de entradas de la Arena: el modelo incluye resultados medidos contra varias políticas rivales con semillas nuevas, útil como referencia para calibrar el rendimiento de nuevas entradas.
- Docencia y divulgación sobre RL en simulación: el desglose de qué parte proviene de cada autor y cómo se combinaron cintas y red facilita explicar pipelines híbridos de control.

## Benchmarks y rendimiento

Resultados medidos por el autor en combates de estilo copa (`arena.tug.run_bout`), con semillas aleatorias nuevas no usadas en entrenamiento ni en la selección de checkpoint, 40 combates por emparejamiento con lados intercambiados (victorias-derrotas; el resto terminó en reinicio del solver):

| Oponente | Pato de copa de esta entrada | Punto de partida (rumezhak) |
|---|---|---|
| `rumezhak/tug-cup7-tug14-search-own` | 22-8 | No disponible |
| `jrubiosainz/tug-c7-lastre008` | 32-4 | 19-12 |
| `DenRakEiw/songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Puntuaciones de las cinco cintas de clasificación (posición del marcador en cm cuando el pato de referencia cae al foso): semilla 1: 169,04553; semilla 2: 169,12532; semilla 3: 168,81822; semilla 4: 169,46276; semilla 5: 168,55410. La resolución del marcador es de 0,000006 cm (número de 32 bits).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo es un único fichero ONNX de una red de cuatro capas con 61 entradas y 14 salidas. El tamaño del repositorio figura como 0,0 GB.
- GPU recomendadas: cualquier GPU capaz de ejecutar ONNX Runtime; el autor entrenó con una sola GPU durante 26 minutos (modelo de GPU no especificado).
- Cabe en cualquier GPU de consumo e incluso en CPU; no requiere aceleradores de datacenter (A100, H100) para inferencia.
- Opciones de despliegue: ONNX Runtime a través de la librería `microduck`; el evaluador oficial es `arena.tug.run_bout` de la Microduck Arena. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento de 56 millones de pasos de control en 26 minutos en una GPU da una idea del orden de magnitud de la simulación, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / E-S | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v8` | Política ONNX (4 capas) + 5 cintas | 61 obs / 14 acciones | 318-12 vs. nueve entradas de copa | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (punto de partida) | No disponible | 301-26 vs. nueve entradas de copa | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX (base de rumezhak) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política ONNX (fuente de cintas) | No disponible | Puntuaciones de clasificación similares a las cintas grabadas | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Sesgo de sobreajuste al banco de oponentes: el entrenamiento vio ficheros públicos concretos; contra un pato nunca visto puede no ser mejor que su punto de partida.
- Los resultados medidos son muestras finitas contra los ficheros tal como estaban el 2026-12-18 y quedarán obsoletos cuando esas entradas cambien.
- Las cintas de clasificación dependen de la pose inicial y de la acción previa; no generalizan a combates de copa, que arrancan de semilla aleatoria.
- La red es idéntica a la de `tug-rating-v7`; las mejoras de esta versión se limitan a las cinco cintas de clasificación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Autoría compartida: el rendimiento de la habilidad de tracción procede de `DenRakEiw` y `rumezhak`; el autor solo documenta cambios de pesos de hasta 0,014 y la búsqueda local sobre las cintas.
- Ambigüedad de atribución: el autor señala que la entrada "Tug Norris" de GinDuck puntúa los mismos cinco combates de clasificación que `rocm-2c9884b2` hasta cinco decimales y desconoce cuál de las dos fue primero.
- Sin datos de idiomas, cuantización ni benchmarks estándar (MMLU, HumanEval, GSM8K): no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Entorno de entrenamiento citado: `microduck_challenges.tug_of_war` (no se proporciona URL directa)
