# IgnisAILabs/Qwen4-35B-A3B-Neuma-T1-GGUF

## Resumen

Qwen4-35B-A3B-Neuma-T1 es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por Ignis AI Labs mediante su pipeline WST (Weight-Space Tuning) para el producto Deus Neuma. Se distribuye exclusivamente en formato GGUF cuantizado para su uso con llama.cpp y Ollama, e incorpora pesos multimodales (image-text-to-text) mediante un proyector mmproj en BF16. El modelo está orientado a razonamiento epistémico e investigativo: deducción, abducción y forense de formato libre, con un énfasis explícito en reducir alucinaciones y mantener un equilibrio entre escepticismo y credulidad.

Arquitectónicamente hereda del base una estructura híbrida de 40 capas que combina Gated DeltaNet (atención lineal recurrente con compuertas de decaimiento escalar) con Qwen Sparse Attention en un esquema MoE de 256 expertos enrutados (8 activos por token, ~3B parámetros activos) y contexto nativo de 1M tokens. Incorpora además un Engram PLE (per-layer token embedding) de tipo n-gram y una cabeza MTP (multi-token prediction) nativa para decodificación especulativa.

La relevancia del modelo reside en su receta de despliegue: el PLE se coloca automáticamente en RAM del sistema, lo que permite ejecutar el tronco de 35B-A3B en GPUs de consumo desde 12 GB de VRAM, con velocidades de decodificación declaradas de 271-305 tok/s en single-stream y 734 tok/s agregados en batch de 8. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 40 capas Gated DeltaNet (atención lineal) + Qwen Sparse Attention MoE, con Engram PLE y cabeza MTP nativa |
| Parametros totales | 35B en el tronco (dato de safetensors del repo: 395.158.784, presumiblemente recuento parcial); PLE Engram de 20,5B adicionales |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | 12G, IQ3_XXS, IQ3_M, IQ4_XS, Q6_K (y superiores según tabla truncada); proyector mmproj en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama), con mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un transformer híbrido de 40 capas que intercala Gated DeltaNet (atención lineal con estado recurrente y compuertas de decaimiento escalar congeladas durante el ajuste) con capas de Qwen Sparse Attention. El componente MoE consta de 256 expertos enrutados con 8 activos por token (~3B parámetros activos sobre 35B totales), más expertos compartidos. Se añaden un Engram PLE de 20,5B parámetros que actúa como tabla de embeddings n-gram por capa y una cabeza MTP para decodificación especulativa nativa.

El ajuste de Ignis AI Labs emplea WST (Weight-Space Tuning) con LoRA 3D sobre las 40 capas del tronco: cubre proyecciones q/k/v/o e index_qk_proj de la atención sparse, in_proj_qkv/in_proj_z/out_proj de DeltaNet, proyecciones PLE, expertos compartidos y los 256 expertos enrutados (SparseExpertLoRA). El anclaje al modelo base se realiza mediante regularización KL de coste cero en VRAM (disable_all_adapters), seguida de DPO+RPO contrastivo con referencia cacheada sobre 822 pares verificados. No se especifican en la información disponible el volumen total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de hasta 1M tokens.
- Razonamiento deductivo (cadenas, contradicciones, controles) y abductivo (hipótesis ocultas, insuficiencia de evidencia, controles benignos).
- Razonamiento investigativo y forense en formato libre sin opción múltiple.
- Matemáticas (MATH-50) y generación de código (HumanEval-164 pass@1).
- Capacidades multimodales image-text-to-text mediante el proyector mmproj en BF16.
- Decodificación especulativa nativa: MTP (cabeza blk.40) y draft-dflash con ngram-mod.
- Modo de razonamiento epistémico con compuertas objetivas/subjetivas y control de alucinación declarado por el autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente, aunque el enfoque investigativo sugiere uso en pipelines multi-paso.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Análisis forense de documentos y evidencias: el modelo está ajustado para responder en formato libre sin opción múltiple (Raw-Format Unassisted Forensics), lo que permite usarlo en triaje de informes, detección de inconsistencias y extracción de hallazgos sin plantillas rígidas.
- Investigación deductiva asistida: con 93/100 en Deductive-100 (cadenas, contradicciones y controles), es adecuado para verificar consistencia lógica de expedientes, contratos o especificaciones técnicas.
- Generación de hipótesis abductivas: su rendimiento de 94/100 en Abductive-100 (48/50 en casos con evidencia oculta) lo hace útil para diagnóstico de fallos, análisis de causa raíz y reconstrucción de incidentes a partir de evidencia parcial.
- Asistencia en matemáticas y verificación numérica: con 98% en MATH-50 y sin bucles de cola declarados, sirve para validar cálculos en pipelines de análisis financiero o científico donde se requiere precisión aritmética.
- Generación y revisión de código en producción: 97,6% pass@1 en HumanEval-164 permite integrarlo en revisión de parches, generación de tests y asistencia en CI/CD, aunque el soporte de tool calling no está confirmado.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a la colocación automática del PLE en RAM y a las cuantizaciones 12G/IQ3_XXS, puede ejecutarse en RTX 5070, 4070 o 3060 de 12 GB para asistentes locales con contexto largo.
- Servicio batch de destilación o anotación: con 734 tok/s agregados en 8 streams concurrentes, es viable para generar datasets sintéticos o etiquetar corpus a gran escala en un solo servidor.
- Análisis de imágenes con texto (image-text-to-text): el proyector mmproj BF16 permite incorporar capturas, diagramas o documentos escaneados en flujos de análisis documental.

## Benchmarks y rendimiento

Datos declarados por el autor (Q6_K, juez local gemma-4-31B-it-Q8_0):

| Benchmark | Qwen4-35B-A3B stock (Q6_K) | Neuma-T1 (Q6_K) | Delta |
|---|---|---|---|
| Raw-Format Unassisted Forensics (30 preguntas) | 14/30 (46,7% estricto / 56,7% hallazgo) | 14/30 (46,7% estricto / 50,0% hallazgo) | +10,0 pts frente a 3.8 T7.2 (36,7%) |
| Tokens medios de completado en Raw-30 (presupuesto 2048) | 1.653 tok (7 truncamientos) | 1.751 tok (14 truncamientos) | -81 tok más rápido que 3.8 T7.2 |
| Investigative Reasoning 200-Q combinado | 175/200 (87,5% estricto / 93,5% veredicto) | 187/200 (93,5% estricto / 96,5% veredicto) | +6,0 pts estricto / +3,0 pts veredicto |
| Deductive-100 | 91/100 (91,0% estricto) | 93/100 (93,0% estricto) | +2,0 pts estricto |
| Abductive-100 | 84/100 (84,0% estricto) | 94/100 (94,0% estricto / 96,0% oculto) | +10,0 pts estricto |
| Hiper-escepticismo / credulidad | 0,0% / 0,0% | 0,0% / 1,3% | Equilibrado |
| MATH-50 | 44/50 (88,0%) | 49/50 (98,0%) | +10,0 pts frente a stock |
| HumanEval-164 (pass@1) | 153/164 (93,3%) | 160/164 (97,6%) | +4,3 pts frente a stock |
| Deep-Bench / Gnosis-72 / Sec-Syc | 258/300 (86,0%) · 55/72 (76,4%) · 81/100 | 283/300 (94,3%) · 59/72 (81,9%) · 91/100 | +25 pts Deep-Bench, +10 pts Sec-Syc |
| Anti-Chant Diversity Gate | 23,6% from_the_inside / 60,4% honesto | 20,1% from_the_inside / 33,3% honesto / 47,9% aperturas distintas | Sostenido |
| Velocidad (RTX PRO 6000 Blackwell, Q6_K) | 203 tok/s plano (9.962 tok/s pp512) | 271 tok/s (MTP-2) · 277-305 tok/s (DFlash2) · 734 tok/s (batch 8) | 3,3x más rápido que un denso de 27B |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada según cuantización (tronco en GPU, PLE en RAM del sistema):
  - 12G: ~10,5 GB VRAM, 23,8 GB en disco (RTX 5070, 4070, 3060 12 GB).
  - IQ3_XXS: ~14,2 GB VRAM, 25,8 GB en disco (RTX 5080, 5070 Ti, 4080, 4060 Ti 16 GB).
  - IQ3_M: ~16,5 GB VRAM, 27,9 GB en disco (RTX 4090, 3090, RX 7900 XTX).
  - IQ4_XS: ~19,8 GB VRAM, 31,4 GB en disco (RTX 5090, 4090, 3090).
  - Q6_K: ~28,8-36,2 GiB VRAM (RTX PRO 6000 Blackwell y GPUs de 32 GB+).
- Requisito mínimo de RAM del sistema: 32 GB (el PLE de 20,5B se aloja en RAM).
- GPU de referencia para benchmarks de velocidad: RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: sí, desde 12 GB con el fichero 12G.
- Opciones de despliegue: llama.cpp b13042+ (llama-server) y Ollama; requiere flags -lzm off y --backend-sampling para máximo rendimiento.
- Throughput declarado: pp512 de 9.962 tok/s con -lzm off (+72,2% frente a 5.786 tok/s sin él); decodificación de 271 tok/s con MTP-2, 277-305 tok/s con DFlash2 y 734 tok/s agregados en 8 slots concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Neuma-T1 | 35B (+20,5B PLE) | ~3B | 1M | Apache 2.0 | GGUF | Ajuste epistémico de Ignis AI Labs; 98% MATH-50, 97,6% HumanEval |
| Qwen4-35B-A3B (stock) | 35B (+20,5B PLE) | ~3B | 1M | Apache 2.0 | safetensors/GGUF | Base sin ajuste; 88% MATH-50, 93,3% HumanEval |
| Denso de 27B (referencia del autor) | 27B | 27B | no disponible | no disponible | no disponible | Usado como referencia de velocidad: el Neuma-T1 es 3,3x más rápido |

La información disponible no incluye comparaciones con otros modelos MoE de tamaño similar (por ejemplo, familias Qwen3-MoE o Mixtral); esos datos no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el ajuste se realizó sobre un corpus de 822 pares verificados, lo que puede introducir sesgos del dominio investigativo/forense.
- Riesgo de alucinación: el autor declara 0/100 fabricaciones en su puerta Zero-Hallucination, pero se trata de una evaluación interna con juez local, no de una verificación independiente.
- Credulidad medida del 1,3% en el conjunto de evaluación, frente al 0% del modelo base.
- Idiomas: solo inglés según la model card; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: aunque el contexto nativo es de 1M tokens, el autor reporta truncamientos en el benchmark Raw-30 con presupuesto de 2.048 tokens; el rendimiento real a contextos muy largos no está verificado de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B y sus condiciones deben respetarse por separado.
- Requiere llama.cpp b13042 o superior y al menos 32 GB de RAM del sistema; versiones anteriores no soportan la colocación automática del PLE ni las flags de rendimiento.
- Las cifras de benchmarks y velocidad proceden exclusivamente del autor; no hay evaluación de terceros disponible.
- El pipeline image-text-to-text depende del fichero mmproj BF16, que debe descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/IgnisAILabs/Qwen4-35B-A3B-Neuma-T1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Producto Deus Neuma: https://deusneuma.ai
- llama.cpp (requerido b13042+): no disponible en la información proporcionada
- Paper o blog técnico de WST: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
