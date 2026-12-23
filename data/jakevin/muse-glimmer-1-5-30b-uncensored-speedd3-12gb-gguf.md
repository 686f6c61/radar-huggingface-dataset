# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF es una cuantización GGUF de precisión mixta (metodología Speed-D3 / D3) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, en su variante "uncensored" (abliterada). El repositorio, publicado por Jakevin, ofrece un punto de equilibrio de 12 GB dentro de una colección de cuatro niveles de cuantización (10, 12, 16 y 20 GB), y está pensado para ejecutarse directamente con llama.cpp mediante `llama-server -hf`.

El modelo base es un transformer denso de 27,85 mil millones de parámetros con capacidades imagen-texto-a-texto (multimodal con visión), bilingüe inglés/chino. La variante uncensored incorpora una abliteración mediante ablation de direcciones de rechazo (rank-1 refusal-direction), ya fusionada en los pesos. La relevancia de esta ficha radica en la calidad de la cuantización: frente a una IQ3_S uniforme del mismo tamaño, SpeedD3-12GB reduce la divergencia KL un 13,8 % en inglés y un 9,2 % en chino, además de mejorar la velocidad de decodificación un 9,6 %, lo que permite ejecutar un modelo de ~28B con visión en GPUs de consumo con 16 GB de VRAM o en equipos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, GQA 32Q/2KV, atención híbrida sliding window + full attention) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 2048 tokens en las capas sliding attention) |
| Tipos de cuantización | Mezcla por componente: iq2_s (26 unidades), iq3_xxs (22), iq3_s (11), iq4_xs (30), q4_k (14), q5_k (1); embed en q4_k, head en q5_k, attn_k/attn_v en q8_0, normas en f32 |
| Idiomas soportados | Inglés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16), con proyector multimodal BF16 sin cuantizar (mmproj, 3,853 GB) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 27,85B parámetros con 52 capas, tamaño oculto de 6656, FFN de 19968 y vocabulario de 202.048 tokens. Emplea una relación 3:1 entre capas de `sliding_attention` (ventana de 2048 tokens con RoPE) y capas de `full_attention` sin posicional (NoPE), una configuración híbrida que reduce el coste de atención en contextos largos manteniendo acceso completo al contexto cada cuatro capas. Usa GQA con 32 cabezas de consulta y 2 de clave-valor, head_dim de 128, RMSNorm centrado, salida de atención con gating y `final_logit_softcapping` de 20,0. Los detalles sobre el preentrenamiento (número de tokens, composición del dataset) y el post-entrenamiento (RLHF/DPO) no están disponibles en la información proporcionada.

La cuantización Speed-D3 es una asignación de precisión consciente de componentes: reparte 104 unidades de bloque más embedding y cabeza entre seis formatos de cuantización según su sensibilidad, fijando `attn_k`/`attn_v` a q8_0 (104 tensores) y todos los pesos de normalización a f32 (313 tensores). La matriz de importancia (imatrix) se calculó de forma multidominio combinando 9.577 chunks de AtomicChat con 40 chunks de chino y 40 de código, disjuntos del conjunto de evaluación. La receta exacta consta de 731 reglas ancladas en el archivo `tensor_types/speed_d3_12gb.types`, con cuantización directa desde BF16 y cero fallbacks. La variante uncensored proviene de un LoRA de abliteración (ablation de la dirección de rechazo rank-1, coincidente con el repo de AtomicChat) ya fusionado en los pesos; la verificación de paridad contra la fuente BF16 mostró KLD medio de 0,000520 y coincidencia de top-p del 99,8 %.

## Capacidades

- Generación de texto conversacional en inglés y chino (pipeline conversacional).
- Comprensión multimodal imagen-texto-a-texto: acepta imágenes como entrada gracias al proyector mmproj BF16 incluido.
- Razonamiento general y generación de código (la calibración de la cuantización incluyó dominio de código).
- Modelo "uncensored"/abliterado: el LoRA de abliteración de la dirección de rechazo está fusionado, reduciendo los rechazos de seguridad (superó un refusal gate con 5/32 peticiones nocivas rechazadas y 0/16 peticiones inofensivas rechazadas).
- Optimizado para llama.cpp: lanzamiento directo con `llama-server -hf`, compatible con la ruta multimodal mtmd de llama.cpp.
- Soporte para decodificación especulativa en el ecosistema (etiquetas dflash/dflash2 asociadas a la familia), aunque sin detalles publicados en este repositorio.

## Casos de uso

- Chat multimodal local con visión: ejecutar un modelo de 28B con comprensión de imágenes en una GPU de consumo de 16 GB (el GGUF ocupa 12,5 GB y el mmproj 3,85 GB) o en Apple Silicon de 32 GB, para describir imágenes, extraer texto de capturas o responder preguntas visuales sin conexión.
- Asistentes bilingües inglés/chino: la cuantización se calibró y evaluó específicamente en ambos idiomas (KLD de 0,062 en inglés y 0,083 en chino frente a BF16), adecuada para chat multi-turno con usuarios de ambos idiomas.
- Prototipado de agentes locales: la compatibilidad con llama.cpp y `llama-server` permite exponer el modelo vía API OpenAI-compatible para pipelines de agentes con tool calling gestionado externamente.
- Procesamiento por lotes de documentos con imágenes (OCR y resumen visual): el throughput de prefill de ~105 tok/s permite procesar prompts largos con imágenes a velocidad razonable en hardware de consumo.
- Investigación en cuantización: la receta de 731 reglas, las tablas de evaluación held-out y los gráficos Pareto hacen de este repo una referencia reproducible para estudiar cuantización de precisión mixta consciente de componentes.
- Aplicaciones sin filtros de seguridad autohospedadas: al ser una variante abliterada, sirve para casos donde el usuario necesita control total del comportamiento del modelo (investigación, ficción creativa), bajo su exclusiva responsabilidad.
- Despliegue en portátiles Apple Silicon: la evaluación se realizó en un Apple M4 Pro de 64 GB, y el tamaño total de ~16,4 GB cabe en equipos unificados de 24-32 GB con buena velocidad de generación (~12,6 tok/s en tg128).

## Benchmarks y rendimiento

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) del modelo base en la información disponible. Sí se publicó una evaluación held-out de la cuantización frente a la referencia BF16 exacta (llama.cpp commit d01252f, Apple M4 Pro 64 GB, `-ngl 30` para la referencia):

| Modelo | Tamaño (GB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB | 19,499 | 7,4232 | +0,0153 | 0,00501 | 97,06 % | 6,3738 | +0,0139 | 0,00589 | 97,22 % | 97,35 | 9,58 |
| SpeedD3-16GB (v3) | 15,199 | 7,5010 | +0,0931 | 0,02312 | 93,69 % | 6,4829 | +0,1231 | 0,03151 | 92,63 % | 101,15 | 11,35 |
| Uniform-IQ4_XS (baseline) | 15,218 | 7,5561 | +0,1481 | 0,02285 | 94,20 % | 6,5186 | +0,1587 | 0,02987 | 93,22 % | 105,99 | 12,90 |
| **SpeedD3-12GB (este repo)** | 12,500 | 7,7407 | +0,3328 | 0,06221 | 90,55 % | 6,7652 | +0,4054 | 0,08328 | 88,51 % | 105,07 | 12,56 |
| Uniform-IQ3_S (baseline) | 12,524 | 7,7435 | +0,3356 | 0,07218 | 89,55 % | 6,7812 | +0,4214 | 0,09169 | 87,96 % | 104,06 | 11,46 |
| SpeedD3-10GB | 9,800 | 8,4620 | +1,0541 | 0,17249 | 83,90 % | 7,5405 | +1,1807 | 0,23348 | 80,75 % | 105,56 | 13,08 |
| Uniform-IQ2_M (baseline) | 9,845 | 8,7881 | +1,3802 | 0,22294 | 82,82 % | 7,7914 | +0,29285* | 79,18 % | 104,86 | 12,43 |

*Fila de baseline incluida tal cual en la model card; consultar el repositorio para la cifra exacta de ZH ΔPPL de Uniform-IQ2_M. Referencias BF16: PPL 7,4212 (EN, WikiText-2) y 6,3598 (ZH). Menor es mejor en PPL/ΔPPL/KLD; mayor es mejor en Top-1 y tok/s.

## Requisitos de hardware

- VRAM/disco para inferencia: 12,500 GB para el GGUF del modelo + 3,853 GB para el proyector multimodal BF16 (total de descarga 16,352 GB). Con el proyector cargado en GPU se recomiendan ~16-17 GB de VRAM; sin visión, ~13 GB.
- Consumer GPUs: cabe en una RTX 4090 (24 GB) con holgura, incluido el mmproj; en una RTX 4060 Ti 16 GB o RTX 5060 Ti 16 GB cabe con offload parcial o descargando el mmproj a CPU/RAM.
- Apple Silicon: validado en Apple M4 Pro 64 GB (la referencia BF16 usó `-ngl 30`); viable también en equipos unificados de 24-32 GB.
- Configuración de referencia de velocidad: pp512 de 105,07 tok/s y tg128 de 12,56 tok/s en M4 Pro 64 GB; en GPUs dedicadas modernas el throughput de generación será superior.
- Despliegue: llama.cpp (nativo, con `llama-server -hf`), incluyendo la ruta multimodal mtmd. No hay evidencia en la model card de soporte verificado en vLLM, TGI, Ollama o LM Studio, aunque el formato GGUF es generalmente compatible con Ollama y LM Studio.
- El repo completo ocupa 17,8 GB en Hugging Face.

## Comparativa con modelos similares

Comparativa con los niveles hermanos de la misma colección Speed-D3 (mismo modelo base, misma metodología):

| Modelo | Tamaño | EN KLD | EN Top-1 | tg128 (tok/s) | Licencia |
|---|---:|---:|---:|---:|---|
| SpeedD3-20GB | 19,5 GB | 0,00501 | 97,06 % | 9,58 | Apache-2.0 |
| SpeedD3-16GB (v3) | 15,2 GB | 0,02312 | 93,69 % | 11,35 | Apache-2.0 |
| SpeedD3-12GB (este repo) | 12,5 GB | 0,06221 | 90,55 % | 12,56 | Apache-2.0 |
| SpeedD3-10GB | 9,8 GB | 0,17249 | 83,90 % | 13,08 | Apache-2.0 |

Frente a cuantizaciones uniformes iso-byte, SpeedD3-12GB supera a Uniform-IQ3_S en calidad (-13,8 % KLD en inglés, +1,00 pp Top-1) y velocidad (+9,6 % en decodificación) a igual tamaño. Como alternativa no abliterada y de otro proveedor de cuantización existe AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (origen del LoRA de abliteración). Comparativas frente a otros modelos multimodales de ~28B (p. ej. Qwen2.5-VL-32B, Gemma 3 27B) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Variante "uncensored"/abliterada: el modelo ha sido modificado deliberadamente para eliminar rechazos de seguridad. Esto conlleva riesgo real de generar contenido dañino; el despliegue en producción sin salvaguardas externas es responsabilidad exclusiva del usuario, y puede incumplir las políticas de plataformas o jurisdicciones concretas.
- Sesgos: no se documentan auditorías de sesgo en la model card; hereda los sesgos del modelo base, sobre los que no se提供 información detallada.
- Alucinaciones: no hay datos de evaluación de factualidad; cuantízalo con la cautela habitual en modelos de ~28B y verifica salidas en usos sensibles.
- Idiomas limitados: solo inglés y chino; el rendimiento en castellano no está evaluado y puede ser inferior al de los idiomas calibrados.
- Contexto: las capas sliding attention usan ventana de 2048 tokens; la longitud de contexto máxima efectiva del modelo no está publicada en este repo. No excedas el contexto verificado.
- La calidad de la cuantización de 12 GB implica una degradación medible frente a BF16 (ΔPPL +0,33 en inglés, Top-1 del 90,55 %); para máxima fidelidad usa los niveles de 16 o 20 GB.
- El proyector de visión va en BF16 sin cuantizar: si tu hardware no puede alojarlo, la funcionalidad multimodal puede degradar el rendimiento.
- Licencia Apache-2.0: permite uso comercial, pero respeta los términos del modelo base de Meta y cualquier política de uso aplicable.
- Datos de la evaluación obtenidos en Apple Silicon con una versión concreta de llama.cpp (commit d01252f); en otras plataformas o versiones los resultados pueden variar.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Speed-D3 uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Repo de referencia uncensored (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Nivel SpeedD3-20GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- Nivel SpeedD3-16GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- Nivel SpeedD3-10GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
- Paper, demo y repositorio de código del modelo base: no disponible
