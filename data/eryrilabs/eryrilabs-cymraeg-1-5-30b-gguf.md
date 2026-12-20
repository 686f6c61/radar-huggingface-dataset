# EryriLabs/EryriLabs-cymraeg-1.5-30B-GGUF

## Resumen

EryriLabs Cymraeg 1.5 30B (GGUF) es una cuantización Q4_K_M calibrada con imatrix del modelo EryriLabs Cymraeg 1.5 30B, desarrollado por Dwain Barnes (EryriLabs) a partir del modelo base Meta Muse-Glimmer-1.5-30B (licencia Apache 2.0). Se trata de un ajuste post-entrenamiento en tres etapas orientado al galés (cymraeg) que busca prosa fluida y natural en múltiples registros, mutaciones consonánticas correctas (*treigladau*), terminología del sector público galés y consistencia en el trato formal/informal (`chi`/`ti`).

El modelo cuenta con 27.854.794.240 parámetros en los pesos completos y se distribuye como un único archivo GGUF de 15,77 GB (4,86 bits por peso), diseñado para ejecutarse en una sola GPU de 24 GB con llama.cpp. La cuantización preserva Q6_K en las capas `output`, `attn_v` y `ffn_down`, lo que mantiene la calidad en las proyecciones más sensibles.

Su relevancia radica en que el galés es un idioma de bajos recursos con escasa representación en modelos generalistas; este ajuste demuestra mejoras medibles frente al modelo base en pruebas de léxico, gramática, respuestas sí/no y traducción legislativa, todo ello con datos permisivos y sin APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Meta Muse-Glimmer-1.5-30B; detalles internos del backbone no disponibles) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M calibrada con imatrix (4,86 BPW); Q6_K preservado en `output`, `attn_v` y `ffn_down` |
| Idiomas soportados | Galés (cy) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13361) |

## Arquitectura y entrenamiento

El modelo parte de Meta Muse-Glimmer-1.5-30B, un transformer de aproximadamente 27,85 mil millones de parámetros. El ajuste se realizó en tres etapas secuenciales con rSLoRA, todas fusionadas en FP32 exacto antes de la cuantización:

1. **Stage 1 — Continued Pre-Training (CPT) en galés a BF16 completo:** rSLoRA con r=64 (419,2 M de parámetros entrenables en las 52 capas) sobre unos 7,9 M de tokens gallegos empaquetados, procedentes de un corpus de 15,5 M de tokens decontaminado con n-gramas de 10 y repartido en 10 dominios (Gobierno de Gales, Senedd, Gobierno del Reino Unido en galés, prosa del sector público, memorias de traducción, NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru). La perplejidad en held-out bajó un 25,4 % (5,68 → 4,24).
2. **Stage 2 — SFT conversacional en galés a BF16 completo:** rSLoRA con r=32 (209,6 M de parámetros entrenables) sobre 3.617 filas conversacionales y de prosa estrictamente OOV-clean, generadas sin APIs cerradas (prosa propia Apache 2.0, definiciones y ejemplos de TermCymru bajo OGL v3.0 y datos generados por reglas para mutaciones, sí/no, registro, modismos y diálogos multiturno). La perplejidad de SFT bajó un 26,1 % (2,76 → 2,04).
3. **Stage 3 — RPO normalizado por longitud (DPO + ancla NLL):** rSLoRA con r=16 (104,8 M de parámetros entrenables) sobre 744 pares de preferencia en galés emparejados en longitud, orientados a prosa natural, terminación limpia, mutaciones y consistencia `ti`/`chi`. Precisión máxima en preferencias held-out del 67,4 %, con el mejor checkpoint en el paso 90 de 93.

La cuantización final se realizó con llama.cpp b13361 usando calibración imatrix, lo que permite mantener calidad superior a una Q4_K_M estándar en un archivo de 15,77 GB.

## Capacidades

- Generación de texto en galés e inglés con foco en prosa natural y fluida en múltiples registros.
- Aplicación correcta de mutaciones consonánticas gallegas (*treigladau*), según los datos de entrenamiento por reglas.
- Terminología del sector público galés (Gobierno de Gales, Senedd, TermCymru).
- Consistencia en el registro formal/informal (`chi`/`ti`).
- Traducción, con énfasis en texto legislativo (evaluada con BLEU en CymraegBench).
- Razonamiento y conversación multiturno en galés e inglés.
- Compatibilidad con el chat template de Muse-Glimmer, que admite `--reasoning-effort low`; la model card menciona etiquetas think en el template, aunque no se detallan capacidades de razonamiento extendido.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información disponible.

## Casos de uso

- **Atención al ciudadano en galés:** el modelo puede gestionar conversaciones multiturno en galés con terminología del sector público (Gobierno de Gales, Senedd) gracias a su SFT sobre corpus de esos dominios y a la consistencia de registro `chi`/`ti`, adecuado para servicios bilingües.
- **Redacción administrativa y de políticas públicas:** generación de borradores de prosa administrativa en galés con terminología correcta, usando los datos de TermCymru y prosa del sector público incluidos en el CPT.
- **Traducción de legislación y documentos oficiales:** la evaluación `welsh-legislation-translation` con BLEU 63,07 frente a 54,55 del base indica uso razonable para borradores de traducción legislativa que luego se revisan por traductores humanos.
- **Generación de contenido editorial y creativo en galés:** ficción, artículos y textos de opinión en galés con prosa fluida; la evaluación de 60 prompts largos muestra 2.648 caracteres de media y 0 fugas al inglés.
- **Herramientas educativas de aprendizaje de galés:** ejercicios de mutaciones, respuestas sí/no, modismos y diálogos, aprovechando los datos generados por reglas del SFT; útil para plataformas de aprendizaje de idiomas.
- **Corrección y revisión de estilo en galés:** normalización de registro (`ti`/`chi`), detección de mutaciones incorrectas y mejora de fluidez en textos producidos por otros sistemas o por traductores no nativos.
- **Despliegue local en una sola GPU de 24 GB:** el archivo Q4_K_M cabe en una RTX 3090 con `-c 16384 -np 2`, apto para entornos con requisitos de privacidad donde no se puede usar API en la nube.

## Benchmarks y rendimiento

### Fluidez en galés real: 60 prompts largos ciegos (`oov.py`)

| Modelo | Tamano / Runtime | Desconocidos / 1k | Ingles / 1k | Filas marcadas (/60) | Fugas | Media de caracteres |
|---|---|---:|---:|---:|---:|---:|
| **EryriLabs Cymraeg 1.5 30B (Q4_K_M, Stage 3, este archivo)** | 15,77 GB (1 GPU de 24 GB) | **6,1** (-48 %) | **3,2** (-56 %) | **49 / 60** | **0** | 2.648 |
| EryriLabs Cymraeg 1.5 30B (Stage 2 pre-RPO Q4_K_M) | 15,77 GB (1 GPU de 24 GB) | 5,7 | 2,6 | 45 / 60 | 0 | 2.727 |
| EryriLabs Cymraeg 30B (Glimmer 1.0 Q4_K_M) | 16,9 GB (1 GPU de 24 GB) | 8,7 | 4,1 | 55 / 60 | 3 | 2.673 |
| Muse Glimmer 1.5 30B (base UD-Q4_K_XL) | 15,69 GB (1 GPU de 24 GB) | 11,8 | 7,3 | 60 / 60 | 0 | 3.056 |
| EryriLabs Cymraeg 35B-A3B (Qwen 4 IQ4_XS) | 19,6 GB (1 GPU de 24 GB) | 32,3 | 8,1 | 60 / 60 | 0 | 2.732 |

### CymraegBench v0.1 (4 suites principales, 400/400 casos, `reasoning_effort = low`)

| Suite | Base Glimmer 1.5 (UD-Q4_K_XL) | Stage 2 (Q4_K_M, pre-RPO) | **Stage 3 final (Q4_K_M, este archivo)** | Ganancia vs base |
|---|---:|---:|---:|---:|
| `welsh-lexicon` | 41,0 % | 57,0 % | **61,0 %** | **+20,0 pts** |
| `welsh-yes-no` | 61,0 % | 71,0 % | **74,0 %** | **+13,0 pts** |
| `welsh-grammar` | 58,0 % | 69,0 % | **67,0 %** | **+9,0 pts** |
| `welsh-legislation-translation` (BLEU) | 54,55 | 63,54 | **63,07** | **+8,52 BLEU** |

### CymraegBench completo (26 suites, referencia Stage 2 pre-RPO)

| Modelo (`reasoning_effort = low`) | Global | Razonamiento (`Rhesymu`) | Gales practico | Traduccion BLEU |
|---|---:|---:|---:|---:|
| **EryriLabs Cymraeg 1.5 30B (Stage 2 pre-RPO Q4_K_M)** | **75,42** | **80,21** | **70,63** | **63,54** |
| Muse Glimmer 1.5 30B (base UD-Q4_K_XL) | 74,59 | 81,19 | 68,00 | 54,55 |
| EryriLabs Cymraeg 30B (Glimmer 1.0 Q8_0, 2 GPU) | 72,36 | 80,61 | 64,11 | 62,22 |
| EryriLabs Cymraeg 30B (Glimmer 1.0 Q4_K_M, 1 GPU) | 71,40 | — | — | 60,71 |
| EryriLabs Cymraeg 35B-A3B (Qwen 4 IQ4_XS, 1 GPU) | 68,20 | — | — | 51,74 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** 15,77 GB de pesos en Q4_K_M; con `-c 16384 -np 2` en una RTX 3090 de 24 GB queda margen para la caché KV.
- **GPU recomendadas:** una GPU de 24 GB (RTX 3090 verificada localmente; aplicable también a RTX 4090, A10G, L4 de 24 GB). Para mayor contexto o más paralelismo, A100 40/80 GB o H100.
- **Cabe en GPU consumer:** sí, en RTX 3090 y RTX 4090 (24 GB) con el contexto indicado.
- **Opciones de despliegue:** llama.cpp (`llama-server` con `--jinja --reasoning-effort low -c 16384 -ngl 99`); tag `endpoints_compatible` en el Hub. Otras opciones como vLLM, Ollama o TGI no están documentadas para este archivo.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CymraegBench global | Traduccion BLEU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **EryriLabs Cymraeg 1.5 30B (Q4_K_M)** | 27,85 B | No disponible (ejemplo con 16k) | 75,42 (Stage 2); Stage 3 mejora léxico y sí/no | 63,07 (Stage 3) | Apache 2.0 | GGUF en HF |
| Muse Glimmer 1.5 30B (base) | 27,85 B (base) | No disponible | 74,59 | 54,55 | Apache 2.0 | Base en HF |
| EryriLabs Cymraeg 30B (Glimmer 1.0, Q8_0) | 30 B (aprox.) | No disponible | 72,36 | 62,22 | Apache 2.0 | GGUF en HF |
| EryriLabs Cymraeg 35B-A3B (Qwen 4, IQ4_XS) | 35 B (A3B, MoE) | No disponible | 68,20 | 51,74 | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- **Sesgos:** el corpus de entrenamiento está dominado por fuentes institucionales galesas (Gobierno de Gales, Senedd, NHS), lo que puede sesgar el estilo hacia el registro administrativo; no se documentan análisis de sesgos.
- **Riesgo de alucinación:** no se han publicado evaluaciones de fidelidad factual; como modelo de 27,85 B cuantizado a 4,86 BPW, puede generar datos incorrectos, especialmente en temas especializados.
- **Idioma:** soporte limitado a galés e inglés; el rendimiento en otros idiomas no está documentado.
- **Contexto:** la longitud máxima de contexto del modelo base no se indica; el ejemplo usa 16.384 tokens y no hay garantías por encima.
- **Cuantización:** Q4_K_M introduce pérdida de precisión frente a BF16; la model card no publica comparativa de calidad Q4_K_M frente a Q8_0 o BF16 del Stage 3.
- **Licencia:** Apache 2.0 permite uso comercial, pero la sección 4(d) obliga a preservar la atribución en el archivo `NOTICE` en redistribuciones y obras derivadas; se debe acreditar a Dwain Barnes (EryriLabs).
- **Producción:** el modelo se calibró y evaluó con `reasoning_effort = "low"`; otros valores del template no están evaluados. Los benchmarks son propios del autor y de CymraegBench, no comparativas independientes.
- **Repositorio:** 0 descargas y 0 likes en el momento de la consulta; ecosistema de validación externa limitado.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-1.5-30B-GGUF
- Perfil del autor: https://huggingface.co/EryriLabs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CymraegBench: https://huggingface.co/BangorAI/cymraeg-bench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TermCymru (OGL v3.0): no disponible como enlace directo en la información proporcionada
