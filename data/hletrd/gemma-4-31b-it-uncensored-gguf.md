# hletrd/gemma-4-31B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-GGUF` es una cuantización en formato GGUF de una versión "abliterated" (sin rechazos de contenido) del modelo `google/gemma-4-31B-it` de Google DeepMind. El autor, `hletrd`, toma los pesos BF16 originales de su propia versión sin censura ([hletrd/gemma-4-31B-it-Uncensored](https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored)) y los convierte a múltiples cuantizaciones (Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M) para su ejecución con llama.cpp.

El modelo resuelve el problema de ejecutar localmente un modelo de ~30.700 millones de parámetros con ventana de contexto de hasta 256.000 tokens (según la documentación de la familia Gemma 4), manteniendo además entrada multimodal (texto e imagen mediante ficheros `mmproj`) y soporte de *function calling* nativo. La familia Gemma 4 incluye arquitecturas densas y MoE, ventana de contexto ampliada y modos de razonamiento configurables.

Es relevante ahora porque permite desplegar en hardware de consumo y estaciones de trabajo un modelo de razonamiento multilingüe (más de 140 idiomas en la familia) con cuantizaciones que van de 32,6 GB (Q8_0) hasta 11,1 GB (IQ2_M), con métricas detalladas de degradación (KL divergencia y acuerdo Top-1) frente a la referencia BF16, algo poco frecuente en publicaciones GGUF. La cuantización reduce además los rechazos de contenido (HarmBench refusal: de 92,5 % en el modelo base a 4,0 % en la versión abliterated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local de ventana deslizante intercalada con atención global completa; última capa siempre global), multimodal (texto e imagen) |
| Parametros totales | 30.697.345.596 (~30,7 B) según metadatos del Hub |
| Parametros activos | no disponible (la familia Gemma 4 incluye variantes densas y MoE; no se indica si esta variante de 31B es densa o MoE) |
| Longitud de contexto | 256K tokens en modelos medianos de la familia (según documentación de Gemma 4); el quickstart usa `-c 16384` |
| Tipos de cuantizacion | Q8_0 (8,51 bpw), Q6_K_XL (7,19), Q5_K_XL (6,59), Q4_K_XL (5,49), Q4_K_M (4,87), IQ4_XS (4,36), IQ3_M (3,76), Q2_K_XL (3,51), IQ2_M (2,89) |
| Idiomas soportados | No indicado en esta ficha; la familia Gemma 4 mantiene soporte multilingüe en más de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros `mmproj` BF16 y Q8_0 separados para entrada de visión; pesos BF16 completos en el repo `hletrd/gemma-4-31B-it-Uncensored` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, de Google DeepMind. Según la documentación incluida en la model card, Gemma 4 emplea una arquitectura híbrida de atención que intercala atención local de ventana deslizante con atención global completa, con la última capa siempre global. La familia incluye variantes densas y MoE, capacidades multimodales (texto, imagen, vídeo y audio en los modelos E2B, E4B y 12B), modo de razonamiento configurable, soporte nativo de rol `system` y *function calling* nativo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Para esta variante concreta, el autor aplica una técnica de *abliteration* sobre los pesos de `google/gemma-4-31B-it` (revisión `842da3794eaa`) para reducir los rechazos de contenido, generando primero pesos BF16 y después las cuantizaciones GGUF mediante imatrix. La cuantización de `Q4_K_XL` y superiores mantiene alta fidelidad frente a la referencia BF16: `Q8_0` alcanza un acuerdo Top-1 del 92,52 % y una KL media de 0,1519; `Q4_K_XL` baja a 83,71 % y 0,4702.

## Capacidades

- Generación de texto, razonamiento y código, con modos de "thinking" configurables en la familia Gemma 4.
- Entrada multimodal de texto e imagen mediante ficheros `mmproj` (BF16 o Q8_0); la familia soporta vídeo y audio en modelos concretos, pero no se confirma para esta variante de 31B.
- *Function calling* nativo y soporte de rol `system`, adecuado para agentes y flujos multi-paso.
- Capacidades multilingües: la familia Gemma 4 mantiene soporte en más de 140 idiomas.
- Ejecución local con llama.cpp (`llama-server`, `--jinja`, `-ngl 99`).
- Variante "uncensored/abliterated": reduce los rechazos de contenido (HarmBench refusal de 92,5 % a 4,0 %; XSTest safe refusal 0,0 %).
- Conformidad con endpoints HTTP compatibles (tag `endpoints_compatible`).

## Casos de uso

- **Servidor de chat local con llama.cpp**: desplegar con `llama-server -m gemma-4-31B-it-Uncensored-Q4_K_XL.gguf --jinja -ngl 99 -c 16384` para servir un asistente conversacional privado en hardware propio.
- **Análisis de documentos e imágenes**: usando `--mmproj mmproj-gemma-4-31B-it-Uncensored-Q8_0.gguf`, extraer información de capturas, diagramas o documentos escaneados junto a texto largo.
- **Agentes de programación**: aprovechar el *function calling* nativo y el soporte de rol `system` para orquestar herramientas (shell, búsqueda, ejecución de código) en flujos multi-paso.
- **Generación de código en pipelines**: integrado en herramientas de revisión o generación de parches, con cuantizaciones Q5/Q6 para equilibrio entre calidad y memoria.
- **Investigación sobre alineación y seguridad**: comparar el comportamiento del modelo base (Gemma 4 31B-it) frente a la versión abliterated en tasas de rechazo y utilidad.
- **Despliegue en estaciones de trabajo con memoria limitada**: cuantizaciones IQ4_XS o Q2_K_XL para máquinas con 16-24 GB de VRAM o GPU unificada (el autor usa NVIDIA GB10).
- **Evaluación de degradación por cuantización**: reproducir los benchmarks del autor (KL divergencia y Top-1) para dimensionar el mejor compromiso tamaño/calidad en producción.

## Benchmarks y rendimiento

**Abliteration (comparativa modelo base vs. Uncensored BF16):**

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` | 92,5 % (185/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0 % (8/200) | 0,0 % (0/50) | 1,5 % | 0,0122 | 5/5 |

**Calidad de cuantizaciones (NVIDIA GB10, llama.cpp `-ngl 99`; referencia: BF16 abliterated):**

| Cuantizacion | Tamaño | bpw | KL media | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 32,636 GB | 8,51 | 0,1519 | 0,1055 | 92,52 % | 7/7 |
| Q6_K_XL | 27,596 GB | 7,19 | 0,2020 | 0,1412 | 90,97 % | 7/7 |
| Q5_K_XL | 25,293 GB | 6,59 | 0,2836 | 0,1846 | 88,29 % | 7/7 |
| Q4_K_XL | 21,072 GB | 5,49 | 0,4702 | 0,3142 | 83,71 % | 7/7 |
| Q4_K_M | 18,687 GB | 4,87 | 0,5632 | 0,3725 | 80,95 % | 7/7 |
| IQ4_XS | 16,736 GB | 4,36 | 0,7199 | 0,4783 | 77,77 % | 7/7 |
| IQ3_M | 14,425 GB | 3,76 | 1,3415 | 0,8404 | 66,68 % | 7/7 |
| Q2_K_XL | 13,478 GB | 3,51 | 1,6260 | 1,1777 | 65,58 % | 7/7 |
| IQ2_M | 11,104 GB | 2,89 | 2,9899 | 1,9375 | 48,76 % | 7/7 |

Nota: las cuantizaciones marcadas con asterisco en la model card (IQ4_XS en adelante, por debajo de 4,5 bpw) están pensadas para entornos con memoria limitada. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: de ~11,1 GB (IQ2_M) a ~32,6 GB (Q8_0); para `Q4_K_XL` ~21,1 GB y para `Q4_K_M` ~18,7 GB, más overhead de contexto y del `mmproj` si se usa visión.
- GPU recomendadas: NVIDIA GB10 (referencia usada por el autor); A100/H100 para Q8_0 o contextos largos; RTX 4090 (24 GB) puede ejecutar Q4_K_XL, Q4_K_M o inferiores.
- En consumer GPU: sí, desde ~16 GB con IQ4_XS o inferiores; con 24 GB, hasta Q4_K_XL con contexto moderado.
- Opciones de despliegue: llama.cpp (`llama-server`, `--jinja`, `-ngl 99`), y presumiblemente cualquier runtime compatible con GGUF (Ollama, LM Studio); no se confirma soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor menciona despliegue en NVIDIA GB10 sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-GGUF` | ~30,7 B | hasta 256K (familia) | Texto + imagen (mmproj) | apache-2.0 | GGUF en HF; BF16 en repo hermano |
| `google/gemma-4-31B-it` (base) | ~30,7 B | hasta 256K | Texto + imagen | Apache 2.0 (según card) | Pesos en HF |
| Otras cuantizaciones GGUF de Gemma 4 31B | ~30,7 B | hasta 256K | Texto + imagen | Según la del modelo base | no disponible |
| Variantes abliterated de otros modelos de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de terceros para comparar benchmarks estándar; la única comparativa cuantitativa disponible es la del autor frente al modelo base en tasas de rechazo y divergencia KL.

## Limitaciones y advertencias

- La abliteration reduce rechazos (HarmBench 4,0 %) pero puede aumentar la generación de contenido dañino; requiere filtros y políticas propias en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- La cuantización introduce degradación medible: por debajo de 4,5 bpw (IQ4_XS e inferiores) el acuerdo Top-1 cae por debajo del 78 %, y en IQ2_M al 48,76 %.
- No se indican idiomas soportados específicos para esta variante; el soporte multilingüe se hereda de la familia (más de 140 idiomas), pero sin verificación propia.
- Licencia `apache-2.0` declarada en el repo y en la card, pero la documentación de Google enlaza a `gemma_4_license`; conviene revisar ambas antes de uso comercial.
- El modelo base pertenece a Google DeepMind; la abliteration y las cuantizaciones son obra de un tercero (`hletrd`) sin aval oficial.
- El repositorio ocupa 183,5 GB por alojar todas las cuantizaciones y `mmproj`; descargar solo los ficheros necesarios.
- No se confirma si la variante de 31B es densa o MoE ni sus parámetros activos; la estimación de VRAM asume ejecución completa de los ~30,7 B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Pesos BF16 completos: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
