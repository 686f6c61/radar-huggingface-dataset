# KomorAI/Meower-V1

## Resumen

Meower-V1 es un modelo de lenguaje de tipo GPT-2 de escala juguete desarrollado por KomorAI y publicado en Hugging Face bajo licencia MIT. Con solo 4.905.984 parámetros reales (4 capas, 128 dimensiones de embedding, 4 cabezas de atención y 128 posiciones de contexto), se trata de un experimento educativo y no de un modelo destinado a producción. Su rasgo más distintivo no es la capacidad de generación, sino la incorporación de un tokenizador completo de Llama 2 (procedente de TinyLlama-1.1B-Chat-v1.0) junto con tokens especiales `` para emular modos de razonamiento.

El modelo fue entrenado sobre un corpus sintético de 200 frases aleatorias generadas a partir de un vocabulario reducido y lúdico (Miau, Mrrr, karma, purr, SASZEEETA!), lo que limita drásticamente su utilidad más allá de la demostración técnica. Su relevancia actual es la de un artefacto didáctico: muestra cómo se puede implementar un mecanismo de "thinking mode" con niveles de esfuerzo (`reasoning_effort`) mediante plantilla de chat, sin recurrir a RLHF ni a datos de razonamiento reales.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 |
| Parámetros totales | 4.905.984 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones (`n_positions = 128`) |
| Tipos de cuantización | No disponible (la model card indica que no hay archivos GGUF) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0.0 GB; no se listan GGUF) |

## Arquitectura y entrenamiento

Meower-V1 es un transformer decoder-only con la configuración clásica de GPT-2 reducida al mínimo: `n_layer = 4`, `n_embd = 128`, `n_head = 4` y `n_positions = 128`. El tokenizador es el de Llama 2 tomado de TinyLlama-1.1B-Chat-v1.0, ampliado con los tokens especiales ``. Esta combinación es inusual: un vocabulario de decenas de miles de tokens asociado a una matriz de embeddings de solo 128 dimensiones y a un cuerpo de 4 capas.

El entrenamiento se realizó mediante un script en Google Colab sobre un conjunto de 200 ejemplos generados aleatoriamente a partir de un vocabulario definido por el autor. No se documenta el número de tokens de entrenamiento, la composición del dataset más allá de esa descripción, ni procesos de RLHF, DPO o ajuste por instrucciones. El "modo de pensamiento" no emerge de un entrenamiento de razonamiento: se controla exclusivamente mediante la plantilla de chat (`reasoning_effort` o `enable_thinking`), que inyecta el bloque `` en el prompt. La model card reconoce explícitamente que "el pensamiento está dirigido por el prompt (chat_template), no por RL completo".

## Capacidades

- Generación de texto autoregresiva básica, limitada a secuencias próximas al corpus de entrenamiento.
- Emulación de modos de razonamiento mediante plantilla de chat: niveles `None`, `Minimal`, `Low`, `Medium`, `High`, `Xhigh` y `Max`, activables con `reasoning_effort` o `enable_thinking`.
- Generación de bloques `` con texto interno en el vocabulario del autor.
- Soporte de plantilla de chat conversacional (`apply_chat_template`) con roles de mensaje.
- Idiomas declarados: polaco e inglés (aunque la generación real se limita al vocabulario sintético de entrenamiento).
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso reales.
- No dispone de visión, audio ni otras modalidades.
- No dispone de cuantizaciones GGUF publicadas.

## Casos de uso

- Docencia sobre arquitecturas transformer: sirve para ilustrar, con un modelo de 4,9 M de parámetros, cómo se configura un GPT-2 (`n_layer`, `n_embd`, `n_head`, `n_positions`) y cómo se carga con `AutoModelForCausalLM`.
- Demostración de plantillas de chat: permite experimentar con `apply_chat_template` y con la inyección de tokens especiales `` sin coste computacional apreciable.
- Prueba de integración de herramientas: útil para validar flujos en LM Studio, Unsloth Desktop, Jan o llama.cpp antes de desplegar modelos mayores, dado su tamaño mínimo.
- Experimentos de tokenización: al usar el tokenizador de Llama 2 sobre un cuerpo de 128 dimensiones, sirve para estudiar el desajuste entre vocabulario grande y capacidad reducida.
- Prototipado de interfaces de "modo pensamiento": permite probar en una UI los controles de `reasoning_effort` (siete niveles) sin consumir recursos de GPU.
- Reproducción educativa end-to-end: el autor documenta que el modelo se generó con un script de Google Colab, por lo que es replicable como ejercicio de entrenamiento desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,9 M de parámetros ocupan ~20 MB en pesos; el grueso corresponde al vocabulario del tokenizador de Llama 2). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (integrada, GTX serie 10xx o superior, RTX 4090, etc.) es más que suficiente.
- Cabe en consumer GPU: sí, en todas, incluidas las de gama baja y las integradas.
- Opciones de despliegue: Transformers (Python), LM Studio, Unsloth Desktop, Jan y llama.cpp según la model card. No se publican archivos GGUF, por lo que el despliegue en llama.cpp/LM Studio requeriría convertir los pesos safetensors a GGUF por cuenta propia.
- Latencia y throughput estimados: no disponibles. Por el tamaño, la latencia será de milisegundos en CPU y prácticamente despreciable en GPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Meower-V1 | 4.905.984 | 128 | MIT | Hugging Face (safetensors) | GPT-2 juguete con tokenizador Llama 2 y modo thinking por prompt |
| GPT-2 small (referencia) | 124 M | 1024 | MIT | Hugging Face | Arquitectura y tokenizador GPT-2 originales; sin modo thinking |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 | Apache 2.0 | Hugging Face | Fuente del tokenizador usado por Meower-V1; modelo conversacional real |
| DistilGPT-2 (referencia) | 82 M | 1024 | Apache 2.0 | Hugging Face | Destilación de GPT-2; sin modo thinking |

La comparativa con GPT-2 small, DistilGPT-2 y TinyLlama-1.1B-Chat se ofrece como referencia de categoría (modelos pequeños de generación de texto); no se dispone de benchmarks comparativos publicados para Meower-V1.

## Limitaciones y advertencias

- Modelo de escala juguete: con 4,9 M de parámetros y 200 ejemplos de entrenamiento, genera principalmente secuencias próximas al corpus sintético; no es apto para tareas reales de lenguaje.
- El "razonamiento" es una emulación por plantilla de chat, no un comportamiento aprendido; no hay RLHF, DPO ni datos de razonamiento.
- Contexto muy limitado: 128 posiciones, insuficiente para conversaciones multi-turno o documentos.
- Idiomas: aunque declara pl e en, la generación efectiva está restringida al vocabulario de entrenamiento (Miau, Mrrr, karma, purr, SASZEEETA!), por lo que el soporte multilingüe es nominal.
- Riesgo de alucinación y de salidas incoherentes inherente a su tamaño y a su corpus sintético.
- Sin archivos GGUF publicados: el despliegue en llama.cpp, LM Studio o Jan requiere conversión manual.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantías de calidad ni de idoneidad para producción.
- Sesgos conocidos: no documentados; el corpus sintético no permite evaluar sesgos de forma significativa.
- Advertencia de producción: no debe desplegarse en sistemas de atención al cliente, generación de código ni pipelines automatizados reales.

## Enlaces

- Hugging Face: https://huggingface.co/KomorAI/Meower-V1
- TinyLlama-1.1B-Chat-v1.0 (origen del tokenizador): https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Repositorio GPT-2 de OpenAI (arquitectura de referencia): https://github.com/openai/gpt-2
- Transformers (librería de carga): https://github.com/huggingface/transformers
- llama.cpp (despliegue GGUF): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
- Jan: https://jan.ai
