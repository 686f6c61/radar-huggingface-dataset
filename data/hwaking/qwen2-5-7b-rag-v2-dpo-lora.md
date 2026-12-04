# hwaking/qwen2.5-7b-rag-v2-dpo-lora

## Resumen

`hwaking/qwen2.5-7b-rag-v2-dpo-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Lo desarrolla el usuario hwaking y su propósito declarado es el ajuste fino orientado a generación aumentada por recuperación (RAG) mediante DPO (Direct Preference Optimization), empleando el dataset interno `gtht_rag_dpo_v2`. El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que requiere cargar el modelo base de 7 mil millones de parámetros para su uso.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7,6 mil millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN según la documentación del modelo base). El ajuste DPO busca alinear las respuestas hacia formatos más fieles al contexto recuperado, reduciendo respuestas no fundamentadas en escenarios RAG.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental con muy poca tracción (6 descargas, 0 likes), documentación incompleta ("More information needed" en todas las secciones sustantivas de la model card) y sin resultados de evaluación publicados. Resulta útil como referencia para quien quiera reproducir un pipeline de DPO con Llama-Factory sobre Qwen2.5, pero no como artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only densa (Qwen2.5) con adaptador LoRA (PEFT) |
| Parámetros totales | 7,6 mil millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA de tamaño no disponible |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; extensible a 131.072 con YaRN (según Qwen2.5) |
| Tipos de cuantización | No disponible en el repo del adaptador; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes (4/8 bits) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 soporta 29 idiomas, incluidos español, inglés, chino, francés, alemán, etc.) |
| Licencia | "other" (licencia del adaptador no especificada); el modelo base Qwen2.5-7B-Instruct usa Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), compatible con transformers y PEFT 0.18.1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención de múltiples cabezas con RoPE, normalización RMSNorm y activación SwiGLU. El entrenamiento se realizó con Llama-Factory y PEFT 0.18.1, empleando DPO sobre el dataset `gtht_rag_dpo_v2` (no publicado). Los hiperparámetros declarados son: learning rate 3e-6, batch total 8 (batch 1 × acumulación 8), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10 %, una sola época y semilla 42. No se especifica el número de pasos, el tamaño del dataset ni la composición de los pares de preferencia.

La innovación técnica es modesta: se trata de un ajuste DPO estándar con LoRA de bajo rango, orientado a preferir respuestas fundamentadas en contexto recuperado frente a respuestas alucinadas o genéricas. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o modos de razonamiento extendido. El adaptador no modifica la arquitectura del modelo base; solo ajusta un subconjunto de pesos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y respuesta fundamentada en contexto recuperado (RAG), objetivo declarado del ajuste DPO.
- Generación de código y matemáticas a nivel del modelo base (no reforzado específicamente por este adaptador).
- Soporte de tool calling / function calling heredado de Qwen2.5-Instruct (formato Qwen-Agent).
- Capacidad de agentes y razonamiento multi-paso, limitada por el tamaño del modelo base.
- Multilingüismo heredado del modelo base (29 idiomas según Qwen), aunque el adaptador puede haber desplazado la distribución hacia el idioma del dataset DPO (no documentado).
- No incluye visión, audio ni modo thinking explícito (Qwen2.5-7B-Instruct no es un modelo QwQ/Qwen3 con thinking nativo).

## Casos de uso

- Asistentes RAG sobre documentación interna: el adaptador se ha entrenado con preferencias hacia respuestas ancladas al contexto, lo que puede reducir respuestas inventadas cuando se le pasa un contexto recuperado en el prompt.
- Atención al cliente con base de conocimiento: combinado con un retriever (p. ej. FAISS, pgvector) y el contexto de 32k tokens, permite conversaciones multi-turno con pasajes largos de FAQ o manuales.
- Generación de respuestas citadas en buscadores corporativos: el ajuste DPO puede favorecer la inclusión de referencias al pasaje fuente frente a respuestas libres.
- Evaluación de pipelines RAG: sirve como baseline ajustado para comparar con el modelo base sin DPO y medir la mejora en fidelidad al contexto.
- Prototipado de asistentes sobre normativa o contratos: con contexto largo y preferencia por respuestas extractivas, útil en dominios donde la alucinación es costosa.
- Fine-tuning incremental: al ser un adaptador LoRA pequeño (0,2 GB), se puede fusionar con el base, servir con vLLM o continuar el entrenamiento con nuevos pares de preferencia.

## Benchmarks y rendimiento

El model-index del autor declara el nombre `gtht-rag-grounded-dpo-lora` con la lista `results` vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base en fp16/bf16: aproximadamente 15-16 GB (7,6B × 2 bytes) más overhead de KV cache; el adaptador LoRA añade un coste marginal (<1 GB).
- VRAM en cuantización 8 bits (bitsandbytes): ~8-9 GB; en 4 bits (GPTQ/AWQ/bnb): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio concurrente; RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto de hasta ~8-16k tokens; en RTX 4060 Ti 16 GB o RTX 4070 Ti Super solo con cuantización 4/8 bits.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (con `--enable-lora`), TGI, llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF, SGLang.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Como referencia orientativa del base Qwen2.5-7B en A100 con vLLM se suele observar throughput de cientos a pocos miles de tokens/s en batch, pero no hay medición publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hwaking/qwen2.5-7b-rag-v2-dpo-lora | 7,6B (LoRA) | 32k (base) | DPO sobre dataset privado | "other" (adaptador) | HF, 6 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32k (131k con YaRN) | SFT + RLHF de Qwen | Apache 2.0 | HF, ampliamente usado |
| Qwen/Qwen2.5-7B (base) | 7,6B | 32k | Preentrenamiento | Apache 2.0 | HF |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32k | SFT | Apache 2.0 | HF |

No hay datos de rendimiento comparativo publicados para este adaptador; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Documentación incompleta: la model card deja sin especificar usos previstos, limitaciones, datos de entrenamiento y evaluación.
- Dataset DPO (`gtht_rag_dpo_v2`) no publicado: imposible auditar sesgos, composición idiomática o calidad de los pares de preferencia.
- Licencia "other" sin texto: no queda claro si se permite uso comercial del adaptador; el modelo base es Apache 2.0, pero el adaptador puede imponer restricciones adicionales.
- Riesgo de alucinación: aunque el DPO busca reducirla, no hay evaluación que lo confirme; el modelo base sigue siendo propenso a inventar cuando el contexto es ambiguo.
- Idiomas no declarados: el adaptador puede haber sobreajustado al idioma del dataset (probablemente chino o inglés); el rendimiento en español no está verificado.
- Tracción mínima (6 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de uso en producción ni reportes de la comunidad.
- Sin benchmarks: no se puede afirmar mejora frente al base Qwen2.5-7B-Instruct en tareas RAG.
- Requiere cargar el modelo base completo: no es un modelo autónomo; el despliegue implica gestionar base + adaptador o fusionarlos.

## Enlaces

- Hugging Face: https://huggingface.co/hwaking/qwen2.5-7b-rag-v2-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Llama-Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
- Paper de DPO: https://arxiv.org/abs/2305.18290
