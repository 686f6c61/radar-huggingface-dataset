# Jaaiva/jaaiva-i1

## Resumen

Jaaiva i1 es un modelo de lenguaje de 503 millones de parámetros entrenado desde cero (no es un fine-tune) por el desarrollador independiente jjge008 bajo el nombre Jaaiva. Se trata de un GPT clásico de estilo GPT-2 con atención pre-LN, QKV fusionada, MLP con GELU y embeddings atados, pensado como artefacto de investigación y no como producto. La versión publicada en este repositorio es la v2.0.0, distribuida únicamente como GGUF f16 para llama.cpp.

El modelo resuelve un problema muy acotado: demostrar que es posible construir y alinear un chatbot pequeño desde inicialización aleatoria con recursos de consumo (una AMD RX 9070 XT con ROCm). La v2.0.0 incorpora una etapa SFT específica de aritmética extremadamente simple que eleva el resultado en su batería interna de matemáticas de 1/10 a 9/10, y el total de la batería de 52 preguntas de 17/52 a 28/52.

Es relevante ahora por su carácter didáctico y por su honestidad: el propio autor advierte que el modelo es inestable, alucina y es más débil que prácticamente cualquier chatbot público. Su interés es el de un caso de estudio reproducible de entrenamiento completo (pretraining, cinco etapas SFT, conversión GGUF) en hardware de gama alta de consumo, no el de una alternativa utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (pre-LN, QKV fusionada, MLP GELU, embeddings atados, posiciones absolutas aprendidas) |
| Parametros totales | 503.377.664 (~503M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Solo f16 en el repositorio (GGUF); no se publican otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | other (pesos y código liberados por jjge008; datos de entrenamiento con licencias propias) |
| Formato de pesos | GGUF f16 (0,94 GiB); no se publican safetensors en este repo |
| Capas / cabezas / dimensión | 25 / 20 / 1280 |
| Vocabulario | 8.192 tokens (BPE a nivel de byte) |
| Precisión de entrenamiento | bf16 (ROCm) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional de 25 capas, 20 cabezas de atención y anchura 1280, con normalización pre-LN, proyección QKV fusionada, MLP con activación GELU, embeddings de entrada y salida atados y codificación posicional absoluta aprendida al estilo GPT-2. El vocabulario es de 8.192 tokens con BPE a nivel de byte, deliberadamente pequeño para reducir el coste de entrenamiento. El contexto máximo es de 1024 tokens y no hay ranura de sistema en el formato de prompt: los tokens especiales son `<|pad|>` (0), `<|bos|>` (1), `<|eos|>` (2), `<|user|>` (3) y `<|assistant|>` (4).

El pretraining consumió 700.022.784 tokens en 7.121 pasos de 98.304 tokens por paso, con AdamW y decaimiento coseno, en bf16 sobre una AMD RX 9070 XT con ROCm. La pérdida de validación final fue 1,4176 (perplejidad 4,13). Sobre esa base se aplicaron cinco etapas de SFT con la pérdida enmascarada únicamente a los tokens del asistente: identidad y multiturno (400 pasos), instrucciones sobre UltraChat y Dolly (2.500 pasos), pulido de identidad (300 pasos), propósito general dirigido sobre 2.643 pares (700 pasos) y, finalmente, matemáticas simples más renombrado del creador (1.200 pasos sobre 4.525 pares generados, con repetición de identidad para evitar el colapso conversacional). No se aplicó RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con formato de turnos usuario/asistente.
- Aritmética extremadamente simple: sumas y restas de dos dígitos, tablas de multiplicar, divisiones exactas, porcentajes sencillos, conteo de letras, comparaciones y secuencias.
- Respuestas de identidad consistentes: se identifica como "jaaiva i1" y atribuye su creación a "jjge008".
- Conversación multiturno básica dentro de la ventana de 1024 tokens.
- Instrucciones sencillas heredadas del SFT sobre UltraChat y Dolly.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Estudio didáctico de entrenamiento desde cero: reproducir el pipeline completo (pretraining, cinco etapas SFT, conversión GGUF) permite entender el coste y las decisiones de un LLM pequeño en hardware de consumo.
- Demostración de despliegue en llama.cpp: servir el GGUF con `llama-server` en modo compatible con OpenAI para experimentar con la API de chat en local.
- Pruebas de cuantización y tooling GGUF: al ser un modelo diminuto y de licencia abierta, sirve como banco de pruebas para validar conversores, cargadores y pipelines de inferencia.
- Evaluación de metodologías de SFT: las cinco etapas documentadas y las baterías de evaluación permiten replicar experimentos sobre enmascarado de pérdida, repetición de identidad y prevención de colapso conversacional.
- Docencia sobre limitaciones de los LLM: el modelo ilustra de forma controlada fenómenos como alucinación, sobreajuste a plantillas y confianza injustificada en respuestas erróneas.
- Benchmark interno de referencia para modelos pequeños: la batería fija de 52 preguntas con decodificación greedy y coincidencia por palabras clave ofrece una línea base reproducible para comparar experimentos propios.
- No se recomienda para atención al cliente, generación de código en producción, análisis documental ni ningún escenario con requisitos de fiabilidad, ya que el propio autor lo describe como inestable y propenso a errores.

## Benchmarks y rendimiento

Resultados de la batería interna de 52 preguntas del autor (`eval_general.py`, decodificación greedy, coincidencia por palabras clave). Los prompts se solapan intencionadamente con los datos de las etapas 4 y 5, por lo que miden capacidad y no pureza sobre datos no vistos.

| Categoría | v2.0.0 | v0.2.0 | Base de pretraining |
|---|---|---|---|
| Matemáticas | 9/10 | 1/10 | 1/10 |
| Conocimiento | 8/16 | 7/16 | 2/16 |
| Razonamiento | 1/6 | 1/6 | 1/6 |
| Instrucciones | 4/8 | 4/8 | 1/8 |
| Código | 2/5 | 1/5 | 0/5 |
| Honestidad | 4/7 | 3/7 | 0/7 |
| **Total** | **28/52 (54%)** | 17/52 (33%) | 5/52 (10%) |

Respuestas repetitivas (repetición de trigramas superior al 20%): 0%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB para el GGUF f16 de 0,94 GiB, más el espacio de contexto (1024 tokens) y el estado del servidor; en la práctica cabe holgadamente en cualquier GPU con 2 GiB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090, RX 9070 XT) o incluso CPU; el modelo es demasiado pequeño para aprovechar aceleradores de gama alta.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas gráficas actuales e integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF. El autor lo ha ejercitado con llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jaaiva i1 v2.0.0 | 503M | 1024 | other | GGUF f16 | Desde cero, inglés, inestable, sin benchmarks estándar |
| GPT-2 (OpenAI) | 124M–1.5B | 1024 | MIT (código) / uso de pesos | safetensors, GGUF | Referencia histórica de la misma familia arquitectónica; sin alineación conversacional |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Entrenado sobre 3T tokens, con benchmarks publicados y amplio ecosistema |
| SmolLM-135M / 360M | 135M–360M | 2048 | Apache 2.0 | safetensors, GGUF | Modelos pequeños de Hugging Face con datos curados y evaluación pública |

La comparación directa es limitada: Jaaiva i1 no publica resultados en benchmarks estándar, por lo que no es posible contrastar su rendimiento numérico con estas alternativas. Su ventaja es la transparencia total del proceso de entrenamiento; su desventaja, la ausencia de alineación, de soporte multilingüe y de datos de evaluación comparables.

## Limitaciones y advertencias

- Modelo declarado explícitamente como inacabado e inestable por su autor; alucina y responde con seguridad a preguntas cuya respuesta desconoce.
- La aritmética más allá de las plantillas simples falla, y los problemas verbales nuevos o largos no se resuelven.
- La etapa de matemáticas se generó por plantillas y se solapa con la batería de evaluación, por lo que las puntuaciones publicadas sobreestiman el rendimiento en preguntas nuevas.
- La inferencia GGUF es greedy y en f16, de modo que una respuesta aritmética casi empatada puede diferir en una unidad respecto al checkpoint en PyTorch.
- Sin prompt de sistema, sin herramientas, sin recuperación, sin ajuste de seguridad y sin RLHF.
- Solo inglés, contexto de 1024 tokens y vocabulario de 8.192 tokens, lo que limita la calidad en textos largos o dominios especializados.
- Licencia "other": los pesos y el código los libera jjge008, pero los datos de entrenamiento (UltraChat, Dolly 15k, DailyDialog, PersonaChat, EmpatheticDialogues, BlendedSkillTalk, SODA, WikiText-103, TinyStories, Wikipedia CC BY-SA y FineWeb-Edu ODC-By) tienen licencias propias que deben revisarse antes de cualquier uso comercial.
- No apto para producción: no hay garantía de corrección ni de comportamiento seguro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaaiva/jaaiva-i1
- Mirror personal del autor: https://huggingface.co/jjge007/jaaiva-i1
