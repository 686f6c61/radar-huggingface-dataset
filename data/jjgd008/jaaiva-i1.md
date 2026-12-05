# jjgd008/jaaiva-i1

## Resumen

Jaaiva i1 es un modelo de lenguaje de 503 millones de parámetros entrenado desde cero (no es un fine-tune) por el desarrollador independiente jjgd008. Se trata de un GPT clásico de tipo decoder-only con 25 capas, 20 cabezas de atención y una anchura de 1280, entrenado en PyTorch sobre una GPU AMD RX 9070 XT con ROCm y convertido posteriormente a GGUF para su uso con llama.cpp. La versión publicada es la v2.0.0, que acumula 700.022.784 tokens de preentrenamiento y cinco etapas de SFT.

El modelo se presenta explícitamente como un artefacto de investigación inestable y sin terminar. Su interés no reside en competir con asistentes comerciales, sino en documentar el proceso completo de construcción de un chatbot desde inicialización aleatoria: tokenizador byte-level BPE de 8.192 tokens, formato de prompt con tokens especiales propios, currículo de SFT por etapas y una batería de evaluación fija de 52 prompts. Es relevante ahora como caso de estudio reproducible de entrenamiento de bajo presupuesto y como ejemplo de las limitaciones reales de los modelos pequeños.

La v2.0.0 introduce una quinta etapa de SFT centrada en aritmética extremadamente simple, que eleva el resultado de la batería de matemáticas de 1/10 a 9/10 y el total global del 33% al 54%. El contexto es de solo 1024 tokens, el vocabulario de 8.192 entradas y el modelo únicamente maneja inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (pre-LN, QKV fusionado, MLP con GELU, embeddings atados) |
| Parametros totales | 503.377.664 (~503M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16 (único archivo publicado); el formato GGUF permite otras cuantizaciones, pero no se distribuyen en el repo |
| Idiomas soportados | inglés |
| Licencia | other (pesos y código liberados por jjge008; datos de entrenamiento con licencias propias) |
| Formato de pesos | GGUF (f16) |
| Capas / cabezas / anchura | 25 / 20 / 1280 |
| Vocabulario | 8.192 (byte-level BPE) |
| Posiciones | absolutas aprendidas (estilo GPT-2) |
| Precisión de entrenamiento | bf16 |
| Tamaño del repo | 3,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con normalización pre-LN, proyección QKV fusionada, MLP con activación GELU y embeddings de entrada y salida atados. Usa embeddings posicionales absolutos aprendidos al estilo GPT-2, sin RoPE ni atención lineal, y un vocabulario reducido de 8.192 tokens byte-level BPE. No incorpora innovaciones como decodificación especulativa, atención lineal o mezcla de expertos; la propuesta es deliberadamente minimalista y entrenada desde inicialización aleatoria.

El preentrenamiento consumió 700.022.784 tokens en 7.121 pasos con lotes de 98.304 tokens, optimizador AdamW con decaimiento coseno y precisión bf16 sobre una AMD RX 9070 XT (ROCm). La pérdida final de validación fue 1,4176 (perplejidad 4,13). El SFT se dividió en cinco etapas: identidad y multi-turno (400 pasos), instrucciones sobre UltraChat y Dolly (2.500 pasos), pulido de identidad (300 pasos), propósito general dirigido sobre 2.643 pares (700 pasos) y una etapa final de matemáticas simples más renombrado sobre 4.525 pares generados (1.200 pasos), con repetición de identidad para evitar el colapso conversacional. La pérdida se enmascara únicamente a los tokens del asistente. No hay RLHF ni DPO.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con formato de prompt basado en los tokens especiales `pad`, `bos`, `eos`, `user` y `assistant`.
- Aritmética extremadamente simple: sumas y restas de dos dígitos, tablas de multiplicar, divisiones exactas, porcentajes sencillos, conteo de letras, comparaciones y secuencias.
- Instrucciones generales básicas y respuesta a preguntas de conocimiento simple.
- Identidad propia: se identifica como "jaaiva i1" y atribuye su creación a "jjge008".
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- No hay slot de system prompt: el formato solo admite turnos de usuario y asistente.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: el modelo sirve para ilustrar el ciclo completo (tokenizador, preentrenamiento, SFT por etapas, conversión a GGUF) con un artefacto pequeño y ejecutable en hardware de consumo.
- Pruebas de pipelines de inferencia con llama.cpp: al ser un GGUF f16 de menos de 1 GiB, permite validar `llama-cli` y `llama-server` con el endpoint compatible con OpenAI antes de pasar a modelos mayores.
- Evaluación de infraestructura de servidores locales: su contexto de 1024 tokens y su bajo coste de cómputo lo hacen útil para medir latencia y throughput de despliegues en CPU o GPU modesta.
- Reproducción de experimentos de investigación: la batería fija de 52 prompts y las curvas de pérdida documentadas permiten replicar el efecto de cada etapa de SFT sobre capacidades concretas.
- Generación de respuestas cortas en entornos controlados y sin requisitos de precisión, como demos internas o pruebas de interfaz conversacional.
- Base para experimentos de alineación o evaluación de sesgos en modelos pequeños, dado que el checkpoint y el código están publicados y el modelo carece de ajuste de seguridad.
- Ejercicios de análisis de fallos: su tendencia a responder con seguridad incorrectamente lo convierte en un caso práctico para estudiar alucinación en modelos de baja escala.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la batería fija de 52 prompts del propio autor (`eval_general.py`), con decodificación greedy y coincidencia por palabras clave. Los prompts se solapan deliberadamente con los datos de entrenamiento de las etapas 4 y 5, por lo que miden capacidad y no generalización a datos no vistos.

| Categoria | v2.0.0 | v0.2.0 | Base de preentrenamiento |
|---|---|---|---|
| Matemáticas | 9/10 | 1/10 | 1/10 |
| Conocimiento | 8/16 | 7/16 | 2/16 |
| Razonamiento | 1/6 | 1/6 | 1/6 |
| Instrucciones | 4/8 | 4/8 | 1/8 |
| Código | 2/5 | 1/5 | 0/5 |
| Honestidad | 4/7 | 3/7 | 0/7 |
| Total | 28/52 (54%) | 17/52 (33%) | 5/52 (10%) |

El autor informa además de un 0% de respuestas repetitivas (repetición de trigramas superior al 20%). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GiB en f16 (el archivo GGUF ocupa 0,94 GiB); con cuantizaciones de 8 o 4 bits no publicadas bajaría de 0,5 GiB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GiB de memoria libre; el modelo se entrenó en una AMD RX 9070 XT con ROCm, pero la inferencia funciona también en CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y en CPU sola.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama; el servidor expone una API compatible con OpenAI en `/v1/chat/completions`.
- Latencia y throughput: no se han publicado mediciones. Por tamaño y contexto (1024 tokens) se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jaaiva i1 v2.0.0 | 503M | 1024 | inglés | other | GGUF en Hugging Face |
| SmolLM2-360M (Hugging Face) | 360M | 8192 | multilingüe | Apache 2.0 | safetensors y GGUF |
| Qwen2.5-0.5B | 494M | 32768 | multilingüe | Apache 2.0 | safetensors y GGUF |
| TinyLlama-1.1B | 1,1B | 2048 | inglés | Apache 2.0 | safetensors y GGUF |

La comparación es estructural: los tres modelos de referencia son fine-tunes de bases preentrenadas sobre corpus de billones de tokens, con contextos de 2.048 a 32.768 tokens y licencias permisivas. Jaaiva i1 parte de 700 millones de tokens y 1024 tokens de contexto, por lo que su rendimiento en conocimiento, razonamiento e instrucciones queda muy por debajo. No se dispone de comparaciones directas de benchmarks entre estos modelos y Jaaiva i1 en la información proporcionada.

## Limitaciones y advertencias

- El propio autor califica el modelo como inacabado e inestable: alucina y responde con seguridad a preguntas cuya respuesta desconoce.
- La aritmética funciona solo dentro de las plantillas simples del entrenamiento; problemas nuevos o de varios pasos fallan.
- La batería de evaluación se solapa con los datos de entrenamiento, por lo que las puntuaciones sobreestiman el rendimiento real en preguntas nuevas.
- La inferencia en GGUF es greedy y en f16, de modo que una respuesta aritmética casi empatada puede diferir en una unidad respecto al checkpoint de PyTorch.
- Sin system prompt, sin herramientas, sin recuperación y sin ajuste de seguridad ni RLHF.
- Solo inglés, contexto de 1024 tokens y vocabulario de 8.192 tokens, lo que limita la cobertura léxica y la longitud de las conversaciones.
- La licencia es "other": los pesos y el código se liberan por jjge008, pero los datos de entrenamiento (UltraChat, Dolly, DailyDialog, PersonaChat, EmpatheticDialogues, BlendedSkillTalk, SODA, WikiText-103, TinyStories, Wikipedia CC BY-SA y FineWeb-Edu ODC-By) tienen términos propios que deben revisarse antes de cualquier uso comercial.
- El modelo se identifica con el creador "jjge008", mientras que el autor del repositorio es jjgd008; conviene verificar la cadena de autoría antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjgd008/jaaiva-i1
- Repositorio de descarga alternativo citado en la model card: https://huggingface.co/jjge007/jaaiva-i1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- UltraChat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Databricks Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
