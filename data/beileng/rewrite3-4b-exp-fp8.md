# beileng/rewrite3-4b-exp-fp8

## Resumen

rewrite3-4b-exp-fp8 es una versión experimental del modelo rewrite3, desarrollado por el usuario beileng, especializada en reescribir texto generado por IA para que parezca escrito por humanos, manteniendo el significado original. Se trata de un modelo de 4.659.865.088 de parámetros construido sobre la base Qwen3.5-4B, orientado al dominio de la narrativa web de ficción en chino, con foco en eliminar lo que el autor denomina "八股" (formulismo y patrones artificiales típicos de los textos generados por LLM).

La novedad principal de esta generación es una cadena de pensamiento (CoT) entrenada que permite al modelo analizar frase por frase el texto de entrada, evaluando su grado de artificialidad y decidiendo cómo intervenirlo antes de producir la reescritura final. Esta versión exp corresponde a un lote experimental de "modo compresión": el modelo produce salidas más cortas que la entrada (ratio entre 0,4 y 1,0, mediana de 0,7), antes de la publicación de la versión estable de rewrite3.

El modelo se distribuye en formato ModelOpt FP8 W8A8, con un cabezal MTP (multi-token prediction) mantenido en bf16 para acelerar la decodificación especulativa. Requiere despliegue con vLLM >= 0.28, longitud máxima de contexto de 32.768 tokens y una GPU capaz de alojar los aproximadamente 5,8 GB del repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-4B (con cabezal MTP integrado para decodificación especulativa); Cuantización ModelOpt FP8 W8A8 |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 W8A8 (ModelOpt), con el cabezal `mtp.*` mantenido en bf16 sin cuantizar |
| Idiomas soportados | no disponible explícitamente; por el dominio descrito (narrativa web en chino) y la base Qwen3.5-4B se asume chino e inglés, aunque la model card no lo especifica |
| Licencia | Sujeta a la licencia del modelo base Qwen3.5 (no se especifica la licencia concreta) |
| Formato de pesos | safetensors, un único archivo (repo de 5,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B y fue adaptado mediante LoRA SFT seguida de fusión de pesos. Sobre esa base se entrenó un cabezal MTP independiente para decodificación especulativa, que se incluye en los pesos y se mantiene sin cuantizar (`mtp.*` excluido del proceso FP8), lo que permite aprovechar la aceleración incluso con los pesos cuantizados. Los datos de entrenamiento se construyeron a partir de 20.000 textos narrativos humanos de buena calidad, a los que se aplicó un proceso de "degradación" mediante deepseek v4.1 flash 1017 usando más de 100 patrones de escritura típica de IA (estructura sintáctica, ritmo, tono, imágenes, transiciones, tendencia a explicarlo todo). Cada fragmento degradado se puntuó frase por frase con el modelo profesor jevnovel3 27B para obtener una probabilidad de "frase artificial". Posteriormente, gemini 4 argon encadenó la degradación, el tipo de cliché, la puntuación de jevnovel y el texto humano original en una cadena de análisis CoT que se usó para entrenar la cadena de razonamiento del modelo.

La cadena de pensamiento está entrenada, no añadida mediante prompting, y precede a la reescritura final; ambos bloques se separan mediante etiquetas think. La tarea definida para esta versión exp es la de "modo compresión": el modelo debe acortar el texto manteniendo la información, con una ratio objetivo entre 0,4 y 1,0 y mediana de 0,7. El modelo consume la entrada con puntuaciones de jevnovel por frase (marcadores tipo 【0.04】) o con el valor 【NA】 cuando no hay puntuación disponible.

## Capacidades

- Reescritura de texto con detección de patrones de escritura IA ("八股") en narrativa web.
- Cadena de pensamiento entrenada que analiza e informa de cada frase antes de reescribirla.
- Detección y supresión de formulismos, explicaciones innecesarias, paralelismos acumulativos y exceso emotivo.
- Capacidad de aprovechar puntuaciones externas (jevnovel) para decidir la intensidad de la edición.
- Generalización a entradas largas: según el autor, "varios miles de caracteres" pueden enviarse de una vez sin trocear, aunque lo recomienda para textos muy extensos.
- Compresión controlada del texto: salida en rango 0,4-1,0 veces la longitud de entrada (mediana 0,7).
- Decodificación especulativa mediante el cabezal MTP incluido (top1 teacher-forced 72,8 %, accept_proxy 83,7 %).
- Compatible con el backend de código abierto bei-leng/rewrite (localización del cuerpo del texto con `locate`, puntuación por frase con `JEVnovel`, integración con SillyTavern y API HTTP).
- No se mencionan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Revisión editorial de novelas web generadas con IA: el modelo se integra con el backend bei-leng/rewrite para pasar manuscritos completos y devolver una versión más humana manteniendo la trama; se aprovechan la ventana de 32.768 tokens y la cadena de pensamiento para reducir la detección editorial de textos IA.
- Edición asistida en flujos de autor humano: un autor con un borrador propio puede enviar frases marcadas con puntuaciones para que el modelo señale exactamente qué construcciones endémicas de IA detecta y proponga variantes más naturales sin reescribir la historia.
- Integración con SillyTavern (酒馆) para juegos de rol o ficción interactiva: el backend proporcionado conecta el modelo directamente y permite que los turnos generados por el LLM de rol se reescriban antes de mostrarse, manteniendo el personaje y la trama.
- API HTTP propia de reescritura: el autor documenta la exposición de un puerto de "改文 API" para que aplicaciones de terceros (plataformas literarias, editores) envíen fragmentos y reciban la versión reescrita junto con la traza analítica.
- Preprocesado antes de publicación: editoriales o herramientas de anti-detección IA pueden procesar lotes de capítulos de forma por lotes usando vLLM, con la ventana de 32.768 tokens y decodificación especulativa para acelerar.
- Investigación sobre detección y mitigación de "八股": la cadena CoT entrenada genera etiquetas de tipo de cliché y puntuaciones que pueden extraerse como datos anotados para entrenar o evaluar clasificadores de escritura IA.
- Reproducción de investigaciones previas: por ser un lote experimental con casos de ejemplo en `samples_autotavern.jsonl` y `SHA256SUMS`, es adecuado para reproducir experimentos de edición de texto sobre Qwen3.5-4B con modelos cuantizados FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni similares. El único dato numérico de rendimiento publicado es el del cabezal MTP de decodificación especulativa: top1 teacher-forced 72,8 % y accept_proxy 83,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos pesan aproximadamente 5,8 GB en FP8 W8A8; con activaciones y KV cache para 32.768 tokens conviene reservar entre 8 y 12 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para carga completa en FP8; tarjetas Hopper/Ada (H100, L40S, RTX 4090) son las más adecuadas por soporte nativo FP8; en Ampere (A100) es posible pero sin aceleración FP8 nativa.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) con holgura; también en GPUs de 12-16 GB si se reduce `--max-model-len` o se usa cuantización adicional. El autor menciona mejora de rendimiento en "tarjetas de gama baja" al activar decodificación especulativa.
- Despliegue: vLLM >= 0.28 (obligatorio para Qwen3.5 con MTP; configuración documentada con `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`). El backend bei-leng/rewrite se usa como frontal para SillyTavern o API. La model card no documenta soporte para llama.cpp ni Ollama en esta versión FP8.
- Latencia y throughput estimados: no disponibles. El autor recomienda `temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144`, con la advertencia de que el CoT suele ocupar 3.000-4.000 tokens, por lo que un `max_tokens` insuficiente produce solo análisis sin reescritura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-4b-exp-fp8 (este) | ~4,66 B | 32.768 tokens | Reescritura narrativa con CoT y modo compresión | Qwen3.5 base | Hugging Face, FP8 W8A8, need vLLM >= 0.28 |
| rewrite2-4b-gguf (beileng) | 4 B aprox. | no disponible | Reescritura narrativa sin CoT; requiere trocear | no disponible | Hugging Face, GGUF, descarga indicada en la model card |
| Qwen3.5-4B (base) | ~4 B | hasta 128K según configuración, no verificada aquí | LLM generalista multilingüe | Qwen3.5 | Ampliamente disponible |

La comparativa con modelos genéricos (LLaMA, Mistral) no se ha incluido porque la información disponible no ofrece datos comparables y el propósito es una tarea muy especializada en chino donde no hay alternativas directas documentadas.

## Limitaciones y advertencias

- Es una versión experimental ("exp") de un lote previo a rewrite3 estable; el autor recomienda explícitamente usar la versión estable cuando esté disponible.
- La tarea del modelo impone salida más corta que la entrada (ratio 0,4-1,0, mediana 0,7). Si se necesita preservar la longitud original, esta versión no lo hace.
- El CoT consume entre 3.000 y 4.000 tokens por consulta; `max_tokens` bajo deja la respuesta sin texto reescrito.
- Las puntuaciones de jevnovel son opcionales pero afectan la calidad: sin puntuación (todo 【NA】) el modelo es más conservador y su reescritura pierde agresividad.
- Dominio muy especializado en narrativa web en chino; su comportamiento fuera de ese dominio no está documentado.
- Licencia: la model card indica que sigue la licencia del modelo base Qwen3.5, sin aclarar los términos concretos (comercial o no) en la información disponible. Se recomienda verificar la licencia de Qwen3.5 antes de uso comercial.
- El backend bei-leng/rewrite requiere una instrucción de sistema específica por versión del modelo; usar la incorrecta degrada la salida.
- Riesgo de alucinación en el cuerpo reescrito no documentado, pero inherente a modelos LLM de 4 B; el autor no ofrece garantías de fidelidad semántica.
- Solo tiene 56 descargas y 0 likes en el momento de la consulta; comunidad y soporte son muy reducidos.
- No se documenta ni tool calling ni función de agente, por lo que no debe asumirse su uso en pipelines conversacionales o de agentes sin verificar.

## Enlaces

- Modelo: https://huggingface.co/beileng/rewrite3-4b-exp-fp8
- Backend de código abierto: https://github.com/bei-leng/rewrite
- Modelo puntuador jevnovel 0.8B (recomendado para generar las puntuaciones): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Generación anterior: https://huggingface.co/beileng/rewrite2-4b-gguf
- Modelo base: Qwen3.5-4B (no se incluye enlace directo en la model card)
