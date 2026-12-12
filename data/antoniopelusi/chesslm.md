# antoniopelusi/chesSLM

## Resumen

PlyGPT (publicado en Hugging Face como `antoniopelusi/chesSLM`) es un modelo de lenguaje decoder-only de 101.307.136 parámetros entrenado desde cero por Antonio Pelusi para jugar al ajedrez. La idea central es tratar cada jugada (ply) como un token: el modelo predice la siguiente jugada de una partida escrita en notación algebraica estándar (SAN), un token por jugada, con un vocabulario que contiene exactamente una entrada por movimiento posible más los tokens especiales `<pad>` y `<bos>`.

El modelo se entrena en dos etapas: primero sobre todas las partidas del dataset PlyGPT y después sobre partidas entre jugadores con ELO 2500 o superior. En tiempo de inferencia se aplica una máscara de jugadas legales mediante `python-chess` que garantiza que todas las jugadas generadas cumplen las reglas, y el motor habla UCI, por lo que puede conectarse a cualquier GUI de ajedrez (CuteChess, etc.) como un motor más.

Es relevante como ejemplo de aplicación de la arquitectura transformer a un dominio cerrado y formal, donde el espacio de salida es finito y verificable. Con ajustes por defecto (temperatura 0 y asistencia activada) alcanza aproximadamente 1800 ELO según el autor; sin asistencia, unos 1500 ELO. El repositorio ocupa 0,4 GB y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE y Pre-LayerNorm |
| Parámetros totales | 101.307.136 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 704 jugadas (tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (dominio ajedrecístico; la model card declara `language: uci`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) más `vocab.json` |

Detalles arquitectónicos adicionales: 10 capas, tamaño oculto 896, 14 cabezas de atención de dimensión 64, feed-forward con activación GELU y factor 4× sobre el tamaño oculto, embeddings de entrada y salida atados (tied), y vocabulario de un token por jugada más `<pad>` (id 0) y `<bos>` (id 1).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con normalización Pre-LayerNorm y codificación posicional rotatoria (RoPE). La particularidad está en la tokenización: cada jugada legal en notación algebraica estándar es un token único, de modo que la tarea de generación de texto coincide exactamente con la predicción de la siguiente jugada. El contexto máximo es de 704 jugadas, suficiente para cubrir partidas completas.

El entrenamiento se realiza en dos fases: una primera sobre el conjunto completo del dataset `antoniopelusi/plygpt-dataset` y una segunda de ajuste sobre partidas entre jugadores con ELO igual o superior a 2500, lo que sesga la distribución hacia un ajedrez de mayor calidad. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (en un dominio de este tipo no serían el mecanismo habitual). En inferencia se combinan dos mecanismos: una máscara de legalidad basada en `python-chess` que restringe la distribución a jugadas válidas, y una búsqueda determinista pequeña (3 plies más capturas, solo material) que filtra jugadas que pierden material o permiten mate, controlada por la opción `Assist` (0 o 1, por defecto 1).

## Capacidades

- Generación de jugadas de ajedrez en notación algebraica estándar, un token por jugada.
- Juego completo de partidas dentro del contexto de 704 jugadas.
- Cumplimiento estricto de las reglas gracias a la máscara de jugadas legales de `python-chess`.
- Interfaz UCI, lo que permite usarlo como motor en cualquier GUI de ajedrez compatible.
- Búsqueda determinista ligera integrada (3 plies más capturas, evaluación material) que evita pérdidas de material y mates inmediatos cuando `Assist` está activado.
- Dos niveles de juego seleccionables: aproximadamente 1800 ELO con asistencia y 1500 ELO sin ella, ambos a temperatura 0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso genérico, visión, audio ni capacidades multilingües; su dominio es exclusivamente el ajedrez.

## Casos de uso

- Motor de ajedrez para análisis y entrenamiento: conectado vía UCI a CuteChess o a cualquier GUI, sirve como rival de nivel intermedio (1500-1800 ELO) para jugadores en progresión, con la ventaja de ser un modelo pequeño y rápido de desplegar.
- Test de referencia para investigación en modelos de lenguaje sobre dominios formales: el espacio de salida finito y verificable permite medir con precisión la tasa de jugadas ilegales, la calidad de la distribución y el efecto de la máscara de legalidad, algo difícil de hacer en texto libre.
- Banco de pruebas de decodificación restringida: la combinación de máscara de legalidad más búsqueda determinista es un caso de estudio reproducible para evaluar técnicas de constrained decoding en producción.
- Generación de partidas sintéticas de ajedrez: útil para aumentar datasets de ajedrez con partidas coherentes y legales, condicionadas a un nivel de juego concreto mediante la opción `Assist` y la temperatura.
- Enseñanza de arquitecturas transformer: con 101 millones de parámetros, 10 capas y un vocabulario diminuto, es un ejemplo didáctico de entrenamiento desde cero con código abierto en GitHub y log de entrenamiento completo.
- Integración en pipelines de análisis por lotes: al ser un modelo de 0,4 GB y pesos safetensors, puede cargarse en CPU o GPU modesta para procesar grandes volúmenes de posiciones o partidas sin infraestructura pesada.

## Benchmarks y rendimiento

El autor reporta únicamente la fuerza de juego medida con CuteChess, en partidas de 100 juegos contra Stockfish 19 limitado a un ELO cercano al del motor, a profundidad fija de 8 y con una incertidumbre de aproximadamente ±63 ELO.

| Configuración | Temperatura | Assist | ELO estimado |
|---|---|---|---|
| PlyGPT con ajustes por defecto | 0 | 1 | ~1800 |
| PlyGPT solo | 0 | 0 | ~1500 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 101 millones de parámetros (unos 0,4 GB de pesos); en FP16 o BF16, alrededor de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en CPU sin problema por el tamaño reducido.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: el repositorio oficial `plygpt` (script `./plygpt.py`) actúa como motor UCI y puede añadirse a CuteChess u otras GUIs. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; el formato safetensors con vocabulario propio hace que estas herramientas no sean directamente aplicables sin adaptación.
- Latencia y throughput: no disponibles en la información proporcionada; la búsqueda determinista de 3 plies más capturas añade un coste acotado por jugada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlyGPT (chesSLM) | 101.307.136 | 704 jugadas | Transformer decoder-only, token por jugada, UCI | Apache 2.0 | Hugging Face y GitHub |
| Stockfish (referencia del autor) | no aplica (motor clásico) | no aplica | Búsqueda alfa-beta con evaluación heurística | GPLv3 | Abierto |
| Leela Chess Zero | redes de decenas de millones de parámetros según versión | no aplica | Red neuronal más MCTS | GPLv3 | Abierto |
| Maia Chess | no disponible en la información | no aplica | Redes por nivel de ELO humano | no disponible | Abierto |

La comparación con Stockfish y Leela es solo contextual: son motores de búsqueda con arquitecturas y objetivos distintos. PlyGPT se distingue por ser un modelo de lenguaje puro con máscara de legalidad y una búsqueda mínima opcional. No se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Fuerza de juego moderada: alrededor de 1800 ELO con asistencia y 1500 ELO sin ella, muy por debajo de motores convencionales como Stockfish.
- Dependencia de `python-chess` para la máscara de legalidad: sin ella, el modelo puede generar jugadas ilegales, ya que la legalidad no está garantizada por los pesos.
- La opción `Assist` introduce una búsqueda determinista que altera el comportamiento del modelo puro; los resultados de ELO deben interpretarse según la configuración.
- Contexto limitado a 704 jugadas y vocabulario restringido al dominio ajedrecístico: no es utilizable para generación de texto general ni para otras tareas.
- Sesgo hacia partidas de alto nivel por el ajuste sobre jugadores con ELO 2500 o superior; el estilo de juego puede no reflejar el de jugadores humanos de nivel bajo o medio.
- Riesgo de alucinación en el sentido de jugadas plausibles pero estratégicamente débiles; la máscara evita ilegalidades, no errores posicionales.
- No hay información sobre cuantizaciones, latencia o throughput en producción; habría que medirlos en el entorno de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias (`python-chess`, Stockfish usado como referencia en la evaluación) por sus propias licencias.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniopelusi/chesSLM
- Dataset PlyGPT: https://huggingface.co/datasets/antoniopelusi/plygpt-dataset
- Código y detalles de entrenamiento: https://github.com/antoniopelusi/plygpt
- safetensors: https://github.com/huggingface/safetensors
