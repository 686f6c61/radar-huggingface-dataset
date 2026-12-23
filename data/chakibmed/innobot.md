# chakibmed/innobot

## Resumen

`innobot` es un conjunto de checkpoints de redes neuronales de política y valor entrenadas mediante aprendizaje por refuerzo (PPO con autoenfrentamiento) para jugar a *Innovation Ultimate*, el juego de cartas de Carl Chudyk publicado por Asmadi Games. Lo desarrolla el usuario `chakibmed` como proyecto independiente de fans e investigación, sin afiliación con el editor ni con Board Game Arena.

No es un modelo de lenguaje: es un agente de juego especializado que recibe características estructurales numéricas de las cartas (matriz de 132 dimensiones para 705 cartas más un token PAD) y emite decisiones de acción y una estimación de valor. La red `InnoPolicyValueNet` tiene 1.239.720 parámetros únicos (~5,3 MB en safetensors) con `dim=128`, `hidden=256`, `n_heads=4` y `card_id_dim=64`, y se distribuye también como exportación ONNX opset 20 en FP32 con latencia de inferencia inferior a 1 ms por decisión en un solo hilo.

Su relevancia es acotada pero clara: demuestra que un agente de refuerzo ligero puede superar de forma medible a bots heurísticos y a un bot web de referencia en un juego de cartas complejo con cinco expansiones, manteniendo un coste de cómputo mínimo y un formato portable (ONNX) apto para ejecutarse en cualquier entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor (`InnoPolicyValueNet`) con atención multi-cabeza: `dim=128`, `hidden=256`, `n_heads=4`, `card_id_dim=64` |
| Parametros totales | 1.239.720 parámetros únicos (~5,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa el estado del juego y las características de 705 cartas) |
| Tipos de cuantizacion | No disponible; exportación en FP32 (ONNX opset 20) y pesos safetensors |
| Idiomas soportados | No aplica; el modelo consume características numéricas sin texto |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.safetensors` (PyTorch) y `model.onnx` (ONNX opset 20, FP32, paridad ≤ 1e-4 frente a PyTorch) |

## Arquitectura y entrenamiento

La red es una política-valor con mecanismo de atención sobre las cartas del estado, que combina un identificador de carta embebido (`card_id_dim=64`) con una matriz de características estructurales de 132 dimensiones y sin texto para las 705 cartas del juego (base más las expansiones `echoes`, `cities`, `artifacts`, `figures` y `unseen`). El entrenamiento se realizó con PPO en autoenfrentamiento, precedido de un calentamiento por imitación (`v1-base-init`) que alcanzó `val_top1 = 81,44 %` y `val_win_acc = 69,28 %` sobre 2.400 partidas guionizadas.

Las versiones v3 introdujeron una sonda de dogmas no operativos (*no-op dogma probe*) con modelado de recompensa (*shaping*) para reducir acciones inútiles, que bajaron del 25,6 % al 5,37 % en el modo base y del 15,6 % al 2,68 % en el modo con las seis expansiones. Los datos de entrenamiento y las repeticiones están publicados en el dataset `chakibmed/innobot-training-data`, y el repositorio incluye configuraciones de ejecución saneadas e historiales de entrenamiento por ejecución.

## Capacidades

- Toma de decisiones en *Innovation Ultimate* en modo base y con las cinco expansiones (705 cartas).
- Estimación de valor del estado, útil para búsqueda o para filtrar acciones candidatas.
- Juego en partidas de 2, 3 y 4 jugadores; los resultados publicados están agregados de forma equiponderada entre esos formatos.
- Inferencia muy rápida: 0,576 ms por decisión (p95 0,879 ms) en ONNX a un solo hilo para `v4-ultimate`.
- Exportación portable a ONNX opset 20 con paridad numérica verificada frente a PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso genérico ni capacidades multilingües: es un agente específico de dominio.
- No procesa texto de cartas ni imágenes; consume únicamente características numéricas estructurales.

## Casos de uso

- Evaluación de agentes de refuerzo en juegos de mesa: el checkpoint `v4-ultimate` sirve como referencia fuerte frente a la que medir nuevas políticas, con bancos de semillas emparejados y rotación de asientos ya definidos en el informe de entrenamiento.
- Bots de práctica para jugadores humanos: integrado mediante el arnés `innovation-gift/innobot`, ofrece un rival con latencia sub-milisegundo que puede ejecutarse en el propio navegador o en un servidor modesto gracias al export ONNX.
- Investigación en autoenfrentamiento y PPO: el repositorio publica configuraciones, historiales y repeticiones, lo que permite reproducir y comparar curvas de aprendizaje entre versiones (`v1` a `v4`).
- Análisis de decisiones y valor de estado: la cabeza de valor permite puntuar posiciones y estudiar qué acciones producen mayores ganancias esperadas en una partida registrada.
- Detección de acciones degeneradas: la sonda de dogmas no operativos de las versiones v3 es reutilizable como técnica de diagnóstico en otros juegos con acciones de efecto nulo.
- Despliegue ligero en entornos con recursos mínimos: al ocupar ~5,4 MB en ONNX y no requerir GPU, puede incrustarse en aplicaciones de escritorio, servidores de juego o incluso en el cliente.
- Comparación de variantes base frente a generalista: `v4-base` y `v4-ultimate` permiten medir el coste de generalizar a las expansiones (`+4,17 ± 2,01 pp` a favor de `v4-ultimate` en modo base).

## Benchmarks y rendimiento

Resultados bot contra bot publicados por el autor sobre bancos de semillas emparejados con rotación de asientos, agregados de forma equiponderada entre 2, 3 y 4 jugadores, con errores estándar agrupados por semilla:

| Checkpoint | Modo objetivo | Confirmación principal | Latencia ONNX (1 hilo) |
|---|---|---|---|
| `v4-ultimate` | base + 5 expansiones | +5,89 ± 2,32 pp vs `v3-ultimate` (ultimate); +23,06 ± 2,57 pp vs heurístico (ultimate); +4,17 ± 2,01 pp vs `v4-base` (base) | 0,576 ms/dec (p95 0,879 ms) |
| `v4-base` | solo base | +9,20 ± 1,73 pp vs `v3-base`; +36,08 ± 1,51 pp vs heurístico; +53,95 ± 1,22 pp vs `web_bot` | 0,574 ms/dec (p95 0,876 ms) |
| `v3-ultimate` | base + 5 expansiones | +3,99 ± 2,22 pp vs `v2-ultimate` (all6); dogmas no operativos 15,6 % → 2,68 % | No disponible |
| `v3-base` | solo base | +7,47 ± 1,62 pp vs `v1-base`; dogmas no operativos 25,6 % → 5,37 % | No disponible |
| `v2-ultimate` | base + 5 expansiones | +6,42 ± 2,50 pp vs `v1-base` (all6); +19,25 ± 1,65 pp vs heurístico (base) | 0,539 ms/dec (p95 0,634 ms) |
| `v1-base` | solo base | +17,48 ± 1,64 pp vs heurístico; +46,22 ± 1,22 pp vs `web_bot` | No disponible |
| `v1-base-init` | calentamiento por imitación | `val_top1 = 81,44 %`, `val_win_acc = 69,28 %` en 2.400 partidas guionizadas | No disponible |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. La fuerza frente a jugadores humanos expertos está sin medir.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB; los pesos ocupan ~5,3 MB en safetensors y ~5,4 MB en ONNX FP32, por lo que la inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna es suficiente; una GPU solo aportaría beneficio en generación masiva de partidas de autoenfrentamiento.
- Cabe en cualquier GPU de consumo, incluida una iGPU, y también en entornos sin GPU.
- Opciones de despliegue: export ONNX opset 20 con cualquier runtime compatible (ONNX Runtime, entre otros) o PyTorch con safetensors; el arnés de referencia se ejecuta con `bun scripts/benchmark-onnx.ts models/v4-ultimate`.
- Latencia y throughput: 0,576 ms por decisión (p95 0,879 ms) en un solo hilo para `v4-ultimate`, y 0,539 ms (p95 0,634 ms) para `v2-ultimate`; el throughput exacto en partidas completas no está publicado.
- Almacenamiento: el repositorio completo ocupa 0,1 GB, repartido entre los checkpoints `v1` a `v4`, los registros de ejecución y la documentación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `innobot` (`v4-ultimate`) | Política-valor RL para *Innovation Ultimate* | 1.239.720 | No aplica | +23,06 ± 2,57 pp vs heurístico; 0,576 ms/dec | CC BY 4.0 | Hugging Face y GitHub |
| `web_bot` (referencia del autor) | Bot de referencia para el mismo juego | No disponible | No aplica | −53,95 ± 1,22 pp frente a `v4-base` | No disponible | No disponible |
| Heurístico (referencia del autor) | Bot heurístico para el mismo juego | No disponible | No aplica | −36,08 ± 1,51 pp frente a `v4-base` | No disponible | No disponible |

No se dispone de información sobre otros agentes de refuerzo públicos para *Innovation Ultimate* con los que comparar; la única comparación disponible es frente a los bots de referencia del propio autor.

## Limitaciones y advertencias

- La fuerza frente a jugadores humanos con experiencia está sin medir; todos los resultados son bot contra bot.
- El modelo está especializado exclusivamente en *Innovation Ultimate*: no sirve para otros juegos ni para tareas de lenguaje.
- Depende de la matriz de características `cards_features.json` (132 dimensiones, 705 cartas más PAD, `sha256=20611c69...`); un cambio en esa matriz invalida los pesos.
- Los nombres de directorio de checkpoints anteriores (`v1-base`, `v2-ultimate`, `v3-base`, `v3-ultimate`) deben conservarse, porque el adaptador de servicio infiere a partir de ellos las características de suministro de robos previas a la versión v4.
- La licencia CC BY 4.0 exige atribución; el autor declara además que el proyecto es no comercial y no está afiliado a Asmadi Games, Carl Chudyk ni Board Game Arena.
- El repositorio no distribuye texto de cartas, ilustraciones ni reglamento, solo pesos, características numéricas y registros; cualquier uso que requiera esos materiales debe obtenerse de la editorial.
- No se han publicado tasas de alucinación ni de sesgo porque el modelo no genera texto; el riesgo relevante es de decisiones subóptimas en posiciones no cubiertas por el entrenamiento.
- El número de descargas y de likes es cero en el momento de la consulta, por lo que no existe validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chakibmed/innobot
- Dataset de entrenamiento: https://huggingface.co/datasets/chakibmed/innobot-training-data
- Código de entrenamiento y evaluación: https://github.com/innovation-gift/innobot
- Informe de entrenamiento: `docs/TRAINING_REPORT.md` (en el repositorio)
- Verificación v4: `docs/v4_recheck_21m.json` (en el repositorio)
- Editor original del juego: https://asmadigames.com/innovation
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
