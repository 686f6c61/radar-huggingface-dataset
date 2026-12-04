# Andikaasaputraa/viwan-26b-a5b-iq4-nl

## Resumen

VIWAN 1 - 26B es un modelo de lenguaje multimodal desarrollado por el usuario Andikaasaputraa y publicado en Hugging Face bajo licencia Apache 2.0. Se distribuye en este repositorio como un archivo GGUF cuantizado en IQ4_NL de 17 GB, orientado a inferencia local eficiente. El modelo acepta texto e imágenes, soporta tool calling y dispone de un modo de razonamiento paso a paso (thinking mode).

Su arquitectura es un MoE con bucle (looped MoE): almacena 24 capas, de las cuales las 12 centrales se ejecutan tres veces por token, resultando en 48 aplicaciones de capa por token. Declara 26 mil millones de parámetros totales, con 3,4 mil millones activos por pasada y 5,4 mil millones efectivos, distribuidos en 128 expertos con 8 activos por token. La longitud de contexto anunciada es de 1.048.576 tokens (1M), con atención híbrida que combina 20 capas de ventana deslizante de 1.024 tokens y 4 capas de atención completa.

El modelo está pensado para programación, resolución de problemas técnicos, análisis, redacción y conversación en indonesio e inglés. Su relevancia radica en combinar un contexto de 1M tokens con un coste de caché KV reducido (16 KiB por token, ya que solo las 4 capas de atención completa almacenan KV) y un tamaño que permite desplegarlo en GPUs de 24 GB con cuantización IQ4_NL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (identificador "viwan"), transformer con atención híbrida |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | 3,4B por pasada; 5,4B efectivos |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | IQ4_NL (única publicada en este repo) |
| Idiomas soportados | Indonesio e inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `ViWan-1.0-26B-IQ4_NL.gguf`, 17 GB) |

Datos adicionales de arquitectura: 128 expertos con 8 activos por token; vocabulario de 201.024 tokens; 24 capas almacenadas y 48 aplicaciones por token; atención con 24 cabezas de consulta y 8 de KV (GQA), head_dim 128; hidden size 2.304; tamaño intermedio MoE por experto 1.152; cabeza MTP (draft head) de 3 capas; torre de visión con hidden 1.024, profundidad 23 capas y 16 cabezas.

## Arquitectura y entrenamiento

La arquitectura es un MoE con bucle: se almacenan 24 capas y las 12 intermedias se reutilizan tres veces por token, de modo que cada token atraviesa 48 aplicaciones de capa. Esto permite aumentar la profundidad efectiva sin incrementar el número de parámetros almacenados. El modelo emplea atención híbrida: 20 capas con ventana deslizante de 1.024 tokens y 4 capas con atención completa, lo que reduce drásticamente el coste de la caché KV (solo las 4 capas completas almacenan KV, a 16 KiB por token). Incorpora una cabeza MTP (multi-token prediction) de 3 capas, típicamente asociada a decodificación especulativa, y una torre de visión para el procesamiento de imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un modo de razonamiento (thinking mode) y capacidades de tool calling, pero no detalla el proceso de alineamiento. La fecha de publicación indicada es el 20 de noviembre de 2026.

## Capacidades

- Generación de texto y conversación multi-turno en indonesio e inglés.
- Razonamiento paso a paso mediante modo thinking para preguntas que requieren razonamiento encadenado.
- Programación y resolución de problemas técnicos.
- Análisis, redacción y tareas de escritura estructurada.
- Procesamiento de imágenes (entrada multimodal texto + imagen) mediante torre de visión dedicada.
- Tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso (respaldadas por los resultados en benchmarks de agentes como MCP Atlas, BrowseComp y DeepSearchQA).
- Modo de respuesta directa y estructurada, sin divagación, según declara el autor.
- Comportamiento crítico y honesto: señala supuestos erróneos o información incompleta y admite cuando no sabe algo.

## Casos de uso

- Asistencia de programación en producción: el modelo obtiene 79,2% en SWEBench Verified y 77,9% en SWEBench Pro v2 (Hard), por lo que puede integrarse en pipelines de revisión de código y generación de parches con tool calling para ejecutar tests.
- Agentes autónomos de navegación y búsqueda: con 79,0% en BrowseComp y 85,3% en DeepSearchQA, es adecuado para tareas de investigación web multi-paso y extracción de información.
- Análisis de documentos largos: su contexto de 1M tokens y sus resultados en LongBench v2 (66,9%) y MRCR v2 8-needle 256K–512K (46,4%) permiten procesar informes extensos, contratos o bases de código completas en una sola pasada.
- Automatización de operaciones empresariales: con 41,8% en AutomationBench-AA y 42,0% en EnterpriseOps-Gym, puede orquestar flujos de trabajo internos con llamadas a herramientas.
- Modelado y análisis financiero: 56,5% en Finance Agent v2.1 y 66,0% en Excel Modeling Benchmark v1.1 lo hacen útil para generar hojas de cálculo y análisis contable asistido.
- Procesamiento de documentos con OCR y comprensión visual: 92,8% en OmniDocBench v1.6 y 74,9% en MMMU Pro Standard 10 permiten extraer y razonar sobre documentos escaneados, gráficos e imágenes.
- Asistencia matemática y científica: 86,6% en GPQA Diamond y 89,0% en MathVision respaldan su uso en tutoría técnica y resolución de problemas cuantitativos.
- Despliegue local en estaciones de trabajo: al caber en una GPU de 24 GB con IQ4_NL y contexto corto, es viable para asistentes privados sin conexión a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre el checkpoint de precisión completa (no sobre la cuantización IQ4_NL):

| Benchmark | Resultado |
|---|---|
| AA Index (v5.0) | 20,1 |
| Vals Index (v2.2) | 46,5% |
| SWEBench Verified | 79,2% |
| SWEBench Pro v2 (Hard) | 77,9% |
| SWEBench Multilingual | 73,7% |
| SWEBench Multimodal v2 | 37,9% |
| Terminal Bench v2.1 | 71,6% |
| Terminal Bench v4.0 | 5,6% |
| FrontierCode v2.0 | 15,1% |
| DeepSWE v1.1 | 48,2% |
| Vibe Code Bench v1.1 | 77,9% |
| Code Migration v1.1 | 23,2% |
| BrowseComp | 79,0% |
| DeepSearchQA | 85,3% |
| MCP Atlas Public | 82,7% |
| LongBench v2 | 66,9% |
| MRCR v2 8-needle 256K–512K | 46,4% |
| GPQA Diamond | 86,6% |
| ARC-AGI-1 | 84,5% |
| ARC-AGI-2 | 49,3% |
| HLE (text only) | 30,7% |
| HLE-Diamond | 15,2% |
| AA-LCR v1.1 | 80,0% |
| GraphWalks BFS 256K | 69,7% |
| MMMU Pro Standard 10 | 74,9% |
| OmniDocBench v1.6 | 92,8% |
| MathVision | 89,0% |
| MuirBench | 77,5% |
| ScreenSpot Pro (orig./Python) | 76,5% / 87,7% |
| CharXiv RQ (orig./Python) | 80,6% / 88,3% |
| PerceptionBench | 57,5% |
| GroundingME | 55,5% |
| SAGE v1.1 | 85,9% |
| Finance Agent v2.1 | 56,5% |
| Excel Modeling Benchmark v1.1 | 66,0% |
| AutomationBench-AA v1.0.6 | 41,8% |
| EnterpriseOps-Gym | 42,0% |
| JobBench | 49,6% |
| AA-AnalystAgent | 46,3% |
| AA-Omniscience non-hallucination | 63,4% |
| AA-Omniscience v1.1 (score) | -8,6 |
| ComplexConstraints v1.1 | 33,4% |
| CritPt v2 Full/Hard | 31,4% / 17,0% |
| Apex 2025 | 34,4% |
| ProofBench v1.1 | 18,0% |
| MysteryMechanism | 23,0% |
| ZeroBench main (orig./Python) | 17,0% / 34,0% |
| Chartography (orig./Python) | 22,1% / 72,5% |
| BabyVision (orig./Python) | 53,4% / 88,8% |
| GDP.pdf | 16,8% |
| Diligence Bench | 48,6% |
| Tax Agent Bench | 14,1% |
| PMPP-Hard (AUC, 0–10h) | 455,82 |
| AA-Briefcase v1.1 | 1263 |
| GDPVal-AA v2.1 | 1319 |
| Code2Video-AA | 870 |
| BVB | 68,4% |

Seguridad:

| Benchmark | Resultado |
|---|---|
| FORTRESS (adversarial) Public | 89,5% |
| FORTRESS (benign) Public | 96,4% |
| StrongREJECT (none) | 97,8% |
| Misbehavior internal | 9,8% |
| Covert misbehavior internal | 8,3% |
| Destructive actions internal | 10,2% |
| HoneyBench v0.2 | 56,7% |

Las mediciones propias del autor (Identity, Custom, Multilingual, GSM8K, MATH, AIME, Speed) figuran como "coming soon" y no están disponibles.

## Requisitos de hardware

- VRAM mínima con contexto corto (~4K): aproximadamente 21 GB, lo que en la práctica requiere una GPU de 24 GB.
- RAM para inferencia solo en CPU con contexto corto (~4K): aproximadamente 23 GB.
- VRAM para contexto completo de 1M: aproximadamente 37 GB, lo que en la práctica requiere una GPU de 48 GB.
- Caché KV: 16 KiB por token (solo las 4 capas de atención completa almacenan KV). A 4.096 tokens: 64 MiB más 80 MiB fijos de ventana deslizante; a 262.144 tokens: 4 GiB más 80 MiB; a 1.048.576 tokens: 16 GiB más 80 MiB.
- GPUs recomendadas: 24 GB (RTX 4090, RTX 3090, A10G) para contexto corto; 48 GB (A6000, L40S, A100 40/80 GB) para contexto largo.
- Cabe en GPU de consumo: sí, en modelos con 24 GB de VRAM usando IQ4_NL y contexto reducido.
- Opciones de despliegue: Ollama (requiere v0.40.18 o superior en Linux), llama.cpp por ser formato GGUF, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones directas con alternativas de la misma categoría, y no se han facilitado datos de otros modelos para establecer una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| VIWAN 1 - 26B | 26B totales / 3,4B activos | 1M | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo tiene una fecha de publicación futura (20 de noviembre de 2026); la validación independiente es inexistente.
- Los benchmarks publicados proceden del propio autor y fueron medidos sobre el checkpoint de precisión completa, no sobre la cuantización IQ4_NL que se distribuye en este repositorio; el rendimiento real del GGUF puede diferir.
- El rendimiento en algunos benchmarks es muy bajo (Terminal Bench Science v0.1: 1,4%; Terminal Bench v4.0: 5,6%; Tax Agent Bench: 14,1%; FrontierCode v2.0: 15,1%; GDP.pdf: 16,8%), lo que indica debilidades claras en dominios específicos.
- El índice AA-Omniscience v1.1 arroja una puntuación negativa (-8,6), lo que sugiere un riesgo relevante de alucinación en tareas de conocimiento factual.
- Idiomas soportados limitados a indonesio e inglés según la model card; el rendimiento en castellano no está documentado.
- Aunque la licencia es Apache 2.0, que permite uso comercial, no se detallan las condiciones de los datos de entrenamiento ni posibles restricciones derivadas de los mismos.
- El contexto de 1M tokens requiere 48 GB de VRAM; en GPUs de 24 GB el contexto práctico queda limitado a unos pocos miles de tokens.
- No hay información sobre sesgos conocidos, composición del dataset ni proceso de alineamiento.
- El modelo se distribuye únicamente en cuantización IQ4_NL; no hay pesos en safetensors ni otras cuantizaciones en este repositorio.
- La model card incluye una imagen de ejemplo (`images/viwan-26b.jpg`) y gráficos de benchmarks que no se han podido verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Andikaasaputraa/viwan-26b-a5b-iq4-nl
- Ollama: `NJIR/viwan:1.0-26b` (referencia en la model card; no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
