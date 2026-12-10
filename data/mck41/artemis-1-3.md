# McK41/artemis-1.3

## Resumen

Artemis 1.3 es un modelo de lenguaje conversacional de escala reducida (30,9 millones de parámetros) desarrollado por McKai Neumann bajo el sello Neumann AI. Se trata de la continuación de Artemis 1.2 y mantiene la misma base preentrenada, pero incorpora un ajuste fino supervisado sobre una mezcla de conversación actualizada que incluye ejercicios aritméticos calculados por código y datos verificados manualmente. El propio autor lo describe explícitamente como un modelo de juguete ("toy") que comete errores frecuentes, incluso en aritmética simple y hechos básicos, y desaconseja su uso para cualquier tarea real.

El modelo emplea una arquitectura transformer densa de 7 capas con dimensión de modelo 512, 8 cabezas de atención, activación SwiGLU, embeddings ligados (tied embeddings) y codificación posicional rotatoria (RoPE). El vocabulario es de 16.384 tokens con un tokenizador BPE a nivel de byte propio. La ventana de contexto es de solo 512 tokens, lo que limita su uso a interacciones muy cortas.

Su relevancia es fundamentalmente educativa y de investigación: sirve como ejemplo de extremo a extremo de un modelo entrenado desde cero (from-scratch) con ~3.000 millones de tokens, publicado con licencia Apache 2.0 y código de definición completo en PyTorch plano, sin kernels personalizados. No compite con modelos de producción ni pretende hacerlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (7 capas, d_model 512, 8 cabezas, SwiGLU, RoPE, embeddings ligados) |
| Parámetros totales | 30.875.136 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache License 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de 7 capas, con dimensión de modelo de 512, 8 cabezas de atención, activación SwiGLU, codificación posicional rotatoria (RoPE) y embeddings de entrada y salida ligados. El vocabulario de 16.384 tokens proviene de un tokenizador BPE a nivel de byte entrenado por el propio autor. La definición completa del modelo está en `model.py`, escrita en PyTorch plano sin kernels personalizados, lo que facilita su lectura y reproducción.

El preentrenamiento consumió aproximadamente 3.000 millones de tokens procedentes de FineWeb-Edu, Cosmopedia y Simple English Wikipedia, a lo largo de 91.000 pasos. Sobre esa base se aplicó un ajuste fino conversacional corto (50 pasos) con pérdida calculada únicamente sobre los tokens del asistente, usando el formato `User: ...\nAssistant: ...`. La mezcla de conversación incorpora ejercicios aritméticos generados y calculados por código, además de hechos verificados manualmente. No se documentan fases de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con el formato `User:` / `Assistant:`.
- Razonamiento aritmético básico, reforzado durante el ajuste fino con ejercicios calculados por código, aunque con tasa de error elevada.
- Respuesta a preguntas factuales simples incluidas en la mezcla de ajuste, con verificación manual, pero sin garantía de fiabilidad.
- Capacidad limitada de completar tareas de sentido común y razonamiento físico de opción múltiple (HellaSwag, PIQA, ARC-Easy).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: únicamente inglés; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: el repositorio incluye la definición completa del modelo en PyTorch plano y los datos de preentrenamiento, lo que permite recorrer el ciclo completo (tokenizador, preentrenamiento, SFT) en un entorno de recursos modestos.
- Reproducción de experimentos a pequeña escala: con 30,9M de parámetros y 0,1 GB de pesos, sirve para validar pipelines de entrenamiento, tokenización BPE o evaluación antes de escalar a modelos mayores.
- Pruebas de infraestructura de inferencia: su reducido tamaño permite verificar integraciones con PyTorch, safetensors y tokenizers en entornos de CI sin coste de GPU significativo.
- Demostración de ajuste fino supervisado: el SFT de 50 pasos con pérdida solo sobre tokens del asistente es un ejemplo mínimo y reproducible de adaptación conversacional.
- Evaluación comparativa de tokenizadores: al emplear un BPE a nivel de byte propio de 16.384 tokens, permite estudiar el efecto del vocabulario en modelos pequeños.
- Generación de texto de relleno en prototipos de interfaz: para maquetar chats o flujos de UI en los que la calidad del contenido no es relevante y se necesita un modelo local de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluador propio, zero-shot, modelo base):

| Tarea | Puntuación | Azar |
|---|---|---|
| HellaSwag (acc_norm) | 27,5% | 25% |
| ARC-Easy (acc) | 44,7% | 25% |
| PIQA (acc) | 59,5% | 50% |

Además, el autor reporta una puntuación de 11/20 en su propia escala de 10 prompts con puntuación por reglas, medida sobre el modelo ajustado. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (30,9M de parámetros ≈ 124 MB de pesos) y en torno a 200-400 MB con overhead de activaciones y contexto de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: PyTorch nativo (el autor proporciona `chat.py`), safetensors + tokenizers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos por token en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Artemis 1.3 | 30,9M | 512 | Apache 2.0 | Hugging Face (PyTorch/safetensors) |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, ampliamente soportado |
| TinyLlama 1.1B | 1,1B | 2.048 | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, GGUF, llama.cpp |

La comparación es orientativa: Artemis 1.3 es entre 4 y 35 veces menor que estas alternativas y su contexto es cuatro veces más corto que el de GPT-2 small. No se dispone de benchmarks comunes que permitan una comparación directa de rendimiento; los datos publicados de Artemis 1.3 (HellaSwag 27,5%, PIQA 59,5%) están próximos al azar y no son comparables con los de los modelos de la tabla, que superan ampliamente esos umbrales.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es un juguete: comete errores frecuentes y falla en hechos simples y aritmética. No debe usarse para nada que requiera fiabilidad.
- Riesgo elevado de alucinación: los benchmarks publicados están cerca del azar en HellaSwag (27,5% frente a 25%) y solo moderadamente por encima en ARC-Easy y PIQA.
- Ventana de contexto de 512 tokens, insuficiente para conversaciones multi-turno largas o documentos.
- Solo inglés; sin soporte documentado de otros idiomas.
- Sesgos conocidos: no documentados por el autor; al entrenarse con FineWeb-Edu, Cosmopedia y Simple English Wikipedia, cabe esperar los sesgos de esas fuentes, pero no se han medido.
- Licencia Apache 2.0: permite uso comercial, pero dada la calidad del modelo no es recomendable en producción.
- Sin soporte documentado de tool calling, agentes, cuantización GGUF ni integraciones con servidores de inferencia estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/McK41/artemis-1.3
- Repositorio del modelo (incluye `model.py`, `chat.py`, `LICENSE` y `NOTICE`): https://huggingface.co/McK41/artemis-1.3/tree/main
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Simple English Wikipedia: https://simple.wikipedia.org
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
