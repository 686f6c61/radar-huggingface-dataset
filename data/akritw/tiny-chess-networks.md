# akritw/tiny-chess-networks

## Resumen

Tiny Chess Networks Without Explicit Search es una familia de cuatro redes neuronales de ajedrez de tamaño extremadamente reducido desarrolladas por Akrit Woranithiphong, publicadas en el repositorio `akritw/tiny-chess-networks` y asociadas al artículo arXiv 2612.45989. El objetivo del trabajo es demostrar que se puede obtener una fuerza de juego razonable en ajedrez sin búsqueda explícita (sin árbol de búsqueda tipo alpha-beta ni MCTS), utilizando únicamente la evaluación de la red sobre el tablero.

La familia se organiza en cuatro niveles marcados (`8k`, `16k`, `123k` y `979k`), con un rango que va de 8.499 a 978.570 pesos no nulos. El nivel superior alcanza 2.017 de Elo en un torneo round-robin anclado con Lc0 T82 en 2.292 puntos, lo que resulta notable para redes de menos de 10 MiB en ONNX `fp16`. Las redes se han destilado de la red BT4 de Leela Chess Zero y se distribuyen en formato PyTorch (`.pt`) y ONNX, lo que facilita la inferencia en navegador y en entornos con recursos muy limitados.

El modelo es relevante ahora porque demuestra que es viable ejecutar motores de ajedrez neuronal en dispositivos sin GPU y en el propio navegador, con artefactos de tamaño inferior a 10 MiB, y porque sirve como caso de estudio de destilación a redes muy pequeñas sin búsqueda explícita. La licencia es Apache 2.0 para los pesos y los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de ajedrez sin busqueda explicita (detalles de capas no disponibles en la informacion) |
| Parametros totales | 31.230 (`8k`), 83.726 (`16k`), 609.152 (`123k`), 5.065.770 (`979k`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Inferencia en `fp32` (`.pt`) y exportacion a `fp16` (`.onnx`); no se documentan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`), con sumas de comprobacion en `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

Las redes se presentan como evaluadores de ajedrez que juegan sin busqueda explicita, es decir, la seleccion de jugadas depende exclusivamente de la evaluacion de la red sobre las posiciones. La model card no detalla el numero de capas, el tipo de bloques ni la dimension de las representaciones, por lo que esa informacion debe consultarse en el articulo. El repositorio incluye codigo para ejecutar enfrentamientos entre checkpoints (`uv run match checkpoints/16k.pt checkpoints/8k.pt --games 200 --opening-moves 2 --seed 0`), lo que indica que el entrenamiento y la evaluacion se basan en partidas encontradas por pares.

Las redes se destilaron de la red BT4 de Leela Chess Zero. La evaluacion de Elo se realizo en `fp32`; la model card advierte explicitamente de que la inferencia en `fp16` del navegador no se ha evaluado por separado. Al exportar a `fp16` ONNX, algunos pesos diminutos se redondean a cero: en `8k` pasan de 8.499 a 8.495, en `16k` de 16.498 a 16.434, en `123k` de 123.204 a 122.880 y en `979k` de 978.570 a 977.492. Tanto los `.pt` como los `.onnx` almacenan los ceros de forma densa.

La familia utiliza cinco grupos de caracteristicas de reglas (`chess-marks`) y un torneo round-robin con Lc0 T82 anclado en 2.292 como referencia de Elo.

## Capacidades

- Juego de ajedrez sin busqueda explicita: seleccion de jugadas basada en la evaluacion directa de la red.
- Evaluacion de posiciones en los cuatro niveles de tamano (`8k`, `16k`, `123k`, `979k`), con trade-off controlado entre tamano y fuerza (de 1.371 a 2.017 Elo).
- Inferencia en navegador mediante ONNX `fp16`, con un artefacto de 0.11 MiB en el nivel `8k` y 9.89 MiB en el nivel `979k`.
- Ejecucion de torneos y enfrentamientos reproducibles entre checkpoints mediante la utilidad de linea de comandos del repositorio.
- Verificacion de integridad de los artefactos mediante `SHA256SUMS.txt`.
- Generacion de texto, vision, audio, tool calling y agentes: no disponible (el modelo es especifico de ajedrez).

## Casos de uso

- Motor de ajedrez en navegador: el nivel `8k` (0.11 MiB en ONNX `fp16`) puede cargarse en una pagina web para ofrecer respuestas de un evaluador neuronal de ajedrez sin backend ni GPU; el nivel `979k` (9.89 MiB) sirve cuando se requiere mas fuerza.
- Analisis de partidas en aplicaciones moviles o embebidas: el nivel `16k` (0.21 MiB) permite inferencia con huella minima de almacenamiento y memoria en dispositivos con recursos restringidos.
- Prototipado de pipelines de destilacion: los cuatro niveles de tamano, con parametros no nulos decrecientes de 978.570 a 8.499, permiten estudiar la relacion entre capacidad de la red y Elo (2.017 frente a 1.371) en experimentos reproducibles.
- Ensenanza y divulgacion de ajedrez asistido por IA: un evaluador ligero y sin busqueda explita se puede integrar en aplicaciones didacticas para clasificar posiciones y sugerir jugadas con latencia baja.
- Evaluacion comparativa de motores: la utilidad de enfrentamientos (`match`) permite enfrentar checkpoints entre si con numero de partidas, jugadas de apertura y semilla configurables para medir fuerza relativa.
- Integracion en entornos sin dependencias pesadas: la exportacion a ONNX permite usar runtimes ligeros en lugar de una pila de PyTorch completa, reduciendo el coste de despliegue.
- Referencia de investigacion en ajedrez neuronal sin busqueda: sirve como punto de partida para comparar variantes de arquitectura o de destilacion a partir de la red BT4 de Leela Chess Zero.

## Benchmarks y rendimiento

La model card proporciona resultados de un torneo round-robin con Lc0 T82 anclado en 2.292 de Elo:

| Tier | Pesos no nulos | Pesos totales | Elo round-robin | Tamano ONNX (`fp16`) |
|---|---:|---:|---:|---:|
| `8k` | 8.499 | 31.230 | 1.371 | 0.11 MiB |
| `16k` | 16.498 | 83.726 | 1.440 | 0.21 MiB |
| `123k` | 123.204 | 609.152 | 1.774 | 1.32 MiB |
| `979k` | 978.570 | 5.065.770 | 2.017 | 9.89 MiB |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo es especifico de ajedrez.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los artefactos (de 0.11 MiB a 9.89 MiB en ONNX `fp16`) la huella de memoria es muy reducida en todos los niveles.
- GPU recomendadas: no disponibles; el diseno apunta a ejecucion en CPU y en navegador, segun la demo publicada.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo e incluso en CPU, dado el tamano maximo de 9.89 MiB en `fp16`; no se detallan requisitos minimos.
- Opciones de despliegue: inferencia con PyTorch (`.pt`), inferencia con runtime ONNX (`.onnx`) y ejecucion en navegador a traves de la demo `chess.akritw.com`.
- Latencia y throughput: no disponibles; la model card indica que la evaluacion en `fp16` del navegador no se ha medido por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Busqueda | Elo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Chess `8k` | 31.230 totales (8.499 no nulos) | No | 1.371 | Apache 2.0 | Pesos `.pt` y `.onnx` en Hugging Face |
| Tiny Chess `16k` | 83.726 totales (16.498 no nulos) | No | 1.440 | Apache 2.0 | Pesos `.pt` y `.onnx` en Hugging Face |
| Tiny Chess `123k` | 609.152 totales (123.204 no nulos) | No | 1.774 | Apache 2.0 | Pesos `.pt` y `.onnx` en Hugging Face |
| Tiny Chess `979k` | 5.065.770 totales (978.570 no nulos) | No | 2.017 | Apache 2.0 | Pesos `.pt` y `.onnx` en Hugging Face |
| Lc0 T82 (referencia de anclaje) | No disponible | Si (MCTS) | 2.292 (anclaje) | No disponible en la informacion | Referencia externa citada |
| Red BT4 de Leela Chess Zero (profesor) | No disponible | Si | No disponible | Sin licencia declarada segun la model card | Pesos externos |

No hay en la informacion disponible otros modelos de ajedrez neuronal de tamano comparable con datos de Elo verificables.

## Limitaciones y advertencias

- Fuerza limitada: el mejor nivel (`979k`) alcanza 2.017 de Elo, por debajo del anclaje Lc0 T82 (2.292) y lejos de motores top con busqueda.
- Ausencia de busqueda explicita: el rendimiento depende solo de la evaluacion de la red, lo que limita la profundidad tactica frente a motores con arbol de busqueda.
- Precesion de la evaluacion: todos los Elo se midieron en `fp32`; la inferencia en `fp16` del navegador no se ha validado por separado.
- Perdida de pesos al exportar: la exportacion a `fp16` ONNX redondea algunos pesos pequenos a cero (por ejemplo, de 16.498 a 16.434 pesos no nulos en el nivel `16k`).
- Almacenamiento denso: tanto `.pt` como `.onnx` guardan los ceros de forma densa, por lo que el ahorro de parametros no nulos no se traduce en un ahorro equivalente de almacenamiento.
- Licencia del profesor: los pesos se destilaron de la red BT4 de Leela Chess Zero, cuyos pesos originales no tienen licencia declarada; esto debe revisarse antes de un uso comercial o redistribucion.
- Idiomas y contexto: no disponibles en la informacion; el modelo no es de proposito general.
- Sin datos de adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akritw/tiny-chess-networks
- Articulo: https://arxiv.org/abs/2612.45989
- Codigo: https://github.com/AkritW/tiny-chess-networks
- Demo en navegador: https://chess.akritw.com
- Web del autor: https://akritw.com
