# illbeyyofficial/KIMIXIKP

## Resumen

KIMIXIKP es un proyecto de adaptación por dominios del modelo abierto Kimi K3.1-Pro de Moonshot AI, desarrollado por el investigador İlbey Kutluhan Papatya bajo el paraguas de İKP Akademi y el EHPAGM. El objetivo declarado es especializar el modelo base en tres áreas: investigación académica (marketing, economía política, gestión y análisis institucional, en inglés y turco), ciberseguridad defensiva y análisis de políticas ecológicas y de la transición verde. No se trata de un chatbot de propósito general, sino de un instrumento de investigación.

Es fundamental señalar que, en el momento de la última actualización del repositorio (7 de diciembre de 2026), los pesos publicados son los del modelo base Kimi K3.1-Pro sin modificar, reflejados aquí como punto de partida del proyecto. El propio autor indica que el entrenamiento de adaptación por dominios está en curso y que los checkpoints adaptados se publicarán como revisiones versionadas con su correspondiente informe de entrenamiento. Por tanto, todas las capacidades y resultados que se describen a continuación corresponden al modelo base.

El modelo cuenta con 2,78 billones de parámetros totales según los safetensors del repositorio, lo que lo sitúa en la categoría de modelos de escala frontier. El repositorio ocupa 1.561,4 GB y emplea cuantización de 8 bits mediante compressed-tensors. La licencia es de tipo "other", con nombre kimi-k3.1-pro, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Kimi K3.1-Pro; el autor no detalla la arquitectura interna) |
| Parámetros totales | 2.780.110.363.392 (2,78 billones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (compressed-tensors) |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | other (kimi-k3.1-pro) |
| Formato de pesos | safetensors, compressed-tensors |
| Pipeline | image-text-to-text |
| Modelo base | moonshotai/Kimi-K3.1-Pro |
| Tamaño del repositorio | 1.561,4 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Kimi K3.1-Pro (si es un transformer denso, un MoE o una arquitectura híbrida), ni el número de tokens de entrenamiento, ni la composición exacta del dataset original de Moonshot AI. Lo que sí documenta el autor es el plan de datos para la fase de adaptación por dominios, que aún no se ha aplicado a los pesos publicados.

El corpus de adaptación previsto se compone exclusivamente de texto con licencia abierta o de dominio público, excluyendo bases de datos comerciales. Incluye peS2o de AllenAI (607.839 artículos de acceso abierto en negocios, economía y gestión, licencia ODC-By 1.0), el Directory of Open Access Books (474.445 secciones de texto, CC BY/CC BY-SA), la Library of Congress Selected Digitized Books (135.500 libros de dominio público), Project Gutenberg (71.810 libros), publicaciones del US Government Publishing Office (178.896 documentos), informes 10-K de SEC EDGAR (241.002 informes, 1993-2024), el Federal Register (808.000 documentos, 2000-2026) y preprints de arXiv en economía e IA (304.000 artículos). Para ciberseguridad se emplean NVD/CVE, CISA KEV, MITRE ATT&CK/CWE/CAPEC y guías OWASP; para ecología, datos de EPA GHGRP y ECHO y Climate TRACE. No se especifica si la adaptación empleará RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), lo que permite entrada multimodal.
- Capacidades multilingües limitadas a inglés y turco según la model card.
- Orientación declarada a síntesis académica con citación explícita de pasajes, mapeo de literatura y alineación terminológica turco-inglés.
- Análisis de vulnerabilidades (resumen de registros CVE, versiones afectadas y parches), revisión de código seguro con detección de clases CWE y mapeo de técnicas de ataque a MITRE ATT&CK.
- Análisis de políticas regulatorias climáticas y ambientales, seguimiento de emisiones frente a compromisos y análisis de patentes verdes.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Revisión sistemática de literatura académica: el modelo puede resumir y comparar artículos completos de peS2o y libros de acceso abierto, citando los pasajes empleados, lo que resulta adecuado para revisiones en economía política y gestión con trazabilidad de fuentes.
- Mapeo de lagunas de investigación: clasificación de estudios por teoría, método y hallazgos para identificar vacíos en un campo, aprovechando el corpus de 607.839 artículos de negocios y economía.
- Alineación terminológica turco-inglés: traducción y armonización de conceptos entre literaturas académicas en ambos idiomas, útil para investigadores turcos que publican en inglés.
- Triaje de vulnerabilidades: resumen de registros CVE y de la lista CISA KEV para priorizar riesgos en un equipo de seguridad, con mapeo a MITRE ATT&CK para contextualizar la explotación.
- Revisión de código seguro en CI/CD: detección de clases CWE en código fuente y propuesta de parches, integrable en pipelines de revisión antes de fusionar cambios.
- Análisis regulatorio comparado: comparación de textos del Federal Register (808.000 documentos) y de normativa ambiental para identificar divergencias entre jurisdicciones.
- Seguimiento de emisiones frente a compromisos climáticos: cruce de datos de instalaciones del EPA GHGRP y Climate TRACE con promesas corporativas para generar escenarios de política.
- Formación en ciberseguridad y CTF: generación de ejercicios anotados y preparación de competiciones capture-the-flag a partir de taxonomías CWE y CAPEC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que, hasta que se publiquen los checkpoints adaptados, todos los resultados de benchmarks pertenecen al modelo base, pero no se incluye ninguno en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2,78 billones de parámetros en 8 bits, el peso de los pesos ronda los 2,8 TB, lo que exige infraestructura multi-nodo; no es viable en una sola GPU.
- GPU recomendadas: no especificadas por el autor. Por escala, requeriría clústeres de GPUs de centro de datos (A100, H100, H200) distribuidos en varios nodos.
- ¿Cabe en GPU de consumo? No. El tamaño del repositorio (1.561,4 GB) y el número de parámetros descartan su ejecución en RTX 4090 o similares.
- Opciones de despliegue: la librería declarada es transformers con soporte de compressed-tensors; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KIMIXIKP | 2,78 billones | no disponible | other (kimi-k3.1-pro) | Hugging Face, pesos del base sin adaptar |
| Kimi K3.1-Pro (Moonshot AI) | no disponible en esta ficha | no disponible | kimi-k3.1-pro | Hugging Face (modelo base) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Los pesos publicados son los del modelo base sin adaptar; las capacidades especializadas en los tres dominios anunciados aún no están implementadas en el checkpoint disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; el autor no documenta mitigaciones específicas.
- Sesgos conocidos: no documentados en la model card.
- Cobertura lingüística limitada a inglés y turco según la declaración del autor; el rendimiento en otros idiomas no está garantizado.
- Licencia "other" con nombre kimi-k3.1-pro: es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones pueden restringir la explotación.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de visión ni sus límites.
- El proyecto se encuentra en estado de entrenamiento en curso; la disponibilidad de checkpoints adaptados y sus fechas no están garantizadas.
- El tamaño del modelo (2,78 billones de parámetros) hace inviable su despliegue en infraestructura convencional y encarece cualquier experimento de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/illbeyyofficial/KIMIXIKP
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Página del laboratorio: https://www.ilbeykutluhanpapatya.com/en/lab
- Página personal del autor: https://www.ilbeykutluhanpapatya.com
- Licencia: https://huggingface.co/illbeyyofficial/KIMIXIKP/blob/main/LICENSE
