# mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la designación A3B del nombre lo indica). Lo desarrolla mr-andrey-isachenko y esta versión concreta la publica mradermacher como cuantizaciones GGUF estáticas del modelo original en safetensors. El modelo parte de una base Qwen3.6 y ha sido sometido a un proceso de ajuste fino con GRPO sobre datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR), orientado a eliminar el estilo de respuesta sobrecargado ("unslop"), reforzar el uso de herramientas y el razonamiento agéntico, y eliminar el rechazo excesivo mediante técnicas de abliteration.

El interés práctico de esta ficha reside en que ofrece un modelo de 35B con activación dispersa (~3B activos), lo que reduce el coste computacional por token frente a un denso equivalente, y en que se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La versión GGUF incluye cuantizaciones desde Q2_K (13,3 GB) hasta Q8_0 (37,9 GB), además de un módulo multimodal mmproj, lo que facilita su despliegue en hardware de consumo.

No se dispone de información sobre la longitud de contexto, el número exacto de tokens de entrenamiento ni los resultados de benchmarks en la documentación proporcionada; estos datos se marcan como no disponibles en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); base Qwen3.6; incluye módulo multimodal (mmproj) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | Aproximadamente 3.000 millones (designación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16; también disponibles cuantizaciones con imatrix (i1-GGUF) |
| Idiomas soportados | en, zh, ru (según model card); la ficha de Hugging Face solo lista en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta versión); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE): de los 35,5 mil millones de parámetros totales, solo alrededor de 3 mil millones se activan por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. El modelo base es mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3, construido a partir de Qwen3.6 y ajustado con GRPO (Group Relative Policy Optimization) sobre tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, orientados respectivamente a contraste de respuestas, evaluación de estilo conversacional y generación de SQL en incidentes. El modelo incorpora técnicas de abliteration (eliminación de direcciones de rechazo) y se etiqueta como "uncensored". Los tags indican soporte de decodificación especulativa (MTP, multi-token prediction) y compatibilidad con vLLM y endpoints. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento agéntico y multi-step reasoning (tags "agentic", "conversational").
- Uso de herramientas y function calling (tags "tool-use", "agentic").
- Generación de código (tag "coding").
- Generación de SQL en contextos de incidentes (dataset Tenet-Incident-SQL-RLVR).
- Capacidades multimodales mediante el módulo mmproj incluido en el repo GGUF (procesamiento de imagen además de texto).
- Decodificación especulativa mediante MTP (multi-token prediction) para acelerar la inferencia.
- Multilingüe limitado a inglés, chino y ruso según la model card.
- Modo "uncensored"/abliterated: menor tendencia al rechazo de peticiones.

## Casos de uso

- Asistencia conversacional multi-turno: el modelo mantiene diálogos con memoria de contexto y está ajustado para evitar respuestas redundantes o excesivamente formateadas ("unslop"), lo que resulta útil en interfaces de chat de atención al cliente donde se busca naturalidad.
- Agentes autónomos con uso de herramientas: los tags "agentic" y "tool-use" indican que puede invocar funciones externas, lo que permite construir pipelines de automatización que consulten APIs, bases de datos o servicios web de forma encadenada.
- Generación de código en producción: el tag "coding" y la integración con vLLM permiten desplegarlo como servicio de autocompletado o generación de código en entornos de desarrollo, con la ventaja de los ~3B parámetros activos para reducir latencia.
- Análisis y generación de SQL en respuesta a incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para consultas SQL en contextos operativos, útil en herramientas de observabilidad o postmortems automatizados.
- Procesamiento multimodal de documentos: el módulo mmproj permite procesar imágenes junto con texto, lo que habilita casos como extracción de información de capturas de pantalla o diagramas en flujos de soporte técnico.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (21,8 GB) y Q5_K_M (25,4 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, lo que facilita prototipado local y entornos de desarrollo sin infraestructura de datacenter.
- Razonamiento multi-step en entornos de investigación: la combinación de GRPO y decodificación especulativa MTP lo hace adecuado para tareas de razonamiento encadenado donde se prioriza el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~13,3 GB; Q3_K_S ~15,6 GB; Q3_K_M ~17,3 GB; Q3_K_L ~18,7 GB; IQ4_XS ~19,5 GB; Q4_K_S ~20,5 GB; Q4_K_M ~21,8 GB; Q5_K_S ~24,7 GB; Q5_K_M ~25,4 GB; Q6_K ~29,3 GB; Q8_0 ~37,9 GB. Añadir ~0,7-1,0 GB si se usa el módulo mmproj multimodal.
- GPU recomendadas: para Q4_K_M y Q5_K_M, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090, A10G). Para Q8_0, GPUs con 40-48 GB (A100 40GB, A6000, L40S). Para Q6_K, 32 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S, con pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (el modelo base está etiquetado como compatible con vLLM y endpoints), transformers con soporte GGUF. Para cuantizaciones con imatrix, usar los ficheros i1-GGUF.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3B parámetros activos y el soporte de decodificación especulativa MTP deberían reducir la latencia frente a un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors | MoE, abliterated, multimodal vía mmproj, GRPO |
| Qwen3-30B-A3B (referencia de la familia) | ~30B | ~3B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | MoE denso de referencia de Qwen; sin ajuste "unslop" |
| Mixtral 8x7B | ~46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF | MoE con más parámetros activos; sin capacidades multimodales nativas |

La comparación con Qwen3-30B-A3B es la más directa por compartir familia y orden de magnitud de parámetros activos; Mixtral 8x7B sirve como referencia de MoE de mayor coste por token. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El modelo está marcado como "abliterated" y "uncensored": se ha eliminado parcialmente la tendencia al rechazo, lo que implica un mayor riesgo de generar contenido inapropiado, sesgado o dañino sin filtros. Requiere moderación adicional en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos.
- El ajuste con GRPO sobre datasets propios puede introducir sesgos específicos de esos datos (estilo "unslop", SQL de incidentes) que no se han evaluado de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.6 puede tener condiciones adicionales que conviene verificar en su repositorio original.
- El tamaño del repo (244,4 GB) y la multiplicidad de cuantizaciones exigen seleccionar cuidadosamente el fichero; las cuantizaciones Q2_K y Q3_K_S degradan la calidad de forma notable.
- El módulo mmproj es un suplemento multimodal; su calidad y alcance no están documentados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Tenet-35B-A3B-Qwen3.6-Unslop-v3-i1-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Tenet-35B-A3B-Qwen3.6-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
