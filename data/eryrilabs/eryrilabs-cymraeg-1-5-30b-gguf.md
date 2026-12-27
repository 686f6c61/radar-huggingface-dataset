# EryriLabs/EryriLabs-cymraeg-1.5-30B-GGUF

## Resumen

EryriLabs Cymraeg 1.5 30B (GGUF) es una cuantización `Q4_K_M` calibrada con imatrix del modelo EryriLabs Cymraeg 1.5 30B, un ajuste posterior de tres etapas para galés (cymraeg) sobre el modelo base Meta `Muse-Glimmer-1.5-30B` (licencia Apache 2.0). Lo desarrolla Dwain Barnes dentro de EryriLabs, y su objetivo es producir prosa galesa natural y fluida en distintos registros, con mutaciones consonánticas (*treigladau*) correctas, terminología del sector público galés y consistencia en el tratamiento `ti`/`chi`.

El modelo resuelve un problema concreto y poco cubierto: la mayoría de los LLM generalistas tienen un rendimiento pobre en galés, con alta tasa de palabras desconocidas, fugas al inglés y errores de mutación. Esta variante se ha entrenado exclusivamente con datos abiertos permisivos y se distribuye como un único archivo GGUF de 15,77 GB en `Q4_K_M`, pensado para caber en una sola GPU de 24 GB con ventana de contexto de 16.384 tokens.

Con 27.854.794.240 parámetros en los pesos del Hub y un repo de 16,9 GB, es relevante ahora porque permite desplegar un modelo especializado en una lengua de recursos limitados en hardware de consumo o de gama profesional de una sola tarjeta, sin depender de APIs cerradas, y con betteras medibles frente al modelo base en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Muse-Glimmer-1.5-30B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 27.854.794.240 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor de referencia usado en las instrucciones de despliegue del autor con `-c 16384`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` calibrado con imatrix (4,86 BPW; `Q6_K` preservado en `output`, `attn_v` y `ffn_down`) |
| Idiomas soportados | Galés (`cy`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un solo archivo `EryriLabs-cymraeg-1.5-30B-Q4_K_M.gguf`, 15,77 GB) |

## Arquitectura y entrenamiento

El modelo parte de Meta `Muse-Glimmer-1.5-30B` (Apache 2.0) y se le aplica un post-entrenamiento en tres etapas, todas ellas con datos abiertos permisivos. La información disponible no detalla la arquitectura interna del modelo base (tipo de atención, número de capas exacto más allá de las 52 mencionadas en el adaptador, ni composición de su preentrenamiento original).

Las tres etapas del ajuste posterior son las siguientes. La etapa 1 consistió en un preentrenamiento continuado (CPT) en galés con un rSLoRA de rango 64 (419,2 M de parámetros entrenables en las 52 capas), entrenado en BF16 completo sobre ~7,9 M de tokens galeses empaquetados procedentes de un corpus de 15,5 M de tokens descontaminado con n-gramas de 10, cubriendo 10 dominios (Gobierno galés, Senedd, Gobierno británico en galés, prosa del sector público, memorias de traducción, prosa sanitaria NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru). La perplejidad en held-out de 10 dominios cayó un 25,4 % (5,68 → 4,24). La etapa 2 fue un SFT en galés orientado a fluidez, tras fusionar exactamente en FP32→BF16, con un rSLoRA de rango 32 (209,6 M de parámetros) sobre 3.617 filas conversacionales y de prosa estrictamente OOV-clean, incluyendo prosa autogenerada Apache 2.0, definiciones y ejemplos de TermCymru (OGL v3.0) y datos sintéticos por reglas de mutaciones, preguntas sí/no, registro, modismos y diálogos multiturno. La perplejidad de SFT bajó un 26,1 % (2,76 → 2,04). La etapa 3 aplicó un RPO (DPO con ancla NLL) de longitud normalizada, con un rSLoRA de rango 16 (104,8 M de parámetros) sobre 744 pares de preferencia emparejados en longitud, alcanzando una precisión de preferencia en held-out del 67,4 %.

Como innovación técnica destacable, el autor señala que la etapa 3 (RPO normalizado en longitud) redujo a la mitad los bucles de repetición (de 2 a 1) y los cortes de longitud (de 4 a 2) respecto a la etapa 2, manteniendo 0 fugas y 0 salidas vacías. Además, el modelo se distribuye con una cuantización imatrix que conserva precisión `Q6_K` en capas sensibles (`output`, `attn_v`, `ffn_down`) para maximizar la calidad dentro del presupuesto de 24 GB.

## Capacidades

- Generación de texto en galés e inglés, con especial énfasis en prosa galesa de formato largo y en múltiples registros (ciencia, historia galesa, salud, recetas, tecnología, opinión, ficción creativa).
- Manejo correcto de mutaciones consonánticas (*treigladau*) y consistencia de tratamiento `ti`/`chi`, según las evaluaciones del autor.
- Terminología del sector público galés y traducción legislativa (evaluada con BLEU en CymraegBench).
- Conversación multiturno en galés, con datos de entrenamiento que incluyen diálogos multiturno.
- Razonamiento con esfuerzo ajustable mediante `--reasoning-effort` en la plantilla de chat; las evaluaciones publicadas se ejecutaron con `reasoning_effort = "low"`.
- Generación de prosa larga (promedio de 2.648 caracteres por respuesta en las pruebas de fluidez del autor).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información proporcionada.
- Compatible con el ecosistema `llama.cpp` (formato GGUF) y con endpoints conversacionales (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Generación de contenido editorial en galés: el modelo puede redactar artículos, boletines y textos divulgativos en distintos registros (científico, histórico, salud, opinión) con una ventana de 16.384 tokens y una tasa de palabras desconocidas de 6,1 por cada 1.000 en las pruebas del autor, adecuado para publicaciones y medios en cymraeg.
- Atención al ciudadano en el sector público galés: puede gestionar consultas y respuestas con terminología administrativa y legislativa aprendida en el CPT (Gobierno galés, Senedd, TermCymru) y mantener el tratamiento `ti`/`chi` de forma consistente, lo que reduce la necesidad de revisión lingüística manual.
- Traducción y adaptación legislativa: la evaluación de traducción legislativa con BLEU de 63,07 (frente a 54,55 del base) lo hace utilizable como primera pasada en flujos de traducción de normativa y documentación oficial, con revisión humana posterior.
- Asistentes conversacionales locales en galés: desplegado en una sola GPU de 24 GB con `llama-server`, permite ofrecer un chatbot en galés sin dependencia de APIs externas ni envío de datos a terceros, relevante para administraciones y organizaciones con requisitos de soberanía de datos.
- Herramientas educativas y de aprendizaje de idioma: con capacidades de mutaciones, registro y preguntas sí/no documentadas, puede usarse para generar ejercicios, explicaciones gramaticales y diálogos de práctica en galés.
- Investigación en lenguas de bajos recursos: el pipeline de tres etapas (CPT + SFT + RPO) y los scripts de evaluación incluidos (`eval/cymraegbench-v0.1/`) sirven como referencia reproducible para adaptar un LLM de 30B a una lengua con corpus limitado usando solo datos abiertos permisivos.
- Generación de contenido creativo y ficción en galés: las pruebas de fluidez del autor incluyen ficción creativa con 0 fugas al inglés y 2.648 caracteres de media por respuesta, adecuado para borradores de relatos y guiones.
- Despliegue en entornos con presupuesto de hardware ajustado: al caber en 15,77 GB en un único archivo GGUF, es viable en estaciones de trabajo con una RTX 3090/4090 o GPU profesional de 24 GB, con 16.384 tokens de contexto y dos slots paralelos (`-np 2`).

## Benchmarks y rendimiento

Evaluación de fluidez galesa en 60 prompts largos ciegos (sin solapamiento con benchmarks), según datos del autor:

| Modelo | Tamaño / runtime | Desconocidas / 1k | Inglés / 1k | Filas marcadas (`/60`) | Fugas | Media de caracteres |
|---|---|---:|---:|---:|---:|---:|
| EryriLabs Cymraeg 1.5 30B (`Q4_K_M`, etapa 3, este archivo) | 15,77 GB (1× 24 GB) | 6,1 (-48 %) | 3,2 (-56 %) | 49 / 60 | 0 | 2.648 |
| EryriLabs Cymraeg 1.5 30B (etapa 2 pre-RPO, `Q4_K_M`) | 15,77 GB (1× 24 GB) | 5,7 | 2,6 | 45 / 60 | 0 | 2.727 |
| EryriLabs Cymraeg 30B (Glimmer 1.0 `Q4_K_M`) | 16,9 GB (1× 24 GB) | 8,7 | 4,1 | 55 / 60 | 3 | 2.673 |
| Muse Glimmer 1.5 30B (base `UD-Q4_K_XL`) | 15,69 GB (1× 24 GB) | 11,8 | 7,3 | 60 / 60 | 0 | 3.056 |
| EryriLabs Cymraeg 35B-A3B (Qwen 4 `IQ4_XS`) | 19,6 GB (1× 24 GB) | 32,3 | 8,1 | 60 / 60 | 0 | 2.732 |

CymraegBench v0.1 (`BangorAI/cymraeg-bench`, `--seed 1 --max-cases 100`, `reasoning_effort = low`), verificación de 4 suites principales (400/400 casos, 0 errores, 0 inválidos):

| Suite | Base Glimmer 1.5 (`UD-Q4_K_XL`) | Etapa 2 (`Q4_K_M`, pre-RPO) | Etapa 3 final (`Q4_K_M`, este archivo) | Ganancia vs base |
|---|---:|---:|---:|---:|
| `welsh-lexicon` | 41,0 % | 57,0 % | 61,0 % | +20,0 pts |
| `welsh-yes-no` | 61,0 % | 71,0 % | 74,0 % | +13,0 pts |
| `welsh-grammar` | 58,0 % | 69,0 % | 67,0 % | +9,0 pts |
| `welsh-legislation-translation` (BLEU) | 54,55 | 63,54 | 63,07 | +8,52 BLEU |

Referencia completa de 26 suites de CymraegBench (etapa 2 pre-RPO frente al base y versiones anteriores), según el autor:

| Modelo (`reasoning_effort = low`) | Overall | Razonamiento (`Rhesymu`) | Galés práctico | Traducción BLEU |
|---|---:|---:|---:|---:|
| EryriLabs Cymraeg 1.5 30B (etapa 2 pre-RPO `Q4_K_M`) | 75,42 | 80,21 | 70,63 | 63,54 |
| Muse Glimmer 1.5 30B (base `UD-Q4_K_XL`) | 74,59 | 81,19 | 68,00 | 54,55 |
| EryriLabs Cymraeg 30B (Glimmer 1.0 `Q8_0`, 2× GPU) | 72,36 | 80,61 | 64,11 | 62,22 |
| EryriLabs Cymraeg 30B (Glimmer 1.0 `Q4_K_M`, 1× GPU) | 71,40 | — | — | 60,71 |
| EryriLabs Cymraeg 35B-A3B (Qwen 4 `IQ4_XS`, 1× GPU) | 68,20 | — | — | 51,74 |

Nota: el autor indica que la etapa 3 añade +4,0 pts en `welsh-lexicon` y +3,0 pts en `welsh-yes-no` sobre la etapa 2, lo que eleva en +1,67 pts la media de 3 suites de Galés práctico. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF `Q4_K_M` ocupa 15,77 GB (4,86 BPW); el repo completo es de 16,9 GB. Con 16.384 tokens de contexto y KV cache cabe en una GPU de 24 GB, según el autor, que lo verificó en una RTX 3090 de 24 GB con `-c 16384 -np 2`.
- GPU recomendadas: RTX 3090 (24 GB, verificada por el autor), RTX 4090 (24 GB), y GPU profesionales de 24 GB o más (A100/H100 con holgura amplia). No se proporcionan requisitos para cuantizaciones menores ni para ejecución en CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 3090 y RTX 4090. No se indica viabilidad en tarjetas de 16 GB o menos.
- Opciones de despliegue: `llama.cpp` b13361 (versión usada para cuantizar), `llama-server -m EryriLabs-cymraeg-1.5-30B-Q4_K_M.gguf --jinja --reasoning-effort low -c 16384 -ngl 99`; compatible con endpoints conversacionales según los tags del Hub. No se documentan vLLM, TGI, Ollama ni otros runtimes en la información disponible.
- Latencia y throughput: no disponible (no se publican medidas de tokens por segundo en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento galesa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs Cymraeg 1.5 30B (Q4_K_M, este archivo) | 27,85 B (nombre comercial 30B) | 16.384 (referencia de despliegue) | 6,1 desconocidas/1k; 61 % léxico, 74 % sí/no, 67 % gramática, BLEU 63,07 | Apache 2.0 | GGUF en HF, 1× GPU 24 GB |
| Muse Glimmer 1.5 30B (base `UD-Q4_K_XL`) | no disponible (mismo base, ~30B) | no disponible | 11,8 desconocidas/1k; 41 % léxico, 61 % sí/no, 58 % gramática, BLEU 54,55 | Apache 2.0 | GGUF en HF, 1× GPU 24 GB |
| EryriLabs Cymraeg 30B (Glimmer 1.0 `Q4_K_M`) | no disponible | no disponible | 8,7 desconocidas/1k; overall 71,40 en 26 suites, BLEU 60,71 | Apache 2.0 (heredada del base) | GGUF en HF, 1× GPU 24 GB |
| EryriLabs Cymraeg 35B-A3B (Qwen 4, `IQ4_XS`) | MoE 35B (3B activos por nombre) | no disponible | 32,3 desconocidas/1k; overall 68,20, BLEU 51,74 | no disponible en la información proporcionada | GGUF en HF, 1× GPU 24 GB |

El modelo de este archivo supera al base en todas las métricas galesas publicadas y mejora en traducción legislativa a la versión Glimmer 1.0, con un tamaño de archivo ligeramente inferior (15,77 frente a 16,9 GB).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el entrenamiento con datos del sector público galés puede sobrerrepresentar registros administrativos y formales.
- Riesgo de alucinación: no se publican tasas de fidelidad factual; el modelo está entrenado para fluidez galesa y no se documentan medidas de exactitud factual fuera de CymraegBench.
- Idiomas: soporte limitado a galés e inglés; no hay datos de otros idiomas, y se observa una tasa residual de palabras en inglés de 3,2 por 1.000 en las pruebas del autor.
- Contexto: la referencia de despliegue es de 16.384 tokens (`-c 16384`); no se confirma una longitud nativa mayor en la información disponible.
- Rendimiento no uniforme: la suite `welsh-grammar` baja de 69,0 % en la etapa 2 a 67,0 % en la etapa 3, y la traducción legislativa BLEU baja de 63,54 a 63,07 entre etapas; es decir, la etapa final no mejora todas las métricas.
- Licencia: Apache 2.0 permite uso comercial, pero la sección 4(d) obliga a preservar la atribución en el archivo `NOTICE` en redistribuciones y obras derivadas; el autor solicita citar a Dwain Barnes (EryriLabs).
- Requisitos de prompting: la plantilla de chat espera `--reasoning-effort low` en `llama-server`; las evaluaciones publicadas se hicieron con ese valor y no se garantiza el mismo comportamiento con otros ajustes.
- Cuantización: los resultados corresponden a `Q4_K_M` calibrado con imatrix y `Q6_K` parcial; no se publican resultados para cuantizaciones menores.
- Hardware: no está verificado en GPU de menos de 24 GB ni en ejecución solo CPU; el contexto de 16.384 tokens consume KV cache adicional.
- Trazabilidad de evaluaciones: las cifras de CymraegBench y de fluidez proceden de scripts del propio autor (`oov.py`, `eval/cymraegbench-v0.1/`), no de terceros independientes.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-1.5-30B-GGUF
- Web de EryriLabs (Welsh AI): https://asiant.ai/
- Perfil del autor en Hugging Face: https://huggingface.co/EryriLabs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Benchmark CymraegBench (`BangorAI/cymraeg-bench`): https://huggingface.co/BangorAI/cymraeg-bench
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp
