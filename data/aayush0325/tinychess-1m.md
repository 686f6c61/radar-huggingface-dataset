# aayush0325/tinychess-1m

## Resumen

TinyChess v2 es una familia de transformadores pequenos entrenados para predecir movimientos legales de ajedrez sin busqueda (search-free). Lo desarrolla el autor independiente aayush0325 y se publica en Hugging Face bajo el identificador `aayush0325/tinychess-1m`. El checkpoint por defecto, denominado Medium, tiene 3.085.187 parametros en FP32 y alcanza un 54,91 % de acierto top-1 imitando movimientos humanos en 50.000 posiciones de test disjuntas por partida del dataset Chessnet Lichess 2000+.

El modelo resuelve un problema concreto: obtener un motor de ajedrez neuronal que juegue razonablemente en una sola pasada hacia adelante (one forward pass), sin arbol de busqueda, con latencia de milisegundos en CPU y capacidad de ejecutarse en el navegador via WebAssembly. Ademas de clasificar movimientos legales, predice el resultado esperado (victoria, tablas o derrota) para el jugador que mueve, lo que lo hace util tanto como politica como para evaluacion posicional.

Su relevancia actual radica en que combina imitation learning, destilacion de Stockfish y reinforcement learning de un paso en un modelo de apenas 3 millones de parametros, con un estudio de interpretabilidad publicado (cabezas de atencion que detectan ataques rivales con AUROC 0,9978 en la variante pieces-only de 77M). El repositorio incluye ocho checkpoints con distintos compromisos de tamano y rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (search-free, prediccion de movimientos legales) |
| Parametros totales | 3.085.187 (checkpoint Medium por defecto); variantes de 1.062.595 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada es una posicion de tablero, no secuencia de texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP32 |
| Idiomas soportados | no disponible (dominio ajedrez, no lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (via PyTorch) |

## Arquitectura y entrenamiento

TinyChess v2 es un transformer pequeno que recibe una representacion del tablero (piezas, derechos de enroque y, segun variante, banderas geometricas de ataque) y produce un ranking sobre movimientos legales junto con una prediccion de resultado W/D/L. No emplea busqueda: la politica se obtiene directamente de una pasada hacia adelante.

El entrenamiento combina tres regimenes segun el checkpoint: imitation learning supervisado sobre posiciones de Lichess (40M o 77M posiciones), destilacion de conocimiento desde Stockfish (checkpoint `distill`, con objetivos de motor, etiquetas humanas y anclaje KL) y reinforcement learning de un paso con recompensas muestreadas de Stockfish (checkpoints `rl` y `rl2`). La variante `attacks` anade 12 banderas geometricas de ataque; la variante `pieces` prescinde de ellas. El checkpoint `medium` entrena desde cero con caracteristicas de ataque sobre 77M posiciones.

## Capacidades

- Prediccion de movimientos legales de ajedrez con ranking top-1, top-3 y distribucion completa.
- Prediccion de resultado esperado (victoria, tablas, derrota) para el jugador que mueve.
- Juego sin busqueda en una sola pasada, con latencia de milisegundos en CPU.
- Ejecucion en navegador mediante WebAssembly (demo interactiva incluida en el repositorio).
- Resolucion de lineas de puzzles de Lichess (2.582/4.096 lineas completas en RL v2).
- Interpretabilidad: cabezas de atencion identificables que detectan piezas atacantes (AUROC 0,9978 en pieces-only 77M, capa 4).
- Inspeccion de atencion y batallas entre modelos en la demo web.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Motores de ajedrez ligeros en navegador: el modelo corre en WebAssembly con latencia mediana de 11,90 ms en CPU (Ryzen 7 7435HS, un hilo), lo que permite integrar un oponente neuronal en aplicaciones web sin servidor.
- Analisis de posiciones en tiempo real: la prediccion W/D/L y el ranking de movimientos permiten anotar partidas o sugerir jugadas en interfaces de estudio con respuesta inmediata.
- Entrenamiento de ajedrecistas: la demo incluye 1.920 partidas grabadas y 4.096 puzzles; el modelo puede usarse como sparring de nivel intermedio (Elo de ajuste 1.883 frente a tres configuraciones de Stockfish, benchmark de motor fijo, no rating humano).
- Investigacion en interpretabilidad: las cabezas de atencion identificadas permiten estudiar como un transformer pequeno representa ataques y amenazas, con intervenciones sobre piezas emparejadas documentadas en el estudio publicado.
- Destilacion y RL como banco de pruebas: la familia de ocho checkpoints (pieces, attacks, rl, medium, distill, rl2) sirve para comparar imitation learning, destilacion y RL de un paso en un dominio con reglas verificables.
- Filtrado y generacion de datasets de ajedrez: el ranking top-3 (82,98 % en Medium) puede usarse para priorizar candidatos en pipelines de anotacion o generacion de posiciones de entrenamiento.
- Evaluacion de motores clasicos: el benchmark de 192 puntos contra Stockfish y el conteo de lineas de puzzle ofrecen una metricas reproducible para comparar politicas neuronales sin busqueda.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card, para TinyChess v2 Medium (77M):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Prediccion de movimiento legal | Chessnet Lichess 2000+ (primeras 50.000 posiciones de test) | Top-1 accuracy | 0,54908 |
| Prediccion de movimiento legal | Chessnet Lichess 2000+ (primeras 50.000 posiciones de test) | Top-3 accuracy | 0,82982 |

Tabla comparativa interna de checkpoints publicada en la model card (Elo de ajuste frente a tres configuraciones de Stockfish, benchmark de motor fijo):

| Checkpoint | Top-1 humano | Top-1 novel | Lineas de puzzle | W-D-L | Elo ajuste (95 %) | CPU p50 |
|---|---:|---:|---:|---:|---:|---:|
| Medium · 77M | 54,91 % | 55,10 % | 59,86 % | 134-23-35 | 1.883 (1.824-1.947) | 11,90 ms |
| RL · v2 | 53,11 % | 53,47 % | 63,04 % | 129-33-30 | 1.883 (1.830-1.940) | 12,19 ms |
| Pieces · 77M | 53,64 % | 53,62 % | 55,98 % | 130-24-38 | 1.861 (1.807-1.919) | 5,24 ms |
| Stockfish student | 53,71 % | 54,03 % | 62,77 % | 122-32-38 | 1.836 (1.772-1.899) | 11,92 ms |
| Attacks · 77M | 53,65 % | 53,73 % | 57,96 % | 120-22-50 | 1.795 (1.747-1.848) | 5,38 ms |
| RL · v1 | 52,55 % | 52,51 % | 52,00 % | 109-39-44 | 1.781 (1.717-1.845) | 5,22 ms |
| Pieces · 40M | 52,85 % | 52,73 % | 53,88 % | 110-29-53 | 1.758 (1.706-1.812) | 5,42 ms |
| Attacks · 40M | 52,89 % | 52,86 % | 54,88 % | 114-19-59 | 1.753 (1.693-1.815) | 5,25 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3.085.187 parametros en FP32 el peso ocupa aproximadamente 12,3 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren; el modelo esta disenado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU de un solo hilo.
- Opciones de despliegue: PyTorch (libreria declarada), WebAssembly para navegador (demo offline en `TinyChess-demo.zip`), y el repositorio de codigo en GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 11,90 ms por llamada en Medium y 5,22-5,42 ms en las variantes de 1,06M, medidas en un hilo de Ryzen 7 7435HS (500 llamadas tras 20 de calentamiento, incluyendo codificacion, filtrado legal y ranking).

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos externos de la misma categoria (motores neuronales de ajedrez sin busqueda). La unica comparativa disponible es interna entre los ocho checkpoints de la propia familia, recogida en la seccion de benchmarks. Como referencia de categoria, el modelo se compara contra Stockfish en un benchmark de motor fijo (Elo de ajuste 1.883), pero no se ofrecen datos de otros transformadores de ajedrez.

## Limitaciones y advertencias

- El Elo de 1.883 es un ajuste frente a tres configuraciones de Stockfish en un benchmark de motor fijo, no un rating humano; no debe interpretarse como fuerza de juego humana equivalente.
- El modelo no usa busqueda: su fuerza esta acotada por la politica de una sola pasada y queda por debajo de motores con arbol de busqueda.
- La diferencia de Elo entre Medium y el lider de v1 es de +102,1 [+18,3, +189,3] en las aperturas de seleccion, pero en 32 aperturas adicionales excluidas de la seleccion la diferencia es +34,9 [-59,1, +126,6], con intervalos que dejan la direccion sin resolver.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial.
- Los resultados de benchmarks del model-index estan marcados como no verificados (`verified: false`).
- El nombre del repositorio (`tinychess-1m`) antecede a la variante de 3M parametros; el checkpoint por defecto es Medium (3.085.187 parametros), no el modelo de 1,06M.
- La accuracy humana se mide sobre posiciones de test disjuntas por partida; la accuracy novel excluye tableros vistos en cualquiera de los 77 shards de entrenamiento (39.314 filas), por lo que ambas metricas no son directamente comparables con otros trabajos.
- No hay informacion sobre sesgos, alucinacion en sentido de lenguaje natural ni soporte multilingue, al tratarse de un modelo de dominio cerrado (ajedrez).

## Enlaces

- Hugging Face: https://huggingface.co/aayush0325/tinychess-1m
- Demo interactiva: https://tinychess-1m.vercel.app/
- Tour del tablero: https://tinychess-1m.vercel.app/?tour=1
- Estudio y formulas: https://tinychess-1m.vercel.app/study.html
- Informe PDF: https://tinychess-1m.vercel.app/report.pdf
- Codigo en GitHub: https://github.com/aayush0325/tinychess
- Demo offline (ZIP): https://huggingface.co/aayush0325/tinychess-1m/resolve/main/TinyChess-demo.zip
- Pesos por defecto (Medium): https://huggingface.co/aayush0325/tinychess-1m/resolve/main/model.safetensors
- Dataset Chessnet Lichess 2000+: https://huggingface.co/datasets/nikaata007/chessnet-lichess-2000plus
- Dataset Lichess puzzles: https://huggingface.co/datasets/Lichess/chess-puzzles
- Paper referenciado (arXiv 2402.04494): https://arxiv.org/abs/2402.04494
