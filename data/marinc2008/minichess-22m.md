# Marinc2008/minichess-22m

## Resumen

MiniChess-22M es un modelo transformer de ajedrez de 21,78 millones de parámetros entrenado desde cero por el desarrollador independiente Marinc2008 (Michele Progetto). El modelo predice movimientos y evaluación de posiciones a partir de representaciones 2D del tablero, incorporando sesgo posicional relativo y una variante del mecanismo Smolgen de Lc0 (Leela Chess Zero). Se distribuye como pesos PyTorch, ONNX y safetensors, y se acompaña de un motor UCI propio escrito en C++20 sobre ONNX Runtime con CUDA Graph.

La relevancia del proyecto está en su escala de entrenamiento: se entrenó íntegramente en una única GPU de portátil (RTX 5050 Laptop, 8 GB de VRAM, con un pico de 3,67 GB) sobre un dataset de 30 millones de posiciones. A pesar de ese tamaño reducido, la versión v2.1 alcanza un 70,04 % de acierto en 10 000 puzles de Lichess en modo solo política (Elo estimado 1798) y un 96,80 % con búsqueda MCTS de 800 nodos (Elo 2694), lo que lo convierte en un caso de estudio interesante sobre eficiencia en modelos especializados pequeños.

El modelo no es un modelo de lenguaje general: no procesa texto libre ni mantiene conversaciones. Su dominio es exclusivamente el ajedrez, y su uso previsto es como motor de ajedrez o como componente de evaluación/política dentro de pipelines de búsqueda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con sesgo posicional relativo 2D y Smolgen estilo Lc0 |
| Parámetros totales | 21,78 M (v2.1); 22,19 M (v1) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos completos en safetensors, ONNX y PyTorch) |
| Idiomas soportados | no disponible (dominio ajedrez, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, PyTorch (checkpoint) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder especializado en ajedrez. La versión v2.1 (`MiniChessFormer-2D`) sustituye la codificación 1D de la v1 por un sesgo posicional relativo 2D sobre el tablero, complementado con una implementación del mecanismo Smolgen de Leela Chess Zero, que genera sesgos de atención dependientes de la posición. El modelo produce dos cabezas: una política (distribución sobre movimientos legales) y una evaluación de posición, siguiendo el esquema habitual de AlphaZero/Lc0.

El entrenamiento se realizó desde cero sobre un dataset de 30 millones de posiciones (el mismo para v1 y v2.1, lo que permite una comparación controlada). No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF/DPO (no aplicable en este dominio) ni número exacto de tokens o pasos. La innovación técnica destacable es la viabilidad del entrenamiento completo en una GPU de consumo con 8 GB de VRAM, con un pico de 3,67 GB, lo que sugiere un diseño cuidadoso de memoria (batch pequeño, posiblemente gradient checkpointing o precisión mixta).

## Capacidades

- Predicción de política: distribución de probabilidad sobre movimientos legales en una posición dada.
- Evaluación de posición: estimación de valor de la posición para cada bando.
- Integración con búsqueda MCTS: el motor C++20 implementa MCTS con c_puct dinámico estilo Lc0, resolución exacta de mate y parada temprana inteligente.
- Motor UCI: el repositorio incluye un motor compatible con UCI que usa ONNX Runtime con CUDA Graph.
- Inferencia en CPU y GPU: los pesos ONNX permiten despliegue sin CUDA.
- Resolución de puzles de táctica: capacidad demostrada en el conjunto de puzles de Lichess.
- Sin soporte de tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo de dominio único.

## Casos de uso

- Motor de ajedrez local: desplegar el motor UCI incluido en el repositorio para análisis de partidas o juego contra humanos, aprovechando su bajo consumo de VRAM (3,67 GB en entrenamiento, previsiblemente menos en inferencia).
- Análisis de partidas y comentario automático: usar la cabeza de evaluación para puntuar posiciones y la política para señalar movimientos candidatos, integrándolo en herramientas de análisis tipo GUI de ajedrez.
- Entrenamiento de jugadores: generar puzles y soluciones con la política y verificar con MCTS, útil para crear sets de práctica personalizados.
- Investigación en eficiencia de transformers: servir como banco de pruebas para estudiar sesgos posicionales 2D y Smolgen en modelos pequeños, dado que el autor publica JSONs crudos y registro de fallos.
- Benchmarking de motores: comparar el rendimiento de MCTS con distintos números de nodos (800 frente a 1600) sobre el mismo modelo para estudiar la curva de escalado de búsqueda.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo y ofrecer ONNX, puede ejecutarse en portátiles o servidores modestos para servicios de análisis de ajedrez.
- Educación y divulgación: el repositorio incluye interfaz web y código C++20, lo que facilita su uso en talleres sobre AlphaZero y MCTS.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (mismo dataset de 30 M para v1 y v2.1):

| Métrica | v1 (1D) | v2.1 (2D) |
|---|---|---|
| Parámetros / VRAM pico | 22,19 M / 4,10 GB | 21,78 M / 3,67 GB |
| Val loss / precisión top-1 frente a Stockfish | 5,2474 / 24,89 % | 4,7487 / 31,20 % |
| Puzles Lichess 10k (solo política, 0 nodos) | 26,90 % (Elo 1043) | 70,04 % (Elo 1798) |
| Puzles Lichess + MCTS 800 nodos (500 puzles) | — | 96,80 % (Elo 2694) |
| Puzles Lichess + MCTS 1600 nodos (500 puzles) | — | 98,00 % (Elo 2810) |
| Contra Stockfish 2400–2700 (30 partidas, 5000 sims) | 18,5/30 (Elo MLE 2643) | 29,5/30 (10-0 contra 2700) |
| Contra Stockfish 3000 / 3150 / 3190 (30 partidas, 5000 sims) | — | 17,0/30 (Elo MLE 3163 ± 129; 5,0/10 contra 3190) |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó 3,67 GB de pico, por lo que la inferencia debería requerir bastante menos (probablemente por debajo de 1–2 GB en FP32 con los 21,78 M de parámetros, más el estado de MCTS).
- GPU recomendadas: cualquier GPU con soporte CUDA para el motor ONNX Runtime con CUDA Graph; el autor entrenó en una RTX 5050 Laptop (8 GB).
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU mediante ONNX Runtime.
- Opciones de despliegue: el motor UCI propio en C++20 con ONNX Runtime; los pesos PyTorch y safetensors permiten integración en scripts Python personalizados. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: el motor reporta 184,9 M NPS en Perft; no se publican cifras de latencia por movimiento ni de throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / búsqueda | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniChess-22M (v2.1) | 21,78 M | MCTS 800–1600 nodos | 96,80–98,00 % puzles Lichess; Elo MLE 3163 ± 129 | MIT | Hugging Face + GitHub |
| Leela Chess Zero (redes pequeñas) | variable (redes de decenas de M) | MCTS con c_puct dinámico | no disponible en la información | GPL (motor) / varias | lczero.org |
| Stockfish (referencia) | no disponible | búsqueda alfa-beta | Elo > 3500 en versiones recientes | GPLv3 | stockfishchess.org |
| AlphaZero (referencia) | no disponible | MCTS | no disponible | no disponible | paper |

No se dispone de datos comparativos directos con otras redes de ajedrez de tamaño similar en la información proporcionada; los valores de Elo de referencia de Stockfish son orientativos y no proceden de la model card.

## Limitaciones y advertencias

- Dominio restringido: solo ajedrez; no procesa lenguaje natural, no responde preguntas ni genera texto.
- Sesgos: al entrenarse sobre un dataset de 30 M de posiciones no documentado, puede heredar sesgos de ese conjunto (posiciones sobrerrepresentadas, aperturas concretas).
- Riesgo de alucinación: en este contexto, el equivalente es proponer movimientos ilegales o evaluaciones erróneas; la política debe filtrarse con generación de movimientos legales y validarse con búsqueda.
- Limitaciones de contexto o idioma: no aplica, pero la ausencia de documentación sobre el dataset impide evaluar cobertura de aperturas, finales o variantes.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; conviene revisar la licencia de las dependencias (ONNX Runtime, PyTorch) y del dataset de entrenamiento, no documentada.
- Caveats para producción: el proyecto es de un autor individual, con 60 descargas y 1 like en el momento de la ficha; no hay garantías de mantenimiento. Los benchmarks son autoinformados y con muestras pequeñas (500 puzles, 30 partidas), por lo que la varianza es alta. No se documentan pruebas de robustez ni de reproducibilidad externa.
- El repositorio ocupa 0,4 GB, lo que sugiere pesos en varios formatos; verificar la integridad de los ficheros antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Marinc2008/minichess-22m
- GitHub (código, motor C++20, interfaz web, JSONs crudos y registro de fallos): https://github.com/micheleprogetto1-commits/minichess-22m
- Leela Chess Zero (referencia del mecanismo Smolgen): https://lczero.org
- Stockfish (referencia de comparación): https://stockfishchess.org
- Lichess (conjunto de puzles usado en los benchmarks): https://lichess.org
