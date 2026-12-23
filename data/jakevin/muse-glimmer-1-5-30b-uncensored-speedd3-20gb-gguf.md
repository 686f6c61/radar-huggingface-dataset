# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF es una cuantización GGUF de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B (edición sin censura), publicado por el usuario Jakevin sobre el modelo base de Meta. El modelo original es un transformer denso de 27,85 mil millones de parámetros con 52 capas, que combina atención deslizante (ventana de 2048, RoPE) y atención completa NoPE en proporción 3:1, con GQA de 32 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128, hidden de 6656, FFN de 19968 y vocabulario de 202.048 tokens. La variante aquí presentada aplica una receta de cuantización propietaria llamada Speed-D3, que asigna tipos de cuantización por unidad de bloque (iq3_s, iq4_xs, q4_k, q5_k, q6_k, q8_0) en lugar de aplicar un tipo uniforme, consiguiendo un tamaño de 19,499 GB (18,160 GiB) con una degradación mínima frente a BF16.

El paquete incluye además el proyector multimodal sin cuantizar en BF16 (3,853 GB), lo que permite ejecutar el modelo como image-text-to-text con llama.cpp. La relevancia de esta ficha radica en que combina tres elementos poco habituales en un mismo artefacto: cuantización de precisión mixta optimizada por bloques, eliminación del sesgo de rechazo (abliteración) mediante una LoRA ya fusionada en los pesos, y soporte multimodal con visión. Todo ello bajo licencia Apache 2.0 y con métricas de fidelidad frente a BF16 publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, atención deslizante 3:1 + atención completa NoPE, GQA 32Q/2KV) |
| Parámetros totales | 27.854.794.240 (27,85B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de atención deslizante de 2048 tokens; contexto máximo no especificado) |
| Tipos de cuantización | GGUF mixto: iq3_s, iq4_xs, q4_k, q5_k, q6_k, q8_0; attn_k/attn_v en q8_0, normas en f32, embed en q5_k, head en q6_k |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo) + GGUF BF16 (proyector multimodal mmproj) |
| Tamaño del modelo | 19,499 GB (18,160 GiB) |
| Tamaño del mmproj | 3,853 GB (3,588 GiB) |
| Descarga total | 23,352 GB (21,748 GiB) |
| Pipeline | image-text-to-text |
| Librería | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 27,85B parámetros con 52 capas. Su diseño alterna atención deslizante con ventana de 2048 tokens y RoPE (3 de cada 4 capas) con atención completa sin codificación posicional (NoPE), una combinación que reduce el coste computacional en contextos largos manteniendo capacidad de atención global. Emplea GQA con 32 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128, hidden de 6656, FFN de 19968, atención con salida gated, RMSNorm centradas, vocabulario de 202.048 tokens y softcapping de logits finales a 20,0. El autor no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La cuantización Speed-D3 se aplica directamente desde BF16 con una receta de 731 reglas ancladas (`speed_d3_20gb.types`) y cero fallbacks en modo dry-run. La asignación por unidad (104 bloques más embed y head) es: iq3_s:1, iq4_xs:3, q4_k:10, q5_k:74, q6_k:14, q8_0:2. Los tensores attn_k y attn_v quedan fijados a q8_0 (104 tensores) y las normas a f32 (313 tensores). Se utiliza una imatrix multidominio que fusiona el imatrix de AtomicChat (9.577 chunks) con 40 chunks de calibración en chino y 40 de código, disjuntos de los conjuntos de evaluación. La eliminación del sesgo de rechazo se realizó mediante una LoRA de ablación de dirección de rechazo de rango 1 (según AtomicChat), ya fusionada en los pesos. No se especifica si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (capacidad heredada del modelo base; sin benchmarks publicados en esta ficha).
- Generación de código, con calibración específica de la imatrix en 40 chunks de código.
- Capacidad multimodal de visión: el pipeline es image-text-to-text y se incluye el proyector mmproj en BF16.
- Modo sin censura (uncensored/abliterated): se ha eliminado la dirección de rechazo mediante ablación de rango 1.
- Compatible con endpoints y con llama.cpp (`llama-server -hf`).
- Soporte de decodificación especulativa mencionado en los tags (speculative-decoding, dflash, dflash2), aunque no se detalla su implementación en la model card.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo acepta imagen y texto y puede ejecutarse con llama.cpp en equipos de 24 GB de VRAM o en Apple Silicon de 64 GB, adecuado para prototipos de atención al cliente con entrada visual.
- Análisis de documentos e imágenes en inglés y chino: la combinación de visión y soporte bilingüe permite extraer información de capturas, diagramas o documentos escaneados en ambos idiomas.
- Generación de código en entornos con restricciones de privacidad: al ejecutarse en local con GGUF, el modelo puede integrarse en pipelines de desarrollo sin enviar código a servicios externos.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin el sesgo de rechazo, comparando respuestas frente a la versión original.
- Evaluación de técnicas de cuantización: el repositorio publica métricas de fidelidad (ΔPPL, KLD, Top-1) frente a BF16, lo que lo convierte en un caso de estudio para investigar cuantización de precisión mixta.
- Despliegue en Apple Silicon: con 21,7 GiB de descarga total, cabe en un Mac con 32 GB o más de memoria unificada y se ha evaluado en un M4 Pro de 64 GB.
- Fine-tuning o adaptación posterior: al estar bajo Apache 2.0 y en formato GGUF, puede servir como base para experimentos de destilación o adaptación con LoRA en entornos de recursos limitados.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval). Evaluación con llama.cpp commit `d01252f` en Apple M4 Pro 64 GB (`-ngl 30` para la referencia BF16). Conjuntos held-out disjuntos de la calibración: WikiText-2 líneas 1-120 (EN, BF16 PPL = 7,4212) y chino held-out (ZH, BF16 PPL = 6,3598).

| Modelo | Tamaño (GB / GiB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB (este repo) | 19,499 / 18,160 | 7,4232 | +0,0153 | 0,00501 | 97,06% | 6,3738 | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| SpeedD3-16GB (v3) | 15,199 / 14,155 | 7,5010 | +0,0931 | 0,02312 | 93,69% | 6,4829 | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (baseline) | 15,218 / 14,173 | 7,5561 | +0,1481 | 0,02285 | 94,20% | 6,5186 | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB (v2) | 12,500 / 11,641 | 7,7407 | +0,3328 | 0,06221 | 90,55% | 6,7652 | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| Uniform-IQ3_S (baseline) | 12,524 / 11,664 | 7,7435 | +0,3356 | 0,07218 | 89,55% | 6,7812 | +0,4214 | 0,09169 | 87,96% | 104,06 | 11,46 |
| SpeedD3-10GB | 9,800 / 9,127 | 8,4620 | +1,0541 | 0,17249 | 83,90% | 7,5405 | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |
| Uniform-IQ2_M (baseline) | 9,845 / 9,169 | 8,7881 | +1,3802 | 0,22294 | 82,82% | 7,7914 | +1,4316 | 0,29285 | 79,18% | 104,86 | 12,43 |

Verificación adicional publicada por el autor:
- Paridad del BF16 sin censura frente a AtomicChat Q8_0: 15/15 tensores comprobados, cos = 0,999983-0,999985; Mean KLD = 0,000520 ± 0,000145; Same top p = 99,804 ± 0,139%.
- Sensibilidad NoPE vs RoPE deslizante: KL media NoPE 0,010352 vs RoPE 0,008648 (1,197×).
- Calibración de anclas MLX→GGUF (126 sondas): LOO Pearson = 0,9696, Spearman = 0,9655, log10-Pearson = 0,9418.
- Refusal gate (32 prompts dañinos / 16 inofensivos, greedy): SpeedD3-16GB 4/32 (rep=0) / 0; el dato de SpeedD3-20GB aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19,5 GB para el modelo GGUF más 3,9 GB del proyector multimodal, es decir, unos 23,4 GB en total si se usa visión. Sin visión, en torno a 20 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, justo para el modelo sin mmproj o con cuantización parcial en CPU), RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB para el modelo de texto; para multimodal completo conviene una GPU de 32 GB o más, o descargar parte de las capas a CPU.
- Apple Silicon: evaluado en Apple M4 Pro de 64 GB con `-ngl 30`; cabe en Mac con 32 GB de memoria unificada o superior.
- Opciones de despliegue: llama.cpp (`llama-server -hf`), Ollama, LM Studio y cualquier runtime compatible con GGUF. El autor indica compatibilidad con endpoints.
- Latencia y throughput estimados: en Apple M4 Pro 64 GB, pp512 = 97,35 tok/s y tg128 = 9,58 tok/s para este tier de 20 GB. Los tiers más pequeños alcanzan 101-106 tok/s en prefill y 11-13 tok/s en generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño GGUF | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB (este) | 27,85B | no disponible (ventana deslizante 2048) | 19,5 GB + 3,9 GB mmproj | Apache 2.0 | Precisión mixta, multimodal, sin censura |
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB | 27,85B | no disponible | 15,2 GB | Apache 2.0 | Mismo modelo, mayor compresión; EN ΔPPL +0,0931 |
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB | 27,85B | no disponible | 12,5 GB | Apache 2.0 | Mayor compresión; EN ΔPPL +0,3328 |
| Uniform-IQ4_XS (baseline del mismo modelo) | 27,85B | no disponible | 15,2 GB | Apache 2.0 | Cuantización uniforme; EN ΔPPL +0,1481, peor que SpeedD3-16GB |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85B | no disponible | no disponible | Apache 2.0 | Fuente de la LoRA de ablación y del imatrix |

No se dispone de datos de modelos comparables de otros autores (mismo tamaño y tarea multimodal) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo es una versión abliterated (sin censura); puede generar contenido sensible o inapropiado sin filtros, lo que exige controles externos en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; como todo modelo de 27,85B, puede inventar datos, especialmente en contextos largos o dominios especializados.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; el contexto máximo no está especificado y la atención deslizante de 2048 tokens puede degradar el rendimiento en ventanas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza uncensored puede incumplir políticas de plataformas o requisitos regulatorios según el sector.
- Caveats para producción: el tamaño total con mmproj (23,4 GB) supera los 24 GB de una RTX 4090 si se quiere cargar todo en VRAM; la cuantización mixta puede no ser soportada por todos los runtimes GGUF; el rendimiento en generación (9,58 tok/s en M4 Pro) es bajo para aplicaciones interactivas exigentes.
- La model card está parcialmente truncada en la información disponible (sección de refusal gate incompleta), por lo que algunos datos de verificación no pueden confirmarse.
- No se especifica soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- Colección Speed-D3: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio fuente de la LoRA uncensored e imatrix: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Tier SpeedD3-16GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- Tier SpeedD3-12GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
- Tier SpeedD3-10GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
