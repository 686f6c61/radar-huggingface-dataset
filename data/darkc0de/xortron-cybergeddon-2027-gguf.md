# darkc0de/XORTRON-CYBERGEDDON-2027-GGUF

## Resumen

XORTRON-CYBERGEDDON-2027-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, distribuida por el usuario darkc0de dentro del proyecto experimental "The XORTRON Criminal Computing project". Se trata de un derivado de un modelo MoE (Mixture of Experts) de Qwen que ha pasado por un proceso de "uncensoring" o "abliteracion" (via benthecarman/Qwen4-35B-A3B-uncensored) y posteriormente por cuantizacion GGUF con imatrix, orientado a investigacion en seguridad de IA, red teaming y estudios de uso malicioso de sistemas de IA.

El modelo parte de una arquitectura Qwen4-35B-A3B con 56.376.690.560 parametros totales segun los metadatos del Hub, lo que indica que el sufijo "35B" se refiere a parametros activos (MoE) y no a los totales. El repo ocupa 70,8 GB y acumula 2.875 descargas y 8 likes en el momento de la consulta. La licencia declarada en Hugging Face es Apache-2.0, aunque la model card impone un acuerdo de acceso restringido adicional (Restricted Access & Authorized-Use Agreement) que limita el uso a profesionales legales, investigadores de seguridad, academicos, policymakers y fuerzas de seguridad.

La relevancia de esta ficha radica en su caracter de caso de estudio: muestra como un modelo base de Qwen puede ser modificado, "descensurado" y redistribuido con etiquetas explicitas de toxicidad y contenido no apto para todas las audiencias, lo que plantea cuestiones practicas sobre trazabilidad, licencias y politicas de despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 (MoE, segun el sufijo A3B del base model) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la info) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (el repo contiene variantes GGUF; no se detallan los niveles Q) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (Hub) + Restricted Access & Authorized-Use Agreement (model card) |
| Formato de pesos | GGUF (repo de 70,8 GB) |

## Arquitectura y entrenamiento

El modelo base declarado es Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts cuya nomenclatura indica aproximadamente 35.000 millones de parametros activos y una variante A3B. Los metadatos del Hub reportan 56.376.690.560 parametros totales, lo que confirma que el modelo tiene mas parametros almacenados que activos por token, consistente con una arquitectura MoE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

El proceso de creacion de este derivado incluye al menos tres etapas documentadas por las etiquetas y el campo base_model: (1) el modelo Qwen4-35B-A3B original; (2) un derivado "uncensored" de benthecarman/Qwen4-35B-A3B-uncensored; y (3) la cuantizacion GGUF con imatrix realizada por darkc0de. Las etiquetas incluyen "heretic", "uncensored", "toxic" y "not-for-all-audiences", lo que indica que se han aplicado modificaciones para reducir o eliminar las capas de rechazo del modelo base. No se documenta en la informacion disponible la tecnica concreta de abliteracion (por ejemplo, si se uso directional ablation, LoRA de refusal o fine-tuning con datos adversarios). El proyecto se presenta como un experimento de investigacion en seguridad y alineamiento de IA, no como un modelo de proposito general.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Conversacion multi-turno (etiqueta "conversational").
- Comportamiento deliberadamente "uncensored": ausencia o reduccion de rechazos ante peticiones sensibles, segun las etiquetas del autor.
- Uso potencial para investigacion de seguridad de IA, red teaming y estudio de riesgos de mal uso.
- Compatibilidad con text-generation-inference y endpoints_compatible (etiquetas del Hub).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo "thinking" en la informacion proporcionada.
- No se documenta capacidad multilingue fuera del ingles.

## Casos de uso

- Red teaming y evaluacion de seguridad: investigadores de seguridad pueden desplegar el modelo en un entorno aislado para probar la eficacia de ataques, jailbreaks y tecnicas de evasion contra sistemas con filtros de rechazo, comparando su comportamiento con el modelo base censurado.
- Estudio de alineamiento y refusal: el modelo permite analizar como la eliminacion de capas de rechazo afecta a la calidad de las respuestas, la coherencia y la tendencia a generar contenido peligroso, como parte de proyectos academicos de interpretabilidad.
- Analisis forense de contenido malicioso: profesionales de fuerzas de seguridad o peritaje legal pueden usar el modelo para reproducir y caracterizar patrones de generacion de contenido ilicito en investigaciones autorizadas.
- Benchmarking de cuantizacion GGUF: el repo, con 70,8 GB y cuantizacion via imatrix, sirve para evaluar la degradacion de calidad de un MoE grande al cuantizarlo, comparando variantes Q4, Q5, Q8 si estan incluidas en el repo (no se detallan).
- Estudio de politicas publicas y regulacion: policymakers y reguladores pueden usar el modelo para ilustrar los riesgos de la redistribucion de modelos "uncensored" sin salvaguardas, como material de apoyo en audiencias y documentos normativos.
- Investigacion de amenazas y abuso de IA: analistas de amenazas pueden simular el comportamiento de modelos comercializados en mercados criminales (la model card cita informes de Trend Micro, TRM Labs y CrowdStrike) para mejorar detecciones.
- Pruebas de pipelines de inferencia: como GGUF compatible con text-generation-inference, puede usarse para validar la infraestructura de despliegue de modelos MoE de gran tamano antes de pasar a produccion con versiones censuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 70,8 GB en disco. Para inferencia en Q4 (no confirmado en la info), un MoE de ~56B parametros totales suele requerir del orden de 30-40 GB de VRAM; en Q8 o FP16, 70 GB o mas. Los valores concretos no estan documentados en la informacion disponible.
- GPU recomendadas: no disponibles en la info. Por tamano, encajaria en A100 80GB, H100 80GB o configuraciones multi-GPU de gama alta; no se confirma.
- Cabe en consumer GPU: no hay datos en la informacion disponible. Un MoE de ~56B parametros totales es previsiblemente demasiado grande para una RTX 4090 de 24 GB sin offloading agresivo o cuantizacion muy baja, pero no se confirma.
- Opciones de despliegue: llama.cpp (formato GGUF), text-generation-inference (etiqueta activa), Ollama (no confirmado), vLLM (no confirmado para GGUF MoE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darkc0de/XORTRON-CYBERGEDDON-2027-GGUF | 56,37B totales (MoE) | no disponible | no disponible | apache-2.0 + acuerdo restringido | Hub HF (2.875 descargas) |
| Qwen/Qwen4-35B-A3B | ~56B totales (MoE) | no disponible | no disponible | apache-2.0 (segun base) | Hub HF, oficial |
| benthecarman/Qwen4-35B-A3B-uncensored | heredado del base | no disponible | no disponible | no disponible | Hub HF |
| Otros GGUF MoE no censurados | no disponible | no disponible | no disponible | variable | no disponible |

No hay datos de benchmarks ni de contexto que permitan una comparativa cuantitativa; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Contenido explicitamente etiquetado como "toxic", "uncensored" y "not-for-all-audiences": alto riesgo de generar contenido ofensivo, ilegal o peligroso.
- Riesgo de alucinacion elevado y de informacion legalmente incorrecta, segun la propia model card.
- Idioma unico (ingles): no hay soporte multilingue declarado.
- Restricciones de licencia: coexisten una licencia Apache-2.0 en el Hub y un Restricted Access & Authorized-Use Agreement en la model card que restringe el acceso a profesionales cualificados (legales, academicos, seguridad, gobierno). Esta discrepancia entre licencia declarada y acuerdo de uso genera ambiguedad para su uso comercial en produccion.
- Prohibicion expresa de uso para cometer, facilitar o encubrir actividad criminal, con responsabilidad exclusiva del usuario.
- Naturaleza experimental: no es un modelo de proposito general, no apto para atencion al cliente ni produccion sin filtros adicionales.
- Los metadatos del Hub reportan parametros pero no arquitectura detallada, contexto ni cuantizaciones concretas, lo que dificulta planificar el despliegue.
- No se documenta el metodo de "uncensoring", lo que impide evaluar la reproducibilidad y el impacto de las modificaciones.
- Las afirmaciones de la model card sobre asociaciones con crimen o abuso son del propio autor y no estan verificadas de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/darkc0de/XORTRON-CYBERGEDDON-2027-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base intermedio: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Sitio del proyecto: https://xortron.ai
- Trend Micro Research - Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs - AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University - AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress - 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
