# antoniopelusi/plygpt

## Resumen

PlyGPT es un modelo de lenguaje decoder-only de 101.307.136 parámetros entrenado desde cero por antoniopelusi para jugar al ajedrez. La idea central es tratar cada jugada de una partida como una palabra: el modelo recibe una partida escrita en notación algebraica estándar (SAN) y predice la siguiente jugada, un token por movimiento. Está entrenado sobre el dataset PlyGPT-dataset del mismo autor y se distribuye con licencia Apache 2.0.

Arquitectónicamente es un transformer clásico de 10 capas, tamaño oculto 896, 14 cabezas de atención de 64 dimensiones, feed-forward con GELU a 4 veces el tamaño oculto, Pre-LayerNorm, RoPE para posiciones y embeddings de entrada y salida atados. La ventana de contexto es de 704 jugadas, suficiente para partidas completas. El vocabulario contiene un token por jugada más `<pad>` y `<bos>`.

El modelo no se usa como generador de texto libre: se integra como motor de ajedrez mediante el protocolo UCI. En tiempo de juego aplica una máscara de jugadas legales con `python-chess` y, opcionalmente, una búsqueda determinista pequeña (3 plies más capturas, solo material) que filtra jugadas que pierden material o permiten mate. Con esa asistencia activada rinde a unos 1800 ELO frente a Stockfish; sin ella, alrededor de 1500 ELO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pre-LayerNorm, RoPE, embeddings atados) |
| Parámetros totales | 101.307.136 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 704 jugadas |
| Tipos de cuantización | no disponible |
| Idiomas soportados | UCI (notación algebraica estándar de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `vocab.json` |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Capas | 10 |
| Tamaño oculto | 896 |
| Cabezas de atención | 14 (tamaño de cabeza 64) |
| Feed-forward | GELU, 4 × tamaño oculto |
| Normalización | Pre-LayerNorm |
| Posiciones | Rotary (RoPE) |
| Embeddings | entrada y salida atados |
| Vocabulario | un token por jugada, más `<pad>` (id 0) y `<bos>` (id 1) |

## Arquitectura y entrenamiento

PlyGPT es un transformer decoder-only entrenado desde cero, sin inicialización a partir de un modelo preentrenado. La formulación del problema es la de modelado de lenguaje autorregresivo: cada jugada en SAN es un token y el modelo aprende la distribución de la siguiente jugada condicionada a la partida previa. El vocabulario es específico del dominio (un token por jugada posible más los tokens especiales), lo que evita la tokenización subpalabra habitual y reduce el problema a clasificación sobre el conjunto de jugadas.

El entrenamiento se realizó en dos etapas: primero sobre la totalidad de las partidas del PlyGPT-dataset y después sobre partidas entre jugadores con ELO 2500 o superior, un ajuste fino orientado a elevar la calidad de las jugadas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada, aunque el autor publica el log completo de entrenamiento en el repositorio de GitHub. La innovación principal no es arquitectónica sino de formulación: reutilizar un LM estándar como motor de ajedrez y delegar la legalidad de las jugadas a una máscara externa basada en `python-chess`.

## Capacidades

- Generación de la siguiente jugada de una partida de ajedrez en notación algebraica estándar, un token por jugada.
- Juego completo de partidas gracias a una ventana de contexto de 704 jugadas.
- Cumplimiento estricto de las reglas: una máscara de jugadas legales construida con `python-chess` impide jugadas ilegales en tiempo de inferencia.
- Búsqueda determinista opcional (opción `Assist`, valores 0 o 1, por defecto 1): 3 plies más capturas, evaluando solo material, que descarta jugadas que pierden material o permiten mate.
- Integración como motor UCI en cualquier GUI de ajedrez compatible (por ejemplo, CuteChess), con el directorio del repositorio como directorio de trabajo.
- Nivel de juego estimado de ~1800 ELO con la configuración por defecto (temperatura 0, asistencia 1) y ~1500 ELO con el modelo solo (temperatura 0, asistencia 0).
- No soporta tool calling, function calling, agentes, visión, audio ni capacidades multilingües en el sentido convencional; su "idioma" es la notación de ajedrez.

## Casos de uso

- Motor de ajedrez en GUI: añadir `./plygpt.py` como motor UCI en CuteChess u otra GUI permite jugar contra el modelo o enfrentarlo a otros motores, aprovechando su nivel de ~1800 ELO con la configuración por defecto.
- Análisis de partidas: dada una partida en SAN, el modelo puede generar continuaciones probables, útil para explorar líneas de forma estadística a partir de un modelo entrenado con partidas de alto nivel.
- Entrenamiento y sparring para jugadores de club: su nivel intermedio (~1500-1800 ELO) lo hace adecuado como rival de práctica para jugadores en progresión, sin la complejidad de instalar un motor de búsqueda completo.
- Investigación en modelos de dominio específico: sirve como caso de estudio de un SLM entrenado desde cero sobre un vocabulario cerrado y un dominio formal, útil para experimentos sobre tokenización por movimientos y modelado autorregresivo en juegos.
- Benchmarking de motores ligeros: con 101 millones de parámetros y un repo de 0,4 GB, es un candidato manejable para comparar estrategias de búsqueda ligera (la opción `Assist`) frente a la predicción pura del modelo.
- Docencia y divulgación: su formulación ("¿y si las jugadas fueran palabras?") y su tamaño reducido lo hacen apropiado para explicar transformers, tokenización y decodificación restringida en cursos y talleres.
- Pruebas de integración UCI: útil para validar pipelines de comunicación con motores UCI en herramientas propias, dado que el motor habla el protocolo estándar.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K u otros). El único dato de rendimiento disponible es la fuerza de juego medida mediante enfrentamientos:

| Métrica | Valor |
|---|---|
| Nivel con configuración por defecto (temperatura 0, asistencia 1) | ~1800 ELO |
| Nivel con el modelo solo (temperatura 0, asistencia 0) | ~1500 ELO |
| Metodología | Partidas de 100 juegos en CuteChess contra Stockfish 19 limitado a un ELO cercano, profundidad fija de 8 |
| Incertidumbre | ±63 ELO |

No se han publicado resultados de benchmarks de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 101 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,4 GB en precisión de 16 bits; en FP32 rondarían 0,8 GB. La memoria adicional para el contexto (704 tokens) es despreciable.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. Una RTX 4090 o una A100 quedan muy sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo, incluidas tarjetas de gama baja y antiguas, y también puede ejecutarse en CPU.
- Opciones de despliegue: el repositorio oficial ofrece `./plygpt.py` como motor UCI, que es la vía prevista. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al usar un vocabulario propio de jugadas en lugar de un tokenizador de texto estándar, su portabilidad a esos frameworks no está soportada en la información disponible.
- Latencia y throughput: no disponibles. La decodificación es de un token por jugada con máscara de legalidad y, opcionalmente, una búsqueda de 3 plies, lo que mantiene el coste por jugada bajo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, los motores de ajedrez neuronales de código abierto como Leela Chess Zero (Lc0) emplean redes neuronales con búsqueda MCTS y superan ampliamente los 1800 ELO, pero sus arquitecturas, tamaños y requisitos de cómputo son de otra escala y no se detallan aquí. La comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El modelo no es un generador de texto general: solo produce jugadas en notación algebraica estándar y no debe emplearse para otras tareas de lenguaje.
- Sin la máscara de jugadas legales, el modelo podría emitir jugadas ilegales; la legalidad depende de la integración con `python-chess`, no del modelo en sí.
- La fuerza de juego es modesta (~1500 ELO sin asistencia, ~1800 con ella), muy por debajo de motores de ajedrez convencionales y de redes neuronales con búsqueda.
- La estimación de ELO tiene una incertidumbre de ±63 ELO y se midió con una metodología concreta (100 partidas, profundidad fija 8); el rendimiento puede variar con otros controles de tiempo o condiciones.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera del dominio de ajedrez; cualquier uso fuera de ese dominio carece de garantías.
- La model card no detalla la composición del dataset de entrenamiento ni posibles sesgos derivados de la selección de partidas (por ejemplo, predominio de partidas de alto ELO en la segunda etapa).
- Licencia Apache 2.0: permite uso comercial y modificación con las obligaciones habituales de atribución y aviso de cambios; conviene revisar los términos exactos antes de redistribuir.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniopelusi/plygpt
- Dataset de entrenamiento: https://huggingface.co/datasets/antoniopelusi/plygpt-dataset
- Repositorio GitHub (código de entrenamiento y log completo): https://github.com/antoniopelusi/plygpt
- safetensors: https://github.com/huggingface/safetensors
