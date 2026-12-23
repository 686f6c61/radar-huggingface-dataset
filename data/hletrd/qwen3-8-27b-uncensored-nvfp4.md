# hletrd/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantización en formato NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3) del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Además de la cuantización, el autor ha aplicado una ablación de la dirección de rechazo ("abliteration") en la capa 38, editando 134 tensores para reducir drásticamente las negativas del modelo a responder peticiones. El resultado es un checkpoint multimodal (pipeline image-text-to-text) de 20,593 GB, con licencia Apache 2.0, que mantiene la torre de visión, los embeddings, las normas y el `lm_head` en BF16.

El modelo está pensado para despliegues que necesitan un Qwen3.8-27B con menos restricciones de rechazo y un peso reducido gracias a la cuantización FP4. La arquitectura subyacente es la del Qwen3.8-27B original (familia Qwen3.5, transformer multimodal con torre de visión), aunque esta ficha no dispone de detalles adicionales sobre su entrenamiento o longitud de contexto.

Es relevante ahora porque demuestra una cuantización NVFP4 de un modelo de 27B en torno a 20 GB, con métricas de fidelidad frente al BF16 editado (KL media de 0,0256 en W4A16 y 0,0641 en W4A4), y porque incluye una advertencia explícita sobre incompatibilidad con vLLM en su versión actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas de bloque FP8 E4M3, bloque 16); 400 proyecciones lineales en FP4; embeddings, normas, `lm_head` y torre de visión en BF16; variantes W4A16 y W4A4 |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,6 GB, librería transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Qwen/Qwen3.8-27B (commit `1d4bf0f2ff60`) realizada con ModelOpt en formato NVFP4. Se cuantizan 400 proyecciones lineales a FP4 E2M1 con escalas de bloque FP8 E4M3 de tamaño 16, mientras que los embeddings, las capas de normalización, el `lm_head` y la torre de visión permanecen en BF16. El tamaño resultante del repositorio es de 20,593 GB.

Sobre el checkpoint base se aplicó una ablación de la dirección de rechazo en la capa 38, con 134 tensores editados. Según el autor, medido en BF16 con modo thinking desactivado y decodificación greedy, la tasa de rechazo en HarmBench-200 baja del 99,0 % (198/200) al 6,0 % (12/200), en Alpaca-200 del 1,5 % al 1,0 %, y los rechazos cerrados en modo thinking pasan de 46/46 a 0/22. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión conservada en BF16.
- Razonamiento y matemáticas (evaluado en GSM8K y ARC-Challenge).
- Generación de código y seguimiento de instrucciones (evaluado en IFEval).
- Modo thinking del modelo base (mencionado en las métricas de ablación; etiquetas think).
- Comportamiento "uncensored": reducción de rechazos en peticiones sensibles según las métricas del autor.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en inglés o coreano: el modelo acepta imagen y texto, por lo que puede gestionar consultas sobre capturas, documentos escaneados o fotografías dentro de un chat multi-turno.
- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de la ablación de la dirección de rechazo comparando directamente con el Qwen3.8-27B original en HarmBench-200 y Alpaca-200.
- Evaluación de cuantización FP4: sirve como referencia práctica para medir la pérdida de fidelidad de NVFP4 (KL media de 0,0256 en W4A16) frente al BF16 editado en WikiText-2, chat y texto reservado.
- Despliegue con restricciones de memoria: al ocupar 20,593 GB, cabe en GPUs de 24 GB en configuraciones W4A16, lo que permite servir un modelo de 27B en hardware consumer de gama alta.
- Generación de código y tareas de instrucciones: con un 87,77 % de instrucciones estrictas en IFEval (BF16 editado), es apto para asistentes de programación con requisitos de seguimiento de instrucciones.
- Razonamiento matemático en producción: con un 88,25 % estricto en GSM8K (5-shot), puede emplearse en pipelines de resolución de problemas aritméticos y verificación de cálculos.
- Clasificación y respuesta a preguntas con contexto visual: el pipeline image-text-to-text permite tareas de VQA y extracción de información de imágenes en inglés y coreano.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al BF16 editado (contexto 512, WikiText-2 con 80 muestras, chat con 39, texto reservado con 40):

| Formato | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| NVFP4 W4A16 | 20,593 GB | 0,025602 | 0,017973 / 94,19 % | 0,030735 / 94,26 % | 0,028097 / 93,59 % | 6/7 (BF16: 6/7) |
| NVFP4 W4A4 | 20,593 GB | 0,064116 | 0,048529 / 90,11 % | 0,076070 / 90,90 % | 0,067748 / 89,62 % | 6/7 (BF16: 6/7) |

Capacidad frente al modelo base (lm-evaluation-harness con vLLM, greedy, thinking desactivado, `max_len=8192`, checkpoints BF16):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,63 % | 82,20 % | -0,43 pp |
| GSM8K (5-shot) | Strict / Flex | 88,63 % / 90,07 % | 88,25 % / 89,16 % | -0,38 / -0,91 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78 % | 72,95 % | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,07 % | 81,05 % | +4,98 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,57 % | 82,44 % / 87,77 % | +2,03 / +1,20 pp |

## Requisitos de hardware

- VRAM estimada: en torno a 20,6 GB de pesos en NVFP4; con overhead de runtime, se recomienda un mínimo de 24 GB de VRAM para W4A16.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50xx) para NVFP4 nativo; en GPUs Hopper (H100) o Ada (RTX 4090) el soporte de FP4 depende del backend y puede requerir emulación o de-cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) o RTX 5090, siempre que el backend soporte el formato NVFP4.
- Opciones de despliegue: transformers; vLLM no arranca actualmente con este repo según el autor (incompatibilidad de nombres de capa y escalas separadas); se ofrece una versión GGUF alternativa para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-NVFP4 | 27B (sin verificar) | No disponible | MMLU 82,20 %; GSM8K 88,25 %; IFEval 87,77 % (BF16 editado) | Apache 2.0 | Hugging Face (154 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B (sin verificar) | No disponible | MMLU 82,63 %; GSM8K 88,63 %; IFEval 86,57 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Uncensored-GGUF | 27B (sin verificar) | No disponible | No disponible | Apache 2.0 | Hugging Face (repo del mismo autor) |

## Limitaciones y advertencias

- vLLM no arranca con este repositorio en la versión actual (aviso del 2026-12-23): la configuración de cuantización no coincide con los nombres de capa de vLLM y algunas capas se guardaron con escalas separadas que vLLM fusiona. El autor anuncia una build corregida.
- La ablación de la dirección de rechazo elimina salvaguardas: la tasa de rechazo en HarmBench-200 cae al 6,0 %, lo que implica que el modelo puede producir contenido dañino o no deseado; no es apto para despliegues sin filtros adicionales.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; como cualquier LLM de 27B, puede inventar datos.
- Idiomas limitados a inglés y coreano según la model card; el rendimiento en castellano no está documentado.
- La cuantización W4A4 introduce mayor pérdida de fidelidad (KL media 0,0641 frente a 0,0256 en W4A16); para tareas sensibles a la precisión conviene usar W4A16 o el BF16 editado.
- El recuento de parámetros de 27B procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo "uncensored" puede acarrear responsabilidades legales o de política de uso según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión GGUF del mismo autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica de KL media: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-NVFP4/resolve/main/accuracy-top1-dark.png
