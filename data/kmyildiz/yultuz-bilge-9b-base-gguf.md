# kmyildiz/Yultuz-Bilge-9B-base-GGUF

## Resumen

Yultuz-Bilge-9B-base-GGUF es una conversión comunitaria a formato GGUF del modelo fundacional Bilge-9B-base, desarrollado desde cero por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). El modelo base es un transformer decoder-only de aproximadamente 9.000 millones de parámetros entrenado en turco e inglés, pensado como base preentrenada para completado de texto, evaluación y ajuste fino posterior.

Esta ficha cubre específicamente la conversión GGUF publicada por el usuario kmyildiz, que ofrece cinco niveles de cuantización (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) generados con llama.cpp e importance matrix. La relevancia de esta conversión radica en que hace accesible el modelo en hardware de consumo: el archivo Q4_K_M ocupa 5,53 GB y puede ejecutarse con unos 5,7 GB de VRAM en 4K de contexto, frente a los 18,07 GB del BF16.

Es importante subrayar que se trata de un modelo base, no de un modelo de chat: continúa texto pero no sigue instrucciones, y en una interfaz conversacional no se detendrá por sí solo. Además, la conversión depende de una pre-tokenización propia de Bilge que, en el momento de publicarse, aún no estaba integrada en llama.cpp estable, por lo que los archivos no cargan en versiones estándar de llama.cpp, Ollama o LM Studio sin el parche correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base preentrenado) |
| Parametros totales | ~9B (el campo safetensors del repo indica 1.324.555, dato inconsistente con el nombre y el tamano de los archivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40K tokens (maximo indicado en las tablas de memoria) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 (K-quants con importance matrix) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer decoder-only entrenado desde cero por TÜBİTAK BİLGEM, según indica la model card. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base preentrenado, lo habitual es que no incluya ajuste por preferencias, pero este dato no se confirma.

La innovación técnica destacable de esta conversión es el uso de una pre-tokenización propia (`tokenizer.ggml.pre = bilge`) que respeta la segmentación del tokenizador original. La model card advierte explícitamente de que sustituirla por `llama-bpe` o `qwen2` rompe los sufijos con apóstrofo del turco (por ejemplo, `Ankara'dan`), y que `ufakzeka` divide los números en dígitos individuales. Las cuantizaciones K-quant se generaron con una importance matrix de unos 500.000 caracteres compuesta por Wikipedia en turco (mitad distinta a la del conjunto de evaluación) y wikitext-2 en inglés.

## Capacidades

- Generación y completado de texto en turco e inglés, propio de un modelo base preentrenado.
- Aprendizaje en contexto y prompting few-shot para tareas de clasificación, extracción o transformación de texto.
- Punto de partida para ajuste fino supervisado (SFT) orientado a instrucciones o a dominios concretos.
- Evaluación de calidad de cuantización mediante perplejidad y divergencia KL.
- No soporta tool calling ni function calling de forma nativa (es un modelo base).
- No incorpora modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües limitadas a turco e inglés según la model card.

## Casos de uso

- Completado de texto en turco para asistentes de redacción: el modelo puede continuar párrafos y sugerir frases en editores o herramientas de escritura, aprovechando su entrenamiento específico en turco y su ventana de hasta 40K tokens.
- Generación aumentada por recuperación (RAG) en corpus turcos: con Q8_0 y 16K de contexto cabe en 16 GB de VRAM, lo que permite indexar documentos largos y generar respuestas extractivas o de resumen.
- Evaluación de técnicas de cuantización: los archivos publicados incluyen métricas de perplejidad y KLD por cuantización, útiles como referencia para estudiar el impacto de Q4_K_M frente a Q8_0 en turco e inglés.
- Ajuste fino para dominios verticales: al ser un modelo base, es un punto de partida adecuado para SFT en sectores como legal, sanitario o administración pública turca, donde se necesita vocabulario y morfología locales.
- Investigación lingüística sobre turco: la pre-tokenización específica preserva sufijos y apóstrofos, lo que facilita análisis morfológicos y tareas de etiquetado sobre texto turco real.
- Despliegue en hardware de consumo para prototipado: con Q4_K_M (5,53 GB) se puede ejecutar en una GPU de 8 GB hasta ~8K de contexto, suficiente para pruebas de concepto y demos locales sin infraestructura en la nube.
- Generación de datos sintéticos en turco: el modelo puede producir texto de dominio general para aumentar datasets de entrenamiento, siempre con revisión humana por el riesgo de alucinación propio de un modelo base.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí ofrece métricas de calidad de cuantización medidas con `llama-perplexity` sobre 40 fragmentos de 512 tokens, comparando cada cuantización con el BF16 de referencia:

| Cuantizacion | Tamano | PPL tr (BF16 13,96) | PPL en (BF16 11,07) | KLD medio tr | KLD medio en | Mismo token top tr | Mismo token top en |
|---|---|---|---|---|---|---|---|
| Q8_0 | 9,60 GB | 13,98 (+0,18%) | 11,09 (+0,18%) | 0,0018 | 0,0015 | 96,97% | 97,40% |
| Q6_K | 7,42 GB | 14,11 (+1,04%) | 11,13 (+0,59%) | 0,0095 | 0,0077 | 93,09% | 94,77% |
| Q5_K_M | 6,44 GB | 14,12 (+1,15%) | 11,18 (+0,97%) | 0,0116 | 0,0099 | 92,63% | 93,90% |
| Q4_K_M | 5,53 GB | 14,25 (+2,09%) | 11,26 (+1,76%) | 0,0205 | 0,0199 | 90,84% | 92,03% |

Datos de velocidad medidos en una RTX 5060 Ti de 16 GB (generación / procesamiento de prompt): Q4_K_M 65 / ~3.000 tok/s, Q5_K_M 57 / ~2.950 tok/s, Q6_K 51 / ~2.600 tok/s y Q8_0 40 / ~3.300 tok/s.

## Requisitos de hardware

- VRAM estimada con todas las capas en GPU (`-ngl 99`), un slot y caché KV en f16: Q4_K_M de 5,7 GB (4K) a 10,8 GB (40K); Q5_K_M de 6,6 a 11,5 GB; Q6_K de 7,3 a 12,4 GB; Q8_0 de 9,2 a 14,0 GB.
- Con caché KV en q8_0, el consumo a 40K baja a 8,2 GB con Q4_K_M y 11,7 GB con Q8_0.
- Cada 1K tokens adicionales de contexto cuestan unos 145 MB con KV f16, o aproximadamente la mitad con KV q8_0.
- GPU recomendadas: RTX 5060 Ti 16 GB (medición real), y por extrapolación A100, H100 o RTX 4090 para servir varias peticiones concurrentes.
- En GPU de consumo: 8 GB permiten Q4_K_M hasta ~8K de contexto; 12 GB permiten Q6_K hasta 16K o Q8_0 hasta 8K; 16 GB permiten Q8_0 hasta 16K o 40K con KV q8_0.
- Solo CPU o Apple Silicon: elegir según RAM disponible, sumando el tamaño del archivo y las cifras de contexto.
- Opciones de despliegue: llama.cpp con el parche de pre-tokenización (PR ggml-org/llama.cpp#34397), y por extensión cualquier frontend que lo incorpore. Las versiones estándar de llama.cpp, Ollama y LM Studio no cargan los archivos tal cual.
- Latencia y throughput: 65 tok/s de generación con Q4_K_M en RTX 5060 Ti; el procesamiento de prompt ronda los 3.000 tok/s en esa misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yultuz-Bilge-9B-base-GGUF | ~9B | 40K | tr, en | bilge-community-1.0 | GGUF en HF |
| BILGEM-AI/Bilge-9B-base | ~9B | 40K | tr, en | bilge-community-1.0 | safetensors en HF |
| Yultuz-Bilge-9B-Instruct | ~9B | no disponible | tr, en | no disponible | en preparacion segun la model card |

No se dispone en la información proporcionada de datos de benchmarks que permitan comparar el rendimiento de Bilge-9B con modelos de tamaño similar de otros desarrolladores, por lo que la comparativa de calidad queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de chat: no sigue instrucciones, no se detiene por sí solo en una interfaz conversacional, puede inventar turnos de diálogo y afirmar ser otro asistente.
- La pre-tokenización propia de Bilge no está integrada en llama.cpp estable al publicarse la conversión, por lo que los archivos no cargan en llama.cpp, Ollama o LM Studio sin el PR correspondiente.
- No debe cambiarse el tipo de pre-tokenizador a `llama-bpe`, `qwen2` o `ufakzeka`: rompe sufijos con apóstrofo o la tokenización de números en turco.
- La conversión es independiente y no está avalada, probada ni validada por TÜBİTAK ni TÜBİTAK BİLGEM; las mediciones son del autor de la conversión.
- Riesgo de alucinación inherente a un modelo base preentrenado, especialmente en generación libre y en dominios especializados.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está documentado.
- La licencia bilge-community-1.0 es de tipo "other" y debe revisarse antes de cualquier uso comercial.
- Las cifras de memoria para GPU de 6, 8 y 12 GB son extrapolaciones no verificadas; solo se midieron en una RTX 5060 Ti de 16 GB.
- El campo de parámetros safetensors del repo (1.324.555) es inconsistente con el nombre y el tamaño de los archivos; conviene tratarlo como un error de metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kmyildiz/Yultuz-Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- PR de pre-tokenización en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
- Dataset de calibración y evaluación en turco: https://huggingface.co/datasets/BILGEM-AI/BILGE-Wiki-Tr-Plus
- Dataset wikitext-2: https://huggingface.co/datasets/Salesforce/wikitext
