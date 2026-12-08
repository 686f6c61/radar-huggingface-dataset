# allitojimenez/Qwen4-35B-A3B-Cyber-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Cyber-oQ4e-mtp es una cuantizacion de 4 bits del modelo sergiogmn/Qwen4-35B-A3B-Cyber, publicada por el usuario allitojimenez. El modelo original deriva de Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, segun indica el propio nombre del modelo base. La variante Cyber ha sido sometida a un proceso de abliteration (reduccion deliberada de la conducta de rechazo) orientado a tareas de seguridad ofensiva, y conserva el codificador de vision y los pesos MTP (multi-token prediction) del modelo de partida.

La aportacion concreta de esta ficha es la cuantizacion: un formato oQ4e (4 bits, calibrado con imatrix) generado con oMLX 0.8.6rc1, pensado para ejecucion en Apple Silicon mediante la libreria MLX. El repositorio ocupa 35,2 GB y contiene 56.823.261.843 parametros reales en safetensors, un valor que supera los 35.000 millones del nombre porque incluye los pesos del codificador de vision y las cabezas MTP adicionales. Es relevante para desarrolladores que quieran ejecutar localmente un modelo MoE multimodal con capacidades de ciberseguridad en equipos Mac con memoria unificada, sin depender de GPUs dedicadas.

La informacion publicada por el autor es muy limitada: solo se han probado dos prompts de texto corto, y no se han evaluado vision, contexto largo ni tareas de ciberseguridad en esta cuantizacion concreta. La model card advierte explicitamente de que el modelo esta pensado solo para investigacion autorizada y no debe desplegarse sin filtros ante usuarios no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal image-text-to-text, con pesos MTP |
| Parametros totales | 56.823.261.843 (safetensors, incluye vision y MTP); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun el nombre del modelo base, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, calibrado con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer de mezcla de expertos con atencion estandar y un codificador de vision para entrada de imagenes, segun el pipeline image-text-to-text declarado en el repositorio. El modelo incorpora pesos MTP (multi-token prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y acelerar la generacion. El nombre 35B-A3B indica 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque la model card no detalla el numero de expertos, el reparto por capa ni la dimension oculta.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el proceso concreto de abliteration aplicado en la variante Cyber. La model card del autor de esta cuantizacion solo indica que se ha realizado una cuantizacion oQ4e con oMLX 0.8.6rc1, que se conservan los pesos MTP y el codificador de vision, y que el unico cambio respecto al modelo fuente es la cuantizacion. Los benchmarks mencionados en la model card original fueron medidos sobre builds GGUF, no sobre esta cuantizacion MLX.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen4-35B-A3B de partida.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con codificador de vision conservado en la cuantizacion.
- Capacidades orientadas a ciberseguridad ofensiva: la variante Cyber reduce deliberadamente los rechazos ante prompts de seguridad ofensiva.
- Decodificacion especulativa mediante pesos MTP, que puede aumentar el throughput en Apple Silicon.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion en seguridad ofensiva autorizada: el modelo permite generar y analizar tecnicas de explotacion, payloads y vectores de ataque en entornos de laboratorio controlados, gracias a la reduccion de rechazos de la variante Cyber. Debe usarse solo sobre sistemas propios o con autorizacion explicita.
- Analisis de imagenes tecnicas en contexto de seguridad: al conservar el codificador de vision, puede procesar capturas de paneles, diagramas de red o interfaces para extraer informacion y razonar sobre ella en una misma conversacion.
- Ejecucion local en Apple Silicon: la cuantizacion oQ4e y la libreria MLX permiten desplegar el modelo en Macs con memoria unificada, sin GPU dedicada, para tareas de asistencia a la investigacion.
- Prototipado de asistentes de pentesting: integrado en un pipeline local, puede ayudar a redactar informes de vulnerabilidades, resumir hallazgos y proponer siguientes pasos en una auditoria, siempre con supervision humana.
- Generacion de codigo y scripts de automatizacion: util para escribir herramientas de reconocimiento, parsers de logs o scripts de explotacion en entornos de laboratorio.
- Experimentacion con decodificacion especulativa: los pesos MTP conservados permiten evaluar el impacto del multi-token prediction en latencia y throughput sobre MLX, como banco de pruebas para investigacion en inferencia eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks del modelo original se midieron sobre builds GGUF y no sobre esta cuantizacion MLX, y que solo se probaron dos prompts de texto corto sin evaluar vision, contexto largo ni tareas de ciberseguridad.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 35,2 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria unificada, mas overhead de ejecucion; se recomienda un minimo de 40-48 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). La libreria MLX no esta pensada para GPUs NVIDIA, por lo que A100 o H100 no son el objetivo de esta cuantizacion.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con 48 GB o mas de memoria unificada; no en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX y oMLX en Apple Silicon; no se ha validado con vLLM, llama.cpp, Ollama ni TGI en esta cuantizacion.
- Latencia y throughput estimados: no disponibles. Los pesos MTP podrian mejorar el throughput, pero no hay mediciones publicadas.
- Requiere trust_remote_code para el codigo del tokenizador de Qwen4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-oQ4e-mtp (este) | 56,8B reales / ~3B activos | no disponible | Apache 2.0 | MLX, Apple Silicon | Cuantizacion 4 bits, vision y MTP conservados |
| sergiogmn/Qwen4-35B-A3B-Cyber | no disponible | no disponible | Apache 2.0 | Modelo fuente sin cuantizar | Variante Cyber con abliteration |
| Qwen/Qwen4-35B-A3B | ~35B / ~3B activos | no disponible | Apache 2.0 | Modelo base original | Sin abliteration, con guardrails estandar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha reducido deliberadamente su conducta de rechazo ante prompts de seguridad ofensiva y no incorpora guardrails; desplegarlo sin filtros ante usuarios no confiables es peligroso.
- El autor restringe el uso a investigacion autorizada y a sistemas propios o con permiso explicito; el uso comercial sin evaluacion de riesgo no esta recomendado.
- Solo se ha probado con dos prompts de texto corto; no hay validacion de vision, contexto largo ni tareas de ciberseguridad en esta cuantizacion.
- Los benchmarks del modelo original se midieron sobre GGUF, no sobre esta cuantizacion MLX, por lo que no son extrapolables.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo sin cuantizar, especialmente en tareas de razonamiento complejo.
- Requiere trust_remote_code, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/allitojimenez/Qwen4-35B-A3B-Cyber-oQ4e-mtp
- Modelo fuente (variante Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: no disponible en la informacion proporcionada
- oMLX: no disponible en la informacion proporcionada
