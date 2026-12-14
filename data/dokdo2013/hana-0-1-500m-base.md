# dokdo2013/Hana-0.1-500M-Base

## Resumen

Hana-0.1-500M-Base es un modelo de lenguaje denso de 499,2 millones de parámetros desarrollado por dokdo2013 (Hana Labs), entrenado desde cero (inicialización aleatoria) con un enfoque Korean-first. Se trata de un modelo causal decoder-only que reutiliza la clase `Qwen3ForCausalLM` de Hugging Face para su exportación, sin herencia de pesos de Qwen. Su relevancia radica en demostrar que es posible preentrenar un modelo competitivo en coreano con un presupuesto de cómputo muy reducido: 10.000 millones de tokens sobre una única GPU de consumo (NVIDIA RTX 5090 de 32 GB) en 70,77 horas, con un coste estimado de unos 36 dólares.

El modelo emplea una arquitectura Deep-and-Thin con 32 capas y dimensión oculta de 1024, atención GQA con 16 cabezas de consulta y 4 de clave/valor, y un tokenizador BPE coreano de 49.152 entradas que reduce el número de tokens en coreano entre un 35% y un 44% frente a tokenizadores multilingües generales. La ventana de contexto es de 4.096 tokens con RoPE theta=500000.

Se distribuye bajo licencia Apache 2.0 e incluye una rama adicional `pre-cooldown` con el checkpoint de 8.500 millones de tokens, pensada para investigadores que quieran continuar el preentrenamiento o aplicar sus propios schedules de annealing. Existe también una variante Instruct y cuantizaciones GGUF publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Deep-and-Thin GQA), clase HF `Qwen3ForCausalLM` |
| Parametros totales | 499.192.832 (~499,2 M, embeddings atados) |
| Parametros activos | no aplica (modelo denso) |
| Parametros sin embeddings | 448.861.184 (~448,9 M) |
| Longitud de contexto | 4.096 tokens (RoPE theta=500000) |
| Tipos de cuantizacion | GGUF disponible en el repo `dokdo2013/Hana-0.1-500M-Instruct-GGUF` (variante Instruct); el base se recomienda en BF16 o FP32 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF para la variante Instruct |
| Capas / dimension oculta | 32 / 1.024 |
| Cabezas de atencion (Q:KV) | 16:4, head_dim=64, QK-RMSNorm |
| Tamano FFN intermedio | 3.712 (SwiGLU) |
| Vocabulario | 49.152 (BPE coreano personalizado, `PreTrainedTokenizerFast`) |
| Tokens de entrenamiento | 10.000 M (8.500 M preentrenamiento + 1.500 M mid-training, 76.294 pasos) |
| Revisiones publicadas | `main` (10.000 M, paso 76.294) y `pre-cooldown` (8.500 M, rama WSD) |
| Dtype recomendado | BF16 o FP32 (no cargar en FP16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con una configuración Deep-and-Thin: 32 capas con dimensión oculta de 1.024, atención GQA (16 cabezas de consulta y 4 de clave/valor con head_dim=64) y QK-RMSNorm. La FFN usa SwiGLU con tamaño intermedio de 3.712. Los embeddings de entrada y salida están atados, lo que reduce el recuento total de parámetros. Durante la conversión a Hugging Face se incorpora el escalado residual CompleteP 1/L (1/32) en `o_proj` y `down_proj`, lo que obliga a cargar el modelo en BF16 o FP32 para evitar underflow de subnormales en FP16.

El entrenamiento cubre 10.000 millones de tokens (8.500 M de preentrenamiento más 1.500 M de mid-training) en 76.294 pasos de 131.072 tokens por paso. Se usó el optimizador Muon (ortogonalización Newton-Schulz en FP32 para pesos lineales 2D) combinado con AdamW para embeddings y normalizaciones, con reset de momento Muon en la frontera pre/mid. El schedule es Warmup-Stable-Decay (WSD), con Output Embedding Centering (OEC=1e-4), escalado residual CompleteP 1/L y enmascaramiento de etiquetas en fronteras de documento (`shift_labels=-100` en EOS). No se registraron picos de norma (`total_norm_spikes = 0`). El corpus es 100% público y auditado, con descontaminación por 13-gramas contra KMMLU, HAE-RAE Bench 1.1, HRM8K, K2-Eval, KoBEST y conjuntos de desarrollo internos. Las fuentes incluyen FineWeb-2, FinePDFs, FinePDFs-Edu, FineWiki, FineWeb-Edu, Ultra-FineWeb, Stack-Edu, OPC Annealing Corpus, FineMath, MegaMath, Dolmino-Mix-1124 y Korean Law Articles. La eficiencia alcanzada fue de 39.249 tok/s de media (pico estable de 40,2k tok/s) con un MFU del 57,5% sobre una RTX 5090.

## Capacidades

- Generación de texto causal en coreano e inglés como modelo base (no instruido).
- Modelado de lenguaje y continuación de texto; requiere prompt engineering o fine-tuning para tareas de instrucción.
- Tokenización coreana eficiente: 3,99 bytes UTF-8 por token en Wikipedia coreana frente a 3,09 de Qwen2.5-0.5B, con reducción del 35-44% en número de tokens.
- Capacidad de servir como base para fine-tuning supervisado (el autor publica el dataset `Hana-Public-Ko-SFT-20k` y la variante Instruct).
- Soporte de tool calling / function calling: no disponible de forma nativa en el modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en el modelo base.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación en preentrenamiento de bajo coste: sirve como referencia reproducible para estudiar schedules WSD, optimizador Muon y arquitecturas Deep-and-Thin en una sola GPU de consumo, con logs de entrenamiento publicados paso a paso.
- Punto de partida para fine-tuning en coreano: al ser un modelo base con tokenizador coreano eficiente, es adecuado para SFT sobre dominios específicos (legal, sanitario, atención al cliente) con presupuestos reducidos.
- Continuación de preentrenamiento con la rama `pre-cooldown`: permite a investigadores aplicar sus propios schedules de annealing sobre los 8.500 M de tokens ya procesados sin repetir el cómputo inicial.
- Generación de texto en coreano en entornos con recursos limitados: con ~499 M de parámetros cabe en GPUs de consumo y permite despliegue en local para tareas de completado y redacción asistida.
- Experimentación con tokenizadores coreanos: útil para comparar eficiencia de tokenización y su impacto en BPB frente a modelos multilingües como Qwen2.5-0.5B o KoGPT2.
- Base para modelos de chat ligeros: combinado con el dataset SFT público del autor, permite construir asistentes conversacionales en coreano con requisitos de hardware mínimos.
- Evaluación de técnicas de estabilidad en entrenamiento: la ausencia de picos de norma y el uso de OEC y CompleteP lo convierten en un caso de estudio para recetas de estabilidad.

## Benchmarks y rendimiento

Los datos publicados en la model card se limitan a métricas de bits-per-byte (BPB) sobre un conjunto held-out de 240 documentos descontaminado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Hana-0.1-500M-Base | Qwen2.5-0.5B | KoGPT2-base-v2 |
|---|---|---|---|
| BPB Wikipedia coreana | 0,9122 | 1,0914 | 1,1340 |
| BPB FinePDFs coreano | 0,8225 | 1,1437 | 1,2247 |
| Bytes UTF-8 por token (Wikipedia coreana) | 3,99 | 3,09 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en BF16 (499 M de parámetros), ~2 GB en FP32. La variante Instruct en GGUF permite cuantizaciones de 4 bits con huella inferior a 500 MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX 5090 (32 GB), pero la inferencia cabe en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (BF16/FP32), llama.cpp u Ollama mediante la variante GGUF Instruct, text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no se han publicado mediciones de inferencia en la información disponible; el throughput de entrenamiento fue de 39.249 tok/s con MFU del 57,5% en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB Wikipedia coreana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hana-0.1-500M-Base | 499,2 M | 4.096 | 0,9122 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~494 M | 32.768 | 1,0914 | Apache 2.0 | Hugging Face |
| KoGPT2-base-v2 | ~125 M | 1.024 | 1,1340 | Apache 2.0 | Hugging Face |

Hana-0.1-500M-Base obtiene mejor BPB en coreano que Qwen2.5-0.5B y KoGPT2-base-v2 pese a tener una ventana de contexto menor que Qwen2.5. No se dispone de comparativas de benchmarks estándar en la información proporcionada.

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones de forma fiable sin fine-tuning o uso de la variante Instruct.
- Ventana de contexto limitada a 4.096 tokens, inferior a la de modelos multilingües contemporáneos como Qwen2.5-0.5B (32.768).
- Entrenado principalmente en coreano e inglés; el rendimiento en otros idiomas, incluido el castellano, no está caracterizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a un modelo de 499 M de parámetros con solo 10.000 M de tokens de entrenamiento; no apto para tareas que requieran alta fiabilidad factual sin verificación.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el corpus es 100% público y auditado, pero no se detallan evaluaciones de sesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el archivo `NOTICE` incluye atribuciones de datasets que deben respetarse.
- No cargar en FP16: el escalado residual CompleteP 1/L incorporado en `o_proj` y `down_proj` puede provocar underflow de subnormales; usar BF16 o FP32.
- No sustituir el tokenizador incluido (`PreTrainedTokenizerFast`) por `Qwen2Tokenizer`; el vocabulario es personalizado y el intercambio degradaría el rendimiento.
- El tag `qwen3` hace referencia a la clase de implementación en transformers, no a herencia de pesos; no debe interpretarse como un modelo derivado de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dokdo2013/Hana-0.1-500M-Base
- Variante Instruct: https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct
- Cuantizaciones GGUF (Instruct): https://huggingface.co/dokdo2013/Hana-0.1-500M-Instruct-GGUF
- Dataset SFT coreano público: https://huggingface.co/datasets/dokdo2013/Hana-Public-Ko-SFT-20k
- Repositorio con código, manifiestos y evaluación: https://github.com/dokdo2013/hana
- Sitio web del proyecto: https://hanalabs.kr
