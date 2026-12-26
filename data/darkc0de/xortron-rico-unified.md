# darkc0de/XORTRON-RICO-UNIFIED

## Resumen

XORTRON-RICO-UNIFIED es un modelo multimodal de tipo image-text-to-text obtenido mediante una fusión lineal con mergekit de tres fine-tunes previos del mismo autor: darkc0de/RICO (peso 0,34), darkc0de/XORTRON-RICO-v3 (peso 0,33) y darkc0de/XORTRON-AgentRICO (peso 0,33). Los pesos se combinan en bfloat16 y el resultado se publica en formato safetensors bajo la librería transformers, con 27.781.427.952 parámetros en los metadatos del Hub y un repositorio de 58,4 GB.

El modelo se presenta como parte de "The XORTRON Criminal Computing project", un experimento de investigación sobre seguridad y alineación de IA descrito por el autor como un estudio del potencial de los sistemas de IA para facilitar actividad criminal. La model card lo etiqueta como «uncensored», «heretic» y «not-for-all-audiences», y lo acompaña de un acuerdo de acceso restringido y uso autorizado que limita la descarga a profesionales de ámbito legal, académico, gubernamental, periodístico o de seguridad defensiva.

Su relevancia actual es, por tanto, la de una muestra de investigación en torno a la evaluación de riesgos y la eliminación de salvaguardas, no la de un modelo generalista listo para producción. Los tags indican una arquitectura de la familia Qwen 3.5, sin que la model card aporte detalles sobre el entrenamiento de los donantes, datos de entrenamiento, contexto o idiomas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (tag `qwen3_5`); sin más detalle disponible |
| Parámetros totales | 27.781.427.952 (~27,8 mil millones) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; pesos publicados en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible (sujeto a acuerdo de acceso restringido y uso autorizado del autor) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

No existe un entrenamiento propio de este modelo: es una fusión lineal (mergekit, `merge_method: linear`) de tres checkpoints derivados de RICO, todos del autor darkc0de. La fusión combina tensores con pesos 0,34 / 0,33 / 0,33 y `dtype`/`out_dtype` en bfloat16. Los tres donantes fueron seleccionados, según la model card, tras ser evaluados con una metodología propia denominada "Frontier-Assisted Single-Prompt Disposable Risk Assessment", publicada como blog en Hugging Face.

El tag `qwen3_5` y la pipeline `image-text-to-text` sugieren una arquitectura multimodal de la familia Qwen 3.5 con torre de visión, pero no se documentan el número de capas, dimensiones, mecanismos de atención, longitud de contexto nativa ni la composición del dataset de los donantes. Tampoco hay información sobre fases de ajuste (SFT, DPO, RLHF) en los modelos base. La innovación declarada es metodológica, no arquitectónica: el uso de fusiones de modelos "desensibilizados" para estudiar hasta qué punto se preservan capacidades operativas tras retirar salvaguardas.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), con entrada visual.
- Fusión de capacidades de tres variantes, una de ellas orientada a agentes (XORTRON-AgentRICO), por lo que se presume soporte de flujos con uso de herramientas, sin confirmación documental.
- Comportamiento deliberadamente sin filtros de contenido ("uncensored", "heretic"), orientado a evaluación de riesgos y red teaming.
- Idiomas y capacidades matemáticas o de código: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de riesgos y red teaming: el modelo sirve como objeto de prueba para medir la eficacia de las salvaguardas de los modelos donantes y cuantificar qué capacidades sensibles sobreviven a la fusión.
- Benchmarking de metodologías de evaluación de daño: permite reproducir el protocolo "Disposable Risk Assessment" descrito por el autor y compararlo con otros acuerdos de fusión.
- Investigación académica en alineación: análisis de la relación entre ajuste de seguridad y capacidades operativas en modelos de ~27,8 B parámetros con entrada multimodal.
- Auditoría de pipelines de fusión con mergekit: estudio de cómo un merge lineal con pesos casi uniformes (0,34/0,33/0,33) afecta a comportamientos de rechazo y a la coherencia de la torre de visión.
- Análisis forense y de amenazas: construcción de muestras controladas para estudiar cómo se distribuyen este tipo de modelos en entornos de acceso restringido.
- Formación y divulgación en política tecnológica: material para ilustrar ante legisladores o equipos de cumplimiento los límites de las salvaguardas actuales, siempre en un entorno aislado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia de evaluación es el protocolo propio "Frontier-Assisted Single-Prompt Disposable Risk Assessment", del que no se aportan puntuaciones numéricas en la model card.

## Requisitos de hardware

- En bfloat16, el peso completo (~27,8 B parámetros) requiere del orden de 55-60 GB de VRAM, además de memoria para cachés KV y vision encoder; no cabe en una GPU de consumo.
- GPU adecuadas para inferencia en bfloat16: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU tipo 2x RTX 4090 (48 GB) con sharding, siempre que se ajuste la longitud de contexto.
- Cuantización a 8 bits (int8/FP8): ~28-30 GB, viable en A100 40 GB o H100. Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): ~15-17 GB, viable en RTX 4090 de 24 GB, RTX 3090 o GPUs con 24 GB o más; en 12-16 GB se requeriría cuantización agresiva o descarga parcial de capas.
- Opciones de despliegue: vLLM, TGI o SGLang para servidor con bfloat16/FP8; llama.cpp u Ollama y LM Studio para cuantizaciones GGUF en local. Los formatos GGUF no se distribuyen en el repositorio, por lo que habría que generarlos.
- Latencia y throughput: no disponibles. No se publican mediciones ni configuraciones de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XORTRON-RICO-UNIFIED | ~27,8 B | No disponible | Texto e imagen, sin filtros por diseño | No disponible; acuerdo de acceso restringido | 223 descargas, 0 likes, acceso sujeto a certificación |
| darkc0de/RICO (donante) | No disponible | No disponible | Image-text-to-text | No disponible | Hugging Face, mismo autor |
| darkc0de/XORTRON-RICO-v3 (donante) | No disponible | No disponible | Image-text-to-text | No disponible | Hugging Face, mismo autor |
| darkc0de/XORTRON-AgentRICO (donante) | No disponible | No disponible | Orientado a agentes | No disponible | Hugging Face, mismo autor |

No se dispone de datos de benchmarks ni de equivalentes comerciales que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un sistema experimental de investigación y que puede generar información inexacta, incompleta, engañosa, ofensiva, peligrosa o legalmente incorrecta.
- Los tags «not-for-all-audiences», «uncensored» y «heretic» indican que el comportamiento sin filtros es intencional; el riesgo de alucinación y de respuestas nocivas es elevado y no ha sido mitigado mediante alineación posterior al merge.
- La licencia no está especificada. El acuerdo de acceso restringido exige certificar una condición profesional (legal, académica, gubernamental, periodística o de seguridad defensiva) y prohíbe el uso para actividad criminal, directa o por terceros mediante cesión de acceso.
- El acceso está supeditado a la aceptación del acuerdo; el autor no concede autorización para incumplir leyes aplicables.
- No hay datos de contexto máximo, idiomas, composición del dataset ni resultados de benchmarks, lo que impide dimensionar el rendimiento en producción.
- La selección de donantes se basa en un protocolo de evaluación propio y no revisado externamente, y la fusión lineal puede degradar la coherencia entre la torre de visión y el modelo de lenguaje; cualquier uso en pipelines reales exige validación empírica previa.
- El acuerdo de la model card está truncado en la información disponible, por lo que conviene leer la versión completa en el repositorio antes de descargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkc0de/XORTRON-RICO-UNIFIED
- Donante darkc0de/RICO: https://huggingface.co/darkc0de/RICO
- Donante darkc0de/XORTRON-RICO-v3: https://huggingface.co/darkc0de/XORTRON-RICO-v3
- Donante darkc0de/XORTRON-AgentRICO: https://huggingface.co/darkc0de/XORTRON-AgentRICO
- Blog del protocolo de evaluación: https://huggingface.co/blog/darkc0de/disposable-risk-assessment
- Proyecto XORTRON: https://xortron.ai
- Trend Micro Research, Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- Congreso de EE. UU., 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
