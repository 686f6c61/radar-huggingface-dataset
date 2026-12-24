# antoniopelusi/chesslm

## Resumen

PlyGPT (publicado en el Hub como `antoniopelusi/chesslm`) es un modelo de lenguaje decoder-only de 101.307.136 parámetros entrenado desde cero para jugar al ajedrez. Lo desarrolla antoniopelusi y la idea central es tratar las jugadas (plies) como si fueran palabras: el modelo recibe una partida en notación algebraica estándar y predice la siguiente jugada, un token por movimiento, con un vocabulario específico de ajedrez.

Es relevante porque demuestra que un modelo de lenguaje pequeño (del orden de 100 M de parámetros) puede alcanzar un nivel de juego competitivo cuando se combina con restricciones del dominio: una máscara de jugadas legales implementada con `python-chess`, una búsqueda determinista pequeña de 3 plies más capturas, y una interfaz UCI que permite integrarlo como motor en cualquier GUI de ajedrez. Con la configuración por defecto (temperatura 0 y `Assist` 1) el autor reporta un nivel de aproximadamente 1800 ELO frente a Stockfish 19, y de unos 1500 ELO sin la asistencia de búsqueda.

El modelo tiene 10 capas, dimensión oculta de 896, 14 cabezas de atención, embeddings atados y una longitud de contexto de 704 movimientos. Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE y pre-LayerNorm |
| Parametros totales | 101.307.136 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 704 movimientos |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión nativa) |
| Idiomas soportados | UCI (notación algebraica estándar de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `vocab.json` |

Detalles adicionales de la arquitectura declarados por el autor:

| Componente | Valor |
|---|---|
| Capas | 10 |
| Dimensión oculta | 896 |
| Cabezas de atención | 14 (tamaño de cabeza 64) |
| Feed-forward | GELU, 4 × dimensión oculta |
| Normalización | Pre-LayerNorm |
| Posiciones | Rotary (RoPE) |
| Embeddings | entrada y salida atados |
| Vocabulario | Un token por jugada, más `<pad>` y `<bos>` |

## Arquitectura y entrenamiento

PlyGPT es un transformer decoder-only clásico con 10 bloques, dimensión oculta de 896, 14 cabezas de atención de 64 dimensiones cada una, activación GELU en la capa feed-forward con expansión de 4× y normalización pre-LayerNorm. Las posiciones se codifican con RoPE y los embeddings de entrada y salida están atados. El vocabulario asigna un token a cada jugada posible en notación algebraica estándar, más los tokens especiales `<pad>` (id 0) y `<bos>` (id 1). El modelo predice la siguiente jugada de una partida, un token por movimiento, y su ventana de contexto cubre 704 movimientos.

El entrenamiento se realizó desde cero sobre el dataset `antoniopelusi/plygpt-dataset` en dos etapas: primero sobre todas las partidas del conjunto y después sobre partidas entre jugadores con rating 2500 o superior. No se menciona en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento.

En tiempo de inferencia, el modelo se apoya en dos componentes externos: una máscara de jugadas legales generada con `python-chess` que garantiza que las jugadas emitidas cumplan las reglas, y una búsqueda determinista pequeña (3 plies más capturas, evaluando únicamente material) que descarta jugadas que pierden material o permiten mate. Esta búsqueda se controla con la opción `Assist` (0 o 1, valor por defecto 1). El motor expone la interfaz UCI.

## Capacidades

- Generación de jugadas de ajedrez en notación algebraica estándar, un token por movimiento.
- Cumplimiento de reglas garantizado mediante máscara de jugadas legales con `python-chess`.
- Búsqueda determinista de 3 plies más capturas con evaluación material, activable o desactivable con la opción `Assist`.
- Interfaz UCI: el motor puede cargarse en cualquier GUI de ajedrez compatible con UCI (CuteChess, entre otras).
- Juego a temperatura 0 (determinista) con niveles reportados de ~1800 ELO con `Assist` 1 y ~1500 ELO con `Assist` 0.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo general: el modelo está especializado exclusivamente en ajedrez.

## Casos de uso

- Motor de ajedrez en GUI de escritorio: el script `./plygpt.py` se registra como motor UCI en CuteChess o cualquier GUI compatible, lo que permite jugar partidas contra el modelo o usarlo como sparring de nivel intermedio (~1500-1800 ELO) con muy pocos recursos de hardware.
- Análisis de partidas y entrenamiento personal: al ser un modelo pequeño y determinista a temperatura 0, puede integrarse en herramientas de revisión de partidas para generar jugadas candidatas rápidas en posiciones concretas, complementando a un motor clásico.
- Investigación en modelos de lenguaje de dominio específico: sirve como referencia reproducible de un SLM de 100 M de parámetros entrenado desde cero con vocabulario cerrado y restricciones simbólicas (máscara legal), útil para estudiar cómo la verificación externa compensa la capacidad limitada del modelo.
- Evaluación de técnicas de asistencia en inferencia: la opción `Assist` permite medir experimentalmente el salto de rendimiento entre el modelo puro (~1500 ELO) y el modelo con búsqueda material de 3 plies (~1800 ELO), un caso de estudio limpio sobre búsqueda guiada por modelo.
- Pruebas de integración de motores UCI en pipelines propios: el repositorio ofrece un flujo reproducible (`make setup`, `./plygpt.py --getmodel`) para desplegar un motor UCI basado en aprendizaje en entornos de desarrollo o CI.
- Docencia y divulgación: el modelo y su código de entrenamiento, junto con el log completo (`training.log`), permiten ilustrar el ciclo completo de entrenamiento de un transformer pequeño con un dominio cerrado y verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

El único dato de rendimiento reportado por el autor es el nivel de juego ELO medido con partidas de CuteChess de 1000 partidas contra Stockfish 19 limitado a un ELO cercano al del motor, a profundidad fija de 8, con una incertidumbre de aproximadamente ±20 ELO:

| Configuración | Nivel reportado |
|---|---|
| Temperatura 0, Assist 1 (por defecto) | ~1800 ELO |
| Temperatura 0, Assist 0 (solo modelo) | ~1500 ELO |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 101.307.136 parámetros, los pesos en safetensors ocupan aproximadamente 0,4 GB (tamaño del repositorio), lo que sitúa la inferencia en precisión nativa en el orden de pocos cientos de MB de memoria, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles. Dado el tamaño del modelo, cualquier GPU de consumo moderna debería poder ejecutarlo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: previsiblemente sí, por el tamaño de los pesos (0,4 GB), aunque no se especifica en la documentación disponible.
- Opciones de despliegue: el repositorio oficial proporciona `./plygpt.py` con soporte UCI y una máscara de jugadas legales basada en `python-chess`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles. El coste por jugada incluye la inferencia del modelo y, si `Assist` está activo, la búsqueda determinista de 3 plies más capturas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada para otros modelos de ajedrez basados en lenguaje (por ejemplo, motores neuronales o propuestas similares). Los únicos puntos de referencia mencionados son Stockfish 19 (usado como oponente y limitado a profundidad 8 para la medición ELO) y los niveles ELO del propio modelo con y sin asistencia.

| Modelo | Parametros | Contexto | Nivel / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlyGPT (Assist 1) | 101.307.136 | 704 movimientos | ~1800 ELO (medido contra Stockfish 19 a profundidad 8) | Apache 2.0 | Hugging Face y GitHub |
| PlyGPT (Assist 0) | 101.307.136 | 704 movimientos | ~1500 ELO (medido contra Stockfish 19 a profundidad 8) | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en ajedrez: no debe esperarse capacidad de generación de texto general, razonamiento fuera del dominio ni multilingüismo.
- Riesgo de alucinación mitigado parcialmente por la máscara de jugadas legales con `python-chess`; sin esa máscara no hay garantía de que las jugadas emitidas sean legales.
- El nivel de juego reportado (~1500 ELO sin asistencia, ~1800 ELO con asistencia) se midió con 1000 partidas contra Stockfish 19 a profundidad fija 8 y tiene una incertidumbre de ±20 ELO; no hay mediciones a otras profundidades ni contra otros motores.
- El rendimiento depende de la configuración: a temperatura distinta de 0 o con `Assist` 0 el comportamiento cambia, y no se publican resultados para otras combinaciones.
- La ventana de contexto de 704 movimientos puede limitar el análisis de partidas muy largas o de estudios con muchas variantes; no se documenta gestión de truncado.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no se documentan términos adicionales del dataset `antoniopelusi/plygpt-dataset` más allá de su referencia; conviene revisar la ficha del dataset antes de reutilizar los datos de entrenamiento.
- La cuantización no está documentada: no hay pesos GGUF ni versiones cuantizadas publicadas, por lo que las opciones de ejecución eficiente en hardware variado quedan limitadas a las que permita el script oficial.
- El proyecto tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validación externa es escasa; se recomienda reproducir el setup por uno mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniopelusi/chesslm
- Dataset de entrenamiento: https://huggingface.co/datasets/antoniopelusi/plygpt-dataset
- Repositorio GitHub: https://github.com/antoniopelusi/plygpt
- Librería safetensors: https://github.com/huggingface/safetensors
- Paper, blog o demo: no disponibles en la información proporcionada
