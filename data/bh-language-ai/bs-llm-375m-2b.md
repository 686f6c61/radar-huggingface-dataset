# BH-Language-AI/bs-llm-375m-2b

## Resumen

bs-llm-375m-2b es un modelo de lenguaje de tipo base (no instruido) desarrollado por BH-Language-AI, entrenado desde cero sobre 2.000 millones de tokens de texto en bosnio e inglés. A pesar del nombre comercial "375m", el recuento real de parámetros almacenados en safetensors es de 442.549.248, de los cuales 375,4 millones corresponden a parámetros no de embedding (308,3M no-embedding según la model card). Se trata de un transformer denso de 24 capas con d_model 1024, 16 cabezas de atención, dimensión de feed-forward de 2816, RMSNorm, RoPE, SwiGLU y embeddings atados, con una longitud de secuencia de 1024 tokens.

El modelo resuelve un problema concreto: la ausencia de modelos base abiertos para bosnio entrenados de forma reproducible y con artefactos verificables. No es un modelo conversacional ni sigue instrucciones; su propósito declarado es servir como base para fine-tuning (SFT para tool calling, clasificación, normalización de ijekavica) y como demostración de un pipeline de entrenamiento completo. La model card es explícitamente honesta sobre el estado del modelo: el texto generado aún no es fluido.

Es relevante ahora porque documenta con transparencia un entrenamiento de bajo presupuesto (29 % del presupuesto Chinchilla) sobre hardware AMD (8x MI250X en LUMI-G), publicando métricas crudas (val_bpb 0,9505, perplexity ~22) y los scripts de entrenamiento y carga. Su licencia Apache-2.0 facilita la reutilización comercial como punto de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (24 capas, d_model 1024, 16 cabezas, d_ff 2816, RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 442.549.248 (375,4M según model card; 308,3M no-embedding) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | bosnio (bs) e inglés (en); 85 % bosnio / 15 % inglés en el corpus |
| Licencia | Apache-2.0 (pesos); datos fineweb-2 y fineweb-edu bajo ODC-By 1.0 |
| Formato de pesos | safetensors (model.safetensors); tokenizer en formato HuggingFace tokenizers (bsen-65k.json) y bsen-65k.model |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 24 capas con d_model 1024, 16 cabezas de atención, dimensión de feed-forward 2816, normalización RMSNorm, embeddings rotatorios (RoPE), activación SwiGLU y embeddings de entrada/salida atados. El tokenizer es un BPE byte-level de 65.536 tokens entrenado sobre bosnio e inglés, con una fertilidad medida de 1,4533 tokens por palabra en bosnio y 1,3610 en inglés sobre 500 frases held-out por idioma. La elección del vocabulario de 65k (frente a 96k, que daría un 4 % mejor de fertilidad) responde a la posibilidad de usar shards en uint16 durante el entrenamiento, reduciendo a la mitad el I/O.

El entrenamiento se realizó desde cero sobre 2.000 millones de tokens (una época) compuestos por fineweb-2 bos_Latn (11,56B tokens disponibles) y fineweb-edu (2,04B tokens disponibles), ejecutado en LUMI-G sobre 8 GPUs AMD MI250X. No se aplicó RLHF, DPO ni SFT en este checkpoint. La métrica principal publicada es val_bpb (bits por byte), que es comparable entre tokenizers distintos: 0,9505 sin corregir y 0,9245 corregido por el bytes_per_token de validación (4,8216 frente a 4,6898). Esto equivale a una perplexity de validación de aproximadamente 22 (3,09 nats). No hay innovaciones de decodificación especulativa ni atención lineal; el interés técnico está en la reproducibilidad del pipeline (train.py, load_model.py, metrics.json, train_log.csv incluidos) y en el uso de hardware AMD.

## Capacidades

- Predicción del siguiente token en bosnio e inglés; es un modelo base, no instruido.
- Generación de texto libre (con fluidez limitada, según admite la model card).
- Punto de partida para fine-tuning supervisado (SFT): la model card reporta que un SFT separado sobre 29.300 ejemplos alcanza un 90 % de tool-calls correctos, pero ese checkpoint no está incluido en este repositorio.
- Base para clasificación de texto, normalización de ijekavica y otras tareas de NLP en bosnio.
- Capacidades multilingües limitadas a bs y en, con claro predominio del bosnio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma nativa en este checkpoint.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Fine-tuning para clasificación de texto en bosnio: el modelo sirve como encoder/decoder base para tareas de etiquetado (sentimiento, tópicos, moderación) tras añadir una cabeza de clasificación y entrenar con datos etiquetados, aprovechando su tokenizer específico para bosnio.
- Normalización y estandarización de ijekavica: la model card cita explícitamente este uso; se puede afinar el modelo para reescribir variantes dialectales a una forma estándar, una tarea útil en corpus periodísticos y editoriales bosnios.
- Investigación sobre entrenamiento de bajo presupuesto: el repositorio incluye train.py, metrics.json y train_log.csv, lo que permite reproducir y estudiar el efecto del número de tokens sobre bpb en modelos pequeños, así como validar pipelines sobre hardware AMD (MI250X).
- Base para SFT de tool calling en bosnio: partiendo de este checkpoint se puede entrenar un modelo que emita llamadas a funciones, como demuestra el SFT separado del autor con 29.300 ejemplos y 90 % de acierto en tool-calls.
- Generación aumentada con recuperación (RAG) en dominios acotados: tras fine-tuning sobre un corpus específico (por ejemplo, documentación legal o administrativa bosnia), el modelo puede redactar respuestas extractivas dentro de su ventana de 1024 tokens.
- Educación e investigación lingüística: permite estudiar la fertilidad del tokenizer, el comportamiento de modelos pequeños en lenguas de bajos recursos y la calidad de generación en función del presupuesto de cómputo, con métricas bpb comparables entre tokenizers.
- Prototipado de asistentes de texto en bosnio con expectativas ajustadas: útil para validar interfaces y pipelines de inferencia antes de migrar a modelos mayores (el autor planea un modelo de 1,5B sobre 13,6B tokens).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_bpb (bits por byte) | 0,9505 |
| val_bpb corregido por bytes_per_token de validación | 0,9245 |
| Perplexity de validación (aprox.) | ~22 (3,09 nats) |
| Fertilidad del tokenizer, bosnio | 1,4533 tokens/palabra |
| Fertilidad del tokenizer, inglés | 1,3610 tokens/palabra |
| Tool-call accuracy (SFT separado, no incluido) | 90 % sobre 29.300 ejemplos |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que no existen benchmarks públicos de bosnio y que la única métrica es bpb.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,8 GB para los 442,5M parámetros; en fp16/bf16: ~0,9 GB; en cuantización de 8 bits: ~0,45 GB (estimación teórica, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; el modelo se ha ejecutado en CPU según la model card.
- Cabe en GPUs de consumo: sí, en cualquier RTX/GTX moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: no es compatible con AutoModel de HuggingFace de forma nativa; requiere cargar con train.py (clase Transformer y ModelConfig) y load_state_dict desde safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo menciona generación en CPU con greedy/top-k y temperatura 0,8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bs-llm-375m-2b | 442,5M (375,4M card) | 1024 | bs, en | Apache-2.0 | Base desde cero, 2B tokens, bpb 0,9505 |
| GPT-2 small | 124M | 1024 | en | MIT | Referencia clásica de modelo pequeño; no entrenado en bosnio |
| Pythia-410M | 410M | 2048 | en | Apache-2.0 | Base reproducible, solo inglés, mayor contexto |
| SmolLM-360M | 360M | 2048 | en (multilingüe limitado) | Apache-2.0 | Entrenado sobre muchos más tokens; no específico de bosnio |

La comparación es aproximada: no se dispone de benchmarks comunes entre estos modelos y bs-llm-375m-2b en la información proporcionada. La ventaja diferencial del modelo bosnio es su tokenizer específico y su transparencia de artefactos; su desventaja es el bajo presupuesto de entrenamiento (29 % de Chinchilla) y la ausencia de evaluación en tareas downstream.

## Limitaciones y advertencias

- Entrenado con una sola época sobre 2B tokens, lo que supone el 29 % del presupuesto Chinchilla (~7,5B) para su tamaño; por eso el bpb es 0,95 y no ~0,85.
- El texto generado no es fluido: la propia model card muestra un ejemplo con salida incoherente.
- No sigue instrucciones ni soporta tool calling en este checkpoint; el SFT existe pero está en un repositorio separado.
- Los datos provienen de web crawl (fineweb-2 y fineweb-edu), con ruido y posibles sesgos no auditados.
- El bosnio representa el 85 % del corpus; el rendimiento en inglés es secundario.
- No evaluado en benchmarks de bosnio (no existen públicos); la única métrica es bpb, que no mide calidad de generación.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- No es compatible con AutoModel de HuggingFace, lo que complica su integración en herramientas estándar (vLLM, TGI, Ollama).
- Licencia Apache-2.0 permite uso comercial de los pesos, pero los datos de entrenamiento están bajo ODC-By 1.0, que exige atribución.
- Riesgo alto de alucinación y de texto gramaticalmente incorrecto en producción; no recomendado como generador de texto sin fine-tuning previo.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bs-llm-375m-2b
- Repositorio de referencia del mismo autor: https://huggingface.co/BH-Language-AI/sspro-repro-baselines
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- LUMI-G (hardware de entrenamiento): https://www.lumi-supercomputer.eu/
- Paper de Chinchilla (referencia de presupuesto de entrenamiento): https://arxiv.org/abs/2203.15556
