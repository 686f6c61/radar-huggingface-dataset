# chenxuan520/AlphaZero-Gomoku-128x12

## Resumen

AlphaZero-Gomoku-128x12 es un modelo de política y valor basado en una red residual (ResNet) de 128 canales y 12 bloques entrenado con el algoritmo AlphaZero para jugar al gomoku (cinco en raya) en tablero de 15×15 sin reglas de apertura restrictivas. Lo desarrolla el usuario chenxuan520 y se publica bajo licencia MIT en Hugging Face.

El modelo se ha entrenado íntegramente mediante autoaprendizaje: 262.656 partidas de juego propio en tres fases sobre una GPU NVIDIA L4 de Colab, sin partidas humanas, sin libros de aperturas y sin módulos externos de búsqueda de jugadas ganadoras. El autor reporta una fuerza de juego de aproximadamente 2680–2690 Elo con 512 simulaciones de MCTS.

Su relevancia práctica radica en que el repositorio no incluye solo los pesos: también distribuye pesos FP16 fusionados con normalización por lotes, un motor de inferencia y MCTS nativo para WebGPU sin dependencias externas, y scripts de entrenamiento e inferencia en PyTorch. Esto permite desplegar el modelo directamente en el navegador o en un servicio GPU propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet de política y valor (AlphaZero), 128 canales × 12 bloques residuales |
| Parametros totales | no disponible (el autor no indica el recuento exacto; el peso FP32 ocupa 14,0 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre representaciones de tablero de 15×15, no sobre texto) |
| Tipos de cuantizacion | FP32 (original) y FP16 con normalización por lotes fusionada (formato XQPVRN02) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.net` propietario del proyecto (FP32 y FP16), más scripts de inferencia en PyTorch y JavaScript WebGPU |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de AlphaZero: una red neuronal con tronco residual que produce simultáneamente una distribución de política sobre las casillas del tablero y una estimación escalar de valor de la posición. La configuración concreta es de 128 canales y 12 bloques residuales, lo que da un modelo compacto (14 MB en FP32) apto para inferencia en el navegador.

El entrenamiento se realizó en tres fases acumulando 262.656 partidas de autoaprendizaje puro con `teacher_targets = 0`, es decir, sin datos humanos ni aperturas precalculadas. La búsqueda durante el entrenamiento y la evaluación emplea MCTS (Monte Carlo Tree Search). El autor reporta que el modelo final, denominado `gpuB3p2b-128x12-iter30-5a76f947`, es el campeón de la iteración 30 de la tercera fase.

## Capacidades

- Juego de gomoku 15×15 sin reglas restrictivas de apertura (sin禁手), con política y valor aprendidos por autoaprendizaje.
- Búsqueda integrada mediante MCTS con distintos presupuestos de simulaciones (48 y 512 simulaciones reportadas).
- Inferencia en GPU mediante un servicio de lotes en PyTorch incluido en el repositorio.
- Inferencia nativa en navegador mediante WebGPU con un motor JavaScript sin dependencias externas (~25 KB).
- Carga rápida en navegador gracias a los pesos FP16 fusionados con normalización por lotes.
- Verificación byte a byte de los archivos `.net` mediante scripts incluidos.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso fuera del dominio del juego.

## Casos de uso

- Motor de gomoku en el navegador: el motor WebGPU y los pesos FP16 permiten integrar un oponente de nivel ~2680 Elo en una aplicación web sin servidor, cargando 7 MB de pesos y ejecutando MCTS en el cliente.
- Análisis de posiciones de gomoku: la salida de política y valor permite evaluar jugadas candidatas y estimar la ventaja de cada posición en herramientas de estudio o entrenadores.
- Investigación en autoaprendizaje: el repositorio incluye scripts de entrenamiento en Colab, útil como referencia reproducible de un pipeline AlphaZero completo para juegos de tablero.
- Benchmark de motores de búsqueda: el autor proporciona un arnés de evaluación (`eval/arena_v3_final.json` con 1.300 partidas) que sirve para comparar configuraciones de MCTS (por ejemplo, 48 frente a 512 simulaciones) de forma controlada.
- Servicio de inferencia por lotes: el servicio PyTorch GPU del directorio `gpu/` permite atender múltiples peticiones de evaluación de posiciones en paralelo en un entorno de servidor.
- Docencia y divulgación: al ser un modelo pequeño, con licencia MIT y con motor de navegador incluido, es adecuado para explicar AlphaZero de forma práctica sin infraestructura pesada.
- Integración en aplicaciones de escritorio o móviles: los pesos FP16 de 7 MB y el formato `.net` permiten incrustar el modelo en clientes ligeros con backend WebGPU.

## Benchmarks y rendimiento

Los datos proceden de la validación reportada por el autor (1.300 partidas en GPU L4):

| Prueba | Configuración | Resultado |
|---|---|---|
| Fuerza estimada | 512 simulaciones MCTS | ~2680–2690 Elo |
| Versus `k1000-best80` (campeón CPU anterior) | 512 simulaciones, 200 partidas | 79,5 % (159:41), +235,4 Elo |
| Versus `k1000-best80` | 48 simulaciones, 200 partidas | 83,0 % (166:34), +275,5 Elo |
| Gauntlet completo L1–L7 | 48 simulaciones, 140 partidas | 138/140 = 98,57 % (L6 y L7 con 20:0 en ambos colores) |
| Versus `Rapfi@500ms` (motor tradicional con aperturas y búsqueda de jugadas ganadoras) | 512 simulaciones, 24 partidas | 66,7 % como negras (8/12) |

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o GSM8K) porque el modelo no es un modelo de lenguaje. Las cifras anteriores son las únicas métricas de rendimiento disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso FP32 ocupa 14,0 MB y el FP16 7,0 MB; con activaciones y árbol MCTS el consumo es del orden de decenas o pocos cientos de MB, aunque el autor no publica una cifra exacta.
- GPU recomendadas: el entrenamiento y la validación se realizaron en NVIDIA L4 (Colab). Cualquier GPU con soporte CUDA sirve para el servicio PyTorch; para el motor de navegador se requiere un navegador con WebGPU habilitado.
- GPU de consumo: por el tamaño de los pesos, cabe holgadamente en cualquier GPU de consumo con WebGPU o CUDA (por ejemplo, series RTX 30/40), aunque no hay mediciones publicadas específicas.
- Opciones de despliegue: servicio PyTorch GPU por lotes incluido en `gpu/`, motor JavaScript WebGPU sin dependencias incluido en el repositorio, y ejecución en CPU mediante los scripts de inferencia (el autor menciona un campeón CPU anterior, `k1000-best80`, como referencia de comparación).
- Latencia y throughput: no disponibles de forma explícita; el autor indica que el modo de 48 simulaciones es la "opción rápida de extremo a extremo" y que los pesos FP16 permiten carga instantánea en el navegador.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Fuerza reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlphaZero-Gomoku-128x12 (este) | ResNet AlphaZero, 128×12 | 14 MB FP32 / 7 MB FP16 | ~2680–2690 Elo (512 sims) | MIT | Hugging Face, pesos y motor WebGPU |
| `k1000-best80` | Campeón CPU anterior del mismo autor | no disponible | Inferior: pierde 79,5 %–83,0 % frente a este modelo | no disponible | Referenciado en la model card |
| `Rapfi@500ms` | Motor tradicional de gomoku con aperturas y búsqueda de jugadas ganadoras | no disponible | Pierde 66,7 % como negras frente a este modelo (24 partidas) | no disponible | Motor externo citado en la evaluación |

No se dispone de datos de otros modelos AlphaZero para gomoku en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con autoaprendizaje y sin aperturas, el modelo puede mostrar preferencias de apertura poco exploradas o distintas de las humanas; no hay análisis publicado de sesgos de estilo.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede ser poco fiable en posiciones muy alejadas de la distribución de entrenamiento; el autor no documenta análisis de calibración del valor.
- Limitaciones de contexto o idioma: el modelo solo opera en gomoku 15×15 sin reglas restrictivas; no es transferible a otros juegos ni a tareas de texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- Caveats para producción: el formato de pesos `.net` y el motor WebGPU son propietarios del proyecto y requieren usar los scripts incluidos; el número de partidas de la comparación contra `Rapfi@500ms` (24) es pequeño, por lo que esa cifra tiene alta incertidumbre; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin validación externa independiente; el tamaño del repo se reporta como 0,0 GB pese a listar archivos de 14 MB y 7 MB, lo que sugiere que los pesos pueden no estar subidos o que la metadata es incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/chenxuan520/AlphaZero-Gomoku-128x12
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
