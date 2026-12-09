# HoseaChern/nanoLM-55M

## Resumen

nanoLM-55M es un modelo de lenguaje causal (decoder-only) de 55.326.720 parámetros, entrenado desde cero por HoseaChern sobre un corpus chino. Se trata de un proyecto educativo de reproducción: el objetivo declarado no es proponer una arquitectura novedosa, sino verificar de extremo a extremo el pipeline de preentrenamiento bajo un presupuesto realista, concretamente una única GPU RTX 4060 Laptop con 8 GB de VRAM durante 15,04 horas.

El modelo emplea una arquitectura transformer tipo GPT con 12 capas, anchura 512, 8 cabezas de atención de dimensión 64, FFN SwiGLU con dimensión oculta 1408, normalización Pre-LN RMSNorm, RoPE con base 10000 y atención causal SDPA con QK-Norm. La ventana de contexto está fijada en 1024 tokens y el vocabulario es de 32.768 entradas con tokenizador SentencePiece BPE. Los pesos están atados (input embedding y proyección de salida comparten matriz).

La relevancia del modelo es fundamentalmente didáctica y de referencia: demuestra que es posible entrenar un LM chino funcional con 1.500 millones de tokens en hardware de consumo, con logs de experimentos y un informe técnico publicados. No está pensado para producción ni para tareas de razonamiento complejo, sino como caso de estudio reproducible y como base para experimentos de ajuste fino en clasificación de texto chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (Pre-LN, SwiGLU, RoPE) |
| Parámetros totales | 55.326.720 (embeddings atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | no disponible (pesos publicados en fp32; el autor recomienda bf16 para GPU) |
| Idiomas soportados | chino (zh); inglés incidental |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), configuración en config.yaml, tokenizador en tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 12 capas y anchura 512. Cada bloque usa atención causal implementada con SDPA (scaled dot-product attention) e incorpora QK-Norm, una técnica de estabilización que normaliza las proyecciones de query y key antes del producto escalar. La FFN es SwiGLU con dimensión oculta 1408. La normalización es Pre-LN RMSNorm y las posiciones se codifican con RoPE de base 10000. El vocabulario de 32.768 tokens se construye con SentencePiece BPE. Los embeddings de entrada y la proyección de salida están atados, de modo que solo se almacena `token_embedding.weight` y `lm_head.weight` se ignora al cargar con `strict=False`.

El entrenamiento utilizó el corpus tinybrain (split nano, disponible en ModelScope), con 986,7 millones de tokens de entrenamiento, y el modelo vio 1.500 millones de tokens en 15.274 pasos. El batch efectivo fue de 98.208 tokens por paso. Se usó AdamW con betas (0,9; 0,95) y weight decay 0,1, con un schedule WSD (warmup-stable-decay) de learning rate pico 1e-3, 300 pasos de warmup y un 20 % de decay. El entrenamiento se ejecutó en fp32 con bf16 durante el cómputo, sobre una RTX 4060 Laptop de 8 GB, con un throughput de 50,6 K tokens por segundo usando `torch.compile`. No se menciona RLHF, DPO ni ajuste por instrucciones en la información disponible.

## Capacidades

- Generación de texto causal en chino: completado de frases y continuación de prompts cortos.
- Fluidez local: produce texto gramatical a nivel de frase y párrafo breve.
- Clasificación de texto chino mediante ajuste fino completo: el autor reporta resultados en THUCNews (14 clases) y ChnSentiCorp.
- Ajuste fino supervisado: el repositorio incluye baselines de inicialización aleatoria, linear probe y LoRA.
- Inferencia con KV cache: el sampler incluido en el repositorio usa caché de claves y valores por defecto.
- Ejecución en CPU y GPU: los pesos pueden cargarse en CPU y moverse a CUDA convirtiendo a bf16.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) según la información disponible.
- Multilingüe limitado: el tokenizador y el corpus son chino-first; la calidad en inglés es incidental.

## Casos de uso

- Estudio y reproducción de pipelines de preentrenamiento: sirve como referencia completa (código, logs, informe) para quien quiera replicar un entrenamiento de LM desde cero en una GPU de 8 GB, con todas las decisiones documentadas (WSD, QK-Norm, SwiGLU, throughput con `torch.compile`).
- Clasificación de noticias chinas: ajuste fino completo sobre THUCNews con 14 clases, donde el autor reporta macro-F1 de 0,9381 ± 0,0009, adecuado para experimentos de transferencia en dominios periodísticos.
- Análisis de sentimiento en chino: ajuste fino sobre ChnSentiCorp con macro-F1 de 0,9150 ± 0,0071, útil como baseline ligero en tareas de polaridad.
- Base para experimentos de eficiencia: al ser un modelo pequeño con contexto de 1024 y pesos atados, permite probar técnicas de cuantización, destilación o poda con coste mínimo de cómputo.
- Generación de texto de relleno o prototipado: para demos locales de completado de texto en chino donde la fluidez a nivel de frase sea suficiente y no se requiera coherencia de largo alcance.
- Docencia de arquitecturas transformer: la implementación en el repositorio (configuración YAML, modelo GPT, sampler con KV cache) es un material didáctico directo para explicar atención causal, RoPE y QK-Norm.
- Benchmark de infraestructura doméstica: el throughput reportado (50,6 K tok/s en RTX 4060 Laptop) sirve como referencia para calibrar expectativas de entrenamiento en hardware de consumo.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validation loss | 2,9349 nats/token |
| Bits per token | 4,2342 |
| Entropía unigrama del corpus H1 | 11,8063 bit/token |
| THUCNews 14 clases, macro-F1 (fine-tune completo) | 0,9381 ± 0,0009 |
| ChnSentiCorp, macro-F1 (fine-tune completo) | 0,9150 ± 0,0071 |
| Throughput de entrenamiento | 50,6 K tok/s con `torch.compile` |
| Tiempo de entrenamiento | 15,04 h en RTX 4060 Laptop (8 GB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de clasificación son medias sobre tres semillas; el informe incluye baselines de inicialización aleatoria, linear probe y LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: con 55,3 M de parámetros, los pesos en fp32 ocupan aproximadamente 221 MB; en bf16, unos 111 MB. La KV cache para contexto 1024 con 12 capas, 8 cabezas y dimensión 64 es pequeña (del orden de decenas de MB en bf16), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor entrenó en una RTX 4060 Laptop de 8 GB. Para inferencia, una GTX 1650, RTX 3050 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: el repositorio oficial usa PyTorch con safetensors y un sampler propio con KV cache; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible. Al no publicarse pesos en GGUF, el despliegue con llama.cpp requeriría conversión manual.
- Latencia y throughput: no se reporta latencia de inferencia; solo el throughput de entrenamiento (50,6 K tok/s). Dado el tamaño, la generación en GPU consumer debería ser de milisegundos por token, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoLM-55M | 55,3 M | 1024 | zh | Apache-2.0 | Hugging Face + GitHub |
| GPT-2 small | 124 M | 1024 | en (principalmente) | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | en, zh | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 0,49 B | 32.768 | multilingüe | Apache-2.0 | Hugging Face |

La comparación es orientativa: nanoLM-55M es un proyecto educativo de 55 M de parámetros centrado en chino, mientras que las alternativas son modelos de producción de mayor tamaño y con contextos más amplios. No se dispone de benchmarks comunes que permitan una comparación directa de rendimiento; el autor no publica MMLU, HumanEval ni GSM8K. En tareas de clasificación china, los resultados reportados (macro-F1 0,9381 en THUCNews y 0,9150 en ChnSentiCorp) no son directamente comparables con los de los modelos anteriores sin ejecutar el mismo protocolo de ajuste fino.

## Limitaciones y advertencias

- Con 55 M de parámetros y 1,5 B tokens vistos, el modelo solo alcanza fluidez local; el autor advierte de deriva temática y repetición en generaciones largas.
- La longitud de contexto está fijada en 1024 tokens y no se ha validado la extrapolación de longitud.
- El tokenizador y el corpus son chino-first; la calidad en inglés es incidental y no debe asumirse.
- Los resultados de clasificación corresponden a tareas relativamente fáciles según el propio autor, por lo que las ganancias de transferencia no deben generalizarse a tareas más difíciles.
- Riesgo de alucinación: al ser un modelo pequeño entrenado con pocos tokens, la generación de hechos es poco fiable; no debe usarse como fuente de información.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus tinybrain puede contener sesgos propios de su procedencia.
- Licencia Apache-2.0 permite uso comercial del modelo y los pesos, pero el corpus de preentrenamiento (tinybrain) y los datasets de clasificación conservan sus licencias originales, que deben verificarse por separado.
- Para producción, el modelo no ofrece tool calling, agentes ni modo de razonamiento; su uso realista se limita a experimentación, docencia y ajuste fino en clasificación.
- El checkpoint ata embeddings, por lo que la carga requiere `strict=False` para ignorar `lm_head.weight`; un uso incorrecto puede romper el atado de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoseaChern/nanoLM-55M
- Repositorio GitHub: https://github.com/HoseaChern/nanoLM-55M
- Informe técnico (PDF): https://github.com/HoseaChern/nanoLM-55M/blob/main/docs/report/report.pdf
- Corpus tinybrain (ModelScope, split nano): no disponible como enlace directo en la información proporcionada
