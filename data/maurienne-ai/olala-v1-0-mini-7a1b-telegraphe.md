# maurienne-ai/Olala-v1.0-mini-7A1B-Telegraphe

## Resumen

Télégraphe es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por maurienne-ai, diseñado para acelerar la inferencia de los modelos objetivo de la familia Olala, concretamente Opinel N°8 y Opinel N°4. No es un modelo de propósito general: su función es proponer varios tokens candidatos en un único paso paralelo (3 por defecto) que el modelo objetivo verifica en una sola pasada forward, aceptando únicamente aquellos con los que está de acuerdo. De este modo, la distribución de salida es la del modelo objetivo y el borrador solo altera la velocidad, no la calidad.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y soporte para vLLM (requiere un fork específico del autor, rama `opinel`). Está etiquetado para inglés y francés, aunque su uso está intrínsecamente ligado al par objetivo-borrador dentro del ecosistema Olala.

Con 455 millones de parámetros reales en safetensors y un repositorio de 0,9 GB, Télégraphe es relevante ahora porque la decodificación especulativa se ha consolidado como una de las técnicas más eficaces para reducir la latencia en serving interactivo, y este borrador reporta aceleraciones de hasta ×1,58 en decodificación greedy de un solo stream en una RTX 5090, con mejoras notables también en concurrencia mixta (×2,57 a 128 streams con prompts reales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador de decodificación especulativa; derivado de la familia Qwen3 según tags) |
| Parametros totales | 455.101.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del borrador más allá de su rol: es un modelo de decodificación especulativa que propone K tokens (3 por defecto, 5 en la configuración de récord de velocidad) en un paso paralelo, y el modelo objetivo (Opinel N°8 o N°4) los verifica en una sola pasada forward. Los tags del repositorio mencionan `qwen3`, lo que sugiere que la familia Olala se construye sobre esa base, pero no se especifica la arquitectura concreta del borrador. Tampoco se publican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El autor menciona en la model card una sección "How it was made" que no se incluye en la información proporcionada, por lo que los detalles del proceso de destilación o entrenamiento del borrador no están disponibles. La innovación técnica principal es el propio mecanismo de decodificación especulativa: el borrador no altera la distribución de salida del objetivo, solo la velocidad, y el autor reporta que la calidad en GSM8K y en tasas de rechazo se mantiene "sin cambios dentro del ruido".

## Capacidades

- Generación de tokens candidatos para decodificación especulativa: propone K tokens (3 por defecto) que el modelo objetivo verifica en un solo paso.
- Aceleración de inferencia en decodificación greedy y con sampling (temperatura 0,8, top-p 0,9, top-k 40 en la configuración recomendada).
- Soporte de decodificación especulativa dinámica (dynamic K) en GPUs Volta (V100).
- Funcionamiento en inglés y francés, con resultados reportados también en prompts multilingües y de código.
- Integración con vLLM mediante el fork del autor (rama `opinel`).
- No es un modelo de chat autónomo: no se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Serving interactivo de baja concurrencia: con un solo stream en una RTX 5090, Télégraphe eleva la decodificación greedy de Opinel N°8 de 481 a 728 tok/s (×1,51) y con sampling de 458 a 586 tok/s (×1,28), lo que reduce la latencia percibida en asistentes conversacionales.
- Récord de velocidad en un solo stream: con K=5 y decodificación greedy, alcanza 1.261 tok/s en respuestas matemáticas (frente a 580 sin borrador), útil para aplicaciones que priorizan el tiempo hasta la respuesta completa.
- Tráfico mixto con prompts largos y concurrencia alta: a 128 streams con prompts reales mixtos, reporta 3.729 tok/s frente a 1.450 sin borrador (×2,57), adecuado para servidores con cargas heterogéneas.
- Cargas de código y RAG: en SPEED-Bench, la categoría Coding pasa de 553 a 919 tok/s (×1,66) en greedy y RAG de 541 a 887 (×1,64), lo que lo hace útil en pipelines de generación de código y recuperación aumentada.
- Despliegue en GPUs de gama consumer: en RTX 3080 reporta al menos ×1,03 de mejora en todas las concurrencias, y en V100 (SM70) con K dinámico, lo que permite acelerar serving en hardware más antiguo.
- Evaluación de latencia en producción: al mantener la distribución del objetivo, puede integrarse en despliegues existentes de Opinel N°8/N°4 sin recalibrar la calidad de salida, solo cambiando la configuración del servidor vLLM.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento (throughput y latencia), no de calidad de tarea. Se resumen a continuación los principales, con Opinel N°8 como objetivo en una RTX 5090 (32 GB, SM120), K=3 salvo indicación.

| Escenario | Sin Télégraphe | Con Télégraphe | Mejora |
|---|---|---|---|
| 1 stream, sampling | 458 tok/s | 586 tok/s | ×1,28 |
| 1 stream, greedy | 481 tok/s | 728 tok/s | ×1,51 |
| Récord 1 stream, greedy, K=5 (math) | 580 tok/s | 1.261 tok/s | — |
| 8 streams, sampling, prompts cortos | 2.043 tok/s | 2.179 tok/s | ×1,07 |
| 128 streams, sampling, prompts mixtos reales | 1.450 tok/s | 3.729 tok/s | ×2,57 |
| 128 streams, sampling, prompts cortos uniformes | 5.544 tok/s | 5.265 tok/s | ×0,95 |

SPEED-Bench v1.1 (RTX 5090, un stream, respuestas naturales, K=3), media de 8 categorías cualitativas: greedy 552 → 874 tok/s (×1,58); sampling 523 → 733 tok/s (×1,40). Por categoría en greedy: Coding ×1,66, Multilingual ×1,70, Q&A ×1,62, RAG ×1,64, Reasoning ×1,67, Role-play ×1,49, Summarization ×1,45, Writing ×1,43.

En el split de throughput de SPEED-Bench con prompts de 1k tokens y 1.024 tokens generados, la mejora es ×1,59 a 1 stream (greedy) y decrece hasta ×0,93 a 128 streams; con sampling, a partir de 16 streams el borrador rinde por debajo del servidor plano (×0,95 a 16, ×0,79 a 128). Con prompts de 32k tokens el prefill domina (×0,89–1,10). No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) más allá de la afirmación de que GSM8K y las tasas de rechazo se mantienen sin cambios dentro del ruido.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB en safetensors; el borrador añade una huella pequeña frente al modelo objetivo, pero la VRAM total depende de Opinel N°8/N°4 y de la caché KV. En RTX 5090, la caché KV aloja 32,8 solicitudes de 32k tokens sin borrador y 26,2 con Télégraphe.
- GPUs validadas: RTX 5090 (32 GB, SM120), RTX 3080 (20 GB, SM86), V100 SXM2 32 GB (SM70, con K dinámico).
- Cabe en GPU consumer: sí, el borrador en sí es pequeño; el requisito real lo impone el modelo objetivo. En RTX 3080 el autor reporta al menos ×1,03 de mejora en todas las concurrencias.
- Opciones de despliegue: vLLM con el fork del autor (rama `opinel`, commits c40d051a97 en RTX 5090 y c67c6fd8b7 en RTX 3080/V100). No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el punto óptimo es baja concurrencia (1–8 streams) y tráfico mixto o de prompts largos. Para lotes de peticiones cortas, el servidor plano iguala o supera al especulativo a partir de ~16 streams en RTX 5090 (y ~2–4 en V100).

## Comparativa con modelos similares

No se dispone de información sobre otros modelos borradores de decodificación especulativa comparables en la documentación proporcionada. La model card compara únicamente el par Opinel N°8 con y sin Télégraphe, y menciona a Opinel N°4 como objetivo alternativo (1.319 tok/s en el récord con K=5). No se aportan datos de borradores de otros autores ni de técnicas alternativas como EAGLE o Medusa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Télégraphe (este) | 455 M | no disponible | Apache 2.0 | Hugging Face, vLLM fork |
| Opinel N°8 (objetivo) | no disponible | no disponible | no disponible | Hugging Face |
| Opinel N°4 (objetivo) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como borrador junto a Opinel N°8 o N°4; no genera respuestas válidas por sí mismo.
- Dependencia de un fork de vLLM: requiere la rama `opinel` del autor, lo que complica el mantenimiento y la actualización a versiones upstream.
- Rendimiento degradado en lotes de peticiones cortas: a partir de ~16 streams en RTX 5090 (y ~2–4 en V100) el servidor plano es igual o más rápido; con sampling a 128 streams cae a ×0,79.
- Con prompts de 32k tokens el prefill domina y la mejora desaparece (×0,89–1,10).
- Idiomas limitados a inglés y francés según los metadatos; no se documenta soporte de español.
- No se publican detalles de sesgos, alucinación ni composición del dataset de entrenamiento; la calidad de salida hereda la del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el fork de vLLM y los modelos objetivo pueden tener condiciones propias que deben verificarse.
- Los benchmarks provienen de una sola ronda por punto y el autor advierte de unos pocos por ciento de ruido; los resultados pueden no reproducirse en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Telegraphe
- Modelo base: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N8
- Modelo objetivo alternativo: https://huggingface.co/maurienne-ai/Olala-v1.0-mini-7A1B-Opinel-N4
- Paper SPEED-Bench: https://arxiv.org/abs/2604.09557
- Dataset SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
