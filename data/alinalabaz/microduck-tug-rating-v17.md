# alinalabaz/microduck-tug-rating-v17

## Resumen

`alinalabaz/microduck-tug-rating-v17` es una política de control para robótica simulada, publicada en formato ONNX y orientada a la competición Tug of War de la Microduck Arena. El modelo recibe 61 observaciones y produce 14 acciones, y está pensado exclusivamente para simulación: no es un controlador válido para un robot físico.

El artefacto combina dos comportamientos: cinco cintas de acciones en bucle abierto para las rondas de rating (cada una asociada a una semilla y reconocida por la pose inicial de las articulaciones) y una red neuronal afinada que actúa desde el primer paso en cualquier otra ronda, incluidas las de copa. La red procede de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y fue ajustada con PPO contra un conjunto de entradas publicadas de la Arena.

Su relevancia es acotada pero concreta: muestra un flujo de trabajo completo de ingeniería de políticas para un entorno competitivo, con búsqueda local sobre cintas de acciones, entrenamiento por refuerzo multijugador y evaluación con el evaluador oficial de la Arena. No se trata de un modelo de lenguaje ni de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de cuatro capas exportada a ONNX, con normalizador de observaciones; no se especifica el tipo exacto de capa |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 61 observaciones y salida de 14 acciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único archivo) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0.0 GB |
| Modelos base | `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` |
| Relacion con modelos base | merge |

## Arquitectura y entrenamiento

La política es una red de cuatro capas que mapea 61 observaciones a 14 acciones. El normalizador de observaciones se mantiene sin cambios respecto al punto de partida (`rumezhak/microduck-tug-cup7-tug14-search-own`, revision `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez hereda las capas ocultas y la escala de observaciones de `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68`. El ajuste propio modificó las cuatro capas, con un cambio máximo de 0,014 en cualquier peso.

El entrenamiento se realizó con PPO en el entorno `microduck_challenges.tug_of_war`, con una modificación: en lugar de competir contra el pato de referencia, cada una de las 4096 simulaciones paralelas se enfrentaba a una entrada publicada de copa congelada, redibujada en cada reinicio. La mezcla de oponentes incluía pesos 3 para `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; peso 1 para otras siete entradas; y peso 0,5 para `greecree/tug-of-war-tug-super-v11` y el pato de referencia. Durante las primeras 40 iteraciones solo aprendió el crítico. La recompensa se basó principalmente en ganar o perder el combate, con los términos de estilo del entorno al 0,3 de su peso, sin penalización por caída y sin aleatorización del robot. El checkpoint final es la iteración 575, tras 56 millones de pasos de control y 26 minutos en una GPU, elegido entre 25 checkpoints.

Las cinco cintas de rating se obtuvieron grabando los combates de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2@214749ed` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd@a3b5dcff`, y después aplicando una búsqueda local estocástica que modifica unas pocas acciones cerca del final del combate y conserva los cambios que mejoran la puntuación en el evaluador oficial de la Arena.

## Capacidades

- Control robótico simulado en el entorno Tug of War de la Microduck Arena.
- Política reactiva: la red genera acciones en cada paso a partir de 61 observaciones.
- Reproducción de cintas de acciones en bucle abierto para cinco rondas de rating, reconocidas por los ángulos articulares de la pose inicial y encadenadas según la acción emitida en el paso anterior.
- Comportamiento diferenciado por tipo de combate: las rondas de copa, con semilla aleatoria secreta, nunca activan las cintas y usan siempre la red.
- No incluye tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo puede enviarse como entrada a los combates de copa, donde la red actúa desde el primer paso con semillas aleatorias no vistas en entrenamiento.
- Reproducción de rondas de rating: las cinco cintas permiten reproducir puntuaciones concretas (entre 168,55414 cm y 169,46293 cm) en el evaluador oficial, útil para comparar entradas.
- Punto de partida para ajuste por refuerzo: al estar en ONNX y con normalizador documentado, sirve como inicialización para nuevos ciclos de PPO contra oponentes actualizados.
- Estudio de búsqueda local sobre planes de acción: las cintas y su método de mejora (cambios en acciones cercanas al final del combate) son un caso reproducible de optimización de políticas en bucle abierto.
- Benchmark de oponentes: los resultados medidos frente a `tug-c7-lastre008`, `songkran-duck-tug14` y nueve entradas adicionales permiten usar esta política como referencia al comparar nuevas entradas.
- Análisis de robustez por semilla: la separación entre cintas (rating) y red (copa) permite estudiar la diferencia de rendimiento entre planes memorizados y política general.
- Integración en pipelines de simulación masiva: al ser un único archivo ONNX con entradas y salidas fijas, puede ejecutarse en lotes dentro de evaluadores propios.

## Benchmarks y rendimiento

Resultados medidos en combates de estilo copa con `arena.tug.run_bout`, semillas aleatorias nuevas no usadas en entrenamiento ni en la selección de checkpoint, 40 combates por emparejamiento y lados intercambiados. Se indican victorias-derrotas; el resto terminó en reinicio del solver.

| Oponente | Esta entrada | Punto de partida (rumezhak) |
|---|---|---|
| `rumezhak/tug-cup7-tug14-search-own` | 22-8 | No disponible |
| `jrubiosainz/tug-c7-lastre008` | 32-4 | 19-12 |
| `DenRakEiw/songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Puntuaciones de las cintas de rating:

| Semilla | Puntuacion (cm) | Origen |
|---|---|---|
| 1 | 169,04801 | `rocm-2c9884b2@214749ed` (169,04529) + búsqueda local (+0,00272) |
| 2 | 169,12572 | mismo origen (169,12528) + búsqueda local (+0,00044) |
| 3 | 168,81891 | mismo origen (168,81341) + búsqueda local (+0,00550) |
| 4 | 169,46293 | `rocm-5a2c67fd@a3b5dcff` (169,46223) + búsqueda local (+0,00070) |
| 5 | 168,55414 | `rocm-2c9884b2` (168,55318) + búsqueda local (+0,00096) |

La puntuación agregada de rating es 169,001940 cm, frente a 169,001888 cm de `tug-rating-v16`.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX de red de cuatro capas, por lo que la huella esperada es mínima.
- GPU recomendadas: no se especifica ninguna. El entrenamiento se completó en 26 minutos en una sola GPU, sin identificar el modelo.
- GPU de consumo: por el tamaño del artefacto, es razonable esperar que quepa en cualquier GPU de consumo e incluso en CPU, aunque no hay mediciones publicadas.
- Opciones de despliegue: el modelo se ejecuta dentro del entorno `microduck` y de la Microduck Arena; no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en copa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v17` | No disponible | No aplica (61 obs, 14 acciones) | 22-8 vs rumezhak; 318-12 vs nueve entradas | No disponible | Hugging Face, ONNX |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | No disponible | No aplica | 19-12 vs `tug-c7-lastre008`; 14-12 vs `songkran-duck-tug14`; 301-26 vs nueve entradas | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | No disponible | No aplica | Puntuaciones de rating de 169,04529, 169,12528, 168,81341 y 168,55318 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` | No disponible | No aplica | Mejores cintas propias en semillas 4 y 5 (169,46264 y 168,55365 cm) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Las cintas de rating están asociadas a semillas concretas y se activan por reconocimiento de la pose inicial; en combates de copa con semilla aleatoria nunca se usan.
- La mejora de las cintas respecto a las grabaciones originales es muy pequeña (entre 0,00044 y 0,0055 cm), y el autor señala que no sabe si las grabaciones de `jrubiosainz` o las de GinDuck "Tug Norris" son anteriores.
- El modelo no es de lenguaje: no tiene capacidades multilingües, de razonamiento ni de generación de texto, por lo que no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- La licencia no está disponible, lo que impide confirmar condiciones de uso comercial o redistribución.
- No se publican datos de sesgos, alucinación ni límites de idioma porque no aplican a este tipo de artefacto.
- El rendimiento medido depende del evaluador y del conjunto de oponentes de la Arena; los resultados frente a entradas futuras no están garantizados.
- El repositorio figura con tamaño 0.0 GB y sin descargas ni likes, lo que sugiere un artefacto de uso muy específico y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v17
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
