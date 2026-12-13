# jrubiosainz/microduck-tug-cup7-rocm-2c9884b2

## Resumen

Microduck-tug-cup7-rocm-2c9884b2 es una política de control para robótica presentada como entrada a la competición Microduck Arena Tug of War, una tarea de simulación en la que dos robots cuadrúpedos tiran de una cuerda. Lo publica el usuario jrubiosainz en Hugging Face y deriva de un linaje de políticas anteriores del mismo autor y de otros participantes del certamen (GinDuck, alinalabaz, alexhegit). No es un modelo de lenguaje: es una política de inferencia para control motor, empaquetada en formato ONNX y con la librería microduck como interfaz de carga.

La entrada combina una red neuronal pequeña (la política de alexhegit/microduck-tug-rocm, de 806.189 bytes, entrenada con PPO sobre MuJoCo) con varias capas de búsqueda tabular (lookup layers) que memorizan acciones replayadas de combates de rating oficiales. El resultado es una política híbrida: cuando una observación coincide exactamente con una fila de la tabla, la acción sale de la tabla; en caso contrario, la red generaliza. El archivo de política final ocupa 1.074.128 bytes (SHA-256 exacto declarado por el autor).

Su relevancia es acotada y muy específica: es una entrada de competición con resultados de replay reproducibles, no un modelo de propósito general. El autor documenta con detalle la procedencia de cada tensor, los créditos de las cintas replayadas y las comprobaciones de linaje, lo que la convierte en un ejemplo interesante de ingeniería de políticas para benchmarks de robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política híbrida: red MLP (tug-rocm) + capas de búsqueda tabular (table, search, lk, search2) |
| Parametros totales | No disponible (el archivo de política pesa 1.074.128 bytes; la red base, 806.189 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (control robótico) |
| Licencia | No disponible en la ficha; la red base tug-rocm se declara Apache-2.0; las cintas replayadas de terceros no se relicencian |
| Formato de pesos | ONNX (librería microduck) |

## Arquitectura y entrenamiento

La política es un híbrido de dos componentes. El primero es la red de alexhegit/microduck-tug-rocm (commit 61b1cf3c), un MLP con capas mlp.0/2/4/6 más un normalizador de observaciones, entrenado con PPO sobre MuJoCo usando microduck_rl_unilab (Apache-2.0) en una GPU AMD ROCm. Sus tensores son idénticos a los de alexhegit/microduck-sprint-race-straight (commit 7e2ea1f2), con un remapeo de comandos y protecciones NaN añadidas. El autor de esta ficha solo prefijó los nombres de nodos y tensores con `rocm_` y renombró la salida a `actions__fallback`.

El segundo componente son las capas de búsqueda tabular, que suman 883 filas activas (tabla 347, search 337, lk 139, search2 60). Estas filas memorizan acciones de cintas de rating oficiales replayadas en abierto. Respecto a la versión r17a-limpia de la que deriva, el único cambio son dos tensores de search2: se sustituyeron 10 filas que replayaban la semilla 4 desde la cinta de alinalabaz/microduck-tug-tape-v2 por 12 filas que la replayan desde la cinta de rating de GinDuck/microduck-tug-norris-t13, grabada por el propio autor sobre una réplica x86-64 exacta del combate de rating. Todos los demás nodos y tensores son idénticos byte a byte a r17a-limpia.

El autor documenta que la red de t13 no está incluida en el archivo (ningún fragmento de 256 bytes de sus pesos aparece en él) y que sus pesos correlacionan con los de tug-rocm por debajo de 0,012 en valor absoluto en todas las capas. Sobre 4.096 observaciones aleatorias, el archivo produce las mismas acciones que tug-rocm y que r17a-limpia.

## Capacidades

- Control motor para la tarea Tug of War en simulación: genera acciones a partir de observaciones del entorno.
- Replay exacto de cinco combates de rating oficiales (uno por semilla), con resultados reproducibles bit a bit.
- Generalización mediante la red tug-rocm cuando ninguna fila de búsqueda coincide exactamente con la observación.
- Comportamiento determinista y verificable: el autor reporta dos replays en procesos separados con resultado idéntico (168,9998710155487, cinco `pit_won`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: la entrada puede someterse al evaluador oficial para obtener una puntuación de tug of war reproducible, con la salvedad de que las comprobaciones head-to-head de r17a-limpia no se repitieron para este archivo.
- Replay y auditoría de combates: las cintas de rating incorporadas permiten reproducir exactamente los resultados de las semillas 1 a 5, útil para verificar la integridad de una entrada de competición.
- Estudio de linaje de políticas: el autor aporta análisis de correlación de pesos (por ejemplo, 0,4678/0,1317/0,1249 frente a las políticas de referencia de Pollen Robotics) que sirve para trazar la procedencia de redes entrenadas con PPO.
- Investigación en políticas híbridas memoria-red: el diseño tabla más MLP con fallback es un caso concreto para estudiar cuándo conviene memorizar acciones exactas y cuándo generalizar.
- Docencia en robótica simulada: como ejemplo reproducible de entrenamiento PPO con MuJoCo y microduck_rl_unilab en hardware AMD ROCm.
- Referencia para competiciones de benchmark: sirve como baseline documentado frente al que comparar futuras entradas del mismo certamen.

## Benchmarks y rendimiento

El autor reporta resultados de replay por semilla frente a otras entradas. No son benchmarks estándar de NLP, sino puntuaciones de la tarea Tug of War.

| Semilla | Esta entrada | r17a-limpia (no publicada) | GinDuck tug-norris-t13 | r16 tug-cup7-d53m3 |
|---|---|---|---|---|
| 1 | 169,04529333114624 | 169,04529333114624 | 169,04528737068176 | 169,04528737068176 |
| 2 | 169,12528276443481 | 169,12528276443481 | 169,12527680397034 | 169,12528276443481 |
| 3 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 |
| 4 | 169,46219205856323 | 169,46210861206055 | 169,46219205856323 | 169,46210861206055 |
| 5 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 |

Replay local exacto en x86 con el evaluador oficial, dos veces en procesos separados, idéntico bit a bit: 168,9998710155487 (0x1.51ffef1800000p+7), con cinco `pit_won`.

## Requisitos de hardware

- VRAM estimada: no disponible; el archivo de política ocupa 1.074.128 bytes, por lo que la inferencia es trivial en memoria.
- GPU recomendadas: no hay requisitos publicados; el entrenamiento de la red base se hizo en una GPU AMD con ROCm, y el replay documentado se ejecutó en x86-64.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se especifican modelos concretos.
- Opciones de despliegue: runtime de la librería microduck con pesos ONNX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Linaje | Resultado semilla 4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta entrada | Híbrido tabla + MLP | r17a-limpia con search2 de t13 | 169,46219205856323 | No disponible | Pública |
| GinDuck/microduck-tug-norris-t13 | Política de competición | Propia | 169,46219205856323 | No disponible | Pública |
| jrubiosainz/microduck-tug-cup7-d53m3 (r16) | Híbrido tabla + MLP | r16 | 169,46210861206055 | No disponible | Pública |
| alexhegit/microduck-tug-rocm | MLP PPO | Base de esta entrada | No disponible | Apache-2.0 | Pública |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no hay validación en hardware real.
- Es una entrada de competición, no un modelo de propósito general: no genera texto, no razona y no procesa lenguaje.
- Las comprobaciones head-to-head de r17a-limpia (el pato de referencia de la Arena y 38 entradas públicas fijadas) no se repitieron para este archivo; solo están en R17AC-x86-replay-receipt.json.
- Licencia no declarada en la ficha: la red base se publica como Apache-2.0 según su card, pero el repositorio de alexhegit no contiene archivo LICENSE; las cintas de terceros replayadas no se relicencian y su uso comercial queda sin claridad.
- Origen probable de los pesos en las políticas de referencia de Pollen Robotics, que no declaran licencia en Hugging Face; el autor no reclama ni concede licencia sobre ese trabajo.
- Riesgo de sobreajuste a las cinco semillas de rating: la política depende en parte de tablas de acciones memorizadas, lo que puede reducir la generalización fuera de esas condiciones.
- Sin datos de sesgos, alucinación o limitaciones de idioma aplicables, al no ser un modelo lingüístico.
- Fecha de creación declarada en 2026-12-13, posterior a la de esta consulta; conviene verificar la vigencia de los artefactos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Red base: https://huggingface.co/alexhegit/microduck-tug-rocm
- Red hermana: https://huggingface.co/alexhegit/microduck-sprint-race-straight
- Cinta de rating de la semilla 4: https://huggingface.co/GinDuck/microduck-tug-norris-t13
- Cinta de la semilla 2: https://huggingface.co/GinDuck/microduck-tug-norris-t12
- Cinta de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-tape-v2
- Cinta de origen de alinalabaz: https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Entrada anterior r16: https://huggingface.co/jrubiosainz/microduck-tug-cup7-d53m3
- Política de referencia del organizador (sprint): https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Política de referencia del organizador (hill climb): https://huggingface.co/pollen-robotics/microduck-hill-climb-1m5-reference
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
