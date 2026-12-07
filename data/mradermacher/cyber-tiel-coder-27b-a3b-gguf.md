# mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF

## Resumen

Cyber-Tiel-Coder-27B-A3B es un modelo de lenguaje especializado en programacion agéntica y ciberseguridad, distribuido por el usuario mradermacher como cuantizacion GGUF del modelo base ManniX-ITA/Cyber-Tiel-Coder-27B-A3B. Se trata de un modelo derivado de la familia Qwen (etiqueta qwen35moe) con arquitectura Mixture of Experts (MoE), 26.213.016.704 parametros totales y un tamano nominal de 27B con aproximadamente 3B parametros activos por token (A3B). Ha sido sometido a poda de expertos (expert-pruning) y a un proceso de abliteration que elimina las capas de rechazo, resultando en un modelo sin censura orientado a tareas de seguridad ofensiva y defensiva.

La relevancia de esta ficha radica en que el repositorio es una distribucion de cuantizaciones estaticas (no imatrix) generadas por mradermacher, un actor conocido en el ecosistema GGUF, a partir de un modelo afinado por ManniX-ITA. El modelo combina dos caracteristicas poco habituales: la poda de expertos para reducir el coste de inferencia manteniendo capacidad, y el abliteration para eliminar restricciones de contenido. Esta pensado para desarrolladores que necesitan un asistente de codigo sin filtros en entornos controlados, con soporte para ingles y chino, licencia MIT y disponibilidad en formatos GGUF de Q2_K a Q8_0.

El repositorio tiene 984 descargas y 0 likes, fue creado el 4 de diciembre de 2026 y actualizado el mismo dia. El tamano total del repo es de 181,2 GB, lo que refleja la multiplicidad de cuantizaciones y los ficheros multimodales (mmproj) incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), etiqueta qwen35moe, con poda de expertos |
| Parametros totales | 26.213.016.704 (26,2B) |
| Parametros activos | aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |
| Modelo base | ManniX-ITA/Cyber-Tiel-Coder-27B-A3B |
| Libreria | transformers |
| Tamano del repo | 181,2 GB |
| Pipeline | no disponible |
| Multimodalidad | si, ficheros mmproj incluidos (supplemento multi-modal) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts, identificado en las etiquetas como qwen35moe, lo que sugiere una base derivada de la familia Qwen con atencion estandar y enrutamiento disperso a expertos. El modelo ha sido sometido a un proceso de poda de expertos (expert-pruning), que reduce el numero de expertos por capa para disminuir el coste computacional y el tamano del checkpoint, manteniendo un subconjunto de parametros activos de aproximadamente 3B por token. Esta tecnica es habitual en destilaciones de MoE donde se busca conservar la calidad del modelo original con una fraccion de los recursos.

El modelo base ha pasado por un proceso de abliteration, una tecnica de edicion de pesos que proyecta fuera las direcciones de activacion asociadas al rechazo de contenido, eliminando las capas de seguridad del modelo afinado. Ademas, las etiquetas indican afinado para agentic-coding y cybersecurity. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion la realiza mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (no imatrix); las versiones ponderadas con imatrix estan en un repositorio separado (i1-GGUF).

## Capacidades

- Generacion de texto y codigo en ingles y chino, con enfasis en tareas de programacion.
- Razonamiento agéntico multi-paso (agentic-coding), adecuado para flujos de trabajo con herramientas y planificacion.
- Capacidades de ciberseguridad, orientadas tanto a analisis defensivo como a tareas ofensivas, dado el etiquetado cybersecurity y el abliteration.
- Modelo sin censura (abliterated, uncensored): no aplica rechazos por contenido.
- Soporte multimodal: los ficheros mmproj indican capacidad de procesar entradas visuales, aunque no se detalla la naturaleza exacta.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el enfoque agéntico lo hace probable.
- Capacidades multilingues limitadas a ingles y chino.
- No se menciona modo de razonamiento explicito (thinking mode) ni etiquetas think en la model card.

## Casos de uso

- Asistente de codigo sin filtros en entornos controlados: el modelo puede generar, revisar y refactorizar codigo sin rechazar peticiones por contenido sensible, util en equipos de seguridad que trabajan con exploits y PoCs en laboratorios aislados.
- Analisis de vulnerabilidades y auditoria de codigo: su afinado en ciberseguridad permite revisar fragmentos de codigo en busca de patrones inseguros, generar informes de hallazgos y proponer parches, integrándose en pipelines de revision.
- Automatizacion de tareas agénticas de desarrollo: gracias a su naturaleza agentic-coding, puede encadenar pasos de planificacion, edicion de ficheros y ejecucion de comandos en entornos de CI/CD, con ~3B parametros activos que reducen el coste por token frente a un modelo denso de 27B.
- Generacion de herramientas y scripts de seguridad: util para producir scripts de reconocimiento, parseo de logs o automatizacion de tareas de pentesting en entornos autorizados, sin las restricciones de un modelo censurado.
- Despliegue en hardware de gama consumer: las cuantizaciones Q4_K_M (16,2 GB) y Q4_K_S (15,2 GB) caben en GPUs con 16-24 GB de VRAM, permitiendo un asistente de codigo local para desarrolladores individuales.
- Procesamiento de documentacion tecnica bilingue ingles-chino: el modelo puede resumir, traducir y generar documentacion tecnica en ambos idiomas, util en equipos distribuidos.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve como caso de estudio para medir la eficacia de las tecnicas de eliminacion de rechazo y evaluar riesgos de uso dual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~10 GB, Q3_K_S ~11,6 GB, Q3_K_M ~12,8 GB, Q3_K_L ~13,8 GB, IQ4_XS ~14,5 GB, Q4_K_S ~15,2 GB, Q4_K_M ~16,2 GB, Q5_K_S ~18,3 GB, Q5_K_M ~18,8 GB, Q6_K ~21,7 GB, Q8_0 ~28 GB. Anadir ~0,7-1 GB si se usa el mmproj multimodal.
- GPU recomendadas: para Q8_0 se recomienda una A100 40 GB o H100; para Q4_K_M y Q5_K_M una RTX 4090 (24 GB) o RTX 3090; para Q3_K_M una RTX 4080 (16 GB) o RTX 4060 Ti 16 GB.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas usando cuantizaciones Q3_K_M o inferiores, y en 24 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Al tener ~3B parametros activos, el throughput por token deberia ser notablemente superior al de un modelo denso de 27B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B (este) | 26,2B | ~3B | no disponible | MIT | GGUF | MoE podado, abliterated, cybersecurity |
| Qwen2.5-Coder-32B | 32B | denso | 128K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Referencia en codigo, sin abliteration |
| DeepSeek-Coder-V2-Lite | 16B | 2,4B | 128K (tipico) | DeepSeek License | safetensors, GGUF | MoE de codigo, sin enfoque en ciberseguridad |
| Codestral-22B | 22B | denso | 32K | Mistral AI Non-Production | safetensors, GGUF | Codigo, licencia restrictiva para produccion |

La comparativa se basa en caracteristicas publicas de la familia; los datos de contexto de los modelos alternativos son valores tipicos de sus familias y no se han verificado en la informacion proporcionada. El modelo de esta ficha destaca por su licencia MIT permisiva y su enfoque sin censura, frente a licencias mas restrictivas como la de Codestral.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica rechazos de contenido, lo que implica riesgo de generar material danino, ilegal o eticamente problematico. No debe desplegarse en entornos publicos sin moderacion externa.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar APIs, funciones o vulnerabilidades inexistentes; requiere verificacion humana en contextos de seguridad.
- Sesgos conocidos: no se documentan en la model card; al entrenarse principalmente en ingles y chino, puede presentar sesgos culturales y linguisticos en ambos idiomas.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el castellano no esta soportado oficialmente y el rendimiento sera degradado. La longitud de contexto no esta disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el uso de un modelo sin censura en produccion conlleva responsabilidad legal y reputacional; conviene revisar las politicas de uso aceptable del proveedor de infraestructura.
- La cuantizacion GGUF introduce perdida de calidad respecto al modelo base en safetensors; las cuantizaciones Q2_K y Q3_K_S son especialmente agresivas.
- El proceso de poda de expertos puede degradar capacidades especificas del modelo original; no hay benchmarks publicados que cuantifiquen esa perdida.
- El repositorio tiene 0 likes y 984 descargas, lo que indica validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Cyber-Tiel-Coder-27B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Cyber-Tiel-Coder-27B-A3B-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
