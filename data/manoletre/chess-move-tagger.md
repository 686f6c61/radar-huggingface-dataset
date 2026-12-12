# manoletre/chess-move-tagger

## Resumen

chess-move-tagger es un modelo de clasificación de tokens (token classification) especializado en texto de ajedrez, desarrollado por el usuario manoletre. Se trata de un fine-tune del encoder LiquidAI/LFM2.5-Encoder-230M que identifica, con spans de caracteres exactos, las menciones ajedrecísticas dentro de un texto libre: movimientos en notación SAN, UCI, algebraica larga o en prosa, piezas, casillas, filas, columnas, diagonales y regiones del tablero, así como afirmaciones verificables (jaque, mate, ganancia de material, ataques, coberturas, casillas prohibidas para el rey y evaluaciones).

El modelo no juega al ajedrez ni valida las afirmaciones: solo las detecta y etiqueta. La verificación contra el tablero se delega a código determinista (python-chess o chess.js). Su propósito declarado es servir como recompensa de proceso en aprendizaje por refuerzo sobre un LLM ajedrecista, premiando reflexiones que contienen ajedrez verdadero y no solo el movimiento final correcto.

Con 229,7 millones de parámetros, licencia LFM Open License v1.0 y una longitud máxima de 1024 tokens, es un modelo pequeño y desplegable en CPU o GPU de consumo. Su relevancia radica en la granularidad de la anotación (cinco cabezas de salida con etiquetado BIO, línea, postura, marco temporal y tipo de afirmación) y en su exportación ONNX de 4 bits que permite ejecutarlo en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (LiquidAI LFM2.5-Encoder-230M) con una capa lineal de salida dividida en cinco cabezas |
| Parametros totales | 229.730.084 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (textos más largos se etiquetan por fragmentos de frase) |
| Tipos de cuantizacion | Exportación ONNX de 4 bits (en `onnx/`, dividida en tres partes); pesos PyTorch en safetensors sin cuantizar |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como "other" en Hugging Face |
| Formato de pesos | safetensors (PyTorch), ONNX 4 bits (navegador) |

## Arquitectura y entrenamiento

El modelo parte del encoder LiquidAI/LFM2.5-Encoder-230M (revisión `0b649ad`) y añade una única capa lineal de salida sobre cada token, dividida en cinco cabezas en el orden definido en `tagger_config.json`: mención (BIO sobre MOVE, PIECE, SQUARE, FILE, RANK, DIAGONAL, REGION), línea (NEW, NEXT, ALT), postura (CHOSEN, REJECTED, CONSIDERED), marco temporal (NOW, AFTER) y afirmación (BIO sobre CHECK, MATE, WINS, ATTACKS, FLIGHT, EVAL). Las cabezas de línea y postura se leen sobre los spans de movimiento, y la de marco sobre spans de pieza y afirmaciones.

El fine-tune se orienta a clasificación de tokens sobre texto ajedrecístico. La versión 3.4 incorpora reflexiones SFT generadas por chessLLM al conjunto de entrenamiento, lo que mejora de forma notable el rendimiento sobre redacciones generadas por ese modelo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el modelo se concibe precisamente como componente de recompensa para RL, no como resultado de RL.

## Capacidades

- Detección de movimientos en SAN, UCI, algebraica larga y prosa ("the queen slides to h8"), con spans de caracteres exactos.
- Clasificación de la línea del movimiento: inicio de línea (NEW), continuación (NEXT) o respuesta alternativa (ALT).
- Clasificación de la postura: movimiento elegido (CHOSEN), rechazado (REJECTED) o solo considerado (CONSIDERED).
- Detección de piezas, casillas, filas, columnas, diagonales y regiones del tablero (centro, flanco de rey, etc.).
- Detección de afirmaciones verificables: jaque, mate, ganancia de material, ataques/coberturas, casillas prohibidas para el rey y evaluaciones.
- Distinción del marco temporal de la afirmación: sobre la posición actual (NOW) o tras el movimiento recién comentado (AFTER).
- Etiquetado por fragmentos de frase para textos que superan los 1024 tokens.
- Exportación ONNX de 4 bits para inferencia en navegador con onnxruntime-web.
- No soporta tool calling, function calling, agentes ni otras capacidades generativas: es un modelo exclusivamente extractivo y de etiquetado.

## Casos de uso

- Recompensa de proceso en RL para LLM ajedrecistas: el modelo etiqueta las reflexiones generadas y el código determinista comprueba las afirmaciones contra el tablero, permitiendo premiar reflexiones con ajedrez verdadero y no solo con el movimiento final correcto.
- Análisis de comentarios de partidas: extraer de un artículo o libro de ajedrez todos los movimientos mencionados, su notación y si se eligieron, rechazaron o solo se consideraron, para reconstruir la línea comentada.
- Verificación automática de anotaciones: detectar afirmaciones de jaque, mate o ganancia de material en un texto y validarlas con python-chess para marcar errores factuales en publicaciones o apuntes.
- Construcción de datasets estructurados de ajedrez: convertir texto libre en anotaciones con spans y etiquetas para entrenar otros modelos o alimentar bases de datos de partidas comentadas.
- Herramienta interactiva en navegador: el demo en manoletre.com/chess/tagger usa la exportación ONNX de 4 bits para resaltar en tiempo real movimientos, piezas y afirmaciones sobre texto pegado por el usuario, sin backend.
- Evaluación de calidad de explicaciones de motores o LLM: medir qué proporción de las afirmaciones ajedrecísticas de una explicación son correctas y qué movimientos se reproducen fielmente, como métrica de fidelidad.
- Enseñanza y revisión de anotaciones: señalar en un texto didáctico qué movimientos y conceptos se mencionan y en qué marco temporal, para revisar la claridad de la explicación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre reflexiones reales reservadas (held-out):

| Metrica | Version completa | Version ONNX 4 bits |
|---|---|---|
| Mention F1 | 0.987 | 0.986 |
| Claim F1 | 0.938 | 0.936 |
| Line accuracy | 0.996 | no disponible |
| Stance accuracy | 0.996 | no disponible |
| Frame accuracy | 0.992 | no disponible |

Resultados sobre redacciones generadas por chessLLM reservadas del entrenamiento:

| Metrica | v3.4 | v3.3 |
|---|---|---|
| Mention F1 | 0.996 | 0.522 |
| Claim F1 | 0.533 | 0.327 |
| Stance accuracy | 0.965 | 0.321 |
| Movimientos reproducidos correctamente | 99.1% | 43.1% |
| Hechos falsos | 0.4% | 9.0% |

En una prueba con formulaciones nuevas, las afirmaciones de mate y jaque se detectan el 71% y el 90% de las veces respectivamente. No se han publicado comparaciones con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: en torno a 1 GB para los pesos (229,7 M de parámetros en fp32), más el estado de activaciones; el repo completo ocupa 2,1 GB.
- La exportación ONNX de 4 bits reduce el peso a una fracción del original y está pensada para ejecutarse en navegador con onnxruntime-web.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con la clase `ChessTagger` del repositorio de GitHub, ONNX Runtime (incluido onnxruntime-web en el navegador). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación de tokens ajedrecísticos en la documentación proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| chess-move-tagger | 229,7 M | 1024 tokens | Token classification de ajedrez | LFM Open License v1.0 |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo detecta menciones y afirmaciones; no las valida. La verificación requiere código determinista externo (python-chess o chess.js).
- El punto débil declarado es el vocabulario no visto: veredictos ("neither side has much"), formulaciones de movimiento elegido y frases de mate. En formulaciones nuevas, la detección de mate baja al 71%.
- El Claim F1 sobre redacciones generadas por chessLLM es de 0,533, notablemente inferior al de reflexiones reales (0,938): el rendimiento depende del dominio y el estilo del texto.
- Solo soporta inglés; no hay soporte multilingüe declarado.
- Longitud máxima de 1024 tokens; los textos más largos se fragmentan por frases, lo que puede romper referencias entre oraciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la detección de menciones y afirmaciones.
- Licencia LFM Open License v1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegarlo en producción.
- Modelo derivado del encoder LFM2.5 con una nueva capa de salida y una exportación ONNX cuantizada; los cambios se documentan en la model card.
- No es un modelo generativo: no puede producir texto, razonar ni ejecutar tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manoletre/chess-move-tagger
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-230M
- Demo en navegador: https://manoletre.com/chess/tagger
- Código, datos y reglas de etiquetado: https://github.com/manoletre/chess-moves-from-text
- Proyecto: https://manoletre.com/chess
- Resultados completos: https://github.com/manoletre/chess-moves-from-text/blob/main/data/generated/RESULTS.md
