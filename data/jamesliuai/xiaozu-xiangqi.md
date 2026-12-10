# jamesliuai/xiaozu-xiangqi

## Resumen

Xiaozu (小卒, "peón pequeño") es una familia de tres redes transformer de muy pequeño tamaño desarrolladas por jamesliuai que juegan al xiangqi (ajedrez chino) mediante una única pasada hacia delante, sin árbol de búsqueda ni lookahead. El modelo imita a Pikafish, un motor de código abierto de referencia para xiangqi, sobre 19,5 millones de posiciones etiquetadas por dicho motor, incluyendo posiciones generadas por las propias partidas de las redes mediante DAgger, de modo que aprenden también a reaccionar ante sus propios errores.

La relevancia del proyecto reside en su relación entre tamaño y rendimiento: la red más grande, Xiaozu-L, con 2,79 millones de parámetros y 2,9 MB en formato int8 para navegador, alcanza un Elo equivalente a Pikafish buscando unas 230 posiciones por jugada, y le gana a Pikafish con presupuestos de hasta 128 nodos por movimiento. Esto demuestra que una política pura aprendida por destilación puede competir con motores de búsqueda clásicos en un dominio de juego de información perfecta.

El repositorio contiene únicamente los pesos liberados en formato ONNX y NumPy; el código, la evaluación y la demo web están en GitHub. La licencia es MIT y el tamaño total del repositorio es de aproximadamente 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (red de política y valor para xiangqi, una pasada, sin búsqueda) |
| Parámetros totales | 0,74M (S), 1,60M (M), 2,79M (L) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 90 tokens, tablero de xiangqi) |
| Tipos de cuantización | fp32 (NumPy y ONNX), int8 con una escala por canal de salida (ONNX y binario de navegador) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz`, ONNX `.onnx` (fp32 e int8), binario `.bin` para navegador |

## Arquitectura y entrenamiento

Xiaozu es un transformer que recibe el tablero codificado como 90 tokens (uno por casilla) junto con cuatro características de mapa de ataque por casilla (`feats`, forma `[batch, 90, 4]`). Produce dos salidas: una política de 8.100 logits indexados como origen × 90 + destino en el marco del bando que mueve, y una cabeza de valor con tres logits de victoria/empate/derrota (WDL). No hay búsqueda: cada jugada es una única pasada hacia delante.

El entrenamiento se basa en destilación desde Pikafish sobre 19,5 millones de posiciones etiquetadas por el motor, incluyendo posiciones de las propias partidas de las redes mediante DAgger. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica en un dominio de juego). La innovación destacable es la compresión extrema: la red L ocupa 2,91 MB en int8 para navegador y mantiene la misma jugada que fp32 en el 99,5% de las posiciones de test (99,6% para el ONNX int8 de L sobre 2.048 posiciones).

## Capacidades

- Juego de xiangqi completo: selecciona la jugada más probable legal en una sola pasada, sin lookahead.
- Evaluación de posición: devuelve probabilidades por jugada y estimación de victoria/empate/derrota (WDL).
- Integración como motor UCI: funciona con cualquier GUI de xiangqi que soporte UCI, requiriendo solo NumPy.
- Inferencia en Python mediante `NetPlayer` y en ONNX Runtime con entradas `tokens` y `feats`.
- Ejecución en navegador con los archivos `.bin` int8 a través de `demo/xiaozu.js`.
- Tres variantes de tamaño (S, M, L) para equilibrar latencia y fuerza.
- No soporta tool calling, agentes, multilingüismo ni modalidades distintas del tablero: es un modelo específico de dominio.

## Casos de uso

- Motor de xiangqi en GUI de escritorio: se instala como motor UCI (`xiaozu-uci --model L`) y responde a cada `go` con una pasada, adecuado para interfaces que requieren respuestas instantáneas sin árbol de búsqueda.
- Demo web interactiva: los archivos `.bin` int8 (0,81-2,91 MB) permiten cargar la red en el navegador y jugar sin servidor, útil para portales educativos o de ocio.
- Análisis de posiciones y estimación WDL: la cabeza de valor permite mostrar al usuario la probabilidad de victoria/empate/derrota y las probabilidades por jugada, útil en herramientas de entrenamiento.
- Benchmarking de destilación: sirve como referencia para investigar imitación de motores de búsqueda con redes pequeñas en juegos de información perfecta.
- Enseñanza de xiangqi: al mostrar las jugadas candidatas con sus probabilidades, puede usarse en aplicaciones didácticas que expliquen opciones tácticas.
- Investigación en eficiencia de modelos: con 0,74-2,79M de parámetros y cuantización int8, es un caso de estudio para despliegue en dispositivos de bajos recursos.
- Pruebas de robustez frente a errores propios: el entrenamiento DAgger permite evaluar cómo se recupera la política tras sus propias jugadas subóptimas.

## Benchmarks y rendimiento

| Red | Elo [IC 95%] | Equivalente Pikafish | Top-1 | Puzzles | Blunders |
|---|---|---|---|---|---|
| Xiaozu-S | −49 [−62, −37] | ≈ 12 nodos | 44,6% | 86,3% | 4,0% |
| Xiaozu-M | +40 [+29, +54] | ≈ 140 nodos | 46,5% | 87,2% | 3,8% |
| Xiaozu-L | +92 [+78, +106] | ≈ 230 nodos | 46,7% | 88,4% | 3,3% |
| Pikafish, 64 nodos | 0 | — | 38,9% | 88,0% | 3,4% |

El Elo es un ajuste Bradley-Terry sobre 50.880 partidas entre las redes y Pikafish con 1 a 4.096 nodos por jugada, anclado en 64 nodos = 0. Cada red jugó 3.840 partidas contra Pikafish (240 aperturas equilibradas con ambos colores contra ocho presupuestos). Top-1 es la coincidencia con una búsqueda profunda de Pikafish (500k nodos) en 3.000 posiciones retenidas; los puzzles son 1.261 posiciones retenidas con una jugada claramente ganadora; un blunder cede al menos 0,3 de la puntuación esperada. Xiaozu-L gana a Pikafish en profundidad 1 y en todos los presupuestos hasta 128 nodos (59,6% a 128 nodos, 480 partidas) y está a la par a 256 nodos (52,3%, dentro del ruido). Los resultados contra jugadores humanos están truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada: insignificante; los pesos van de 0,81 MB (S int8) a 11,3 MB (L fp32), por lo que caben en cualquier GPU, CPU o incluso en memoria de navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU con NumPy. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en dispositivos de bajos recursos; también en navegador.
- Opciones de despliegue: NumPy puro (runtime incluido en el repositorio), ONNX Runtime, motor UCI (`xiaozu-uci`), demo web con los archivos `.bin`.
- Latencia y throughput: no se publican cifras explícitas; cada jugada es una única pasada hacia delante sobre una entrada de 90 tokens, lo que implica latencias del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaozu-L | 2,79M | 90 tokens (tablero) | Elo +92 vs Pikafish 64 nodos | MIT | Hugging Face, GitHub, demo web |
| Pikafish | no disponible (motor de búsqueda) | no aplica | Referencia; escala con nodos | GPL (según proyecto upstream) | GitHub |
| Redes de ajedrez tipo Leela Chess Zero | no disponible en la información | no aplica | no disponible | no disponible | no disponible |

La comparación directa más relevante es con Pikafish como motor de referencia: Xiaozu-L iguala a Pikafish con unos 230 nodos por jugada y le gana hasta 128 nodos, pero pierde frente a búsquedas más profundas. No se dispone de datos de otras redes pequeñas de xiangqi en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo específico de xiangqi; no es un modelo de lenguaje ni admite otras tareas.
- Sin búsqueda, su fuerza está acotada: pierde frente a Pikafish con presupuestos superiores a 256 nodos.
- Sesgos heredados de Pikafish: la política imita al motor, por lo que reproduce sus preferencias y posibles errores sistemáticos.
- Riesgo de alucinación en el sentido de jugadas subóptimas: la red puede elegir movimientos legales pero malos en posiciones fuera de la distribución de entrenamiento.
- La cuantización int8 introduce discrepancias menores (0,4-0,7% de jugadas distintas respecto a fp32).
- No se documentan limitaciones idiomáticas ni de contexto porque el dominio es el tablero.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia de Pikafish si se redistribuyen datos derivados.
- Los resultados contra humanos están incompletos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jamesliuai/xiaozu-xiangqi
- Dataset de entrenamiento: https://huggingface.co/datasets/jamesliuai/xiaozu-xiangqi
- Demo en navegador: https://jamesliuai.github.io/xiaozu-xiangqi/
- Código en GitHub: https://github.com/jamesliuai/xiaozu-xiangqi
- Informe técnico (PDF): https://jamesliuai.github.io/xiaozu-xiangqi/technical_report.pdf
- Pikafish (motor de referencia): https://github.com/official-pikafish/Pikafish
