# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF es una cuantización GGUF de precisión mixta, denominada Speed-D3, del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` en su variante sin censura (abliterated). Lo publica el usuario Jakevin bajo licencia Apache 2.0 y está pensado para ejecutarse con `llama.cpp` en equipos con alrededor de 12 GB de VRAM para el modelo, más unos 3,85 GB adicionales del proyector multimodal en BF16.

El modelo base es un transformer denso de 27,85 mil millones de parámetros y 52 capas, con atención deslizante y atención completa alternadas en proporción 3:1, GQA con 32 cabezas de consulta y 2 de clave/valor, y un vocabulario de 202.048 tokens. La cuantización emplea una receta de 731 reglas que asigna tipos distintos por unidad (bloques de capas, embeddings y cabeza de salida) y fija tensores sensibles como `attn_k`/`attn_v` en `q8_0` y las normalizaciones en `f32`.

Su relevancia radica en que permite desplegar un modelo multimodal de casi 28B en hardware de consumo con una pérdida de calidad medida y documentada frente a la referencia BF16, incluyendo métricas de perplejidad, divergencia KL y tasa de acierto top-1 tanto en inglés como en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 3:1 de `sliding_attention` (ventana 2048, RoPE) y `full_attention` NoPE; GQA 32Q/2KV, `head_dim=128`, `hidden=6656`, `ffn=19968`, RMSNorm centrada, `final_logit_softcapping=20.0` |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la ventana de atención deslizante es de 2048 tokens |
| Tipos de cuantizacion | GGUF de precisión mixta Speed-D3: `iq2_s`, `iq3_xxs`, `iq3_s`, `iq4_xs`, `q4_k`, `q5_k`; `attn_k`/`attn_v` en `q8_0`; normas en `f32`; `embed=q4_k`, `head=q5_k` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de 12,500 GB / 11,641 GiB) más proyector multimodal `mmproj` BF16 de 3,853 GB / 3,588 GiB; descarga total 16,352 GB / 15,229 GiB |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un transformer denso de 52 capas que alterna atención deslizante con ventana de 2048 tokens y RoPE con atención completa sin codificación posicional (NoPE) en una proporción de 3 a 1. Emplea atención con consultas agrupadas (GQA) de 32 cabezas de consulta y 2 de clave/valor, dimensión de cabeza de 128, dimensión oculta de 6656 y dimensión de feed-forward de 19968, con normalizaciones RMS centradas y un vocabulario de 202.048 tokens. La salida final aplica un softcapping de logits de 20,0. El pipeline declarado es `image-text-to-text`, con un proyector multimodal separado en formato GGUF BF16.

La variante Uncensored aplica una ablación de la dirección de rechazo (rank-1 refusal-direction ablation) mediante una LoRA ya fusionada en los pesos, replicando el trabajo de `AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF`. La cuantización Speed-D3 se generó directamente desde BF16 con una receta de 731 reglas ancladas y sin fallbacks (`--dry-run`: 0 fallbacks), usando una imatrix multidominio que combina 9.577 fragmentos de AtomicChat con 40 fragmentos de calibración en chino y 40 de código, disjuntos de los conjuntos de evaluación. La asignación por unidad cubre 104 unidades de bloque más `embed` y `head`: `iq2_s:26`, `iq3_xxs:22`, `iq3_s:11`, `iq4_xs:30`, `q4_k:14`, `q5_k:1`, con 104 tensores `attn_k`/`attn_v` fijados a `q8_0` y 313 pesos de normalización en `f32`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el proyector multimodal BF16 incluido.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Capacidad multimodal de visión: el repositorio incluye el `mmproj` necesario para entrada de imágenes con `llama-mtmd-cli` y `llama-server`.
- Comportamiento sin censura (abliterated): la model card reporta una puerta de rechazo con 5 de 32 prompts dañinos rechazados y 0 de 16 prompts inocuos rechazados, con `rep=0`.
- Compatible con endpoints (`endpoints_compatible`) y con el formato de plantilla Jinja para chat.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con 12,5 GB de modelo y 3,85 GB de proyector, se puede ejecutar en una GPU de consumo de 16-24 GB para consultas sobre imágenes acompañadas de texto en inglés o chino.
- Análisis de documentos con imágenes en entornos con privacidad estricta: al ejecutarse con `llama.cpp` en local, los datos no salen del equipo, lo que resulta adecuado para material confidencial que no puede enviarse a APIs externas.
- Prototipado de aplicaciones de visión por computador asistida por lenguaje: el pipeline `image-text-to-text` permite generar descripciones, responder preguntas sobre capturas o extraer información de figuras sin entrenar un modelo propio.
- Evaluación de cuantizaciones y recetas de compresión: el repositorio documenta métricas de perplejidad, KL y top-1 frente a BF16, lo que lo convierte en una referencia práctica para estudiar el compromiso entre tamaño y calidad.
- Despliegue en servidor con `llama-server -hf`: la model card indica que el repositorio está listo para arranque directo con `llama-server -hf`, útil para montar un endpoint compatible con OpenAI en hardware modesto.
- Investigación sobre alineación y rechazo: la variante abliterated permite estudiar el comportamiento del modelo ante prompts sensibles, con métricas de la puerta de rechazo documentadas.
- Generación de código y calibración multilingüe: aunque el modelo no está especializado en código, la imatrix incluyó 40 fragmentos de código y 40 de chino, lo que mejora la fidelidad en esos dominios frente a una calibración solo en inglés.

## Benchmarks y rendimiento

Evaluación con `llama.cpp` commit `d01252f` en Apple M4 Pro de 64 GB. Conjuntos retenidos disjuntos de la calibración: WikiText-2 líneas 1-120 (20 chunks de 512) para inglés, con PPL BF16 de 7,4212, y chino retenido (10 chunks de 512) con PPL BF16 de 6,3598.

| Modelo | Tamano (GB / GiB) | EN PPL | EN ΔPPL | EN KLD | EN Top-1 | ZH PPL | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB | 19,499 / 18,160 | 7,4232 | +0,0153 | 0,00501 | 97,06% | 6,3738 | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| SpeedD3-16GB (v3) | 15,199 / 14,155 | 7,5010 | +0,0931 | 0,02312 | 93,69% | 6,4829 | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (base) | 15,218 / 14,173 | 7,5561 | +0,1481 | 0,02285 | 94,20% | 6,5186 | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB (v2, este repo) | 12,500 / 11,641 | 7,7407 | +0,3328 | 0,06221 | 90,55% | 6,7652 | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| Uniform-IQ3_S (base) | 12,524 / 11,664 | 7,7435 | +0,3356 | 0,07218 | 89,55% | 6,7812 | +0,4214 | 0,09169 | 87,96% | 104,06 | 11,46 |
| SpeedD3-10GB | 9,800 / 9,127 | 8,4620 | +1,0541 | 0,17249 | 83,90% | 7,5405 | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |
| Uniform-IQ2_M (base) | 9,845 / 9,169 | 8,7881 | +1,3802 | 0,22294 | 82,82% | 7,7914 | +1,4316 | 0,29285 | 79,18% | 104,86 | 12,43 |

Frente al baseline iso-byte `Uniform-IQ3_S`, la receta SpeedD3-12GB mejora el KLD en inglés un 13,8% y en chino un 9,2%, sube el top-1 en 1,00 y 0,55 puntos porcentuales respectivamente y acelera la decodificación un 9,6%.

## Requisitos de hardware

- VRAM para inferencia: el archivo GGUF del modelo ocupa 12,500 GB (11,641 GiB) y el proyector multimodal BF16 3,853 GB (3,588 GiB); la descarga total es de 16,352 GB (15,229 GiB). Para texto solo se necesita el GGUF del modelo; para visión hay que cargar también el `mmproj`.
- GPU recomendadas: no hay una lista oficial en la información proporcionada. Por tamaño, encaja en GPU de 16 GB o más para uso multimodal completo, y en GPU de 12-16 GB si se prescinde de visión o se descarga parcialmente con `-ngl`.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores para el conjunto completo; en 12 GB solo el modelo de texto, con margen limitado para el contexto KV.
- Opciones de despliegue: `llama.cpp` (`llama-server -hf`, `llama-mtmd-cli --jinja` para visión, `llama-perplexity` para evaluación). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: medidos en Apple M4 Pro de 64 GB con `-ngl 30`: 105,07 tok/s en prefill (`pp512`) y 12,56 tok/s en decodificación (`tg128`). No hay datos para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (EN KLD / Top-1) |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB (este repo) | 27,85B denso | Ventana deslizante 2048; contexto total no disponible | Apache 2.0 | GGUF en Hugging Face | 0,06221 / 90,55% |
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB | 27,85B denso | Igual | Apache 2.0 | GGUF en Hugging Face | 0,02312 / 93,69% |
| Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB | 27,85B denso | Igual | Apache 2.0 | GGUF en Hugging Face | 0,00501 / 97,06% |
| Uniform-IQ3_S (mismo modelo base, cuantización uniforme) | 27,85B denso | Igual | Apache 2.0 | GGUF en Hugging Face | 0,07218 / 89,55% |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (Q8_0) | 27,85B denso | Igual | Apache 2.0 | GGUF en Hugging Face | No disponible en la información proporcionada |

Las alternativas de otros fabricantes con arquitectura y tamaño comparables no están documentadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo abliterated, la eliminación de la dirección de rechazo puede aumentar la probabilidad de respuestas inapropiadas o dañinas.
- Riesgo de alucinación: propio de modelos de 27,85B y agravado por la cuantización de 12 GB, con un aumento de perplejidad de +0,3328 en inglés y +0,4054 en chino respecto a BF16.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; la ventana de atención deslizante es de 2048 tokens y el contexto máximo total no está especificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la adaptación uncensored deben verificarse por separado; la model card no detalla condiciones adicionales.
- Caveat de producción: la cuantización de 12 GB es un punto de compromiso; para tareas sensibles a la fidelidad conviene usar los niveles de 16 o 20 GB, que reducen el KLD en un orden de magnitud.
- El proyector multimodal debe cargarse aparte y añade 3,85 GB de VRAM; sin él no hay capacidades de visión.
- La evaluación se realizó en Apple M4 Pro con `llama.cpp` commit `d01252f`; el rendimiento en otras plataformas y backends puede diferir.
- La variante uncensored no ha pasado filtros de seguridad estándar; su uso en aplicaciones de cara al público requiere controles adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
- Colección Speed-D3 Uncensored: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Variante de 20 GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- Variante de 16 GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- Variante de 10 GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
- Adaptador uncensored original: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no se proporciona URL directa en la información disponible)
