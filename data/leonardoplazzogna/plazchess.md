# LeonardoPlazzogna/PlazChess

## Resumen

PlazChess es un motor de ajedrez neuronal entrenado desde cero mediante aprendizaje por refuerzo auto-jugado, siguiendo el paradigma de AlphaZero: una red neuronal propone jugadas y evalúa posiciones, y una búsqueda en árbol Monte Carlo (MCTS) valida sus ideas. Lo desarrolla Leonardo Plazzogna en el contexto de su tesis de grado en Ingeniería Matemática en el Politecnico di Milano (curso 2025-26). El modelo nunca vio partidas humanas: aprendió únicamente a partir de las reglas del ajedrez.

El entrenamiento se ejecutó en una sola tarjeta gráfica durante 1000 ciclos y 2,5 millones de partidas, entre el 26 de octubre y el 27 de noviembre de 2026. La red es una CNN residual de 15 bloques y 256 canales con squeeze-and-excitation, con 18,3 millones de parámetros, y se distribuye en formato ONNX (16 bits) para inferencia con ONNX Runtime, tanto en navegador como en un motor UCI descargable.

Su relevancia radica en que demuestra un pipeline completo de RL auto-jugado reproducible en hardware de consumo, con un artefacto ligero (36,7 MB) y licencia MIT, útil para investigación en RL, ajedrez por computadora y despliegue de redes neuronales en entornos web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual, 15 bloques de 256 canales con squeeze-and-excitation |
| Parametros totales | 18,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 105 planos 8x8, historial de 7 posiciones) |
| Tipos de cuantizacion | Pesos almacenados en 16 bits (float16), convertidos a float32 al cargar |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`lr1-c1000-half.onnx`, 36,7 MB) |

## Arquitectura y entrenamiento

La red es una CNN residual con 15 bloques de 256 canales y módulos squeeze-and-excitation. La entrada `planes` es un tensor float32 de forma `[batch, 105, 8, 8]`: 18 planos para la posición actual (doce tipos de pieza, lado al turno, cuatro derechos de enroque, casilla de captura al paso), 12 planos por cada una de las siete posiciones anteriores, 2 para repeticiones y 1 para el contador de cincuenta jugadas. La codificación es siempre desde el punto de vista del lado al turno: cuando mueven las negras, el tablero se invierte verticalmente y se intercambian los colores.

Las salidas del motor son cuatro: `p_from` (64), `p_delta` (4096, 64×64), `promo` (96, 8 columnas × 3 direcciones × 4 piezas) y `wdl` (3 logits de victoria, tablas y derrota para el lado al turno). El entrenamiento siguió un esquema de campeón retador: cada ciclo, el campeón reinante jugó 2500 partidas contra sí mismo, un candidato aprendió de las partidas de los últimos ciclos y reemplazó al campeón si lo superaba en una arena. La mitad de las partidas comenzaron con una línea del catálogo de aperturas nombradas de Lichess.

## Capacidades

- Evaluación de posiciones de ajedrez mediante red neuronal (política de jugadas y valor WDL).
- Búsqueda MCTS guiada por la red para selección de jugadas.
- Generación de jugadas legales codificadas como origen, destino y promoción.
- Estimación de resultado (victoria, tablas, derrota) desde la perspectiva del lado al turno.
- Inferencia en navegador mediante ONNX Runtime Web.
- Integración como motor UCI en En Croissant, Cute Chess y Arena.
- No soporta tool calling, agentes, multilingüismo ni otras capacidades de modelos de lenguaje.

## Casos de uso

- Motor de ajedrez en navegador: la red de 36,7 MB se carga con ONNX Runtime Web en la web de Plaz, permitiendo jugar contra la IA sin instalación ni servidor.
- Integración en GUI de ajedrez: el motor UCI `uci-c1000` permite usarlo en En Croissant, Cute Chess o Arena para análisis y partidas.
- Investigación en RL auto-jugado: el pipeline completo (codificador, búsqueda y entrenamiento) es reproducible en una sola GPU, útil para estudiar AlphaZero a pequeña escala.
- Benchmark de despliegue ONNX: sirve como caso de prueba de inferencia float16 en entornos web y de escritorio con latencia baja.
- Docencia y tesis: el modelo y su código acompañan una tesis de grado, por lo que es material didáctico para cursos de RL y ajedrez por computadora.
- Análisis de posiciones: con 600 simulaciones por jugada alcanza un nivel competitivo frente a Stockfish limitado, adecuado para análisis amateur.

## Benchmarks y rendimiento

Con 600 simulaciones por jugada, frente a Stockfish limitado a niveles fijos, 100 partidas por nivel:

| Nivel de Stockfish | Ganadas | Tablas | Perdidas |
|---|---|---|---|
| 2300 | 85 | 2 | 13 |
| 2600 | 50 | 13 | 37 |
| 2900 | 3 | 30 | 67 |
| 3190 | 0 | 18 | 82 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el archivo pesa 36,7 MB y los pesos se cargan en float32, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, iGPU y cualquier GPU moderna (RTX 4090, A100, H100 no son necesarias).
- Cabe en consumer GPU: sí, en cualquier modelo; también en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), motor UCI `uci-c1000` del repositorio PlazChess.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de simulaciones MCTS (600 en los benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlazChess | 18,3 M | no aplica | ~2300-2600 frente a Stockfish limitado | MIT | ONNX en HF, UCI en GitHub |
| Leela Chess Zero (redes pequeñas) | variable (millones a decenas de millones) | no aplica | superior a 3000 | GPL/otros según red | disponible |
| Stockfish (NNUE) | ~decenas de millones | no aplica | élite (>3500) | GPLv3 | disponible |

No se dispone de datos comparativos detallados de estos modelos en la información proporcionada; la comparación es orientativa.

## Limitaciones y advertencias

- Fuerza limitada: pierde la mayoría de partidas contra Stockfish a nivel 3190 (18 tablas, 82 derrotas en 100 partidas) y no es competitivo a nivel de élite.
- Entrenamiento acotado: 1000 ciclos y 2,5 millones de partidas en una sola GPU, muy por debajo de los regímenes de AlphaZero o Leela Chess Zero.
- Sin datos de sesgos ni de alucinación: no aplica como modelo de lenguaje, pero la red puede evaluar erróneamente posiciones fuera de su distribución de entrenamiento.
- Dependencia de MCTS: la calidad de juego depende del número de simulaciones; con pocas simulaciones el nivel cae.
- Licencia MIT: permite uso comercial y modificación, pero requiere conservar el aviso de copyright.
- Artefacto único: solo se publica un archivo ONNX; no hay versiones cuantizadas adicionales ni pesos en otros formatos.
- Sin soporte multilingüe ni de texto: no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/LeonardoPlazzogna/PlazChess
- Repositorio GitHub: https://github.com/LeonardoPlazzogna/PlazChess
- Demo en navegador: https://leonardoplazzogna.github.io/chess/play/
- Tesis: *The Algorithmic Emergence of Strategic Reasoning: An End-to-End Deep Reinforcement Learning Approach to Chess and Italian Draughts*, Leonardo Plazzogna, Politecnico di Milano, 2025-26 (no disponible enlace directo en la información proporcionada).
