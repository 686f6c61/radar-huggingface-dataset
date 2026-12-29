# mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF

## Resumen

BLACKBOX-Guard-Inkling-26B es un modelo especializado en ciberseguridad y seguridad de agentes, desarrollado por blackboxai-org y cuantizado en formato GGUF por mradermacher. Con 26.070.385.152 parametros, esta disenado para tareas de guardrail, auditoria de trayectorias de agentes, deteccion de prompt injection y generacion de alertas para sistemas SIEM. La arquitectura emplea un esquema "looped MoE" segun las etiquetas del repositorio, aunque los detalles concretos de capas y expertos no estan disponibles en la informacion proporcionada.

El modelo es relevante ahora porque aborda un problema creciente en despliegues de agentes autonomos: la necesidad de un componente dedicado que supervise y audite las interacciones de otros modelos y agentes en tiempo real, detectando intentos de manipulacion o comportamientos anomalos. Su licencia Apache 2.0 facilita la integracion comercial.

Esta publicacion concreta ofrece cuantizaciones estaticas GGUF en un rango que va de 11,0 GB (Q2_K) a 27,9 GB (Q8_0), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. El modelo base es blackboxai-org/BLACKBOX-Guard-Inkling-26B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (segun etiquetas del repositorio; detalles de capas y expertos no disponibles) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj-Q8_0 y mmproj-f16 (complemento multimodal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantizacion estatica de mradermacher); el modelo base usa safetensors via transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base BLACKBOX-Guard-Inkling-26B emplea una arquitectura "looped MoE" (mixture of experts con bucle), segun las etiquetas del repositorio. No se proporcionan datos sobre el numero de capas, el numero de expertos, la dimension de las representaciones ni el mecanismo exacto de bucle. Tampoco se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras.

La publicacion de mradermacher se limita a generar cuantizaciones GGUF estaticas del modelo base mediante la libreria transformers. Los archivos mmproj-Q8_0 y mmproj-f16 indican que el modelo original incluye componentes multimodales (probablemente proyeccion de vision), aunque no se especifica su funcion exacta dentro del pipeline de seguridad.

## Capacidades

- Auditoria de trayectorias de agentes: analisis de secuencias de acciones y decisiones de agentes autonomos para detectar comportamientos anomalos.
- Deteccion de prompt injection: identificacion de intentos de manipulacion en prompts de entrada.
- Funcion de guardrail: actuacion como barrera de seguridad en sistemas conversacionales y pipelines de agentes.
- Generacion de eventos para SIEM: produccion de alertas estructuradas compatibles con sistemas de gestion de eventos e informacion de seguridad.
- Clasificacion y etiquetado de contenido malicioso o sospechoso en flujos de texto.
- Soporte conversacional (etiqueta "conversational").
- Capacidades multimodales parciales (presencia de archivos mmproj, funcion exacta no documentada).
- Soporte de tool calling y function calling: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Supervision de agentes autonomos en produccion: integrar el modelo como auditor que revisa la trayectoria de acciones de un agente (llamadas a herramientas, decisiones de planificacion) y emite una alerta cuando detecta desviaciones respecto a politicas definidas. Es adecuado porque sus etiquetas cubren explicitamente trajectory-auditing y agent-safety.
- Proteccion frente a prompt injection en chatbots: colocar el modelo como filtro previo o posterior a un LLM principal para identificar prompts maliciosos. Su etiqueta prompt-injection indica entrenamiento especifico en esta tarea.
- Generacion de alertas SIEM: conectar el modelo a un pipeline que consuma logs de interacciones de agentes y genere eventos estructurados que alimenten un SIEM, gracias a su etiqueta siem.
- Guardrail en plataformas de atencion al cliente: validar las respuestas y las entradas de usuario en conversaciones multi-turno para bloquear contenido que intente exfiltrar datos o manipular el sistema.
- Evaluacion de seguridad de modelos y agentes en investigacion: usar el modelo como juez automatico en experimentos de red teaming, clasificando intentos de jailbreak y trayectorias de ataque.
- Cumplimiento normativo y auditoria de logs: analizar registros historicos de sistemas de IA para detectar patrones de abuso y documentar incidentes con etiquetas consistentes.
- Filtrado de entrada en APIs de agentes: desplegar el modelo en una pasarela de entrada (con cuantizacion Q4_K_M, 17,6 GB) que inspeccione cada solicitud antes de reenviarla al modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar KV cache): Q2_K 11,0 GB; Q3_K_S 12,7 GB; Q3_K_M 13,8 GB; Q3_K_L 14,3 GB; IQ4_XS 14,9 GB; Q4_K_S 16,2 GB; Q4_K_M 17,6 GB; Q5_K_S 18,7 GB; Q5_K_M 20,0 GB; Q6_K 23,6 GB; Q8_0 27,9 GB. Hay que anadir la memoria del contexto KV, no disponible en la informacion.
- GPU recomendadas: para Q4_K_M o superiores, una GPU con 24 GB o mas (RTX 4090, RTX 3090, A6000) permite cargas parciales o completas segun contexto; para Q8_0 se recomienda A100 40/80 GB, H100 o dos GPUs de 24 GB. Las cuantizaciones Q2_K a Q3_K_L (~11-14 GB) caben en GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB, y parcialmente en 12 GB con offload.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base usa transformers. No se documentan despliegues con vLLM ni TGI para estos archivos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio modelo base (blackboxai-org/BLACKBOX-Guard-Inkling-26B) es la alternativa directa en safetensors; las cuantizaciones ponderadas/iMatrix estan en mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BLACKBOX-Guard-Inkling-26B-GGUF (este) | ~26B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, 11-27,9 GB |
| BLACKBOX-Guard-Inkling-26B (base) | ~26B | no disponible | Apache 2.0 | safetensors (transformers) | Modelo original |
| BLACKBOX-Guard-Inkling-26B-i1-GGUF | ~26B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas |
| Otros modelos de guardrail comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos |

## Limitaciones y advertencias

- Solo soporta ingles; su uso en entornos en castellano u otros idiomas puede degradar la deteccion.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precision, recall o tasas de falsos positivos en tareas de guardrail.
- Riesgo de alucinacion inherente a los modelos de lenguaje: las alertas o clasificaciones generadas deben validarse en produccion antes de accionar bloqueos automaticos.
- La arquitectura "looped MoE" no esta documentada en detalle, lo que dificulta estimar el comportamiento bajo contextos largos o cargas elevadas.
- La etiqueta multimodal (mmproj) sugiere capacidades de vision sin documentar; no asumir su funcionamiento sin pruebas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base y de los datos de entrenamiento, no disponibles en esta ficha.
- Las cuantizaciones Q2_K y Q3 pueden degradar significativamente la calidad en tareas de clasificacion fina; se recomienda Q4_K_M o superior para guardrails en produccion.
- El tamano del repositorio (190,5 GB) implica descargas grandes si se quieren todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Cuantizaciones ponderadas/iMatrix: https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF
- Pagina de vista general del autor: https://hf.tst.eu/model#BLACKBOX-Guard-Inkling-26B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion (mradermacher): https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
