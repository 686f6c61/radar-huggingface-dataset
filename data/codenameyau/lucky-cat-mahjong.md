# codenameyau/lucky-cat-mahjong

## Resumen

Lucky Cat Mahjong es una colección de pesos de redes neuronales entrenadas mediante aprendizaje por refuerzo y self-play para jugar al mahjong de Hong Kong. El proyecto lo desarrolla codenameyau como parte del videojuego Lucky Cat Mahjong, que incluye un entrenador integrado. No se trata de un modelo de lenguaje, sino de un conjunto de políticas especializadas en un dominio muy concreto: la toma de decisiones en una partida de mahjong a cuatro jugadores.

El repositorio agrupa tres linajes de modelos neuronales (Neural Cat, Lucky Cat y Only Orphans) junto con una línea base basada en reglas llamada Jorge Yau. Cada linaje mantiene su propio historial de versiones, y el modelo que el juego utiliza en cada linaje aparece en la carpeta raíz correspondiente, mientras que las versiones anteriores se conservan en `models/`. La versión más reciente destacada es Neural Cat NC23 (`NCR11c2`), que emplea una arquitectura DeepSets con codificador 1D-Conv equivariante de palos.

La relevancia del proyecto reside en su enfoque metodológico: entrena cada linaje únicamente contra versiones anteriores de sí mismo y solo publica un modelo tras superar un umbral de rendimiento en partidas emparejadas sobre el simulador nativo. Además, publica los conjuntos de datos de partidas completas, lo que permite reproducir y auditar los resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal específica de dominio: DeepSets con codificador 1D-Conv equivariante de palos (Neural Cat); red sin reglas incorporadas con búsqueda look-ahead (Lucky Cat); misma red que Neural Cat con reglas fijas (Only Orphans) |
| Parámetros totales | no disponible (Neural Cat NC22 ocupa ~449 KB en float16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es el estado observable del asiento) |
| Tipos de cuantización | no disponible (pesos en float16) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | JSON (`neural-cat.json` y equivalentes por linaje) |

## Arquitectura y entrenamiento

Neural Cat parte de la versión NC22 (`featureVersion: 5`, ~449 KB en float16) y combina un codificador 1D-Conv de 48 canales con simetría de palos sobre una representación de 34×24, más 32 escalares globales que forman un estado de 192 dimensiones. Cada candidato legal se representa con 64 características y un embedding de ficha de 128 dimensiones obtenido por gather directo. La red puntúa conjuntamente cada descarte, reclamación (pung, chow, kong) y declaración de kong legal, con una comprobación de contradicción (`consistentFirst`). En NC23 se añaden ajustes de juego en `meta.play` que ponderan la probabilidad de victoria y la probabilidad de victoria por faan.

Lucky Cat emplea una red sin reglas incorporadas que asigna una probabilidad a cada movimiento legal y una pequeña búsqueda look-ahead que selecciona entre sus mejores descartes, contabilizando también victorias sobre descartes de otros jugadores. Only Orphans reutiliza la red de Neural Cat dentro de reglas fijas (prioriza 1s, 9s y honores, antepone Trece Huérfanos y nunca hace chow). El entrenamiento es por self-play con aprendizaje por refuerzo: desde NC10, lc33 y OW1, cada modelo se entrena solo contra versiones anteriores de su propio linaje y se publica únicamente tras superar su umbral en partidas emparejadas del simulador nativo. No se especifican en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si hubo RLHF o DPO (no aplica en este dominio).

## Capacidades

- Selección de descartes legales en mahjong de Hong Kong, puntuando cada opción en puntos esperados.
- Decisión conjunta sobre reclamaciones (pung, chow, kong) y declaraciones de kong.
- Lectura de la mano propia y del estado observable del asiento (cada estrategia ve solo lo que su asiento puede ver).
- Búsqueda look-ahead limitada en Lucky Cat para elegir entre los mejores descartes.
- Juego con reglas fijas especializadas en Only Orphans (Trece Huérfanos, prioridad de terminales y honores).
- Adaptación de estilo de juego mediante ajustes en `meta.play` (peso de victoria y de faan).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión ni audio.

## Casos de uso

- Integración como oponente en el videojuego Lucky Cat Mahjong: el modelo se carga desde el JSON del linaje correspondiente y sustituye a la política del asiento para ofrecer una IA entrenada con self-play.
- Entrenador y análisis de partidas: al puntuar cada movimiento legal en puntos esperados, el modelo puede señalar el descarte o la reclamación óptima y compararla con la jugada del usuario.
- Investigación en aprendizaje por refuerzo aplicado a juegos de información imperfecta: el repositorio publica linajes versionados y partidas completas, lo que permite reproducir curvas de mejora entre versiones.
- Evaluación comparativa de estrategias: la tabla de puntos por mano entre Neural Cat, Jorge Yau, Only Orphans y Lucky Cat permite estudiar el equilibrio entre frecuencia de victoria y tamaño de las victorias.
- Generación de datos sintéticos de partidas: el conjunto `mixed-100k-2` contiene 2.086.510 manos sobre 100.000 partidas completas, útil para entrenar o validar otras políticas.
- Benchmark de agentes basados en reglas frente a agentes neuronales: la línea base Jorge Yau sirve como referencia reproducible para medir la ganancia real del aprendizaje.
- Estudio de estilos de juego: comparar Lucky Cat (más manos ganadas, victorias pequeñas) con Neural Cat (menos manos, victorias mayores) ilustra el compromiso entre frecuencia y magnitud en la recompensa.

## Benchmarks y rendimiento

Evaluación del 2026-12-02 en la versión 0.86.0 del juego, con 100.000 partidas completas de las cuatro rondas (semillas 8.100.001 a 8.200.000), un asiento por estrategia y rotación de asientos en cada partida: 2.086.510 manos.

| Estrategia | Puntos por mano | Manos ganadas | Deal-ins | Victoria media | Faan medio | Manos límite |
|---|---:|---:|---:|---:|---:|---:|
| Neural Cat NC20 (`NU2g`) | +23,9 ± 1,3 | 26,9% | 13,4% | 265 puntos | 4,46 | 6.257 |
| Jorge Yau (basado en reglas) | +10,8 ± 1,3 | 17,3% | 13,6% | 346 puntos | 4,79 | 5.291 |
| Only Orphans OO5 (`OVC1`) | −3,9 ± 1,2 | 14,0% | 16,0% | 340 puntos | 5,18 | 5.217 |
| Lucky Cat lc44 (`LP12l`) | −30,7 ± 0,9 | 27,7% | 13,5% | 112 puntos | 4,30 | 446 |

Puntos netos entre pares sobre las 2.086.510 manos (puntos de la fila ganados a la columna):

| | Jorge Yau | Neural Cat | Lucky Cat | Only Orphans |
|---|---:|---:|---:|---:|
| **Jorge Yau** |  | −4.203.184 | +21.807.968 | +4.810.968 |
| **Neural Cat** | +4.203.184 |  | +32.003.224 | +13.958.968 |
| **Lucky Cat** | −21.807.968 | −32.003.224 |  | −10.238.456 |
| **Only Orphans** | −4.810.968 | −13.958.968 | +10.238.456 |  |

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos de Neural Cat NC22 ocupan aproximadamente 449 KB en float16, por lo que la inferencia cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada. Una GPU integrada o CPU es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; el cuello de botella es la lógica del juego y la búsqueda look-ahead de Lucky Cat, no los pesos.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI no aplican). El despliegue previsto es la carga del JSON dentro del motor del juego Lucky Cat Mahjong.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neural Cat NC23 (`NCR11c2`) | Red neuronal específica de mahjong | no disponible (~449 KB en float16 para NC22) | no aplica | no disponible | Hugging Face |
| Lucky Cat lc45 (`LR12o3`) | Red neuronal + búsqueda look-ahead | no disponible | no aplica | no disponible | Hugging Face |
| Only Orphans OO6 (`O7lt0r6`) | Red neuronal con reglas fijas | no disponible | no aplica | no disponible | Hugging Face |
| Jorge Yau | Algoritmo basado en reglas | no aplica | no aplica | no disponible | Incluido en el juego |

No se dispone de información sobre otros modelos comparables de mahjong en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts en lenguaje natural ni procesa documentos.
- Dominio cerrado: solo es válido para mahjong de Hong Kong con las reglas y el simulador del proyecto; no se transfiere a otros juegos ni a otras variantes sin reentrenamiento.
- Cada estrategia ve únicamente lo que su asiento puede ver; no hay acceso a información oculta, lo que limita el techo de rendimiento en información imperfecta.
- Lucky Cat gana muchas manos pero con victorias pequeñas (112 puntos de media) y pierde puntos netos frente a las otras tres estrategias; su uso en producción debe considerar ese perfil de riesgo.
- Only Orphans presenta la mayor tasa de deal-ins (16,0%) y un rendimiento neto negativo en la evaluación de referencia.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial; es un caveat importante antes de integrar los pesos en un producto.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no opera sobre lenguaje ni datos textuales.
- Los resultados dependen de la composición de la mesa: la propia documentación advierte de que los puntos varían según quién se siente a jugar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codenameyau/lucky-cat-mahjong
- Repositorio del juego: https://github.com/codenameyau/lucky-cat-mahjong
- Conjunto de datos de partidas: https://huggingface.co/datasets/codenameyau/lucky-cat-mahjong-games
- Tablas completas de patrones de mano: https://huggingface.co/datasets/codenameyau/lucky-cat-mahjong-games/blob/main/docs/hand-patterns-2.md
