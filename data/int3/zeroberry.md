# int3/zeroberry

## Resumen

Zeroberry es un agente de refuerzo para el juego de tablero tipo Scrabble (variante NWL23 en inglés), desarrollado por int3 y publicado bajo licencia MIT. Se trata de un sistema entrenado desde cero mediante self-play, sin tablas de deja KLV2, sin heurísticas de equity estáticas y sin características estratégicas diseñadas a mano: el modelo aprende puramente del entorno de juego.

El sistema no es un único modelo, sino un conjunto de redes pequeñas (entre 0,88 M y 7,15 M de parámetros) coordinadas con búsqueda y un módulo de creencias sobre las fichas del rival. La versión v1.1 añade 8,77 MB de pesos auxiliares que reducen la latencia de búsqueda unas 5 veces en un Apple M4 Mac Mini (13,7 s de media frente a 65,5 s de la v1.0) y supera al rival MacondoZig v1.0.2 bestbot-infer sin límite de búsqueda con un 51,32 % ± 0,83 % de victorias en 4.096 pares de semillas.

Es relevante porque demuestra que un agente de juego de tablero de dominio complejo (vocabulario, colocación, azar de fichas) puede entrenarse sin conocimiento humano previo y competir con bots basados en tablas y heurísticas, con una huella de pesos de 139,51 MB distribuida en 8 checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes neuronales PyTorch (propuesta Q, evaluador after-state, creencia del rival, evaluador de hoja cacheado) con búsqueda |
| Parametros totales | Conjunto de 8 checkpoints; el mayor, `zeroberry-as-7.2m-a/b/c`, tiene 7.152.823 parámetros cada uno; el menor, `zeroberry-cached-vleaf-0.9m`, tiene 880.187 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de juego de tablero, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el lexicón es NWL23, inglés) |
| Licencia | MIT para pesos y código Python; el directorio `csrc/` en GitHub enlaza con MAGPIE bajo GPL-3.0 |
| Formato de pesos | `.pt` (PyTorch), más `tau-calibration.json` y `manifest.json` |

## Arquitectura y entrenamiento

Zeroberry es un sistema de reinforcement learning con self-play diseñado para un juego de tablero de colocación de letras tipo Scrabble. La arquitectura combina varias redes: una red de propuesta `ZeroBerryQNet` (4 capas, dimensión 192, 1,78 M de parámetros); un evaluador de estados posteriores `ZeroBerryASNet` (10 capas, dimensión 256, 7,15 M de parámetros) en un ensemble de tres miembros `a`, `b` y `c`; una red de creencias sobre las fichas del rival (`M=4` mezcla de multiset con programación dinámica, 3,79 M); un observador contrafactual Q emparejado con la red de creencias; y dos módulos ligeros añadidos en la v1.1 (evaluador de hoja cacheado de 0,88 M y seleccionador compacto de movimientos de 1,30 M).

El entrenamiento se realizó íntegramente desde cero mediante self-play, sin tablas de deja KLV2, sin heurísticas de equity estáticas y sin características estratégicas codificadas manualmente. La búsqueda, la calibración de `tau` (valores `[0.0098, 0.0176, 0.0341, 0.0861]` sobre particiones de self-play) y la combinación con la red de creencias conforman el sistema completo. Las evaluaciones usan semillas emparejadas sobre `TEST_SEED = 42` estrictamente reservado.

## Capacidades

- Juego de tablero tipo Scrabble (lexicón NWL23, inglés) mediante propuesta de movimientos, evaluación de estados posteriores y búsqueda.
- Estimación de la distribución de fichas del rival (red de creencias `M=4`).
- Búsqueda con búsqueda de hoja cacheada y selección de movimientos en rollouts internos.
- Evaluación de estados con ensemble de tres miembros (`a`, `b`, `c`) y TTA.
- Modo single-pass sin búsqueda (`Q + AS ens3 + TTA`) y modo single-pass primario (`Q + AS-a + TTA`).
- Sistema de calibración de `tau` mediante self-play split-half.
- No dispone de capacidades de generación de lenguaje natural, código, matemáticas ni visión.

## Casos de uso

- Evaluación de bots de Scrabble competitivo: el modelo permite medir el rendimiento de otros agentes (por ejemplo, MacondoZig o HastyBot) con semillas emparejadas y sobre un lexicón fijo (NWL23).
- Investigación en RL sin priors: sirve como banco de pruebas para estudiar el aprendizaje desde cero en dominios con azar y decisiones secuenciales, al no emplear tablas ni heurísticas estáticas.
- Análisis de búsqueda y evaluación de estados: los distintos modos (single-pass, search + belief) permiten aislar la contribución de cada componente.
- Despliegue en hardware de consumo: la v1.1 está optimizada para búsqueda nativa en Apple M4 Mac Mini (13,7 s de media), lo que permite usarla como referencia en máquinas sin GPU dedicada.
- Comparación de módulos de creencia del rival: la red de creencias y el observador contrafactual son reutilizables en otros juegos de información imperfecta.
- Estudios de calibración: el fichero `tau-calibration.json` y el `manifest.json` con hashes SHA256 permiten reproducir la calibración y auditar las semillas.

## Benchmarks y rendimiento

| Modo | Rival | Pares (partidas) | Tasa de victoria | Diferencia | Latencia H100 (media / p50) |
|---|---|---|---:|---:|---:|
| Full Search + Belief (v1.1) | MacondoZig v1.0.2 bestbot-infer sin límite (`infer=1000`) | 4.096 (8.192) | 51,32 % ± 0,83 % (+3,11σ, p=0,0019) | +1,59 ± 1,39 (+2,24σ) | 8,0 s / 3,2 s (frente a 37,5 / 22,9) |
| Full Search + Belief (v1.1) | MacondoZig v1.0.2 bestbot-infer sin límite (`infer=200`) | 4.096 (8.192) | 51,57 % ± 0,81 % (+3,78σ, p=0,00016) | +1,66 ± 1,42 (+2,30σ) | 7,5 s / 3,1 s (frente a 14,0 / 13,1) |
| Single-Pass (`Q + AS ens3 + TTA`, sin búsqueda) | macondo-tf (9,6 M) | 4.000 (8.000) | 51,69 % ± 0,83 % (+3,98σ) | +3,87 ± 1,46 (+5,19σ) | 54,6 ms / 43,1 ms (frente a 77,8 / 58,0) |
| Single-Pass primario (`Q + AS-a + TTA`, sin búsqueda) | HastyBot clásico (KLV2) | 10.000 (20.000) | 58,27 % ± 0,55 % | +13,48 ± 0,96 | 36,9 partidas/s (1× H100) |
| Single-Pass primario (`Q + AS-a + TTA`, sin búsqueda) | Greedy | 10.000 (20.000) | 73,37 % ± 0,54 % | +52,72 ± 1,02 | 48,5 partidas/s (1× H100) |

## Requisitos de hardware

- VRAM: no disponible de forma explícita para el modo búsqueda; el conjunto completo de pesos ocupa 139,51 MB, por lo que cabe holgadamente en GPUs de consumo para inferencia single-pass.
- GPU recomendadas: H100 (usada en las evaluaciones de latencia y throughput: 36,9–48,5 partidas/s en single-pass primario).
- Consumer GPU: sí; el peso total del conjunto lo permite, y la v1.1 se ha optimizado además para Apple M4 Mac Mini (latencia de búsqueda de 13,7 s de media / 10,0 s de mediana).
- Opciones de despliegue: la rápida descarga y ejecución se realiza mediante el repositorio GitHub (`scripts/download_weights.py --revision v1.1`); no hay información sobre integración en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: single-pass primario 36,9 partidas/s contra HastyBot y 48,5 partidas/s contra Greedy en 1× H100; búsqueda completa 7,5–8,0 s por movimiento en H100.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Enfoque | Tasa de victoria vs MacondoZig / HastyBot | Licencia |
|---|---|---|---|---|---|
| Zeroberry v1.1 | Conjunto RL + búsqueda | 8 checkpoints (máx. 7,15 M) | Self-play desde cero, sin KLV2 | 51,32 % / 58,27 % | MIT (GPL-3.0 en `csrc/`) |
| MacondoZig v1.0.2 bestbot-infer | Bot con tablas | 9,6 M (`macondo-tf`) | Tablas de deja y heurísticas | Rival de referencia | No disponible |
| HastyBot clásico | Bot clásico | No disponible | KLV2 | 58,27 % en contra (Zeroberry) | No disponible |
| Greedy | Estrategia simple | — | Heurística greedy | 73,37 % en contra (Zeroberry) | No disponible |

## Limitaciones y advertencias

- El lexicón `NWL23` está protegido por derechos de autor de NASPA y **no se incluye en el repositorio**; sin él no se puede jugar partidas con el modelo.
- El modelo está entrenado exclusivamente para Scrabble variante NWL23 en inglés; no es un modelo de lenguaje ni admite otras tareas.
- La latencia de búsqueda es alta sin optimización (`v1.0`: 65,5 s de media en M4), por lo que en producción conviene usar la v1.1 con pesos auxiliares.
- Parte del código (`csrc/`) enlaza con MAGPIE bajo GPL-3.0, lo que puede afectar a la distribución combinada aunque los pesos sean MIT.
- Los resultados de benchmark proceden de semillas emparejadas sobre `TEST_SEED = 42`; se recomienda reproducirlos con las mismas semillas y el `manifest.json` incluido.
- No se han publicado datos sobre sesgos, robustez frente a lexicones distintos o generalización a otros juegos de tablero.

## Enlaces

- Hugging Face: https://huggingface.co/int3/zeroberry
- Repositorio GitHub: https://github.com/int3/zeroberry
- Descarga de pesos: `scripts/download_weights.py --revision v1.1` (o `--revision v1.0`)
