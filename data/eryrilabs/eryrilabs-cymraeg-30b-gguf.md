# EryriLabs/EryriLabs-cymraeg-30B-GGUF

## Resumen

EryriLabs Cymraeg 30B (GGUF) es una versión cuantizada en formato GGUF del modelo EryriLabs Cymraeg 30B, un ajuste posterior (post-training) en galés de Muse-Glimmer-30B (Apache 2.0) desarrollado por Dwain Barnes bajo el sello EryriLabs. El objetivo es ofrecer prosa en galés fluida y multirregistro, con mutaciones consonánticas naturales (*treigladau*), terminología del sector público galés y consistencia en el registro `ti`/`chi`. La distribución concreta analizada aquí es la cuantización Q4_K_M, un único archivo de 16,9 GB que cabe en una GPU de 24 GB.

El modelo base Muse-Glimmer-30B tiene 27.854.794.240 parámetros (aproximadamente 27,85 mil millones), y la cuantización Q4_K_M se ha generado con `llama.cpp` b12065. El repositorio está etiquetado como compatible con endpoints, conversacional y de generación de texto, con soporte declarado para galés (cy) e inglés (en) y licencia Apache 2.0.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos de tamaño medio-alto con calidad real en galés, un idioma de bajos recursos, y con resultados reproducibles publicados en CymraegBench v0.1 (71,40 global en Q4_K_M, frente a 70,64 del modelo base sin post-entrenamiento en galés). Todo ello con un pipeline de entrenamiento documentado en tres etapas y con datos permisivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer-30B; no se detalla en la información proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens verificados en la prueba local (`-c 65536`); el quickstart usa 16.384 |
| Tipos de cuantizacion | GGUF Q4_K_M (16,9 GB); se menciona también Q8_0 (29,6 GB) en la comparativa de benchmarks |
| Idiomas soportados | Galés (cy), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`EryriLabs-cymraeg-30B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B (tipo de transformer, mecanismos de atención, etc.), por lo que este apartado se limita a lo documentado en la model card. El modelo es un post-entrenamiento en galés del base Muse-Glimmer-30B y el pipeline consta de tres etapas:

1. **Etapa 1 — Pre-entrenamiento continuado (CPT) en galés:** 15,5 millones de tokens empaquetados en bloques de 1.536 tokens, decontaminados con n-gramas de 10 contra CymraegBench, procedentes de 10 dominios galeses limpios (Gobierno de Gales, Senedd, Gobierno del Reino Unido en galés, prosa del sector público, memoria de traducción, prosa de información al paciente del NHS/Cwm Taf, transcripciones orales del norte y del sur, y TermCymru). La perplejidad de validación en galés sobre 10 dominios bajó un 25,1 % (de 5,59 a 4,19).
2. **Etapa 2 — SFT en galés orientado a fluidez:** 3.617 filas conversacionales y de prosa en galés, estrictamente limpias de solapamiento (OOV-clean) y sin APIs cerradas, combinando prosa autogenerada con Glimmer bajo Apache 2.0, definiciones y ejemplos de TermCymru bajo OGL v3.0, y datos generados por reglas sobre mutaciones, sí/no, registro, modismos y conversaciones multiturno.
3. **Etapa 3 — RPO calibrado con normalización de longitud (DPO + ancla NLL):** 744 pares de preferencia emparejados por longitud, combinando prosa galesa on-policy limpia frente a marcada y contrastes de mutaciones y registro `ti`/`chi` de OGL v3.0, con una precisión de preferencia del 93,5 % en el conjunto de validación.

La cuantización Q4_K_M se generó con `llama.cpp` b12065 y está pensada para ejecutarse en una única GPU de 24 GB.

## Capacidades

- Generación de texto en galés e inglés, con foco en prosa galesa fluida y multirregistro.
- Manejo de mutaciones consonánticas galesas (*treigladau*) y consistencia en el registro formal/informal (`ti`/`chi`).
- Terminología del sector público galés (Gobierno de Gales, Senedd, NHS, TermCymru).
- Razonamiento con modo de esfuerzo configurable (`--reasoning-effort`, evaluado en `low`), con etiquetas think.
- Conversación multiturno (etiqueta `conversational` en el Hub).
- Traducción galés-inglés e inglés-galés (evaluada con BLEU en CymraegBench).
- Matemáticas en galés (suite `mgsm-cy` con 95,0 % en Q4_K_M).
- Comprensión lectora y sentido común en galés (ARC en galés, COPA-cy).
- Resumen y seguimiento de instrucciones en galés (suite `ccc-crynhoi-dyfynnu` con 96,7 %).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, audio ni tool calling/function calling en la información disponible.

## Casos de uso

- **Redacción administrativa en galés para el sector público:** el modelo está entrenado con prosa del Gobierno de Gales, la Senedd y TermCymru, por lo que puede generar borradores de comunicados, circulares y documentos oficiales con terminología consistente y registro formal (`chi`).
- **Traducción y localización inglés-galés:** con un BLEU de 60,71 en CymraegBench Q4_K_M, es adecuado para primeras traducciones y localización de contenidos web o documentación, siempre con revisión humana posterior.
- **Atención al ciudadano en galés:** gracias a su ventana de contexto de hasta 65.536 tokens y su naturaleza conversacional, puede gestionar conversaciones multiturno con historial largo en servicios públicos bilingües.
- **Generación de material didáctico y ejercicios de galés:** las suites de gramática (64,0 %), modismos (`ccc-priod-ddull` 90,6 %) y registro (`welsh-registers` 85,0 %) lo hacen útil para crear ejercicios, ejemplos de mutaciones y prácticas de redacción.
- **Resumen de documentos largos en galés:** la suite de resumen y seguimiento de instrucciones (`ccc-crynhoi-dyfynnu`, 96,7 %) y la ventana de 65.536 tokens permiten resumir informes, actas o expedientes extensos.
- **Investigación en PLN para lenguas de bajos recursos:** el pipeline de entrenamiento documentado y los resultados reproducibles en CymraegBench lo convierten en una referencia para experimentos de post-entrenamiento en galés.
- **Asistente conversacional local en una sola GPU de 24 GB:** con 17,5 GB de VRAM en Q4_K_M, es desplegable en estaciones de trabajo con una RTX 3090 o similar, útil para prototipos y entornos con requisitos de privacidad.
- **Razonamiento matemático básico en galés:** la suite `mgsm-cy` con 95,0 % indica buen desempeño en problemas matemáticos escolares planteados en galés.

## Benchmarks y rendimiento

Resultados publicados en CymraegBench v0.1 (ejecución local reproducible, `--seed 1 --max-cases 100`, `reasoning_effort = low`, 26 suites, 2.053 casos):

| Modelo | Overall | BLEU traducción | Notas |
|---|---:|---:|---|
| EryriLabs Cymraeg 30B (Q4_K_M, este archivo) | 71,40 | 60,71 | Una GPU de 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 30B (Q8_0, 29,6 GB) | 72,36 | 62,22 | 2× GPU de 24 GB (80,61 razonamiento / 64,11 práctico) |
| Muse Glimmer 30B (base, referencia AIsteddfod) | 70,64 | No disponible | Modelo base antes del post-entrenamiento en galés |
| EryriLabs Cymraeg 12B (Q8_0, referencia AIsteddfod) | 62,14 | 48,94 | Lanzamiento anterior de 12B |

Destaques por suite en Q4_K_M: `arc-welsh-easy` 98,0 %, `mgsm-cy` 95,0 %, `arc-welsh-challenge` 94,0 %, `copa-cy` 92,0 %, `welsh-toxigen` 92,0 %, `welsh-registers` 85,0 %, `welsh-grammar` 64,0 %, `ccc-priod-ddull` 90,6 %, `ccc-termau` 81,3 %, `ccc-crynhoi-dyfynnu` 96,7 %.

## Requisitos de hardware

- **VRAM estimada:** 17,5 GB en Q4_K_M con `-c 65536 -np 8`, dejando unos 6,5 GB libres en una GPU de 24 GB (verificado en una RTX 3090 de 24 GB). La variante Q8_0 ocupa 29,6 GB y requiere 2× GPU de 24 GB.
- **GPU recomendadas:** RTX 3090 de 24 GB (verificada), RTX 4090 de 24 GB, A100/H100 para mayor concurrencia o contexto.
- **¿Cabe en GPU de consumo?** Sí, en GPUs de 24 GB con la cuantización Q4_K_M. No cabe en GPUs de 16 GB o menos sin reducir contexto o usar cuantizaciones más agresivas (no documentadas).
- **Opciones de despliegue:** `llama.cpp` (`llama-server` con `--jinja`), y por el formato GGUF, compatible con el ecosistema llama.cpp (Ollama, LM Studio, etc., aunque no se mencionan explícitamente en la información). El repositorio está etiquetado como `endpoints_compatible`.
- **Latencia y throughput:** no disponibles. El quickstart sugiere `-c 16384 -ngl 99` para uso general y `-c 65536 -np 8` para contexto largo con 8 slots paralelos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CymraegBench Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs Cymraeg 30B Q4_K_M | ~27,85 B | Hasta 65.536 tokens | 71,40 | Apache 2.0 | GGUF en HF |
| EryriLabs Cymraeg 30B Q8_0 | ~27,85 B | No disponible | 72,36 | Apache 2.0 | GGUF en HF |
| Muse Glimmer 30B (base) | ~27,85 B (modelo base) | No disponible | 70,64 | Apache 2.0 | Modelo base en HF |
| EryriLabs Cymraeg 12B Q8_0 | No disponible (~12 B) | No disponible | 62,14 | No disponible | GGUF en HF |

La información disponible no incluye comparativas con otros modelos de galés ajenos a la familia EryriLabs/Muse Glimmer, por lo que no se pueden ofrecer alternativas externas con datos verificables.

## Limitaciones y advertencias

- **Suites de consulta MCQ estrechas no entrenadas:** `welsh-cefr`, `welsh-bilingual-placenames`, `welsh-lexicon` y `welsh-obscenities` se dejaron deliberadamente sin entrenar con generadores sintéticos de examen para mantener el entrenamiento limpio y centrado en fluidez; el rendimiento en estas suites será previsiblemente inferior.
- **Préstamos del inglés:** en ensayos largos en galés pueden aparecer ocasionalmente préstamos del inglés (aproximadamente 4 por cada 1.000 palabras).
- **Bucles de razonamiento:** pueden darse casos límite raros en las etiquetas think; se recomienda fijar un límite de tokens de salida (por ejemplo, `max_tokens = 4096`) para evitarlos.
- **Alucinaciones:** la model card advierte explícitamente de que los modelos de lenguaje pueden alucinar y producir salidas inexactas, incompletas o sesgadas; no debe usarse para decisiones de alto riesgo ni como asesoramiento legal, médico, financiero o de seguridad.
- **Idiomas:** solo galés e inglés; no hay soporte declarado para otras lenguas.
- **Licencia:** Apache 2.0 permite uso comercial, pero la sección 4(d) obliga a preservar la atribución a Dwain Barnes (EryriLabs) en el archivo `NOTICE` en redistribuciones y obras derivadas, y a cumplir las licencias del modelo base.
- **Naturaleza del proyecto:** es un lanzamiento independiente de aficionado/investigación, proporcionado "tal cual" y "según disponibilidad", sin garantías de ningún tipo; el autor declina responsabilidad por daños en el sistema, pérdida de datos o uso de las salidas.
- **Contexto:** aunque se verifican 65.536 tokens, el quickstart usa 16.384; el rendimiento en contextos muy largos no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-30B-GGUF
- Perfil del autor: https://huggingface.co/EryriLabs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Benchmark CymraegBench: https://huggingface.co/BangorAI/cymraeg-bench
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- TermCymru (datos OGL v3.0): no disponible (no se proporciona URL en la información)
- Paper o blog técnico: no disponible
- Demo: no disponible
