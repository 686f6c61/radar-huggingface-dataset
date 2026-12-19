# agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-AP-GGUF es una cuantizacion GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AgentionAI. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de Mistral AI con 95.192.439.439 parametros totales y aproximadamente 6.700 millones de parametros activos por token, disenado para generacion de texto con una ventana de contexto de 1 millon de tokens.

La variante "AP" (fast checkpoint) esta optimizada para velocidad de decodificacion: los pesos de los expertos se mantienen en el formato MXFP4 original de Mistral copiados bit a bit, mientras que el resto de pesos se codifican en tipos estandar de llama.cpp (Q4_K, Q6_K, Q8_0). El resultado ocupa 53,2 GB repartidos en dos shards y esta pensado para ejecutarse en llama.cpp, aunque requiere una build especifica (PR #35028) porque la arquitectura aun no esta integrada en la rama principal.

Su relevancia practica radica en que permite ejecutar un MoE de casi 100.000 millones de parametros con solo 6.700 millones activos en hardware de consumo o servidores modestos, manteniendo el contexto de 1M tokens y la posibilidad de decodificacion especulativa mediante la cabeza MTP separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, con cabeza de multi-token prediction (MTP) separada |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 6.700 millones (segun el nombre A7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Expertos en MXFP4 (bit a bit); resto en Q4_K, Q6_K y Q8_0; normas en F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (licencia "other" con nombre propio) |
| Formato de pesos | GGUF (2 shards de 25,5 GB y 25,9 GB; MTP draft opcional de 1,8 GB en Q6_K) |

Datos adicionales: tamano del repo 53,2 GB, modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (commit 9cd610c3), solo texto (sin proyector de vision), libreria gguf, pipeline text-generation.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts propia de Mistral AI dentro de la familia "Mistral 5": 95.200 millones de parametros totales de los que se activan unos 6.700 millones por token, lo que reduce el coste computacional de inferencia a niveles de un modelo denso de ~7B manteniendo la capacidad de un modelo mucho mayor. Incluye una cabeza de multi-token prediction (MTP) que predice 3 tokens por adelantado y que en este repo se distribuye como archivo GGUF independiente (`mtp-Nano-95B-A7B-Q6_K.gguf`, bloque `blk.40`, 27 tensores) para usarse como draft en decodificacion especulativa. La plantilla de chat admite el parametro `reasoning_effort` para ajustar el esfuerzo de razonamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible tampoco detalla innovaciones de atencion mas alla de la ventana de 1M tokens y la cabeza MTP. Esta variante AP no reentrena ni modifica el modelo: solo reempaqueta los pesos del modelo base en GGUF, manteniendo los expertos en MXFP4 original y recodificando el resto con un encoder propio de AgentionAI.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational), con plantilla Jinja propia que debe aplicarse con `--jinja` en llama.cpp.
- Razonamiento configurable mediante el parametro `reasoning_effort` de la plantilla de chat.
- Contexto de hasta 1.000.000 tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Decodificacion especulativa mediante la cabeza MTP separada (prediccion de 3 tokens hacia delante), aunque el autor no ha medido la tasa de aceptacion.
- Capacidad MoE con 6.700 millones de parametros activos, orientada a velocidad de decodificacion.
- Solo texto: no incluye proyector de vision ni capacidades multimodales.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: el autor menciona pruebas con agentes de programacion, pero indica que aun no las ha ejecutado sobre esta variante.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno muy largas y consultar historiales completos gracias a su ventana de 1M tokens, con un coste de inferencia propio de un modelo de ~7B activos.
- Procesamiento de documentos extensos: analisis, resumen y preguntas sobre contratos, informes o bases de codigo de cientos de miles de tokens en una sola pasada, sin troceado agresivo.
- Asistentes de programacion locales: con 53,2 GB de pesos y 6,7B activos, puede ejecutarse en una estacion de trabajo con una GPU de 48-80 GB o en configuracion CPU+GPU, ofreciendo un asistente de codigo privado sin salida a la nube.
- Generacion de codigo en pipelines: integrable via `llama-server` con API compatible con OpenAI, util para completar codigo o generar tests en entornos de CI/CD autoalojados.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort` permite usar el modelo en modo rapido para tareas simples o con mayor esfuerzo para problemas complejos, ajustando latencia y calidad segun la carga.
- Decodificacion especulativa en produccion: el archivo MTP opcional permite acelerar la generacion en runtimes que lo soportan como draft, reduciendo latencia en tareas de decodificacion larga (pendiente de medicion por el autor).
- Despliegue en hardware modesto: al activar solo 6.700 millones de parametros, es viable en servidores con una o dos GPUs de gama alta o incluso en configuraciones mixtas CPU/GPU con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las mediciones de velocidad de decodificacion y de fidelidad frente a su GGUF de calidad completa estan pendientes, y que no ha ejecutado sus pruebas de agentes de programacion sobre esta variante. Tampoco hay datos de tasa de aceptacion del draft MTP.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 53 GB para cargar el modelo completo en memoria (dos shards de 25,5 GB y 25,9 GB), mas overhead de contexto KV; el archivo MTP opcional anade 1,8 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB o 2x A6000 de 48 GB) para cargar los 53 GB completos.
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) ni en GPUs de 32 GB; requiere reparto entre varias GPUs o descarga parcial a RAM del sistema via llama.cpp.
- Opciones de despliegue: llama.cpp exclusivamente (build con el PR #35028, rama `nemochonk`), usando `llama-server -m <primer shard> --jinja`. vLLM, TGI, Ollama y otros runtimes no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor no ha medido velocidad de decodificacion para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-AP-GGUF | 95,2B / ~6,7B | 1M | GGUF (MXFP4 + Q4_K/Q6_K/Q8_0) | mistral-5-ecosystem-open-weight | Disponible, requiere llama.cpp PR #35028 |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (calidad completa, AgentionAI) | 95,2B / ~6,7B | 1M | GGUF | mistral-5-ecosystem-open-weight | Disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / ~6,7B | 1M | Pesos originales (BF16/FP8/MXFP4) | mistral-5-ecosystem-open-weight | Disponible |

No se dispone de informacion sobre modelos comparables de otros fabricantes con arquitectura MoE y contexto de 1M en la informacion proporcionada.

## Limitaciones y advertencias

- La rama principal de llama.cpp no puede cargar este modelo todavia; es obligatorio compilar el PR #35028. La compatibilidad futura no esta garantizada hasta que se integre.
- Licencia restrictiva: los operadores de Model-as-a-Service y las empresas con mas de 1.000 millones de dolares de ingresos necesitan una licencia comercial separada de Mistral AI. El aviso de copyright y permiso debe acompanar a cualquier copia.
- Solo texto: no hay soporte de vision.
- El autor no ha medido la perdida de calidad frente a su GGUF de calidad completa ni la velocidad de decodificacion; las afirmaciones de "fast checkpoint" no estan cuantificadas.
- La tasa de aceptacion del draft MTP no se ha medido y no se hace ninguna promesa de velocidad.
- Idiomas soportados no disponibles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Los expertos se mantienen en MXFP4, por lo que no hay margen adicional de cuantizacion en esa parte; el resto de pesos ya esta cuantizado a Q4_K/Q6_K/Q8_0, lo que puede afectar a la precision frente al modelo base.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-AP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF de calidad completa (AgentionAI): https://huggingface.co/agentionai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Perfil de AgentionAI: https://huggingface.co/agentionai
- Sitio de AgentionAI: https://www.agention.ai/
- Perfil de Mistral AI: https://huggingface.co/mistralai
- llama.cpp PR #35028 (soporte de arquitectura): https://github.com/ggml-org/llama.cpp/pull/35028
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
