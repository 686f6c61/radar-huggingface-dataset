# Nactium/Nactium-10M

## Resumen

Nactium-10M es un modelo de lenguaje causal en francés de tamano muy reducido (10,01 millones de parámetros) desarrollado por Nactium y publicado bajo licencia Apache 2.0. Se trata de un modelo entrenado desde cero (*from scratch*) con una arquitectura transformer de tipo decodificador que incorpora RMSNorm, RoPE, SwiGLU y *weight tying*, siguiendo un diseno profundo de 10 capas y dimension oculta de 256, inspirado en el enfoque de MobileLLM.

El modelo se ha preentrenado con más de 7 000 millones de tokens en francés (6,51 mil millones en la fase principal y 491,5 millones en una fase de *cooldown* sobre Wikipedia francesa), lo que supone una ratio de aproximadamente 651 tokens por parámetro, alineada con las recomendaciones tipo Chinchilla. Su ventana de contexto es de 512 tokens y su vocabulario BPE de 8 192 tokens.

Su relevancia radica en que demuestra que un modelo de 10 M de parámetros puede alcanzar una calidad gramatical y léxica notable en francés (63,87 % en Grammar y 56,30 % en Vocab en los benchmarks del autor), superando con claridad a modelos de mayor tamano de otros autores en tareas lingüísticas francesas, lo que lo convierte en una base interesante para experimentación educativa, investigación sobre escalado y *fine-tuning* ultraligero en entornos con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de decodificador (RMSNorm, RoPE, SwiGLU, weight tying) |
| Parámetros totales | 10 007 808 (10,01 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (los pesos se distribuyen en PyTorch/safetensors sin variantes cuantizadas publicadas según la información disponible) |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoints `NactiumForCausalLM`, más `tokenizer.json` de la librería `tokenizers`) |

Otros detalles de arquitectura proporcionados por el autor: 10 capas (`n_layers`), dimension oculta `d_model = 256`, 4 cabezas de atención, dimension de MLP SwiGLU `d_ff = 688`, vocabulario BPE de 8 192 tokens entrenado exclusivamente sobre el conjunto `train`, RoPE con `theta = 10000`, RMSNorm y pesos ligados entre `tok_emb` y `lm_head`.

## Arquitectura y entrenamiento

Nactium-10M es un transformer causal de decodificador de tipo denso con una arquitectura deliberadamente profunda pero estrecha (10 capas y 256 de dimensión oculta), siguiendo el planteamiento de MobileLLM. Incorpora componentes modernos: normalización RMSNorm, embeddings posicionales rotatorios RoPE con `theta = 10000`, capa MLP con activación SwiGLU y *weight tying* entre los embeddings de entrada y la cabeza de salida (`lm_head`), lo que reduce el número de parámetros únicos a 10 007 808.

El entrenamiento se ha dividido en dos fases. La primera, de preentrenamiento principal, ha consumido 6,51 mil millones de tokens en francés filtrados (`language_score >= 0.85`, longitud >= 400 caracteres) provenientes de Wikipedia francesa y de *shards* de FineWeb-2 en francés, con un batch efectivo de 32 768 tokens por paso, dropout 0,0 y una planificación de tasa de aprendizaje coseno de 8e-4 a 8e-6. La segunda fase, de *cooldown* o annealing, ha utilizado 491,5 millones de tokens de artículos limpios de Wikipedia francesa con un LR de 6e-5 a 0,0 y 200 pasos de warmup. No se menciona en la información disponible el uso de RLHF ni DPO. Sobre el split de test de Wikipedia (200 000 tokens) el autor reporta BPB = 1,070, perplejidad = 12,65, top-1 = 48,21 % y top-5 = 68,77 %.

## Capacidades

- Generación de texto en francés: completado de texto libre y continuaciones condicionadas, con salida coherente en gramática y vocabulario franceses.
- Modelo de base: no está ajustado para instrucciones ni chat; el autor indica explícitamente que completa texto.
- Razonamiento básico y comprensión lectora en formato *cloze* (ARC Challenge en francés, Grammar/Vocabulary de french-bench, PIQA en inglés) evaluado por log-verosimilitud zero-shot.
- Capacidad gramatical y léxica destacada para su tamano (63,87 % Grammar, 56,30 % Vocab en los benchmarks del autor).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base de 10 M sin entrenamiento en agentes).
- Capacidades multilingües: restringidas al francés como idioma objetivo; en PIQA (inglés) obtiene 54,52 % en `acc` y 53,10 % en `acc_norm`, lo que refleja una competencia muy limitada fuera del francés.
- Capacidades especiales (modo de razonamiento, visión, audio, decodificación especulativa): no disponibles.

## Casos de uso

- Completado de texto en francés en aplicaciones ligeras: el modelo puede integrarse en editores o formularios para autocompletar frases cortas de hasta 512 tokens, gracias a su ratio calidad/tamano en gramática y léxico.
- Investigación sobre escalado y leyes de escalado con presupuesto minimo: al seguir un regimen tipo Chinchilla (651 tokens/parámetro) y publicar BPB y perplejidad en Wikipedia FR, sirve como punto de partida reproducible para estudios de eficiencia.
- Base para fine-tuning ultraligero: con 10 M de parámetros y licencia Apache 2.0, cabe en cualquier GPU consumer y permite experimentar con ajuste fino para tareas concretas (clasificación, generación de titulares, normalización de texto).
- Educación y ensenanza de arquitecturas transformer: el modelo implementa RMSNorm, RoPE, SwiGLU y weight tying con scripts de inferencia simples en PyTorch, lo que lo hace apto para laboratorios didácticos.
- Generación de datos sintéticos en francés para destilación: puede producir continuaciones de texto controladas por temperatura y top-k como fuente de datos de bajo coste para experimentos de destilación sobre modelos mayores.
- Evaluación lingüística y benchmarking local: apto para reproducir evaluaciones zero-shot por log-verosimilitud (ARC Challenge FR, Grammar, Vocab, PIQA) en máquinas sin GPU dedicada, al ser un modelo de 10 M.
- Prototipado de aplicaciones de *prompt completion* en dominios acotados: por ejemplo, autocompletar descripciones o fichas técnicas breves siempre que las entradas se mantengan por debajo de los 512 tokens.

## Benchmarks y rendimiento

Evaluación zero-shot por log-verosimilitud (`acc` / `acc_norm`) sobre `manu/french_bench_arc_challenge` (1 169 preguntas, test), `manu/french-bench-grammar-vocab-reading` (Grammar 119 y Vocabulary 119), `baber/piqa` (1 838, validación):

| Benchmark | Nactium-10M | Nactium 39M | Houzeric mini-gpt-french 60M | Klovis 144M |
|---|---|---|---|---|
| ARC Challenge (FR) | 18,14 % (25,06 %) | 18,39 % (24,04 %) | 19,85 % (27,89 %) | 21,13 % (26,18 %) |
| Grammar (FR) | 63,87 % (68,07 %) | 64,71 % | 27,73 % | 21,85 % |
| Vocab (FR) | 56,30 % (61,34 %) | 58,82 % | 21,85 % | 25,21 % |
| PIQA (EN) | 54,52 % (53,10 %) | 56,15 % (55,50 %) | 53,48 % (50,82 %) | 51,90 % (49,67 %) |
| Media (`acc`) | 48,21 % | 49,52 % | 30,73 % | 30,02 % |
| Media (`acc_norm`) | 51,89 % | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de MB para los pesos (10 M de parámetros ≈ 40 MB en float32, ≈ 20 MB en float16/bfloat16). El cuello de botella real es el contexto (512 tokens) y la sobrecarga de framework, no los pesos.
- GPU recomendadas: cualquier GPU consumer sirve; no hay requisitos especificos documentados. Tambien es viable en CPU.
- Cabe holgadamente en GPU consumer (RTX 3050, RTX 4060, RTX 4090, incluso tarjetas integradas) y en portátiles sin GPU dedicada.
- Opciones de despliegue: la model card solo documenta inferencia directa con PyTorch y `tokenizers` (`modeling_nactium.NactiumForCausalLM`). No se proporciona información sobre integración con vLLM, llama.cpp, Ollama o TGI; no disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media `acc` (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nactium-10M | 10,01 M | 512 | 48,21 % | Apache 2.0 | Hugging Face (0 descargas al momento del registro) |
| Nactium 39M | ~39 M | No disponible | 49,52 % | No disponible | Mismo autor (referido en el benchmark) |
| Houzeric mini-gpt-french 60M | 60 M | No disponible | 30,73 % | No disponible | Referido en el benchmark |
| Klovis 144M | 144 M | No disponible | 30,02 % | No disponible | Referido en el benchmark |

Puntos clave de la comparación publicada por el autor: Nactium-10M supera a modelos mucho mayores (60 M y 144 M) en Grammar y Vocabulary franceses, mientras que en ARC Challenge francés obtiene puntuaciones algo inferiores a los modelos de 39 M y 144 M. Frente a Nactium 39M, el modelo de 10 M queda ligeramente por debajo en media (48,21 % frente a 49,52 % en `acc`), a cambio de un tamano 4 veces menor. La licencia y disponibilidad de los modelos comparados no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Modelo de base preentrenado: no está ajustado para chat ni instrucciones; responde generando continuaciones, no siguiendo ordenes.
- Tamano muy reducido (10 M): el autor advierte de sesgos y errores frecuentes en hechos concretos (fechas, cifras, nombres propios) y riesgo alto de alucinacion factual.
- Contexto limitado a 512 tokens: inadecuado para tareas de documentos largos o razonamiento de multiples pasos.
- Idiomas: entrenamiento exclusivamente en francés; el rendimiento en otros idiomas (inglés) es cercano al azar en tareas de comprensión (PIQA ≈ 52-54 %).
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar (atribución, inclusión de aviso de licencia). El autor orienta el modelo a investigación, experimentación, educación y *fine-tuning* ligero, no a uso directo en producción de alta exigencia.
- Sin datos sobre sesgos mitigados, RLHF/DPO ni evaluaciones de seguridad: no hay evidencia documentada de alineamiento.
- Por su fenotipo de modelo base sin post-entrenamiento, no debe usarse como asistente conversacional directo ni en aplicaciones donde la exactitud factual sea crítica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nactium/Nactium-10M
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Benchmark ARC Challenge (FR): https://huggingface.co/datasets/manu/french_bench_arc_challenge
- Benchmark french-bench-grammar-vocab-reading: https://huggingface.co/datasets/manu/french-bench-grammar-vocab-reading
- PIQA: https://huggingface.co/datasets/baber/piqa
- Referencia arquitectónica MobileLLM: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible
