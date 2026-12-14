# danbrooks/draftzero-fdn-exp1

## Resumen

DraftZero experiment #1 es un agente de aprendizaje por refuerzo entrenado mediante self-play para jugar cualquier mazo limited de Magic: The Gathering Foundations (FDN), en lugar de especializarse en un único mazo. Lo desarrolla Daniel Brooks (usuario `danbrooks` en Hugging Face) sobre el framework MageZero y el motor de reglas XMage, y se publica como baseline y como conjunto de oponentes preentrenados para quien entrene agentes de limited, no como un jugador fuerte.

El modelo es una red transformer de 2 capas con dimensión `d_model` 512 que produce políticas de acción indexadas en un vocabulario específico (`FDN_SPG.tsv`). Se entrenó con 2.507 partidas repartidas en 34 generaciones durante unas 34 horas en una sola GPU RunPod L40S, con un coste aproximado de 28 dólares. Cada partida se juega con dos mazos extraídos al azar de un pool de 28.366 mazos de jugadores de alto rendimiento construidos a partir de datos públicos de 17lands.

Su relevancia es metodológica: demuestra que un único agente generalista puede añadir una ventaja modesta sobre búsqueda pura (55,8 % frente a raw search en la evaluación final, con intervalo de confianza del 95 % de 49–63 %) y libera todos los artefactos del experimento (checkpoints, mazos, partidas, métricas y dashboard) bajo licencia CC BY 4.0, lo que facilita reproducir y comparar futuros agentes de draft y limited.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas, `d_model` 512 (MageZero) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints en `.pt.gz`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt.gz`) |

## Arquitectura y entrenamiento

La red es el transformer de 2 capas de MageZero con `d_model` 512, que actúa como política sobre un vocabulario de acciones (`FDN_SPG.tsv`) emitido por una versión modificada de XMage. Cada checkpoint lleva su propio vocabulario de características y de acciones, por lo que para reproducir partidas se necesita MageZero 0.1.0 (v0.1.0-alpha más 7 commits del fork de Daniel Brooks), el vocabulario de acciones y la build generalista de XMage de la rama `exp1-fdn-generalist`.

El entrenamiento es self-play con búsqueda tipo Monte Carlo (MCTS) sobre 2.507 partidas en 34 generaciones, precedido por 96 partidas de arranque con búsqueda heurística que dieron lugar al checkpoint `gen0`. Cada partida empareja dos mazos muestreados al azar del pool de 28.366 mazos de entrenamiento (construidos a partir de 17lands FDN Premier Draft, jugadores con win-rate ≥60 %). La evaluación final se hizo contra raw search (misma búsqueda sin red) y contra el checkpoint `gen10`, donde el rendimiento se estancó.

## Capacidades

- Política de selección de acciones en partidas de Magic: The Gathering limited (formato FDN), tanto en draft como en juego.
- Juego con mazos arbitrarios del pool FDN, no limitado a un mazo concreto.
- Búsqueda guiada por red (MCTS con evaluación de red) frente a búsqueda pura.
- Generación de estadísticas de valor de cartas a partir del self-play (aunque con baja concordancia con 17lands: Spearman ρ = 0,28 en comunes desde gen 10).
- Reutilización como oponente preentrenado para entrenar otros agentes de limited.
- No es un modelo de lenguaje: no hay generación de texto, código, tool calling, visión ni capacidades multilingües.

## Casos de uso

- Entrenamiento de agentes de limited: usar los checkpoints `gen0`, `gen10` y `gen33` como oponentes fijos en evaluaciones intermedias de nuevos agentes, aprovechando que llevan asociados el vocabulario y la build de XMage necesarios.
- Investigación en self-play con MCTS: reproducir el bucle de entrenamiento con el harness `draft-zero` (MIT) y comparar curvas de rendimiento frente a raw search.
- Estudio de valoración de cartas: analizar las estadísticas de valor producidas por el agente y contrastarlas con las de 17lands, sabiendo que la concordancia actual es baja (ρ = 0,28 en comunes).
- Benchmark de generalización entre mazos: evaluar cómo se comporta un agente entrenado con un pool amplio frente a agentes especializados por mazo, usando los splits `decks.tsv` (28.366 train / 3.150 eval).
- Análisis de partidas: explotar `run/games.jsonl` y `run/metrics.jsonl` para estudiar decisiones, colores y resultados por generación.
- Desarrollo de motores y vocabularios: usar la build generalista de XMage y el vocabulario `FDN_SPG.tsv` como base para integrar nuevas acciones o formatos en pipelines de investigación.
- Docencia y divulgación de RL aplicado a juegos de cartas: el repositorio incluye dashboard, informe y todos los datos, lo que permite reproducir el experimento de principio a fin.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Entrenamiento | 2.507 partidas en 34 generaciones, 1× RunPod L40S, ~34 h, ~28 USD |
| Gen 33 vs raw search (evaluación final) | 110/197 (55,8 %, IC 95 % 49–63 %) |
| Gen 33 vs gen 10 (evaluación final) | 96/196 (49,0 %, IC 95 % 42–56 %) |
| Todas las evaluaciones de hitos vs raw search (agregado) | 137/238 (57,6 %, IC 95 % 51–64 %) |
| Concordancia de valor de carta con 17lands (Spearman ρ, comunes, gen 10+) | 0,28 |

## Requisitos de hardware

- Entrenamiento: una GPU RunPod L40S durante ~34 h para 2.507 partidas en 34 generaciones.
- Inferencia: no se publican requisitos específicos; el checkpoint es una red de 2 capas con `d_model` 512 y el repositorio ocupa 0,6 GB, por lo que debería caber en GPU consumer, aunque no hay cifras oficiales de VRAM.
- GPU recomendadas: no disponible; el autor solo documenta L40S para entrenamiento.
- Despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI; la inferencia se hace a través del harness `draft-zero` y de XMage con la build generalista.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DraftZero experiment #1 | Agente RL (transformer 2 capas, `d_model` 512) | No disponible | No disponible | 55,8 % vs raw search (IC 95 % 49–63 %) | CC BY 4.0 | Hugging Face + repos GitHub |
| MageZero (base) | Framework de agentes RL para MTG | No disponible | No disponible | No disponible | No disponible | GitHub (WillWroble/MageZero) |
| Agentes especializados por mazo | Agentes RL por mazo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos públicos comparables de otros agentes generalistas de limited de MTG en la información proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como baseline y conjunto de oponentes preentrenados, no como un jugador fuerte.
- El entrenamiento se estancó alrededor de la generación 10: `gen33` frente a `gen10` da 49,0 %, sin mejora clara.
- Las estadísticas de valor de cartas del self-play no son fiables: el removal premium se juega al 45–46 % frente al 58 % de 17lands, y la correlación Spearman con 17lands es de 0,28 en comunes.
- Los intervalos de confianza son amplios (49–63 % en la evaluación final), por lo que la ventaja sobre raw search es modesta y con incertidumbre.
- Dependencias frágiles: requiere MageZero 0.1.0 con 7 commits del fork, una build concreta de XMage (`exp1-fdn-generalist`, commit `5a32441c`) y el vocabulario `FDN_SPG.tsv`; no se ha probado end-to-end fuera del harness de entrenamiento ni la carga bajo MageZero v0.2.0.
- Ámbito restringido al formato FDN limited y a un pool de mazos de jugadores con win-rate ≥60 %; no hay evidencia de generalización a otros formatos.
- Licencia CC BY 4.0: uso comercial permitido con atribución a 17lands y a esta release; los datos de origen son de 17lands (también CC BY 4.0).
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/danbrooks/draftzero-fdn-exp1
- MageZero (framework base): https://github.com/WillWroble/MageZero
- Fork de MageZero usado: https://github.com/danieljbrooks/MageZero/tree/bcc76de
- Harness de entrenamiento `draft-zero`: https://github.com/danieljbrooks/draft-zero/tree/exp1-fdn-generalist
- Vocabulario de acciones `FDN_SPG.tsv`: https://github.com/danieljbrooks/draft-zero/blob/exp1-fdn-generalist/assets/vocab/FDN_SPG.tsv
- Build generalista de XMage: https://github.com/danieljbrooks/mage/tree/exp1-fdn-generalist
- XMage upstream: https://github.com/magefree/mage
- 17lands: https://www.17lands.com/
- Datasets públicos de 17lands: https://www.17lands.com/public_datasets
- Issue de MageZero con consejos de rendimiento: https://github.com/WillWroble/MageZero/issues/3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
