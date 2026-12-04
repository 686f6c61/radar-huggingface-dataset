# mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF

## Resumen

Tenet-14B-Qwen3-Unslop-v2-GGUF es la distribucion en formato GGUF del modelo Tenet-14B-Qwen3-Unslop-v2, un ajuste fino de la familia Qwen3 desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. El modelo parte de una base Qwen3 de aproximadamente 14.700 millones de parametros (14.768.307.200 exactos segun los pesos safetensors) y se ha sometido a un proceso de entrenamiento orientado a razonamiento, uso de herramientas y codigo, con tecnicas de GRPO y un tratamiento que el autor etiqueta como "abliterated" y "uncensored", es decir, con reduccion deliberada de los mecanismos de rechazo.

Su relevancia practica para desarrolladores radica en tres factores. Primero, la disponibilidad de cuantizaciones GGUF estaticas que van desde Q2_K (5,9 GB) hasta Q8_0 (15,8 GB), lo que permite ejecutarlo en hardware de consumo. Segundo, sus etiquetas declaran soporte para razonamiento con etiquetas think, tool calling, uso agentico y codigo, capacidades que lo situan en la estela de los modelos Qwen3 originales. Tercero, la licencia Apache 2.0 facilita su integracion comercial sin las restricciones habituales de otros modelos abiertos.

No obstante, conviene subrayar que esta ficha describe una cuantizacion, no el modelo original: las cifras de rendimiento del modelo base no se trasladan automaticamente a todas las variantes GGUF, y la model card no aporta resultados de benchmarks. La informacion disponible es limitada y se limita practicamente a metadatos, etiquetas y la tabla de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3; detalles especificos no disponibles) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; existen tambien cuantizaciones ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | en, zh, ru (segun la model card); el listado de Hugging Face solo indica en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3, por lo que hereda la arquitectura transformer decoder-only de esa familia, con aproximadamente 14.700 millones de parametros. La model card no detalla el numero de capas, dimensiones ocultas, mecanismos de atencion ni la longitud de contexto nativa, por lo que estos datos deben consultarse en la documentacion del modelo base.

En cuanto al entrenamiento, las etiquetas y metadatos indican el uso de GRPO (Group Relative Policy Optimization) y referencian tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El nombre "Unslop" y las etiquetas "abliterated" y "uncensored" sugieren un proceso de ajuste orientado a reducir respuestas evasivas o excesivamente cautas, probablemente mediante preferencias o RL. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de SFT, DPO o RLHF adicionales mas alla de lo inferido por las etiquetas. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso (segun la model card).
- Razonamiento con modo de pensamiento, indicado por las etiquetas "reasoning" y "thinking" (etiquetas think en la practica).
- Generacion de codigo, con etiqueta explicita "coding".
- Uso de herramientas y function calling, segun la etiqueta "tool-use".
- Comportamiento agentico y razonamiento multi-paso, segun la etiqueta "agentic".
- Respuestas con menor tasa de rechazo gracias al ajuste "abliterated"/"uncensored".
- Compatibilidad con endpoints (etiqueta "endpoints_compatible") y despliegue en vLLM segun las etiquetas.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (9,1 GB) o Q5_K_M (10,6 GB) puede ejecutarse en una GPU de consumo de 12-16 GB y usarse como autocompletado o chat de programacion en IDE, aprovechando su ajuste en codigo y su modo de razonamiento.
- Automatizacion de agentes con tool calling: el modelo puede integrarse en pipelines que requieran invocar APIs o funciones externas, ya que declara soporte de tool-use y comportamiento agentico.
- Procesamiento de conversaciones multi-turno en ingles, chino y ruso: util para soporte al cliente o asistentes internos en organizaciones con esos idiomas, aunque la longitud de contexto debe verificarse en el modelo base.
- Generacion de consultas SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento especifico en tareas de SQL y diagnostico, lo que lo hace candidato para asistentes de bases de datos y triaje de incidencias.
- Prototipado rapido con Ollama o llama.cpp: al estar en GGUF, se puede desplegar en estaciones de trabajo sin GPU dedicada (con Q2_K o Q3_K_S) para pruebas de concepto y evaluacion interna.
- Investigacion sobre alineacion y censura: su naturaleza "abliterated" lo convierte en un objeto de estudio util para comparar comportamientos de rechazo frente a Qwen3 original, siempre con las cautelas eticas correspondientes.
- Despliegue en servidores con vLLM: la etiqueta "vllm" y "fp8" indica compatibilidad con inferencia de alto rendimiento en GPUs de datacenter para cargas concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos. Cualquier cifra de rendimiento del modelo base deberia consultarse en la model card de mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2, que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~5,9 GB; Q3_K_S ~6,8 GB; Q3_K_M ~7,4 GB; Q3_K_L ~8,0 GB; IQ4_XS ~8,3 GB; Q4_K_S ~8,7 GB; Q4_K_M ~9,1 GB; Q5_K_S ~10,4 GB; Q5_K_M ~10,6 GB; Q6_K ~12,2 GB; Q8_0 ~15,8 GB. Añadir margen para el contexto KV cache (aproximadamente 1-3 GB adicionales en contextos largos).
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4070 Ti/4080 (12-16 GB) para Q4_K_M y Q5_K_M; GPUs de 8 GB para Q2_K y Q3_K_S con contexto reducido.
- Cabe en GPU de consumo: si, desde tarjetas de 8 GB con cuantizaciones bajas hasta 24 GB con las mas altas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y vLLM (para el modelo base en safetensors o FP8). El autor referencia el repo i1-GGUF para cuantizaciones ponderadas/imatrix de mayor calidad.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 (este) | ~14,7 B | no disponible | Apache 2.0 | GGUF, safetensors | Ajuste "uncensored" con GRPO, tool-use y codigo |
| Qwen3-14B (original) | ~14,7 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Base del modelo; alineacion estandar, sin "abliteration" |
| Gemma 3 12B | ~12 B | no disponible en esta ficha | Gemma license | safetensors, GGUF | Alternativa de tamano similar con licencia mas restrictiva |
| Mistral Nemo 12B | ~12 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa abierta de tamano comparable |

La comparacion cuantitativa de rendimiento no es posible con la informacion disponible, ya que no se han publicado benchmarks del modelo. La principal diferencia frente a Qwen3-14B original es el ajuste "unslop"/"abliterated", que reduce rechazos a costa de posibles riesgos de seguridad y alineacion.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a Qwen3-14B u otros modelos, por lo que cualquier afirmacion de calidad es especulativa.
- Naturaleza "abliterated" y "uncensored": el modelo ha sido modificado para reducir rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado. No es recomendable para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de ~14 B; no se documentan mitigaciones especificas.
- Idiomas: la model card declara en, zh y ru, pero el listado de Hugging Face solo indica en; el soporte real de chino y ruso no esta verificado. No se declara soporte de castellano.
- Longitud de contexto no documentada en esta ficha: debe consultarse en el modelo base antes de disenar aplicaciones con contextos largos.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M por velocidad y Q8_0 por calidad.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado por un modelo sin alineacion estandar.
- El repositorio ocupa 102 GB, lo que implica descargas parciales: conviene seleccionar unicamente el archivo GGUF de la cuantizacion deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Tenet-14B-Qwen3-Unslop-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-14B-Qwen3-Unslop-v2-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
