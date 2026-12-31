# ASPal8/torsa-54m-base

## Resumen

torsa-54m-base es un modelo de lenguaje causal decoder-only de 54,54 millones de parámetros desarrollado por ASPal8 dentro de la serie Nadi, orientado fundamentalmente al bengalí (95% bengalí / 5% inglés). Se ha entrenado completamente desde cero, con inicialización aleatoria, sobre 1.310 millones de tokens, empleando una arquitectura Qwen3ForCausalLM de 12 capas con atención de consultas agrupadas (GQA) y un tokenizador SentencePiece Unigram propio de 32.768 tokens.

El modelo resuelve un nicho concreto: ofrecer una línea base ligera, reproducible y de código abierto para experimentación en procesamiento del lenguaje natural en bengalí, un idioma con menos recursos que el inglés. Su ventana de contexto es de 1.024 tokens y su licencia Apache-2.0 facilita su reutilización tanto en investigación como en desarrollos comerciales ligeros.

Es relevante ahora porque demuestra que un modelo entrenado desde cero con un presupuesto de cómputo reducido puede aprender gramática, matras, conjunciones y cambios de código técnico en bengalí con fluidez, aunque no memoriza hechos del mundo de forma fiable. Su tamaño (0,2 GB de repositorio) permite ejecutarlo en hardware muy modesto, incluido CPU o GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (decoder-only transformer, 12 capas, 512 de dimensión oculta, GQA 8Q/4KV, QK-Norm, SwiGLU, RoPE, embeddings atados) |
| Parámetros totales | 54.540.288 (54,54 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors y ONNX; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | Bengalí (bn) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, tokenizer.json y spm.model (SentencePiece Unigram) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3ForCausalLM` con 12 capas, dimensión oculta de 512, atención de consultas agrupadas con 8 cabezas de query y 4 de key/value, QK-Norm, activación SwiGLU, RoPE y embeddings atados entre entrada y salida. El tokenizador es un SentencePiece Unigram propio de 32.768 tokens, con fertilidad de 1,233 tokens por palabra en bengalí, seguro frente a ZWJ y con tokens ChatML reservados. Se incluye también `tokenizer.json` con `byte_fallback=True` para compatibilidad con `AutoTokenizer` y Transformers.js.

El entrenamiento se realizó desde cero sobre 1.310 millones de tokens con un esquema en dos fases Warmup–Stable–Decay (WSD) y una fase final de annealing de alta calidad. La mezcla de datos es 95% bengalí (Wikipedia, FineWeb-2 `ben_Beng`, Sangraha `verified/ben`) y 5% inglés limpio (FineWeb-Edu, Wikipedia). Las salvaguardas de limpieza incluyen normalización NFC segura para bengalí preservando ZWJ/ZWNJ (como en `র‍্যাব`), eliminación explícita de caracteres asamés (`ৰ`, `ৱ`), filtrado de repeticiones y deduplicación entre fuentes. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en bengalí con gramática fluida, matras, conjunciones y cambios de código técnico.
- Generación básica de texto en inglés (5% de la mezcla de entrenamiento).
- Modelado de lenguaje causal para continuación de texto y tareas de perplexidad.
- Compatibilidad con `AutoTokenizer`, `Transformers.js` y pipelines de `text-generation-inference`/endpoints.
- Soporte de tokens ChatML reservados para formateo de conversaciones (sin fine-tuning de instrucciones documentado).
- Capacidad multilingüe limitada a bengalí e inglés.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación académica en NLP bengalí: línea base reproducible para comparar técnicas de tokenización, limpieza o esquemas de entrenamiento desde cero con presupuesto reducido.
- Generación de texto y continuación en bengalí: producción de borradores de artículos enciclopédicos o textos culturales aprovechando la fluidez gramatical aprendida del corpus de Wikipedia.
- Experimentación educativa: estudio de la arquitectura Qwen3 y de esquemas WSD en un modelo de 54 M que cabe en CPU y GPU de consumo.
- Evaluación de tokenizadores: comparación de fertilidad, manejo de ZWJ/ZWNJ y cobertura de un vocabulario SentencePiece Unigram de 32.768 tokens en bengalí.
- Prototipado de aplicaciones ligeras en bengalí: generación de resúmenes o continuaciones en entornos con recursos limitados (edge, móvil o contenedores pequeños) gracias a su tamaño de 0,2 GB.
- Benchmarking de perplexidad por dominio: uso de las métricas de `val_wiki`, `val_web`, `val_en` y `sft_val_answer` como referencia para modelos bengalíes más grandes o con datos adicionales.
- Pruebas de pipelines de inferencia: validación de integración con `transformers`, ONNX y TGI en entornos de CI/CD antes de escalar a modelos mayores de la misma serie.

## Benchmarks y rendimiento

Perplejidad en conjuntos de validación retenidos:

| Split | Loss | Perplexity | Bits/Token |
|---|---|---|---|
| val_wiki | 3,1928 | 24,36 | 4,606 |
| val_web | 3,6471 | 38,36 | 5,262 |
| val_en | 3,3151 | 27,52 | 4,783 |
| sft_val_answer | 4,2128 | 67,54 | 6,078 |

Benchmarks estándar en bengalí (zero-shot):

| Benchmark | Métrica | Puntuación | Línea base aleatoria | Muestras |
|---|---|---|---|---|
| belebele_bn | acc_norm | 26,00% | 25,0% | 300 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El resultado de `belebele_bn` (26,00% frente al 25,0% aleatorio) es coherente con un modelo base de este tamaño sin ajuste por instrucciones.

## Requisitos de hardware

- VRAM estimada: unos 110 MB en bfloat16 para pesos (54,54 M × 2 bytes), más overhead de activaciones y KV cache; en torno a 150-300 MB en total para contexto de 1.024 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en iGPU; también es viable en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, ONNX Runtime, `text-generation-inference` (compatible con endpoints), Transformers.js en navegador y, potencialmente, llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por su tamaño se espera inferencia en milisegundos por token en GPU y decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torsa-54m-base | 54,54 M | 1.024 | bn, en | Apache-2.0 | Hugging Face (ASPal8/torsa-54m-base) |
| Modelos bengalíes de 50-100 M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (bengalí, ~50 M, entrenados desde cero) en los datos proporcionados.

## Limitaciones y advertencias

- Con 54,54 M de parámetros, el modelo no memoriza hechos del mundo de forma fiable y puede alucinar fechas, geografía o detalles técnicos.
- Su rendimiento en tareas factuales o de alto riesgo en producción es insuficiente; está pensado para investigación abierta, educación y experimentación ligera en NLP bengalí.
- La ventana de contexto es de solo 1.024 tokens, lo que limita conversaciones multi-turno largas y documentos extensos.
- El modelo está orientado a bengalí (95% de la mezcla); su inglés es limitado.
- No hay fine-tuning de instrucciones documentado, por lo que el seguimiento de instrucciones es limitado y requiere formateo explícito (ChatML).
- Aunque los pesos y el código se publican bajo Apache-2.0, los datos de entrenamiento tienen sus propias licencias: Wikimedia Wikipedia (CC BY-SA 4.0), FineWeb-2 y FineWeb-Edu (ODC-By 1.0) y Sangraha (bengalí verificado), cuyos términos deben respetarse.
- No se documentan sesgos específicos, pero al entrenarse principalmente con Wikipedia y web bengalí puede heredar sesgos de esas fuentes.
- No se han publicado cuantizaciones GGUF ni formatos optimizados para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/torsa-54m-base
- Dataset Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Sangraha (AI4Bharat): https://huggingface.co/datasets/ai4bharat/sangraha
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
