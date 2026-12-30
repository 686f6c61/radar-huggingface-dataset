# kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt

## Resumen

DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt es una cuantización mixta de precisión del checkpoint oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kataguru (Katajisto, J.) el 24 de diciembre de 2026. Se distribuye como un paquete de 328,64 GiB en formato propio `basalt` (librería basalt-v10.1) e incluye pesos cuantizados en tres niveles (MXFP4, IQ2_XXS e IQ1_M) para los expertos enrutados, junto con la tabla Engram en FP8 completa, el tronco denso en Q8_0, un proyector de visión (`mmproj`) y decodificación especulativa DSpark.

El objetivo del autor es conservar el 100 % de las neuronas del modelo base (35 389 440 neuronas SwiGLU, sin poda REAP ni reducción de anchura) mientras comprime los expertos enrutados a 122,998 GiB y reduce el espacio total necesario para ejecutar un MoE multimodal de contexto de 1 M en un entorno de escritorio con GPUs consumer. Según la model card, está afinado para prosa creativa, corrección de estilo, traducción multilingüe (inglés y finés declarados, con pruebas con 12 sistemas de escritura no latinos) y código/STEM.

Es relevante porque propone una metodología reproducible (QuantWise, publicada en Zenodo con DOI) para cuantizar MoE dispersos sin eliminar neuronas, con una alternativa oficial declarada (`QuantWise-v4.1-Basalt`) y perfiles de VRAM por capa para repartir expertos entre varias GPUs consumer de 16 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso sobre transformer denso con tabla de memoria Engram (40 capas, 384 expertos, dimensión 2 304) y torre de visión ViT (mmproj) |
| Parámetros totales | no disponible (el autor publica recuento de neuronas: 35 389 440 neuronas SwiGLU; el tamaño del repo es de 353,1 GB) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1 048 576 tokens (contexto elástico FP8) |
| Tipos de cuantización | Expertos enrutados en tres niveles: MXFP4, IQ2_XXS e IQ1_M; tronco denso en Q8_0 (GGUF); Engram en FP8; pesos con formato propietario `basalt` |
| Idiomas soportados | inglés (en), finés (fi) y multilingüe; la model card reporta pruebas de traducción desde ZH, RU, AR, KA, HY, AM, MY, KM, TH, TA, HI y EL hacia finés |
| Licencia | MIT |
| Formato de pesos | `basalt` (librería basalt-v10.1), con componentes GGUF para el tronco denso, `mmproj` para visión y perfiles binarios de expertos ordenados por VRAM |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214`: 40 capas con 384 expertos por capa y dimensión 2 304, sin poda ni pérdida de anchura. La cuantización se aplica por filas de neurona ("global neuron-row mixed quantization"): en `gate`/`up` los expertos se reparten entre MXFP4 (5,17 % de las neuronas, repack bit-exacto con 0,0 de error), IQ2_XXS (19,30 %) e IQ1_M (75,54 %); en `down_proj` se conservan 1 164 expertos en MXFP4 bit-exacto y 14 196 en IQ1_M. Incluye un firewall con `fw_alpha = 0.0` y prioridad 1,5× para literatura creativa, según la nota del autor. Los expertos enrutados ocupan 122,998 GiB.

El resto del paquete son la tabla Engram en FP8 (188,833 GiB, leída en streaming `O_DIRECT` desde NVMe), el tronco denso en Q8_0 (8,445 GiB, con un ajuste de "de-censoring" quirúrgico en `V_core` que el autor describe como ortogonal a la seguridad), visión ViT/mmproj (0,905 GiB), DSpark para decodificación especulativa con factor 8 (7,429 GiB) y un perfil de 41 carriles por expertos de 61,5 KiB. El autor no detalla el entrenamiento del modelo base; sí publica la metodología QuantWise (Zenodo DOI 10.5281/zenodo.25586970) y un artículo sobre steering de router (DOI 10.5281/zenodo.25561145).

## Capacidades

- Generación de texto en inglés y finés, con soporte multilingüe (la model card cita 12 sistemas de escritura no latinos probados hacia finés).
- Prosa creativa y ficción literaria, con un control "slider" de creatividad del runtime Kide v3 (`/v1/creativity`, 0-100 %).
- Corrección y edición de estilo (inglés-inglés y finés-finés): gramática, fraseo, precisión factual y morfología finlandesa.
- Traducción de capítulos o libros completos aprovechando el contexto de 1 M tokens.
- Programación y tareas STEM (el autor reporta conservación del 98,53 % de la "energía" STEM/código en MXFP4).
- Comprensión de imagen-texto mediante el proyector ViT (`image-text-to-text` en el pipeline tag).
- Contexto largo habilitado por el contexto elástico FP8 de 1 048 576 tokens.
- Decodificación especulativa DSpark (factor 8) integrada en el paquete.

## Casos de uso

- **Edición literaria y proofreading en finés**: el modelo corrige gramática, morfología y estilo en una sola pasada sin mezclar alfabetos (el autor reporta 82,9 % en `ultra_tricky_nouns` y 0/120 de "bleed" a escrituras CJK o cirílicas). Encaja porque no tiene neuronas podadas, a diferencia de checkpoints afines más agresivos.
- **Traducción de libros completos**: con 1 048 576 tokens de contexto se pueden cargar capítulos enteros y mantener terminología coherente entre capítulos; el autor reporta 29/30 traducciones semánticamente correctas desde 12 escrituras no latinas.
- **Escritura de ficción asistida**: el control de creatividad 0-100 % del runtime permite ajustar el registro del texto sin reentrenar, útil en herramientas de escritura de novelas y relatos.
- **Asistente general de visión y texto**: la torre ViT de 0,905 GiB permite describir imágenes, extraer texto y responder preguntas sobre capturas en el mismo pipeline que la generación de texto.
- **Asistencia a programación en equipos con varias GPUs consumer**: con el perfil de expertos de 41 carriles y `gpu-mode=peer`, el modelo se puede repartir entre tres GPUs de 16 GB (48 GiB) y un host de 122 GiB de RAM, escenario que el autor demuestra en una máquina con RTX 5070 Ti y dos RTX 5060 Ti.
- **Búsqueda y resumen de corpus largos**: el tronco en Q8_0 con Engram en streaming desde NVMe permite procesar documentos extensos sin cargar los 328 GiB en memoria, a cambio de depender de la SSD.
- **Aplicaciones de escritorio con requisitos de licencia permisivos**: la licencia MIT permite uso comercial e integración en productos propietarios, lo que encaja en herramientas locales de redacción.

## Benchmarks y rendimiento

La model card solo incluye fragmentos de una tabla comparativa, sin métricas completas ni el nombre del resto de modelos frente a los que compara. Los resultados disponibles:

| Métrica | Valor reportado |
|---|---|
| Carga en frío desde NVMe | 33,9 s (133,3 GiB residentes, 17 GiB de RAM libres, 0 swap) |
| `Kotus-200` (finés) | no disponible (la fila está truncada en el texto proporcionado) |
| `ultra_tricky_nouns` (morfología finés) | 82,9 % frente a 77,1 % en `v1` |
| "Energía" creativa conservada en MXFP4 | 98,94 % |
| "Energía" STEM/código conservada en MXFP4 | 98,53 % |
| Traducción desde 12 escrituras no latinas a finés | 29/30 correctas semánticamente |
| Mezcla de escrituras detectada | 0/120 |
| Hot-16 SwiGLU MSE frente a `v1` | 2,67× menor al mismo presupuesto de 123,000 GiB |
| Rendimiento de la versión `QuantWise-v4.1-Basalt` | 34,7-51,6 tok/s (hasta +78 % frente a esta versión) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible. Las cifras son mediciones declaradas por el autor sobre la máquina BIGIPA (1× RTX 5070 Ti + 2× RTX 5060 Ti, 48 GiB de VRAM, 122 GiB de RAM), con `kv=fp8`, `spec=8` y `images=on`.

## Requisitos de hardware

- **VRAM/UMA recomendada**: el autor ejecuta la configuración completa con 48 GiB de VRAM en tres GPUs de 16 GB más 122 GiB de RAM; la carga en frío deja 133,3 GiB residentes entre GPU y RAM. El paquete ocupa 328,64 GiB en disco y el repositorio 353,1 GB.
- **Por componente**: expertos enrutados 122,998 GiB, Engram FP8 188,833 GiB (streaming desde NVMe), tronco denso 8,445 GiB, DSpark 7,429 GiB, visión 0,905 GiB.
- **GPUs probadas**: RTX 5070 Ti 16 GB y RTX 5060 Ti 16 GB (arquitectura Blackwell, etiqueta `blackwell` en las etiquetas del modelo). El autor no informa pruebas en A100, H100 ni RTX 4090.
- **GPU consumer**: sí, siempre que se reparta entre varias tarjetas de 16 GB; no cabe en una sola GPU consumer de 16-24 GB.
- **Despliegue**: runtime Basalt v10.1 (`kide-v3`, `0-sgd`), con soporte para `gpu-mode=peer`, `kv=fp8`, `spec=8`, `images=on` y carga via `O_DIRECT` desde NVMe. No se menciona vLLM, llama.cpp, Ollama ni TGI como compatibles con este paquete.
- **Latencia y throughput**: carga en frío de 33,9 s desde NVMe; la versión `v4.1` declara 34,7-51,6 tok/s, un 59-78 % más rápida que `v2`, por lo que el throughput exacto de esta versión no está en el texto disponible.

## Comparativa con modelos similares

| Modelo | Formato y tamaño | Poda | Expertos enrutados | Licencia | Notas |
|---|---|---|---|---|---|
| `QuantWiseV2-MXFP4-123GiB.basalt` (este) | basalt, 328,64 GiB | 0 % | 122,998 GiB, 3 niveles | MIT | Con Engram FP8, visión y DSpark |
| `QuantWise-v4.1-Basalt` | basalt, no disponible | 0 % | 2,24× expertos por capa en VRAM | no disponible | Recomendado por el autor; +59 % a +78 % más rápido y contexto de 1 M |
| `SpitTake-58Gb` | checkpoint de 58-72 GiB | agresiva | no disponible | no disponible | Orientado a STEM/código, con pérdida de neuronas creativas según la model card |
| Base oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214` | no disponible | 0 % | no disponible | no disponible | Punto de partida sin cuantizar |

La model card no incluye comparativas con modelos de otros autores además de los citados.

## Limitaciones y advertencias

- El propio autor recomienda una versión posterior (`QuantWise-v4.1-Basalt`) con 40/40 capas de menor MSE en validación, más expertos por capa en VRAM y un 59-78 % más de velocidad; esta versión `v2` es por tanto una referencia intermedia.
- La ejecución depende de un runtime propietario del autor (`basalt-v10.1`, `kide-v3`) poco extendido; no hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI.
- El rendimiento depende de la SSD NVMe: la tabla Engram de 188,833 GiB se lee en streaming `O_DIRECT` y no se mantiene en VRAM.
- La cuantización IQ1_M cubre el 75,54 % de los expertos `gate`/`up` y 14 196 expertos de `down_proj`; por debajo de MXFP4 la fidelidad numérica se degrada y el propio autor solo garantiza bit-exactitud en el subconjunto MXFP4.
- El tronco denso incorpora una variante de-censurada del GGUF del autor, sin detallar el impacto en filtros de seguridad; en producción conviene verificar el comportamiento en temas sensibles.
- Riesgo de alucinación factual no cuantificado: la model card menciona "0 geographic entity hallucinations" en una prueba concreta de traducción, pero no reporta benchmarks generales ni tasas de alucinación.
- Idiomas verificados: inglés y finés; el multilingüe se apoya en pruebas de traducción hacia finés, no en evaluación de generación en cada idioma.
- Hash de seguridad de cuantización ligado a un imatrix recortado y a perfiles específicos (`mxfp4_zsign`, `snake8`), por lo que mezclar perfiles puede invalidar los resultados declarados.
- Las mediciones de latencia y calidad provienen del autor y no hay evidencia independiente publicada.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWiseV2-MXFP4-123GiB.basalt
- Versión recomendada QuantWise-v4.1-Basalt: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt
- Metodología QuantWise (Zenodo): https://doi.org/10.5281/zenodo.25586970
- Artículo sobre steering de router, Kide Part III (Zenodo): https://doi.org/10.5281/zenodo.25561145
- Artículo QuantWise v4.1 (Zenodo): https://doi.org/10.5281/zenodo.25700661
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (sin URL directa en la información disponible)
