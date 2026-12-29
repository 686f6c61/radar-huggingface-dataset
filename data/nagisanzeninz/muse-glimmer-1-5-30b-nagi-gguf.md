# nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Nagi-GGUF es un repositorio de cuantizaciones GGUF del modelo base Muse-Glimmer 1.5 30B (desarrollado por meta-models) creado por el usuario nagisanzeninz bajo la metodología propia NAGI-QUANT. El modelo original ronda los 27.850 millones de parámetros (etiquetado comercialmente como 30B) y está orientado a tareas de razonamiento matemático y generación de código, con formato conversacional. El repositorio publica dos builds de precisión mixta: NAGI v3 Omega (4,492 bpw, 14,5655 GiB) y NAGI v2 IQ2_XXS (3,095 bpw, 10,0346 GiB).

La relevancia inmediata de este repositorio es técnica: demuestra cuantizaciones de 4 bits y 2 bits compatibles con llama.cpp sin modificar, sin kernels personalizados ni destilación, y con compatibilidad bit a bit con `mmproj` y `DFlash-2` del modelo base. Según los datos del autor, la build de 4 bits reduce la divergencia KL respecto a BF16 entre 2,8× y 5,7× frente a la referencia Unsloth UD-Q4_K_XL, manteniendo el perplexity de WikiText-2 a +0,89 % de BF16.

El repositorio acumula 13.474 descargas y 13 likes, está creado el 23 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con un tamaño total de 80,5 GB (incluye pesos, gráficas y artefactos de evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits mixed-precision NAGI v3 Omega (4,492 bpw) y 2 bits IQ2_XXS NAGI v2 (3,095 bpw); imatrix |
| Idiomas soportados | no disponible |
| Licencia | other (licencia del modelo base no especificada en los metadatos) |
| Formato de pesos | GGUF (stock, compatible con llama.cpp sin modificar) |
| Tamaño repo | 80,5 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| Cuantizado por | nagisanzeninz |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de bloque, atención, capas, tamaño de vocabulario ni contexto máximo). Los metadatos Solo indican que es un modelo de 27.854.794.240 parámetros, etiquetado como `base_model: meta-models/Muse-Glimmer-1.5-30B`, con relación `quantized`. El pipeline declarado es `text-generation` y la nomenclatura de los builds hace referencia a módulos `mmproj` y `DFlash-2`, lo que sugiere soporte multimodal y decodificación especulativa en el modelo base, aunque la model card no detalla su funcionamiento.

En cuanto al proceso de cuantización, el autor declara cero pasos de destilación (0 OPKL) y cero kernels personalizados: las builds se ejecutan en `llama.cpp` sin parches. NAGI v3 Omega emplea precisión mixta con 4,492 bpw efectivos y matriz de importancia (imatrix); NAGI v2 emplea cuantización IQ2_XXS de 3,095 bpw. El informe metodológico se publica como paper PDF y pruebas formales en Lean en el repositorio GitHub nagi-quant, con un DOI en Zenodo. No se describen datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat, según el pipeline declarado.
- Razonamiento matemático y de competición, respaldado por las evaluaciones OOD AIME / Olympiad citadas.
- Generación y resolución de código, evaluada con EvalPlus, HumanEval+, LiveCodeBench y MBPP+.
- Seguimiento de instrucciones con formato estricto, evaluado mediante IFEval (prompt e instrucciones).
- Compatibilidad con decodificación especulativa `DFlash-2` del modelo base (según el aviso de compatibilidad bit a bit).
- Compatibilidad con `mmproj` del modelo base, lo que indica soporte multimodal si se acompaña del proyector correspondiente.
- No se documentan tool calling, function calling, capacidades de agentes, multilingüismo ni modos explícitos de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Asistente de código en local: la build de 4 bits obtiene 84,47 % en EvalPlus avg@3 y 88,56 % en LiveCodeBench según el autor, por lo que es adecuada para completar y revisar código en entornos de desarrollo con GPU de 24 GB.
- Resolución de problemas matemáticos de nivel de competición: la evaluación OOD AIME / Olympiad (71,88 %) la sitúa como opción para generación de soluciones razonadas y verificación de pasos en pipelines de investigación.
- Evaluación de técnicas de cuantización: el repositorio incluye resultados pares frente a Unsloth UD-Q4_K_XL (KL, perplexity, Top-1 en WikiText-2 y C4), útil como base para reproducir experimentos de compresión de modelos.
- Inferencia en equipos con 12 GB de VRAM o 16 GB de memoria unificada usando la build de 2 bits (10,03 GiB) para tareas de generación de texto y código no críticas.
- Atención al cliente o generación conversacional con formatos estrictos: el modelo cumple IFEval strict prompt en el 91,47 % de los casos según la evaluación del autor, apto para salidas estructuradas y plantillas JSON.
- Despliegue en infraestructura con llama.cpp: los GGUF son compatibles con endpoints estándar (`endpoints_compatible`), lo que permite servirlos desde servidores autoalojados sin modificar el runtime.
- Benchmarking de decodificación especulativa: la compatibilidad declarada con `DFlash-2` permite comparar throughput con y sin borradores especulativos en el mismo entorno H200 (`-np 48`, ~341 tok/s en LiveCodeBench según el autor).

## Benchmarks y rendimiento

Según los datos comparativos publicados por el autor entre NAGI v3 Omega (4,492 bpw) y Unsloth UD-Q4_K_XL (4,608 bpw aproximados, 14,6090 GiB), con prompts y semillas emparejados en llama.cpp:

| Benchmark | NAGI v3 Omega | Unsloth UD-Q4_K_XL | Diferencia |
|---|---|---|---|
| EvalPlus avg@3 | 84,47 % | 84,10 % | +0,37 pp |
| EvalPlus pass@3 | 87,43 % | 87,80 % | −0,37 pp |
| HumanEval+ avg@3 | 92,78 % | 92,07 % | +0,71 pp |
| LiveCodeBench (201 pares) | 88,56 % | 84,08 % | +4,48 pp |
| LiveCodeBench Hard | 77,78 % | 66,67 % | +11,11 pp |
| IFEval strict prompt | 91,47 % | 90,72 % | +0,74 pp |
| IFEval strict inst. | 94,25 % | 93,94 % | +0,31 pp |
| OOD AIME / Olympiad (64) | 71,88 % | 70,31 % | +1,56 pp |
| OOD MBPP+ (64) | 89,06 % | 92,19 % | −3,12 pp |
| WikiText-2 Top-1 | 94,34 % | 90,88 % | +3,46 pp |
| C4 Top-1 | 94,45 % | 89,80 % | +4,65 pp |
| WikiText-2 perplexity | 6,7686 | 6,8984 | −1,88 % (menor) |
| WikiText-2 KL vs BF16 | 0,01927 | 0,05309 | −63,7 % |
| C4 KL vs BF16 | 0,01753 | 0,05379 | −67,4 % |
| FineWeb-Edu KL | 0,01463 | 0,04460 | −67,2 % |
| Harmony math KL | 0,01826 | 0,10361 | −82,4 % |
| Harmony code KL | 0,04237 | 0,12502 | −66,1 % |
| KL medio global | 0,01897 | 0,06479 | −70,7 % |

En la prueba LiveCodeBench con presupuesto de 1.500 s en H200 (`-np 48`), NAGI v3 Omega completó 284/335 problemas a 341 tok/s sin bucles de repetición, frente a 204/335 a 248 tok/s y un bucle en la build de Unsloth. Los intervalos de confianza al 95 % para las diferencias externas emparejadas (pp) se publican en la model card: EvalPlus avg@3 −0,71 a +1,48, IFEval strict prompt −1,48 a +2,97, LiveCodeBench −0,50 a +9,45, AIME/Olympiad +1,56 pp con 46/64 frente a 45/64. Para la build NAGI v2 de 2 bits, el autor declara que supera a Unsloth UD-IQ2_XXS en EvalPlus, LiveCodeBench, Gold avg@5, exactitud OOD (+2,34 pp) y KL respecto a BF16 (−14,2 %), sin cifras absolutas completas en la información disponible.

No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,03 GiB para la build NAGI v2 IQ2_XXS (2 bits) y 14,57 GiB para NAGI v3 Omega (4 bits); el tamaño del repositorio, 80,5 GB, incluye todos los artefactos y no equivale a un único archivo de pesos.
- Memoria unificada: según el autor, la build de 2 bits está pensada para 12 GB de VRAM o 16 GB de memoria unificada.
- GPU de referencia en las evaluaciones: NVIDIA H200 con `-np 48` para el test LiveCodeBench de 1.500 s a 341 tok/s (NAGI v3 Omega) y 248 tok/s (Unsloth UD-Q4_K_XL).
- Consumer GPU: la build de 4 bits cabe en GPUs con 24 GB (por ejemplo, RTX 4090 o RTX 3090) con margen para contexto; la de 2 bits cabe en GPUs de 12 GB y en equipos Apple con 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp sin parches; el repositorio no indica soporte explícito de vLLM, Ollama, TGI ni de endpoints compatibles salvo la etiqueta `endpoints_compatible` de los metadatos del Hub.
- Latencia y throughput: 341 tok/s con NAGI v3 Omega y 248 tok/s con UD-Q4_K_XL en H200 según la model card; no se publican cifras para GPUs consumer ni para la build de 2 bits.

## Comparativa con modelos similares

| Aspecto | NAGI v3 Omega (4,492 bpw) | Unsloth UD-Q4_K_XL | NAGI v2 IQ2_XXS (3,095 bpw) | Unsloth UD-IQ2_XXS |
|---|---|---|---|---|
| Modelo base | Muse-Glimmer 1.5 30B | Muse-Glimmer 1.5 30B | Muse-Glimmer 1.5 30B | Muse-Glimmer 1.5 30B |
| Parametros | ~27,85 B | ~27,85 B | ~27,85 B | ~27,85 B |
| Tamaño del archivo | 14,5655 GiB | 14,6090 GiB | 10,0346 GiB | no disponible |
| Bits por peso | 4,492 bpw | no disponible | 3,095 bpw | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| KL medio vs BF16 | 0,01897 | 0,06479 | no disponible | no disponible |
| EvalPlus avg@3 | 84,47 % | 84,10 % | no disponible (líder declarado) | no disponible |
| LiveCodeBench | 88,56 % | 84,08 % | no disponible | no disponible |
| Licencia | other | no disponible | other | no disponible |
| Disponibilidad | HF nagisanzeninz | HF Unsloth | HF nagisanzeninz | HF Unsloth |

No hay comparativas publicadas en la información disponible frente a modelos base distintos (Llama, Qwen, Mistral u otros de tamaño similar).

## Limitaciones y advertencias

- Sesgos: la información disponible no documenta análisis de sesgos del modelo base ni de las builds cuantizadas.
- Riesgo de alucinación: no se publica evaluación de alucinación; los resultados de IFEval, EvalPlus y LiveCodeBench no cubren generación factual en abierto.
- Limitaciones de contexto e idioma: la longitud de contexto máxima no está publicada y la lista de idiomas soportados figura como "no disponible"; la evaluación publicada está centrada en inglés técnico.
- Licencia: la licencia es "other" y no se detalla en los metadatos del repositorio; el uso comercial depende de los términos del modelo base `meta-models/Muse-Glimmer-1.5-30B`, que no aparecen descritos en la información disponible.
- Significancia estadística: la propia model card indica que los intervalos de confianza al 95 % de las diferencias externas en EvalPlus, IFEval y LiveCodeBench solapan cero (salvo LiveCodeBench Hard, que roza 0,00), por lo que las mejoras en tareas downstream son modestas frente a la reducción de divergencia KL.
- Reproductibilidad: los resultados de LiveCodeBench dependen de un presupuesto de 1.500 s en H200 con `-np 48`; las cifras de throughput no son extrapolables a otros equipos.
- Build de 2 bits: la cuantización IQ2_XXS introduce una pérdida de calidad mayor que la de 4 bits; el autor solo publica comparativas parciales frente a Unsloth UD-IQ2_XXS.
- Fecha: el repositorio y el modelo base aparecen con fechas de creación de diciembre de 2026, lo que debe considerarse al verificar procedencia y mantenimiento.
- No se revelan datos de entrenamiento, evaluación de seguridad ni comportamiento en dominios no técnicos; no se recomienda su uso en producción sin validación propia sobre el corpus objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Descarga NAGI v3 Omega (4,49 bpw): https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Nagi-v3-Omega-NearLossless-4p50bpw.gguf
- Descarga NAGI v2 IQ2_XXS (2 bits): https://huggingface.co/nagisanzeninz/Muse-Glimmer-1.5-30B-Nagi-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Nagi-v2-IQ2_XXS.gguf
- Repositorio GitHub NAGI-QUANT: https://github.com/nagisanzenin/nagi-quant
- Informe PDF (teoría v2): https://github.com/nagisanzenin/nagi-quant/blob/main/paper/nagi_quant_theory_v2.pdf
- Índice de experimentos: https://github.com/nagisanzenin/nagi-quant/blob/main/experiments/INDEX.md
- Pruebas formales en Lean: https://github.com/nagisanzenin/nagi-quant/tree/main/formal
- Página de investigación: https://nagisanzenin.github.io/research/nagi-quant/
- BibTeX: https://nagisanzenin.github.io/research/nagi-quant/citation.bib
- Zenodo (v2): https://doi.org/10.5281/zenodo.25680328
- Zenodo (citación NAGI v3): https://doi.org/10.5281/zenodo.25729028
