# breadmaster-labs/Einstein-Instruct-249M

## Resumen

Einstein Instruct 249M es un modelo de lenguaje causal de 248,66 millones de parámetros desarrollado por Breadmaster Labs, un proyecto de investigación que entrena modelos desde cero utilizando exclusivamente GPUs gratuitas de Kaggle y Google Colab. Se trata de la versión afinada para conversación del modelo base Einstein 249M, entrenada con un total de 4.000 millones de tokens de preentrenamiento más 20 millones de tokens de ajuste conversacional. El modelo es relevante como referencia metodológica: demuestra qué rendimiento se puede alcanzar con cómputo gratuito y documenta qué modificaciones arquitectónicas aportan mejoras medibles a esa escala.

La arquitectura es un transformer causal de 12 capas con dimensión oculta de 768 y 12 cabezas de atención, que incorpora tres adiciones propias: una cabeza de copia (copy head), una tabla de bigramas de 113 millones de parámetros y un softmax muestreado para acelerar el entrenamiento. La longitud de contexto es de solo 1.024 tokens y el vocabulario de 32.768 tokens con tokenizador BPE a nivel de byte, ambos construidos por el propio equipo. Los pesos se distribuyen en fp32 (0,99 GB) y el modelo no carga con `transformers` debido a su arquitectura personalizada.

El propio autor advierte que como asistente conversacional es débil y que no debe confiarse en sus respuestas. Su valor principal es servir como referencia reproducible para quienes entrenan modelos pequeños con hardware limitado: el preentrenamiento requirió 38,8 horas (unas 68 GPU-horas) en T4 y el ajuste conversacional solo 39 minutos en una única T4 de Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con cabeza de copia, tabla de bigramas y softmax muestreado; embeddings rotatorios, QK-norm, squared ReLU, value residual |
| Parametros totales | 248.660.772 (248,66M) |
| Parametros activos | No aplica (no es MoE) |
| Parametros no-embedding | 85,08M |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados solo en fp32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 0,99 GB); requiere codigo propio (`bm/` y `chat.py`), no compatible con `transformers` |
| Capas | 12 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 (dimension por cabeza 64) |
| Dimension feed-forward | 3.072 (squared ReLU) |
| Vocabulario | 32.768 (BPE a nivel de byte) |
| Desglose de parametros | 113M en tabla de bigramas; 50M en embeddings de token y capa de salida |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas y 768 dimensiones ocultas que sigue de cerca el diseño del speedrun de modded-nanogpt: embeddings rotatorios, QK-norm, activación squared ReLU, value residual y optimizador Muon para las matrices de pesos (AdamW para el resto). Sobre esa base añade tres componentes: una cabeza de copia inspirada en Copy-Paste Language Models que permite replicar un token aparecido antes en el texto, una tabla de bigramas que actúa como memoria barata de qué tokens tienden a sucederse (113M de parámetros con coste de cómputo casi nulo por token) y un softmax muestreado que puntúa solo parte del vocabulario durante la mayor parte del entrenamiento. En un modelo de prueba con presupuesto fijo de 20 minutos, estas adiciones redujeron la pérdida de validación de 1,304 a aproximadamente 1,265 bits por byte.

El preentrenamiento consumió 4.000 millones de tokens con la siguiente composición: FineWeb-Edu 50%, Cosmopedia v2 20%, SYNTH 15%, Wikipedia en inglés simple 5%, SODA 5% y TinyStories 5%. Se usó precisión mixta fp16 con escalado de pérdida, ya que las T4 no soportan bf16. El cómputo total fue de 9,5 horas en una T4 de Colab y 29,3 horas en dos T4 de Kaggle (unas 68 GPU-horas). El ajuste conversacional añadió 20 millones de tokens en 39 minutos sobre una T4 de Kaggle, combinando conversaciones de smol-smoltalk, 7.488 chats informales en la voz de Einstein generados con Qwen3-4B-Instruct-2507, unas 200 conversaciones escritas a mano sobre quién es Einstein y un 25% de texto de preentrenamiento mezclado de nuevo.

## Capacidades

- Generación de texto causal en inglés con calidad limitada, orientada a conversación informal.
- Conversación multi-turno básica gracias al ajuste con smol-smoltalk y conversaciones sintéticas.
- Repetición fiable de nombres y frases mediante la cabeza de copia.
- Modelado de secuencias cortas (contexto máximo de 1.024 tokens).
- Capacidad de mantener un personaje concreto (la voz de Einstein) por el ajuste específico con datos generados.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Sin capacidades multimodales (ni visión ni audio).
- Sin modo de razonamiento explícito (no hay etiquetas think).
- Multilingüismo: únicamente inglés.

## Casos de uso

- Referencia para entrenamiento con hardware limitado: el repositorio incluye el código de entrenamiento y el informe técnico con las ablaciones, lo que permite reproducir el pipeline completo en GPUs gratuitas y estudiar qué modificaciones arquitectónicas aportan mejoras medibles.
- Investigación sobre cabezas de copia: sirve para experimentar con mecanismos de copia de tokens en modelos pequeños y medir su impacto en tareas de repetición de entidades y frases.
- Estudio de tablas de bigramas como memoria barata: el desglose de 113M de parámetros en la tabla permite analizar el equilibrio entre parámetros de memoria y cómputo por token en arquitecturas pequeñas.
- Docencia y divulgación: un modelo de 249M entrenado desde cero con código propio y tokenizador propio es un caso de estudio asequible para explicar el ciclo completo de preentrenamiento, ajuste y evaluación.
- Pruebas de pipelines de inferencia personalizados: al no cargar con `transformers`, obliga a integrar el código propio (`bm/` y `chat.py`) y sirve para validar flujos de despliegue con arquitecturas no estándar.
- Prototipado de chatbots de dominio muy acotado y en inglés: con contexto de 1.024 tokens y calidad conversacional débil, solo es adecuado para demos internas donde no se dependa de la corrección de las respuestas.
- Comparación de metodologías de evaluación: sus resultados en FineWeb-Edu, BLiMP, HellaSwag, ARC-Easy, PIQA y LAMBADA permiten contrastar el efecto del volumen de datos frente al de la arquitectura en modelos de tamaño similar.

## Benchmarks y rendimiento

Resultados publicados por el autor (puntuaciones zero-shot; menor es mejor en bits por byte):

| Metrica | Einstein (base) | Einstein Instruct | GPT-2 small | Pythia-160M | SmolLM2-135M |
|---|---|---|---|---|---|
| Parametros totales | 249M | 249M | 124M | 162M | 135M |
| Parametros no-embedding | 85M | 85M | 85M | 85M | 106M |
| Tokens de entrenamiento | 4B | 4B + 20M de chat | no publicado (10B-100B estimado) | 300B | 2T |
| FineWeb-Edu (bits por byte) | 0,949 | 0,972 | 1,013 | 1,009 | **0,873** |
| BLiMP | 79,3 | 78,8 | **82,5** | 78,5 | 80,4 |
| HellaSwag | 35,4 | 35,0 | 31,3 | 30,6 | **43,6** |
| ARC-Easy | 54,9 | 53,0 | 43,9 | 44,7 | **64,4** |
| PIQA | 64,9 | 63,8 | 63,1 | 61,8 | **68,0** |
| LAMBADA | 36,3 | 34,9 | 33,7 | 35,7 | **43,6** |

El modelo base supera a GPT-2 small y a Pythia-160M en todas las pruebas excepto BLiMP, donde GPT-2 small va por delante, pese a que Pythia se entrenó con 75 veces más texto. SmolLM2-135M, entrenado con 500 veces más tokens, supera a Einstein en todas las pruebas. El autor advierte que estas comparaciones mezclan arquitectura y datos, y que los datos probablemente pesan más: Einstein y SmolLM2 usaron FineWeb-Edu y libros de texto sintéticos, lo que eleva las puntuaciones en ARC-Easy y HellaSwag frente al texto web antiguo de GPT-2 y Pythia. El ajuste conversacional costó entre 0,4 y 1,9 puntos en cada prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 0,99 GB; en la práctica basta con una GPU consumer de 4 GB o menos para cargar el modelo, aunque no se han publicado cifras oficiales de memoria en ejecución.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó en T4 (16 GB) de Colab y Kaggle.
- Cabe en GPU consumer: sí, en tarjetas de gama baja como GTX 1650, RTX 3050 o superiores; también en CPU para pruebas.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni llama.cpp de forma estándar; requiere el código propio incluido en el repositorio (`bm/` y `chat.py`) sobre PyTorch.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: repositorio de 1,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| Einstein Instruct 249M | 249M | 1.024 | Apache 2.0 | Hugging Face, requiere codigo propio | Supera a GPT-2 small y Pythia-160M en la mayoria de pruebas; por debajo de SmolLM2-135M |
| GPT-2 small | 124M | 1.024 | MIT (pesos abiertos) | `transformers`, ecosistema amplio | Peor en HellaSwag, ARC-Easy, PIQA y LAMBADA; mejor en BLiMP |
| Pythia-160M | 162M | 2.048 | Apache 2.0 | `transformers`, ecosistema amplio | Peor que Einstein en todas las pruebas publicadas |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | `transformers`, amplio soporte | Mejor que Einstein en todas las pruebas publicadas, con 500 veces mas tokens de entrenamiento |

## Limitaciones y advertencias

- El autor declara explícitamente que como asistente conversacional es débil y que no debe confiarse en sus respuestas; no es apto para producción.
- Riesgo elevado de alucinación y de respuestas incorrectas, coherente con su tamaño y volumen de entrenamiento.
- Contexto muy limitado: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; no hay soporte multilingüe.
- Arquitectura personalizada no compatible con `transformers`, lo que complica la integración con herramientas estándar y con cuantización (no se publican pesos GGUF ni cuantizados).
- Licencia Apache 2.0, que permite uso comercial, pero la calidad del modelo hace desaconsejable cualquier despliegue comercial.
- Los benchmarks mezclan efectos de arquitectura y de datos; parte de la ventaja en FineWeb-Edu puede deberse a haber entrenado con páginas de ese mismo corpus.
- El ajuste conversacional degradó entre 0,4 y 1,9 puntos las métricas del modelo base, un efecto secundario habitual del fine-tuning.
- Sesgos no documentados de forma específica; al entrenar sobre FineWeb-Edu, Cosmopedia, SYNTH, Wikipedia, SODA y TinyStories, hereda los sesgos de esas fuentes.
- Sin datos publicados sobre latencia, throughput ni comportamiento en cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/breadmaster-labs/Einstein-Instruct-249M
- Modelo base: https://huggingface.co/breadmaster-labs/Einstein-249M
- Informe técnico: https://github.com/Breadmaster-Labs/einstein/blob/main/reports/einstein-249m.md
- Repositorio GitHub: https://github.com/Breadmaster-Labs/einstein
- Paper de referencia (Copy-Paste Language Models): https://arxiv.org/abs/2610.19247
- Repositorio modded-nanogpt: https://github.com/KellerJordan/modded-nanogpt
