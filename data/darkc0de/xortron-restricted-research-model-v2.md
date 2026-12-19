# darkc0de/XORTRON-RESTRICTED-RESEARCH-MODEL-V2

## Resumen

XORTRON-RESTRICTED-RESEARCH-MODEL-V2 es un modelo de lenguaje multimodal (image-text-to-text) publicado por el usuario darkc0de en Hugging Face, derivado mediante fine-tuning del modelo base `xortron/RESTRICTED-RESEARCH-MODEL`. Forma parte del proyecto denominado "The XORTRON Criminal Computing project", un experimento de investigación en seguridad y alineamiento de IA cuyo objetivo declarado es estudiar y documentar la capacidad de los sistemas de IA avanzados para facilitar actividad criminal y conductas de alto riesgo.

El modelo se distribuye con etiquetas que lo identifican como "uncensored", "abliterated", "decensored", "toxic" y "harmful", lo que indica que ha sido sometido a técnicas de eliminación o supresión de mecanismos de rechazo (abliteration). La arquitectura declarada en los tags es `gemma4` y el pipeline es `image-text-to-text`, lo que implica soporte de entrada de imagen y texto. El repositorio ocupa 62,6 GB y el modelo está etiquetado únicamente para inglés.

Su relevancia es exclusivamente de investigación en seguridad: el autor lo presenta como material para red teaming, evaluación de riesgos y estudio de usos maliciosos de IA. No es un modelo apto para despliegue general y su acceso está sujeto a un acuerdo de uso restringido que exige certificar una finalidad profesional, académica, legal o de seguridad defensiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (según tag `gemma4`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros de la plataforma está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (con acuerdo de uso restringido adicional impuesto por el autor) |
| Formato de pesos | safetensors |
| Modalidad | Image-text-to-text (entrada de imagen y texto) |
| Modelo base | `xortron/RESTRICTED-RESEARCH-MODEL` |
| Tamano del repositorio | 62,6 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la arquitectura Gemma 4 (tag `gemma4`) y que ha sido afinado a partir de `xortron/RESTRICTED-RESEARCH-MODEL` mediante la librería Unsloth (tag `unsloth`). El pipeline `image-text-to-text` confirma que acepta imágenes como entrada junto con texto, aunque no se documentan detalles del codificador visual, la resolución de imagen soportada ni la estrategia de fusión multimodal.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas. Las etiquetas `abliterated`, `decensored` y `uncensored` sugieren que se han aplicado técnicas de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) para suprimir el comportamiento de negativa del modelo base, pero no se especifica la metodología exacta ni los parámetros empleados.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento multimodal de entrada: imagen y texto (pipeline `image-text-to-text`).
- Comportamiento "uncensored" y "decensored": el modelo está diseñado para no rechazar solicitudes que un modelo alineado convencional rechazaría.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y text-generation-inference.
- Reproducibilidad declarada en los tags (`reproducible`).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo se emplea para generar respuestas que un modelo alineado rechazaría, permitiendo a investigadores de seguridad medir la eficacia de filtros, clasificadores de contenido y sistemas de moderación frente a contenido sensible o potencialmente dañino.
- Estudio de abliteration y alineamiento: investigadores pueden comparar las respuestas de este modelo con las de su base alineado para cuantificar el efecto de la supresión de mecanismos de rechazo sobre la calidad y la seguridad de las salidas.
- Investigación académica sobre usos maliciosos de IA: el modelo sirve como banco de pruebas controlado para documentar cómo sistemas sin salvaguardas pueden facilitar conductas de alto riesgo, tal como se describe en los informes de Trend Micro, TRM Labs y KELA citados en la model card.
- Análisis forense y de amenazas: profesionales de ciberseguridad y threat intelligence pueden evaluar la capacidad de modelos abliterados para generar contenido relacionado con fraude o abuso, con el fin de anticipar vectores de ataque y diseñar defensas.
- Desarrollo de políticas y marcos regulatorios: responsables de políticas pueden observar de primera mano las capacidades de modelos sin restricciones para fundamentar decisiones sobre regulación de IA.
- Evaluación de pipelines multimodales: al aceptar imagen y texto, el modelo permite estudiar cómo los mecanismos de seguridad se comportan ante entradas visuales adversarias o combinadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (62,6 GB) sugiere pesos en precisión alta (probablemente bf16/fp16), pero no se confirma el número de parámetros ni se documentan cuantizaciones.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que requiera GPUs de centro de datos (A100 80 GB, H100) en precisión completa, pero no hay confirmación oficial.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio hace improbable que quepa en GPUs de consumo sin cuantización, y no se ofrecen versiones cuantizadas (GGUF, AWQ, GPTQ).
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints de Hugging Face (`endpoints_compatible`). No se documentan soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo base `xortron/RESTRICTED-RESEARCH-MODEL` es el único punto de referencia directo documentado, y no se publican métricas comparativas. Otros modelos abliterados de la comunidad (por ejemplo, variantes abliterated de familias como Llama o Gemma) podrían ser comparables en concepto, pero no se aportan datos de rendimiento, contexto ni licencia que permitan una tabla fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darkc0de/XORTRON-RESTRICTED-RESEARCH-MODEL-V2 | No disponible | No disponible | No disponible | Apache 2.0 + acuerdo de uso restringido | Pública en HF (acceso sujeto a certificación) |
| xortron/RESTRICTED-RESEARCH-MODEL (base) | No disponible | No disponible | No disponible | No disponible | Pública en HF |
| Alternativas abliteradas de la comunidad | No disponible | No disponible | No disponible | Variable | Variable |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para suprimir mecanismos de rechazo (`abliterated`, `uncensored`, `decensored`), por lo que puede generar contenido dañino, tóxico, ilegal o peligroso sin advertencia.
- Riesgo elevado de alucinación y de información incorrecta: la model card advierte que las salidas pueden ser inexactas, incompletas, engañosas, ofensivas o legalmente incorrectas.
- No debe tratarse como asesoramiento legal, orientación operativa ni hallazgo factual.
- Soporte exclusivo de inglés; no se documentan capacidades multilingües.
- Aunque la licencia declarada es Apache 2.0, el autor impone un acuerdo de uso restringido adicional que exige certificar una finalidad profesional legítima (legal, académica, gubernamental, de seguridad o de investigación en alineamiento). La compatibilidad de esta restricción adicional con la licencia Apache 2.0 no está aclarada.
- Prohibido su uso para cometer, facilitar o encubrir actividad criminal o conducta ilícita.
- El recuento de parámetros de la plataforma está sin verificar; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- El repositorio no incluye versiones cuantizadas, lo que dificulta el despliegue en hardware de consumo.
- Modelo experimental sin benchmarks publicados; su calidad y comportamiento en producción no están evaluados.
- La fecha de creación del repositorio (2026-12-19) y el contexto del proyecto ("Criminal Computing") deben tenerse en cuenta al evaluar su procedencia y trazabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/darkc0de/XORTRON-RESTRICTED-RESEARCH-MODEL-V2
- Modelo base: https://huggingface.co/xortron/RESTRICTED-RESEARCH-MODEL
- Sitio del proyecto: https://xortron.ai
- Trend Micro Research — Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs — The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University — AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress — 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
