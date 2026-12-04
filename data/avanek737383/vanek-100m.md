# avanek737383/VanEk-100M

## Resumen

VanEk-100M es un modelo de lenguaje transformer tipo decoder, con arquitectura GPT (estilo nanoGPT), de aproximadamente 110 millones de parámetros, entrenado desde cero por Andrew Van Ek sobre el conjunto de datos TinyStories. No parte de pesos preentrenados: el modelo aprende vocabulario, gramática y estructura narrativa exclusivamente a partir de historias cortas sintéticas generadas con GPT-3.5/GPT-4, a lo largo de 200 millones de tokens de entrenamiento. El objetivo declarado del autor es validar de extremo a extremo la tubería completa de entrenamiento (preparación de datos, tokenizador, entrenamiento, evaluación y publicación) antes de abordar un modelo mayor de 1.500 millones de parámetros.

El modelo tiene 12 capas, 12 cabezas de atención y una anchura de 768, con una longitud de contexto de 512 tokens y un vocabulario de 16.000 tokens BPE a nivel de byte entrenado sobre el propio corpus. Se distribuye en varios formatos: un checkpoint de PyTorch completo, un export en formato Hugging Face (`safetensors` en fp32, cargable como `GPT2LMHeadModel`) y una cuantización GGUF Q8_0 de unos 113 MB para llama.cpp y LM Studio.

Su relevancia es fundamentalmente educativa y de reproducibilidad: demuestra que es posible entrenar un modelo de lenguaje coherente en un corpus estrecho con una única GPU de portátil (RTX A2000 de 4 GB) en poco más de cuatro horas. No es un modelo de propósito general: no responde preguntas ni mantiene conversación, sino que completa historias dentro del estilo TinyStories.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo GPT (estilo nanoGPT, atención SDPA) |
| Parámetros totales | 110.025.216 (~110M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | GGUF Q8_0 (~113 MB); fp32 y bf16 en PyTorch |
| Idiomas soportados | no disponible (entrenado únicamente en inglés de TinyStories) |
| Licencia | no disponible (el autor indica "research and experimentation" sin licencia formal) |
| Formato de pesos | `safetensors` (fp32), checkpoint PyTorch (`ckpt_latest.pt`), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder autoregresiva al estilo GPT, con 12 capas, 12 cabezas de atención, dimensión de embedding de 768 y atención implementada mediante SDPA (scaled dot-product attention). El tokenizador es un BPE a nivel de byte de 16.000 tokens entrenado específicamente sobre TinyStories, lo que reduce el tamaño del vocabulario y lo ajusta al dominio. El `lm_head` está destado (untied) respecto a los embeddings en la conversión a GGUF.

El entrenamiento se realizó en PyTorch 2.14.1+cu126 con autocast en bf16, optimizador AdamW, batch de 8 × 512 tokens, learning rate de 6e-4 con decaimiento coseno hasta 6e-5, durante 48.829 pasos (200 millones de tokens). El corpus es TinyStoriesV2-GPT4, del que se prepararon 230,09 millones de tokens y se entrenaron 200 millones. Todo el entrenamiento se ejecutó en una única GPU NVIDIA RTX A2000 de 4 GB de VRAM en 4 horas y 5 minutos, con un throughput sostenido de ~14.170 tokens/segundo y un pico de VRAM de 3,659 GB. No se menciona uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto narrativo corto en inglés, en el estilo de TinyStories (historias infantiles simples y gramaticales).
- Completado de historias a partir de un prompt inicial (por ejemplo, "Once upon a time").
- Generación con muestreo por temperatura y top-k (el código de referencia usa temperatura 0,8 y top_k 40).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No responde preguntas ni mantiene conversaciones multi-turno.
- Capacidad multilingüe: no disponible; el corpus es exclusivamente en inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: sirve como ejemplo reproducible y de bajo coste de una tubería completa de entrenamiento desde cero, con checkpoint, tokenizador, configuración y curvas de pérdida incluidos.
- Experimentación con tokenizadores: el `tokenizer.json` de 16.000 tokens BPE permite estudiar el efecto del vocabulario en un dominio estrecho y compararlo con tokenizadores de propósito general.
- Pruebas de cuantización e inferencia en llama.cpp: el GGUF Q8_0 permite validar flujos de conversión y comparar la salida codiciosa frente al checkpoint original, con diferencias documentadas de un solo token en algunos prompts.
- Generación de texto sintético para pruebas de pipelines: produce historias cortas y gramaticales útiles como datos de relleno en tests de sistemas de procesamiento de texto, sin depender de APIs externas.
- Benchmark de hardware de bajo consumo: con ~113 MB en Q8_0 y ~440 MB en fp32, es adecuado para medir latencia y throughput en CPU, GPUs integradas o portátiles modestas.
- Educación en evaluación de modelos: permite ilustrar la diferencia entre pérdida de entrenamiento y validación (1,2824 frente a 1,2871) y el comportamiento de un modelo de dominio estrecho frente a uno de propósito general.
- Prototipado de interfaces de generación de cuentos: puede integrarse en demos o juguetes educativos que completen historias infantiles, siempre dentro del estilo TinyStories.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida final de entrenamiento | 1,2824 |
| Pérdida final de validación | 1,2871 (conjunto de validación TinyStories, 5,39M tokens) |
| Pérdida de validación inicial (2M tokens) | 3,2364 |
| Throughput sostenido | ~14.170 tokens/segundo |
| VRAM pico durante entrenamiento | 3,659 GB |
| Tiempo total de entrenamiento | 4 h 05 min |

## Requisitos de hardware

- VRAM estimada para inferencia: ~440 MB en fp32, ~220 MB en bf16, ~113 MB en GGUF Q8_0.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX A2000 de 4 GB. Funciona también en CPU (más lento).
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, GTX 1650, etc.) e incluso en GPUs integradas para la versión cuantizada.
- Opciones de despliegue: llama.cpp / `llama-server` (GGUF Q8_0), LM Studio, PyTorch con el script `vanek-train.py` como cargador de referencia, o `transformers` cargando el export como `GPT2LMHeadModel`.
- Latencia y throughput de inferencia: no disponibles; solo se documenta el throughput de entrenamiento (~14.170 tokens/segundo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con otros modelos. A nivel cualitativo, los modelos comparables serían otros modelos pequeños entrenados sobre TinyStories (por ejemplo, variantes de nanoGPT o GPT-2 pequeños ajustados al corpus), pero no se han proporcionado sus métricas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VanEk-100M | ~110M | 512 | no disponible | Hugging Face (safetensors, GGUF) |
| Alternativas TinyStories | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo genera historias al estilo TinyStories; no responde preguntas, no conversa y no sigue instrucciones.
- Riesgo de alucinación y de incoherencia fuera del estilo aprendido; el propio autor advierte que la salida "se mantiene dentro de ese mundo".
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado únicamente en inglés; no hay evidencia de capacidad multilingüe.
- Licencia no especificada formalmente: el autor indica que los pesos se publican "for research and experimentation", lo que genera incertidumbre para uso comercial.
- El corpus de entrenamiento es sintético (generado con GPT-3.5/GPT-4) y puede heredar sesgos y patrones del modelo generador; además, el modelo puede reproducir estereotipos presentes en TinyStories.
- No apto para producción en tareas de propósito general, atención al cliente, código o razonamiento.
- La cuantización Q8_0 introduce pequeñas diferencias en la decodificación codiciosa (cambios de argmax en tokens aislados) respecto al checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avanek737383/VanEk-100M
- Página del proyecto del autor (VanEk-1.5B): https://andrewtvanekportfolio.online/projects.html#vanek-1-5b-title
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
