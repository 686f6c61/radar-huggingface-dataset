# damopierog/nanochat-depth-sweep

## Resumen

nanochat-depth-sweep es una familia de 24 modelos GPT pequeños desarrollados por damopierog en el marco de un Major Qualifying Project de la Universidad WPI (Worcester Polytechnic Institute), centrado en aprendizaje profundo y sistemas dinámicos. El objetivo no es competir con modelos de producción, sino servir de banco de pruebas controlado para estudiar cómo evoluciona el flujo residual (el estado oculto que pasa de bloque en bloque) a medida que aumenta la profundidad de la red. Todos los modelos se entrenan con el mismo pipeline (nanochat, de Andrej Karpathy) y la profundidad es la única variable que cambia entre ellos.

La familia cubre un rango de 12,8 millones a 1.384 millones de parámetros totales, con anchuras de 128 a 1.536 y entre 1 y 12 bloques transformer. Cada profundidad existe en dos variantes: base (preentrenada para predecir el siguiente token) y chat (ajustada con SFT sobre conversaciones). La relevancia actual es doble: por un lado, ofrece un conjunto de checkpoints alineados para investigación en interpretabilidad mecanicista y dinámica de representaciones; por otro, documenta de forma transparente la relación entre profundidad, anchura, tokens de entrenamiento y bits por byte en la validación.

La arquitectura es el GPT de nanochat sin modificaciones, con attention de ventana deslizante, value embeddings, reinyección de x0, smear, backout y soft-cap de logits. El contexto es de 2.048 tokens, el tokenizador es un BPE de 32.768 tokens y el entrenamiento se hizo en GPUs NVIDIA L40S del clúster Turing de WPI. La licencia es MIT y el repositorio ocupa 39,5 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT de nanochat) con RoPE, QK norm, ReLU² MLP, sliding-window attention, value embeddings, x0 re-injection, smear y backout |
| Parámetros totales | De 12,8M (d1) a 1.384,1M (d24); ver tabla de modelos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | No disponible (el repo distribuye pesos en el formato de nanochat; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints de nanochat (compatibles con `nanochat.checkpoint_manager.load_model`); no disponible como safetensors o GGUF en la información proporcionada |

Tabla de modelos (extracto representativo; la familia completa va de d1 a d24):

| Modelo | Profundidad | Anchura | Cabezas | Params totales | Params matrices + head | Tokens preentrenamiento | Val bpb ↓ |
|---|---|---|---|---|---|---|---|
| d1 | 1 | 128 | 1 | 12,8M | 4,4M | 0,04B | 1,496 |
| d4 | 4 | 256 | 2 | 36,7M | 11,5M | 0,09B | 1,192 |
| d8 | 8 | 512 | 4 | 125,8M | 41,9M | 0,34B | 0,968 |
| d12 | 12 | 768 | 6 | 286,3M | 110,1M | 0,88B | 0,868 |
| d16 | 16 | 1.024 | 8 | 536,9M | 234,9M | 1,88B | 0,799 |
| d20 | 20 | 1.280 | 10 | 896,5M | 435,2M | 3,48B | 0,753 |
| d24 | 24 | 1.536 | 12 | 1.384,1M | 729,8M | 5,84B | 0,718 |

Las variantes chat solo están entrenadas para d1–d9 y d24; las versiones chat de d10–d23 no se han entrenado todavía.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con varias modificaciones propias de nanochat: rotary position embeddings, normalización de queries y keys antes de la attention (QK norm), MLPs con activación ReLU al cuadrado y anchura 4×, y attention de ventana deslizante en un patrón repetido corto-corto-corto-largo, donde el último bloque siempre ve el contexto completo de 2.048 tokens. Además incorpora value embeddings en bloques alternos (una embedding por token mezclada en los values de la attention), reinyección de la embedding inicial x0 antes de cada bloque con escalas aprendidas (`x ← λ_l·x + μ_l·x0`), una compuerta "smear" que mezcla la embedding de cada token con la del anterior, una resta aprendida de la salida del bloque central antes de la cabeza de salida (backout) y soft-cap de logits a ±15. La reinyección de x0 es especialmente relevante para el estudio de dinámicas: la entrada de un bloque no es simplemente la salida del anterior.

El preentrenamiento usa ClimbMix (texto web) con secuencias de 2.048 tokens y un tokenizador BPE de 32.768 tokens entrenado sobre los mismos datos. Cada modelo ve aproximadamente 8 tokens por parámetro de matriz, ligeramente por debajo de lo óptimo en cómputo. El optimizador es Muon para matrices y AdamW para embeddings, con cómputo en bf16 y sin FP8. El batch size y los learning rates se ajustan automáticamente según el tamaño del modelo. El entrenamiento se ejecutó en GPUs NVIDIA L40S del clúster Turing de WPI: una GPU para d1–d12, dos para d13–d14 y cuatro para d15–d24 (d23 tardó 13 horas y d24, 19 horas). El SFT consiste en una pasada sobre una mezcla de SmolTalk (conversaciones generales), MMLU (opción múltiple, 3 copias) y GSM8K (matemáticas con herramienta de calculadora, 4 copias), partiendo de los pesos y el estado del optimizador del modelo base. El autor advierte que reentrenar con los mismos ajustes produce modelos igual de buenos pero no idénticos, por no determinismo de la aritmética en GPU.

## Capacidades

- Generación de texto autoregresiva y continuación de texto en inglés (variantes base).
- Conversación tipo asistente en las variantes chat entrenadas (d1–d9 y d24), gracias al SFT sobre SmolTalk.
- Respuesta a preguntas de opción múltiple estilo MMLU, por exposición durante el SFT.
- Resolución de problemas matemáticos elementales con uso de calculadora, por el entrenamiento con GSM8K.
- Razonamiento multi-paso limitado, condicionado por el tamaño reducido de los modelos.
- No se documenta soporte de tool calling ni function calling generalizado más allá de la herramienta de calculadora vista en SFT.
- No se documenta soporte de agentes, visión, audio ni modo thinking.
- Capacidad multilingüe muy limitada: solo inglés declarado.
- Contexto útil de 2.048 tokens, adecuado para tareas cortas.

## Casos de uso

- Investigación en interpretabilidad mecanicista: la familia permite comparar el mismo pipeline de entrenamiento variando solo la profundidad, lo que facilita estudiar cómo se forman circuitos y representaciones a distintas escalas. Es el caso de uso principal del proyecto.
- Estudio de dinámicas del flujo residual: con 24 checkpoints alineados se puede analizar la trayectoria del estado oculto bloque a bloque, medir normas, ángulos y estabilidad, y validar hipótesis de sistemas dinámicos sobre redes reales.
- Ablaciones controladas de profundidad y anchura: como la anchura se deriva de la profundidad (depth × 64 redondeado a múltiplo de 128), sirve para estudiar el compromiso entre ambas variables con un único eje de variación.
- Prototipado docente: modelos de 12,8M a 1.384M parámetros que caben en hardware modesto y permiten enseñar entrenamiento, SFT y evaluación de LLMs de extremo a extremo.
- Generación de texto corta en inglés en entornos con recursos mínimos: las variantes base pequeñas (d1–d8) pueden ejecutarse en CPU para demos de continuación de texto.
- Evaluación de técnicas de SFT: la mezcla SmolTalk + MMLU + GSM8K con calculadora permite reproducir experimentos de ajuste supervisado y medir su efecto en tareas de opción múltiple y matemáticas.
- Benchmark de infraestructura: el repo documenta tiempos y número de GPUs por modelo, útil para calibrar costes de entrenamiento en clústeres pequeños.

## Benchmarks y rendimiento

La información proporcionada solo incluye la métrica de validación bits per byte (bpb) del modelo base. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras tareas estándar en la información disponible.

| Modelo | Val bpb ↓ |
|---|---|
| d1 | 1,496 |
| d2 | 1,416 |
| d3 | 1,214 |
| d4 | 1,192 |
| d5 | 1,075 |
| d6 | 1,053 |
| d7 | 0,982 |
| d8 | 0,968 |
| d9 | 0,928 |
| d10 | 0,918 |
| d11 | 0,877 |
| d12 | 0,868 |
| d13 | 0,837 |
| d14 | 0,830 |
| d15 | 0,805 |
| d16 | 0,799 |
| d17 | 0,781 |
| d18 | 0,777 |
| d19 | 0,758 |
| d20 | 0,753 |
| d21 | 0,738 |
| d22 | 0,734 |
| d23 | 0,721 |
| d24 | 0,718 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los modelos pequeños (d1–d8, hasta ~126M de parámetros totales) caben en CPU y en GPUs consumer con pocos GB; los modelos grandes (d21–d24, ~1,1–1,4B de parámetros totales) requieren del orden de varios GB en bf16 y bastante menos si se cuantizan, aunque el repo no distribuye versiones cuantizadas.
- GPU recomendadas: el entrenamiento se hizo en NVIDIA L40S; para inferencia, cualquier GPU con suficiente memoria sirve. No hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: sí para los modelos pequeños; los grandes dependen de la cuantización, no documentada.
- Opciones de despliegue: el flujo documentado es descargar el repo con `hf download` y cargar los checkpoints mediante `nanochat.checkpoint_manager.load_model` desde un checkout de nanochat. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada. Como referencia cualitativa, la familia se sitúa en la categoría de modelos GPT pequeños de investigación (del orden de decenas a pocos miles de millones de parámetros) entrenados desde cero con nanochat, y su interés es metodológico más que de rendimiento absoluto.

| Modelo | Params totales | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| nanochat-depth-sweep | 12,8M–1.384,1M | 2.048 | MIT | Barrido controlado de profundidad para interpretabilidad |
| nanochat (Karpathy) | Variable según configuración | 2.048 | MIT | Framework de entrenamiento base |
| GPT-2 small/medium | 124M / 355M | 1.024 | MIT | Modelo de referencia histórico |
| SmolLM2 (familia) | 135M–1,7B | 8.192 | Apache 2.0 | Modelos pequeños de propósito general |

Los datos de SmolLM2 y GPT-2 se incluyen solo como orientación de categoría; no se han comparado rendimientos porque no hay benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Modelos de investigación: no están pensados para producción ni para uso comercial crítico, pese a la licencia MIT.
- Tamaño reducido: los modelos pequeños (d1–d8) tienen capacidad muy limitada de razonamiento y conocimiento factual.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo alto de alucinación, especialmente en los modelos de menor tamaño y en las variantes base, que no siguen instrucciones.
- Variantes chat incompletas: d10–d23 no tienen versión chat entrenada.
- No determinismo: reentrenar produce pesos distintos, lo que complica la reproducibilidad exacta.
- Sin cuantizaciones documentadas: el despliegue eficiente en hardware consumer no está soportado de forma oficial.
- Formato de pesos específico de nanochat: requiere el código del proyecto para cargar los checkpoints.
- Sesgos: al entrenarse sobre texto web (ClimbMix) y conversaciones de SmolTalk, hereda los sesgos de esas fuentes; no se documentan evaluaciones de sesgo.
- Fecha de creación del repositorio (2026) y estado con 0 descargas y 0 likes: ecosistema mínimo, sin validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/damopierog/nanochat-depth-sweep
- Repositorio de entrenamiento: https://github.com/djadczak956/nanochat
- nanochat original (Karpathy): https://github.com/karpathy/nanochat
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
