# EryriLabs/EryriLabs-cymraeg-1.5-30B-GGUF

## Resumen

EryriLabs Cymraeg 1.5 30B (GGUF) es una cuantización Q4_K_M calibrada con imatrix del modelo EryriLabs Cymraeg 1.5 30B, un ajuste en tres etapas para lengua galesa sobre el modelo base Meta Muse-Glimmer-1.5-30B (licencia Apache 2.0). Lo desarrolla Dwain Barnes bajo el sello EryriLabs y está orientado a prosa galesa natural y fluida en múltiples registros, mutaciones gramaticales (*treigladau*) correctas, terminología del sector público galés y consistencia de registro `ti`/`chi`.

El modelo cuenta con 27.854.794.240 parámetros de pesos completos según los metadatos del Hub y se distribuye como un único archivo GGUF de 15,77 GB con 4,86 bits por peso (BPW), diseñado para caber en una sola GPU de 24 GB. La cuantización conserva Q6_K en las capas `output`, `attn_v` y `ffn_down`, y se generó con llama.cpp b13361.

Su relevancia actual radica en que cubre un hueco poco atendido: modelos abiertos con calidad real en galés (idioma de bajos recursos) que además pueden ejecutarse en hardware de consumo. El autor publica evaluaciones propias (CymraegBench v0.1 y un conjunto de 60 prompts largos ciegos) que muestran mejoras sustanciales frente al modelo base en léxico galés, gramática y traducción legislativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Meta Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (pesos completos, metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el autor verifica ejecución con `-c 16384` en llama.cpp |
| Tipos de cuantizacion | Q4_K_M calibrada con imatrix (Q6_K preservado en `output`, `attn_v`, `ffn_down`); 4,86 BPW |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Meta Muse-Glimmer-1.5-30B, un transformer de aproximadamente 27,85 mil millones de parámetros. Sobre esa base, EryriLabs aplica un post-entrenamiento en galés en tres etapas, todas con datos abiertos permisivos y adaptadores rSLoRA fusionados secuencialmente en FP32 exacto:

1. **Etapa 1, pre-entrenamiento continuado (CPT) en BF16 completo:** rSLoRA con rango 64 (419,2 M de parámetros entrenables en las 52 capas) sobre unos 7,9 M de tokens galeses empaquetados, procedentes de un corpus de 15,5 M de tokens descontaminado con n-gramas de orden 10 y repartido en 10 dominios (Gobierno galés, Senedd, Gobierno británico en galés, prosa del sector público, memorias de traducción, prosa sanitaria NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru). La perplejidad en el conjunto de retención bajó un 25,4 % (5,68 a 4,24).
2. **Etapa 2, SFT de fluidez en BF16 completo:** rSLoRA con rango 32 (209,6 M de parámetros) sobre 3.617 filas conversacionales y de prosa estrictamente fuera del conjunto de evaluación, con prosa autogenerada bajo Apache 2.0, definiciones y ejemplos de TermCymru (OGL v3.0) y datos generados por reglas para mutaciones, sí/no, registro, modismos y diálogos multiturno. La perplejidad de retención cayó un 26,1 % (2,76 a 2,04).
3. **Etapa 3, RPO normalizado por longitud (DPO más anclaje NLL):** rSLoRA con rango 16 (104,8 M de parámetros) sobre 744 pares de preferencia galeses emparejados en longitud, orientados a prosa natural, terminación limpia, mutaciones y consistencia `ti`/`chi`. Precisión máxima de preferencia en retención del 67,4 %, con el mejor punto de control en el paso 90 de 93.

La model card indica que el modelo base usa `--reasoning-effort low` en su plantilla de chat, parámetro empleado en todas las evaluaciones locales del autor.

## Capacidades

- Generación de texto y conversación en galés e inglés, con foco en prosa galesa natural y fluida.
- Manejo de mutaciones galesas (*treigladau*) y consistencia de registro `ti`/`chi`.
- Terminología del sector público galés y traducción de textos legislativos (evaluada con BLEU).
- Razonamiento en galés (suite `Rhesymu` de CymraegBench).
- Conversación multiturno (datos de SFT con diálogos multiturno).
- Modo de razonamiento configurable mediante `--reasoning-effort low` en la plantilla de chat.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp mediante `--jinja`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades de agentes y razonamiento multi-paso: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- **Atención ciudadana en galés:** el modelo puede gestionar conversaciones multiturno con registro `ti`/`chi` consistente y terminología del sector público galés, lo que lo hace adecuado para asistentes de administraciones locales o servicios públicos en Gales.
- **Traducción de textos legislativos y administrativos:** la suite `welsh-legislation-translation` obtiene 63,07 BLEU frente a 54,55 del modelo base, lo que lo hace útil para borradores de traducción de normativa y documentos oficiales con revisión humana posterior.
- **Generación de contenido editorial en galés:** con 0 fugas al inglés en las 60 pruebas largas ciegas y una media de 2.648 caracteres por respuesta, es adecuado para redacción de artículos, recetas, textos de divulgación científica o ficción creativa en galés.
- **Herramientas educativas de lengua galesa:** la mejora de +20 puntos en `welsh-lexicon` y +13 en `welsh-yes-no` respecto al base permite construir ejercicios de vocabulario, gramática y mutaciones con corrección automática.
- **Chatbot bilingüe galés-inglés en una sola GPU:** al caber en 24 GB con cuantización Q4_K_M, permite desplegar un asistente bilingüe en servidores modestos o estaciones de trabajo con RTX 3090/4090.
- **Procesamiento de corpus galeses a escala:** con 16.384 tokens de contexto verificados en llama.cpp, puede resumir o reescribir documentos largos en galés en pipelines por lotes.
- **Evaluación comparativa de modelos para lenguas de bajos recursos:** sirve como referencia reproducible para investigadores que comparan calidad en galés mediante CymraegBench v0.1.

## Benchmarks y rendimiento

Los resultados proceden de las evaluaciones publicadas por el autor en la model card. Todas se ejecutaron con `reasoning_effort = "low"`.

**Fluidez galesa en 60 prompts largos ciegos (`oov.py`):**

| Modelo | Tamaño / ejecución | Desconocidos / 1k | Inglés / 1k | Filas marcadas (/60) | Fugas | Media de caracteres |
|---|---|---:|---:|---:|---:|---:|
| EryriLabs Cymraeg 1.5 30B (Q4_K_M, etapa 3, este archivo) | 15,77 GB (1 GPU de 24 GB) | 6,1 (-48 %) | 3,2 (-56 %) | 49 / 60 | 0 | 2.648 |
| EryriLabs Cymraeg 1.5 30B (etapa 2, Q4_K_M) | 15,77 GB (1 GPU de 24 GB) | 5,7 | 2,6 | 45 / 60 | 0 | 2.727 |
| EryriLabs Cymraeg 30B (Glimmer 1.0, Q4_K_M) | 16,9 GB (1 GPU de 24 GB) | 8,7 | 4,1 | 55 / 60 | 3 | 2.673 |
| Muse Glimmer 1.5 30B (base, UD-Q4_K_XL) | 15,69 GB (1 GPU de 24 GB) | 11,8 | 7,3 | 60 / 60 | 0 | 3.056 |
| EryriLabs Cymraeg 35B-A3B (Qwen 4, IQ4_XS) | 19,6 GB (1 GPU de 24 GB) | 32,3 | 8,1 | 60 / 60 | 0 | 2.732 |

**CymraegBench v0.1, 4 suites principales (400/400 casos, 0 errores):**

| Suite | Base Glimmer 1.5 (UD-Q4_K_XL) | Etapa 2 (Q4_K_M) | Etapa 3 final (Q4_K_M, este archivo) | Mejora vs base |
|---|---:|---:|---:|---:|
| `welsh-lexicon` | 41,0 % | 57,0 % | 61,0 % | +20,0 puntos |
| `welsh-yes-no` | 61,0 % | 71,0 % | 74,0 % | +13,0 puntos |
| `welsh-grammar` | 58,0 % | 69,0 % | 67,0 % | +9,0 puntos |
| `welsh-legislation-translation` (BLEU) | 54,55 | 63,54 | 63,07 | +8,52 BLEU |

**CymraegBench v0.1, referencia de 26 suites (etapa 2 frente al base y versiones anteriores):**

| Modelo (`reasoning_effort = low`) | Global | Razonamiento (`Rhesymu`) | Galés práctico | Traducción (BLEU) |
|---|---:|---:|---:|---:|
| EryriLabs Cymraeg 1.5 30B (etapa 2, Q4_K_M) | 75,42 | 80,21 | 70,63 | 63,54 |
| Muse Glimmer 1.5 30B (base, UD-Q4_K_XL) | 74,59 | 81,19 | 68,00 | 54,55 |
| EryriLabs Cymraeg 30B (Glimmer 1.0, Q8_0, 2 GPU) | 72,36 | 80,61 | 64,11 | 62,22 |
| EryriLabs Cymraeg 30B (Glimmer 1.0, Q4_K_M, 1 GPU) | 71,40 | — | — | 60,71 |
| EryriLabs Cymraeg 35B-A3B (Qwen 4, IQ4_XS, 1 GPU) | 68,20 | — | — | 51,74 |

La model card indica que la etapa 3 añade +4,0 puntos en `welsh-lexicon` y +3,0 en `welsh-yes-no` sobre la etapa 2, y que la RPO normalizada por longitud redujo los bucles de repetición (de 2 a 1) y los cortes por longitud (de 4 a 2) manteniendo 0 fugas y 0 salidas vacías. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- **VRAM estimada:** 15,77 GB para los pesos en Q4_K_M; el autor verifica ejecución en una GPU de 24 GB con `-c 16384 -np 2` dejando margen para la caché KV.
- **GPU recomendadas:** RTX 3090 de 24 GB (verificada localmente por el autor), RTX 4090 de 24 GB; no se documentan pruebas en A100 o H100.
- **GPU de consumo:** sí cabe en tarjetas de 24 GB (3090, 4090); no cabe en GPUs de 16 GB o menos con esta cuantización.
- **Opciones de despliegue:** llama.cpp (`llama-server` con `--jinja --reasoning-effort low -c 16384 -ngl 99`); etiqueta `endpoints_compatible` en el Hub. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CymraegBench global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs Cymraeg 1.5 30B (Q4_K_M, este archivo) | 27,85 B | No disponible (verificado a 16.384 tokens) | 75,42 (etapa 2, 26 suites) | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B (base, UD-Q4_K_XL) | 27,85 B (base) | No disponible | 74,59 | Apache 2.0 | GGUF en Hugging Face |
| EryriLabs Cymraeg 30B (Glimmer 1.0, Q4_K_M) | No disponible | No disponible | 71,40 | Apache 2.0 (según etiquetas del proyecto) | GGUF en Hugging Face |
| EryriLabs Cymraeg 35B-A3B (Qwen 4, IQ4_XS) | No disponible | No disponible | 68,20 | No disponible | GGUF en Hugging Face |

En traducción legislativa, este modelo (63,07 BLEU en la etapa 3) supera al base (54,55) y a la versión Cymraeg 35B-A3B (51,74), y es comparable a la versión Cymraeg 30B con Glimmer 1.0 (60,71 en Q4_K_M y 62,22 en Q8_0).

## Limitaciones y advertencias

- **Sesgos:** no se documentan sesgos específicos; el corpus de entrenamiento se concentra en fuentes del sector público galés y del Gobierno británico, lo que puede sesgar el estilo hacia registros administrativos.
- **Alucinación:** no se publican tasas de alucinación; como todo modelo generativo de 27,85 B, puede inventar datos, especialmente en temas fuera del galés administrativo.
- **Idioma:** solo galés e inglés; el rendimiento en otras lenguas no está evaluado. En las pruebas ciegas del autor aparecen 3,2 palabras en inglés por cada 1.000 caracteres, es decir, fugas residuales al inglés.
- **Contexto:** la model card no especifica la longitud máxima de contexto del modelo; 16.384 tokens es solo la configuración verificada en llama.cpp.
- **Licencia:** Apache 2.0 permite uso comercial, pero la sección 4(d) obliga a preservar la atribución en el archivo `NOTICE` en redistribuciones y obras derivadas; el autor solicita citar a Dwain Barnes (EryriLabs).
- **Cuantización:** el archivo es Q4_K_M (4,86 BPW); el autor recomienda esta cuantización para una sola GPU de 24 GB, pero no se documenta la pérdida de calidad frente a pesos completos.
- **Evaluaciones propias:** todos los benchmarks publicados son del propio autor, con conjuntos propios o CymraegBench v0.1; no hay validación independiente.
- **Plantilla de chat:** requiere `--reasoning-effort low` en la plantilla; un uso con otra configuración puede degradar los resultados observados.
- **Descargas y adopción:** 595 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-1.5-30B-GGUF
- Perfil del autor: https://huggingface.co/EryriLabs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referencia de la model card; no verificado en la búsqueda)
- CymraegBench: https://huggingface.co/BangorAI/cymraeg-bench (referencia de la model card; no verificado en la búsqueda)
- Informes de evaluación: carpeta `eval/cymraegbench-v0.1/` dentro del repositorio del modelo
- llama.cpp: no disponible (no se enlaza en la información proporcionada)
