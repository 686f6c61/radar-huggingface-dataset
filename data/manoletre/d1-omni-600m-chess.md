# manoletre/d1-omni-600M-chess

## Resumen

d1-omni-600M-chess es un ajuste fino del modelo base LiquidAI/d1-omni-600M, desarrollado por el usuario manoletre, especializado en jugar al ajedrez. A diferencia de los modelos de lenguaje generativos, d1 no produce texto: evalúa una lista de opciones y devuelve puntuaciones. Formulado como pregunta sobre los movimientos legales, actúa como una política de selección de jugada; formulado sobre diez intervalos de probabilidad de victoria, actúa como una cabeza de valoración de posición.

El modelo parte de los 380.732.161 parámetros del modelo base y ha sido ajustado mediante SFT y DAgger con etiquetas de Stockfish (MultiPV 8, profundidad 12). Con una búsqueda de 4 plies y anchura 3 sobre la política y la cabeza de valoración en las hojas, el modelo vence a Stockfish limitado a 1700 Elo en el 62,5 % de las partidas. El repositorio incluye pesos en safetensors y exportaciones ONNX cuantizadas a 4 bits pensadas para ejecución en navegador.

La relevancia actual reside en su enfoque de "modelo de decisión" aplicado al ajedrez: no genera notación algebraica, sino que puntúa opciones discretas, lo que reduce el espacio de salida y permite integrar búsqueda clásica encima de un transformer de 600M. La licencia es la LFM Open License v1.0, derivada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/d1-omni-600M) con cabeza de decisión; torres de visión y audio sin ajustar |
| Parametros totales | 380.732.161 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit weight-only (bloque 32) con tabla de embeddings en fp16 en la exportación ONNX; fp16 parcial en la variante voice-fp16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (model.safetensors, tronco y cabeza), ONNX (model_q4.onnx, voice-speed, voice-fp16, audio.onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base LiquidAI/d1-omni-600M, un transformer con torres multimodales (visión y audio) que en este ajuste permanecen sin tocar. El ajuste fino cubre el tronco de texto y la cabeza de decisión, que produce dos tipos de salida: una distribución sobre opciones (tipo `choice`) y una puntuación sobre diez niveles (tipo `score`). El estado del tablero se introduce como texto: FEN, listado de piezas por color y hasta las últimas tres jugadas en UCI.

El entrenamiento se estructura en tres fases. Primero, un warm start con SFT sobre aproximadamente 300.000 posiciones ya etiquetadas (partidas de Lichess, partidas DAgger de d1-3B y puzzles). Después, 11 rondas de DAgger en las que el modelo juega contra una escalera de oponentes y Stockfish etiqueta las posiciones alcanzadas, con una pérdida KL hacia la distribución de movimientos de Stockfish (MultiPV 8, profundidad 12, softmax sobre win% con τ = 4). Finalmente, 9 rondas de SFT con datos frescos (esta checkpoint corresponde a la ronda 9): unas 118.000 posiciones nuevas por ronda de la base de evaluaciones de Lichess, rebalanceadas al material de partidas reales, más unas 60.000 posiciones de partidas estándar etiquetadas durante el entrenamiento, con replay y puzzles. La pérdida por jugada bajó de 6,67 (zero-shot) a 2,23, y la tasa de puzzles resueltos sin búsqueda pasó del 28,2 % al 42,1 %.

## Capacidades

- Selección de jugada de ajedrez: puntúa todos los movimientos legales en UCI y devuelve la distribución de probabilidad; el argmax es la jugada elegida.
- Evaluación de posición: clasifica la posición en diez intervalos de probabilidad de victoria; el valor esperado se calcula como Σ p_i · (10 i + 5).
- Búsqueda integrada: la política combinada con una búsqueda de 4 plies y anchura 3 (top 3 movimientos por ply, cabeza de valoración en las hojas) mejora sustancialmente el rendimiento frente a una sola pasada.
- Ejecución en navegador: exportación ONNX cuantizada a 4 bits con entradas `ids`, `pad`, `marker_pos`, `marker_mask` y `qtype`, y salida `logits`.
- Variante con voz: el subdirectorio `voice-speed` incluye un ajuste fino con entrada de audio (`audio.onnx`) y vocabulario reducido a 1.930 tokens.
- Multimodalidad heredada del base: torres de visión y audio presentes aunque no ajustadas en este modelo.
- No es un modelo de generación de texto: no escribe notación algebraica ni explicaciones; solo puntúa opciones.

## Casos de uso

- Motor de ajedrez en navegador: la exportación `onnx/model_q4.onnx` (339 MB) se carga con WebGPU y permite jugar contra el modelo en el cliente sin servidor; en Chrome de escritorio cada posición tarda 59 ms con la variante fp16.
- Análisis de posiciones y puzzles: el modelo resuelve el 58,9 % de 1.000 puzzles de Lichess retenidos con búsqueda de 4 plies, frente al 42,1 % sin búsqueda, lo que lo hace útil para entrenamiento táctico o generación de ejercicios.
- Evaluación automática de partidas: la cabeza de valoración sobre diez intervalos permite asignar una probabilidad de victoria a cada posición de una partida, útil para anotación o detección de errores.
- Asistente de ajedrez por voz: la variante `voice-speed` con `audio.onnx` acepta comandos hablados (80,8 % de acierto en 52 grabaciones) y puede integrarse en interfaces de voz para jugar o consultar posiciones.
- Benchmarking de motores: sirve como referencia de un modelo neuronal de 600M con búsqueda ligera frente a Stockfish limitado por Elo (1320, 1500, 1700, 2000), útil para estudios comparativos de policy networks.
- Investigación en modelos de decisión: el modelo ilustra el paradigma de puntuar opciones discretas en lugar de generar texto, aplicable a otros dominios de decisión con acciones enumerables.
- Integración en pipelines de análisis: la API PyTorch con `system_one` y el formato de prompt documentado permiten incorporar la política y la valoración en herramientas de análisis offline.

## Benchmarks y rendimiento

Resultados publicados en la model card: 1.000 puzzles de Lichess retenidos (porcentaje resueltos hasta el final) y 40 partidas por oponente desde posiciones equilibradas tras la jugada 5 (porcentaje de puntuación; sf-N = Stockfish limitado a N Elo).

| Modo | Puzzles | sf-1320 | sf-1500 | sf-1700 | sf-2000 |
|---|---|---|---|---|---|
| Política (una pasada) | 42,1 % | 61,3 | 18,8 | 12,5 | 5,0 |
| Búsqueda 4 plies, anchura 3 (~0,3 s/jugada en A100) | 58,9 % | 87,5 | 78,8 | 62,5 | 35,0 |
| Modelo base sin entrenar | 1,9 % | no disponible | no disponible | no disponible | no disponible |

Rendimiento de la exportación ONNX cuantizada a 4 bits sobre los mismos 1.000 puzzles (2.378 posiciones, una pasada): elige el mismo movimiento que fp32 en el 91,4 % de las posiciones y resuelve el 40,5 % de los puzzles (fp32: 42,1 %); la diferencia media en win% respecto a fp32 es de 1,9 puntos. La variante `voice-fp16` coincide con fp32 en el 93,02 % de las posiciones y resuelve el 38,3 % de los puzzles en una pasada (`voice-speed`: 38,4 %).

## Requisitos de hardware

- VRAM estimada: el checkpoint en fp32 ocupa aproximadamente 1,5 GB para los 380M parámetros del tronco y la cabeza; la exportación ONNX a 4 bits pesa 339 MB y la variante `voice-fp16` 202 MB (frente a 217 MB de `voice-speed`).
- GPU recomendadas: A100 para la búsqueda de 4 plies a ~0,3 s por jugada según la model card; cualquier GPU con WebGPU y soporte de `shader-f16` para la variante de navegador.
- GPU de consumo: la variante cuantizada a 4 bits (339 MB) cabe en cualquier GPU de consumo moderna con WebGPU; la variante fp16 (202 MB) requiere WebGPU con `shader-f16` (Chrome de escritorio).
- Opciones de despliegue: PyTorch con `transformers` y `safetensors` (cargando `model.safetensors` sobre el base con `trust_remote_code=True`), ONNX Runtime con WebGPU para navegador, y el sitio de demostración `manoletre.com/chess/d1`.
- Latencia y throughput: 59 ms por posición en Chrome de escritorio con `voice-fp16` (72 ms con `voice-speed`); ~0,3 s por jugada con búsqueda de 4 plies en A100. No se han publicado cifras de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-omni-600M-chess | 380.732.161 | no disponible | Modelo de decisión ajustado para ajedrez con búsqueda | LFM Open License v1.0 | Hugging Face, ONNX, demo web |
| LiquidAI/d1-omni-600M (base) | 380.732.161 | no disponible | Modelo de decisión multimodal sin ajuste en ajedrez (resuelve 1,9 % de puzzles) | LFM Open License v1.0 | Hugging Face |
| Stockfish (limitado a 1700 Elo) | no aplica (motor clásico) | no aplica | Motor de búsqueda alfa-beta | GPLv3 | Ampliamente disponible |

No se dispone de datos de otros modelos neuronales de ajedrez comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de posición: la model card advierte de un ligero sesgo posicional de d1; recomienda barajar las opciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede puntuar de forma errónea movimientos legales; la búsqueda mitiga parcialmente el problema.
- Limitación de contexto: no se ha publicado la longitud de contexto del modelo base; el prompt incluye FEN, listado de piezas y hasta las últimas 3 jugadas en UCI.
- Idiomas: no disponibles; el prompt está en inglés.
- Licencia: LFM Open License v1.0, derivada de LiquidAI/d1-omni-600M; es necesario revisar los términos del archivo LICENSE para uso comercial.
- Restricciones de uso: el modelo solo puntúa opciones discretas; no genera texto ni explicaciones, por lo que no sirve para tareas generativas.
- Caveat de producción: la cuantización a 4 bits introduce una divergencia del 8,6 % en la elección de movimiento respecto a fp32 y reduce la tasa de puzzles resueltos en 1,6 puntos; la variante `voice-fp16` requiere WebGPU con `shader-f16`.
- Entrenamiento incompleto: la model card indica que el modelo seguía mejorando cuando terminó la ronda 9 de SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manoletre/d1-omni-600M-chess
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Demo en navegador: https://manoletre.com/chess/d1
- Explicación del entrenamiento: https://manoletre.com/chess
- Licencia: LICENSE (incluido en el repositorio del modelo)
