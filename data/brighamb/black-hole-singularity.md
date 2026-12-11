# brighamb/black-hole-singularity

## Resumen

Black Hole · Singularity es una red neuronal compacta de política y valor (policy/value CNN) desarrollada por Brigham Brown como oponente artificial para el juego de mesa Black Hole, diseñado por Walter Joris. No es un modelo de lenguaje: se trata de un artefacto de pesos de inferencia especializado que se integra en un motor de búsqueda Monte Carlo Tree Search (MCTS) para jugar a este juego de tablero de seis filas y 21 casillas. El modelo se distribuye como pesos `aznet.bhn` en formato propio (BHN1, tensores float32 little-endian) y está pensado para ejecutarse junto al repositorio de código `blackholetraining`.

La arquitectura es una CNN "plain" con 23 planos de entrada y 53.475 parámetros totales, un tamaño extremadamente reducido que refleja su propósito acotado: estimar la política sobre las 21 casillas del tablero y el valor de la posición. Se entrenó con puntuaciones exactas del libro de aperturas y posiciones adicionales etiquetadas por un solver, y en producción el motor combina la red con MCTS, cediendo el control al solver exacto cuando quedan 12 casillas vacías.

Su relevancia es limitada fuera del ámbito específico del juego: es un ejemplo de cómo aplicar técnicas de AlphaZero (política + valor + MCTS) a dominios de baja dimensionalidad con presupuesto computacional mínimo. No dispone de descargas ni interacciones en el momento de la consulta y el repositorio ocupa 0,0 GB, lo que confirma el tamaño reducido de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN "plain" de política y valor (policy/value) |
| Parametros totales | 53.475 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de juego, tablero de 21 casillas) |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.bhn` (BHN1, tensores float32 little-endian) |
| Planos de entrada | 23 |
| SHA-256 de los pesos | 205c96d54fe92ff7668d090f28a276ee4ca966e4c5da30348406bcb81faca0a6 |

## Arquitectura y entrenamiento

La red es una CNN de tipo "plain" con 23 planos de entrada que procesa el estado del tablero de Black Hole (seis filas, 21 casillas) y produce dos salidas: una cabeza de política que puntúa las 21 casillas y una cabeza de valor que estima el resultado de la posición. Con 53.475 parámetros, el modelo está dimensionado para inferencia rápida en CPU dentro de un bucle de MCTS con presupuesto de simulaciones ajustable. La máscara de movimientos legales debe aplicarse sobre la salida de política antes de integrarla en la búsqueda.

El entrenamiento combina puntuaciones exactas del libro de aperturas y posiciones de apertura adicionales etiquetadas por un solver, según indica la model card. El formato `.bhn` almacena únicamente los pesos para inferencia o para un arranque en caliente de entrenamiento; el estado del optimizador y los datos de replay del entrenamiento original son artefactos separados. El script `scripts/train_selfplay.py --init` permite continuar el entrenamiento con datos JSONL de self-play. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento más allá de las fuentes citadas.

## Capacidades

- Evaluación de posiciones del juego Black Hole de seis filas mediante cabeza de valor.
- Puntuación de las 21 casillas del tablero mediante cabeza de política, con aplicación de máscara de movimientos legales.
- Integración con Monte Carlo Tree Search para selección de jugadas.
- Transferencia al solver exacto cuando quedan 12 casillas vacías.
- Arranque en caliente para continuar entrenamiento por self-play.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión, audio ni capacidades multilingües.
- Específica del juego de seis filas; no generaliza a otras variantes del tablero.

## Casos de uso

- Oponente en navegador: el modelo se ejecuta con MCTS en el cliente web de playblackhole.com para ofrecer un rival entrenado sin necesidad de servidor dedicado, gracias a sus 53.475 parámetros y bajo coste de inferencia.
- Entrenamiento por self-play: sirve como inicialización (`--init`) para generar nuevas partidas JSONL y refinar los pesos en un pipeline de aprendizaje por refuerzo.
- Banco de pruebas de MCTS: al ser un modelo pequeño y determinista, permite experimentar con presupuestos de simulaciones (`-sims`) y parámetros de búsqueda (`-k`) sin coste computacional apreciable.
- Validación de libros de aperturas: la red puede contrastarse contra las puntuaciones exactas del dataset `black-hole-opening-book` para detectar discrepancias en posiciones de apertura.
- Enseñanza de técnicas AlphaZero: su tamaño reducido lo convierte en un ejemplo didáctico de arquitectura política/valor combinada con búsqueda en árbol.
- Análisis de partidas: la cabeza de valor permite puntuar posiciones intermedias y estudiar la calidad de las jugadas en un contexto de análisis post-mortem.
- Integración en herramientas de escritorio: los pesos pueden cargarse desde un checkout local del repositorio Go (`cmd/selfplay`) para pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de fuerza de juego, elo, tasa de victorias ni comparaciones cuantitativas con otros oponentes.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en float32 (53.475 parámetros × 4 bytes ≈ 214 KB), más el estado de MCTS.
- GPU recomendadas: no necesarias; la inferencia está pensada para CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: binario Go (`go run ./cmd/selfplay`) o scripts Python (`scripts/train_selfplay.py`) del repositorio `blackholetraining`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible; dependen del presupuesto de simulaciones (`-sims`) y del hardware, pero el tamaño del modelo sugiere coste despreciable por evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Búsqueda | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Black Hole · Singularity | 53.475 | Black Hole (6 filas) | MCTS + solver exacto | CC BY 4.0 | Hugging Face |
| Otros oponentes AlphaZero para juegos de tablero | no disponible | variable | MCTS | variable | no disponible |
| Motores de ajedrez tipo Leela Chess Zero | no disponible en la información | ajedrez | MCTS | GPL | pública |

No se dispone de datos comparativos de rendimiento con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico del juego Black Hole de seis filas; no es reutilizable en otros dominios ni como modelo de lenguaje.
- No se han publicado métricas de fuerza de juego, por lo que no puede evaluarse su nivel frente a jugadores humanos o solver puro.
- Depende del código del repositorio `blackholetraining` para cargar los pesos y ejecutar MCTS; el formato `.bhn` no es estándar.
- El estado del optimizador y los datos de replay no se incluyen, lo que limita la reproducibilidad exacta del entrenamiento original.
- Riesgo de alucinación no aplica en el sentido habitual, pero la cabeza de valor puede estar mal calibrada en posiciones fuera de la distribución del libro de aperturas y del solver.
- Licencia CC BY 4.0 permite uso comercial con atribución; se sugiere el crédito "Black Hole Singularity weights by Brigham Brown, CC BY 4.0".
- Sin descargas ni validación comunitaria en el momento de la consulta; el repositorio tiene 0,0 GB y no hay pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/brighamb/black-hole-singularity
- Jugar Black Hole: https://playblackhole.com/
- Reglas del juego: https://playblackhole.com/#/rules
- Notas de entrenamiento y evaluación: https://github.com/brigham/blackholetraining/blob/b717a66baf5f4b1251952dad83a08b027696830d/docs/mcts-journey-2.md
- Dataset del libro de aperturas: https://huggingface.co/datasets/brighamb/black-hole-opening-book
- Repositorio de código: https://github.com/brigham/blackholetraining
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
