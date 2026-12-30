# balllvin/NOCA-Game-E2B

## Resumen

NOCA-Game-E2B es un scaffold de agente para juegos desarrollado por balllvin, construido sobre el modelo base google/gemma-4-E2B-it. El repositorio no contiene pesos entrenados: agrupa el harness de herramientas de raton y teclado (`game_control`), siete entornos de RL verificables renderizados en pixeles (ajedrez con Stockfish 18, 2048, Connect-4, Sudoku, Buscaminas, Tetris y FPS Aim), un adaptador de replays de CS2/CS:GO y los scripts de entrenamiento Dr. GRPO con adaptadores LoRA por juego.

El objetivo es entrenar un agente de computer-use que controle juegos desde observaciones visuales mediante tool calling real (movimientos de raton absolutos y relativos, pulsaciones sostenidas, secuencias de micro-ticks), en lugar de elegir acciones abstractas. Cada entorno incorpora un oraculo o verificador determinista que permite RLVR (RL con recompensa verificable): Stockfish 18 en ajedrez, solver CSP exacto en Buscaminas, minimax con bitboard de 49 bits en Connect-4, MRV con solucion unica en Sudoku y expectimax en 2048.

Es relevante como plantilla reproducible de entrenamiento de agentes con recompensa verificable y como referencia de los fallos documentados de la version anterior (NOCA 1.2 perdio 58,6 puntos porcentuales de razonamiento multi-documento frente al base E2B en IDs emparejados de `v4_hard`, emitio 251 llamadas a `terminate` frente a 45 en NOCA 1.0 y filtraba fronteras de parada `<|tool_response>`). El estado actual es una release previa al entrenamiento: no se han publicado pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre google/gemma-4-E2B-it (modelo base de arquitectura no detallada en la informacion disponible) |
| Parametros totales | no disponible (tamano de repo 0.0 GB; sin pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo hermano balllvin/NOCA-1.2-E2B-GGUF se distribuye en GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (sin pesos; el repo contiene harness, entornos, scripts y demo) |

## Arquitectura y entrenamiento

El pipeline parte de google/gemma-4-E2B-it y aplica adaptadores LoRA por juego con Dr. GRPO sobre recompensas verificables generadas por los oraculos de cada entorno. El harness define un esquema unificado de `game_control` con `mouse_move_abs`, `mouse_move_rel` sin limite, `mouse_button` sostenido, `mouse_wheel`, `key_state` con multiples teclas simultaneas, `action_seq` de 1 a 16 micro-ticks, `wait_ms` y `noop`, sin sesgo hacia la herramienta `terminate`. Un `InputState` con estado mantiene la coherencia entre llamadas.

El formateador de chat de Gemma-4 coloca la imagen antes del texto y supervisa explicitamente la frontera de respuesta de herramienta (en lugar de enmascararla con -100), incorpora un parser que rechaza claves duplicadas, un lint de prompts HUD limitado a informacion observable y un detector de bucles. La configuracion de entrenamiento aplica limites solo de fisica (`max_seq_len=0`, `enable_thinking=Tr…`, texto truncado en la model card). No se informa del numero de tokens de entrenamiento ni de la composicion del dataset, aunque se cataloga un conjunto de 43 datasets de Hugging Face verificados con HTTP 200, entre ellos `wangyz1999/X-EGO-CS`, `TeaPearce/CounterStrike_Deathmatch`, `Lichess/chess-puzzles`, `Masao-Taketani/vizdoom-inference-pixel-dataset` y `CraftJarvis/minecraft-grounding-action-dataset`.

Los entornos renderizan su estado en pixeles; la frecuencia de tick es de 1 Hz en los juegos de tablero y de 20 Hz en Tetris y FPS Aim. El adaptador `cs2_replay` usa los replays de `wangyz1999/X-EGO-CS` como fixture de evaluacion.

## Capacidades

- Generacion de acciones de juego mediante tool calling real: raton absoluto, raton relativo sin limite, botones sostenidos, rueda y estado de teclas simultaneas.
- Secuencias de micro-acciones de 1 a 16 ticks por llamada (`action_seq`), esperas (`wait_ms`) y acciones nulas (`noop`).
- Agentes multi-paso con estado interno de entrada (`InputState`) y deteccion de bucles.
- Razonamiento visual a partir de fotogramas renderizados en pixeles (formato imagen-antes-de-texto de Gemma-4).
- Control en siete dominios de juego: ajedrez (UCI/Stockfish), 2048, Connect-4, Sudoku, Buscaminas, Tetris (SRS) y FPS Aim en pasillo 3D con ADS y WASD.
- Adaptador de replays de CS2/CS:GO.
- Capacidad de thinking del modelo base (la configuracion de entrenamiento menciona `enable_thinking`), sin detalles adicionales disponibles.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Entrenamiento y evaluacion de agentes con recompensa verificable (RLVR): los siete entornos aportan recompensas deterministas y comprobadas por CI (71/71 en el verificador de ida y vuelta), lo que permite reproducir curvas de aprendizaje sin etiquetado humano.
- Investigacion en computer-use con raton y teclado: el harness `game_control` sirve como banco de pruebas para politicas que deben operar interfaces graficas reales con movimiento relativo y teclas sostenidas, transferible despues a aplicaciones de escritorio.
- Desarrollo de jugadores automaticos en juegos de tablero: el oraculo de Stockfish 18 (con `perft` exacto), minimax de bitboard y solver CSP proporcionan rivales y verificadores para medir la calidad de cada jugada, no solo el resultado final.
- Evaluacion de robustez de agentes frente a fallos de protocolo: el parser con rechazo de claves duplicadas, el lint de HUD observable y el detector de bucles permiten auditar problemas como llamadas repetidas a `terminate` o fugas de fronteras de respuesta de herramienta.
- Ajuste fino por dominio con LoRA sobre un modelo compacto: el pipeline por adaptador demuestra como especializar un modelo E2B en tareas de control visual sin reentrenar el base completo.
- Analisis offline de partidas de CS2/CS:GO: el adaptador de replays permite convertir demos en trayectorias supervisables y compararlas contra un fixture de referencia (5,00/5,00 frente a 2,38/5,00 aleatorio).
- Audicion de modelos previos y regresiones: el repositorio documenta cuantitativamente las perdidas de NOCA 1.2, de modo que puede usarse como metodologia para diagnosticar degradacion en ajustes de chat y herramientas.

No hay pesos del modelo publicados, por lo que estos casos se refieren al pipeline y a los entornos, no a un agente desplegado listo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la informacion disponible. Si se publican baselines de CPU verificados de los oraculos y verificadores (no del modelo entrenado):

| Entorno | Oracle / verificador | Tick Hz | Recompensa oraculo (legal %) | Recompensa aleatoria (legal %) | Paso ms |
|---|---|---:|---:|---:|---:|
| `chess` | Stockfish 18 UCI, `perft` exacto | 1 | 4,000 (100,0 %) | 0,000 (16,7 %) | 11,61 |
| `2048` | Expectimax profundidad 2/3 | 1 | 4,933 (100,0 %) | 4,073 (94,4 %) | 7,93 |
| `connect4` | Minimax alfa-beta con bitboard de 49 bits | 1 | 6,000 (100,0 %) | 1,879 (100,0 %) | 7,45 |
| `sudoku` | MRV con solucion unica | 1 | 4,965 (100,0 %) | 0,685 (61,1 %) | 7,35 |
| `minesweeper` | Solver CSP exacto con enteros grandes | 1 | 6,142 (100,0 %) | 1,199 (80,0 %) | 4,79 |
| `tetris` | SRS + bolsa de 7 + oraculo Dellacherie | 20 | 6,167 (100,0 %) | 0,414 (100,0 %) | 3,40 |
| `fps_aim` | Pasillo 3D, `dx/dy` relativo, ADS, WASD | 20 | 5,214 (100,0 %) | 0,483 (100,0 %) | 4,35 |
| `cs2_replay` | Adaptador de `wangyz1999/X-EGO-CS` | — | 5,00/5,00 (fixture) | 2,38/5,00 | — |

Otros resultados verificados: CI de ida y vuelta 71/71 (100,0 %) en los ocho entornos; tests unitarios de CPU 39/39; catalogo de datasets 43/43 con HTTP 200.

## Requisitos de hardware

- VRAM para inferencia: no disponible (no hay pesos publicados). El base Gemma-4-E2B-it es un modelo compacto y el entrenamiento se ejecuta en GPU de Colab, pero la model card no detalla memoria.
- GPU recomendadas: no disponible. Los scripts de entrenamiento estan preparados para Colab.
- Inferencia en CPU: los oraculos y entornos corren en CPU con pasos de 3,40 a 11,61 ms por tick, pero esto mide los entornos, no el modelo.
- Renderizado de la demo: video 1920x1080 a 60 fps producido con Cinetic Studio 3.1, sin requisitos de GPU especificados.
- Opciones de despliegue: no disponible para este modelo. El proyecto hermano balllvin/NOCA-1.2-E2B-GGUF indica una via GGUF para modelos de la misma familia.
- Latencia y throughput del modelo: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| NOCA-Game-E2B | no disponible (base Gemma-4-E2B-it) | no disponible | Agente de juegos con harness de raton/teclado y RLVR | apache-2.0 | Sin pesos; harness y entornos publicos | 7 entornos verificables, CI 71/71 |
| balllvin/NOCA-1.2-E2B-GGUF | no disponible | no disponible | Co-piloto de escritorio (compaMero de NOCA-Dive) | no disponible | Pesos en GGUF | Version anterior con adaptador `noca12_polish_dpo`; perdida de 58,6 pp en razonamiento multi-documento |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal conversacional | no disponible en la informacion | Publico en Hugging Face | Base sobre la que se entrena NOCA-Game |

No se dispone de datos para comparar con otros modelos de agentes de juegos.

## Limitaciones y advertencias

- No hay pesos entrenados: la propia model card declara que este repositorio es una release previa al entrenamiento y que los pesos de `NOCA-Game-E2B` estan pendientes de entrenamiento en GPU de Colab. El tamano de repo es 0.0 GB.
- Las cifras de oraculos y baselines aleatorios miden los entornos y verificadores, no el rendimiento de un modelo. No deben citarse como resultados del modelo.
- La model card esta truncada en la seccion de entrenamiento (`enable_thinking=Tr…`); faltan detalles de hiperparametros, datos y composicion del dataset.
- La licencia apache-2.0 se indica en los metadatos, pero la licencia y las condiciones de uso comercial del modelo base google/gemma-4-E2B-it no se detallan en la informacion disponible; conviene verificarlas antes de uso en produccion.
- Riesgo de alucinacion y sesgos: no disponibles. En agentes de computer-use el fallo tipico observado en versiones previas incluye llamadas espurias a `terminate` (251 frente a 45) y fugas de fronteras de respuesta de herramienta, problemas que el harness actual intenta mitigar.
- Idioma: no se documenta cobertura multilingue; los prompts HUD son solo observables.
- El adaptador de CS2/CS:GO depende de datasets externos; el catalogo excluye `RekaAI/CS2-10k` (retirado por Valve), `blanchon/opencs2` (HTTP 401) y `AceAction/AceAction-5M` (vacio), lo que limita la disponibilidad de datos de ese dominio.
- La fiabilidad de la transferencia a juegos fuera de los siete entornos no esta evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/NOCA-Game-E2B
- Repositorio fuente: https://github.com/Balllvin/noca-game
- Companion desktop co-pilot: https://github.com/Balllvin/noca-dive
- Modelo GGUF hermano: https://huggingface.co/balllvin/NOCA-1.2-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Demo: https://huggingface.co/balllvin/NOCA-Game-E2B/resolve/main/demo/noca_game_demo.mp4
- Poster de la demo: https://huggingface.co/balllvin/NOCA-Game-E2B/resolve/main/demo/poster.png
- Herramienta de renderizado de la demo: https://github.com/Leonxlnx/cinetic
- Dataset de replays CS2 referenciado: https://huggingface.co/datasets/wangyz1999/X-EGO-CS
