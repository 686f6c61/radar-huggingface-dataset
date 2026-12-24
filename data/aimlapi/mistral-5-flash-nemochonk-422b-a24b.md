# aimlapi/Mistral-5-Flash-NemoChonk-422B-A24B

## Resumen

NemoChonk Flash 422B A24B (comercializado como Mistral 5 Flash) es un modelo de lenguaje de pesos abiertos publicado por Mistral AI en formato preview, y esta ficha corresponde a la réplica subida a Hugging Face por el proveedor de API AI/ML API (id `aimlapi/Mistral-5-Flash-NemoChonk-422B-A24B`), cuyo modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Se trata de un transformer de mezcla de expertos (MoE) con 422,1B parametros totales y 24,1B activos por token, lo que le permite combinar capacidad de un modelo de escala muy alta con un coste de inferencia comparable al de un modelo denso de ~24B.

Su rasgo diferencial es una ventana de contexto de 1 millon de tokens y entrada multimodal de texto e imagen, orientada explicitamente a cargas de trabajo agenticas y de generacion de codigo. En el indice Artificial Analysis Intelligence Index v5.0.2 reportado por Mistral alcanza 40,4 puntos, por detras de DeepSeek V4.1 Flash 1214 Max (40,6) y por delante de Amazon Ergo (38,0) y GLM-5.3 (31,3).

Es relevante ahora porque compite en la franja de MoE de gran escala con contexto de 1M, un espacio donde la mayoria de alternativas o bien son cerradas o bien exigen infraestructura de multiples aceleradores. La licencia no es Apache ni MIT: se distribuye bajo `mistral-5-ecosystem-open-weight-license`, con condiciones especificas que conviene revisar antes de un despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other`) |
| Formato de pesos | no disponible |
| Modalidades de entrada | Texto e imagen |
| Version | Preview |
| Publicador de esta replica | aimlapi (modelo base: mistralai/NemoChonk-Flash-422B-A24B-Preview) |
| Fecha de subida | 2026-12-17 |

## Arquitectura y entrenamiento

La model card describe un MoE de 422,1B parametros totales con 24,1B activos, lo que implica un ratio de activacion de aproximadamente el 5,7 % del total de parametros por token. No se detalla el numero de expertos, la granularidad del enrutado, el uso de expertos compartidos ni si el modelo emplea atencion lineal o hibrida junto a la atencion estandar para sostener el contexto de 1M tokens: esa informacion no esta disponible en la documentacion proporcionada, y la etiqueta `moe` es el unico descriptor arquitectonico explicito.

Tampoco se han publicado en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o entrenamiento por refuerzo verificable. Si se documenta un parametro de control de razonamiento (`reasoning_effort`) con tres niveles —`low`, `high` y `max`—, lo que indica que el modelo fue entrenado con un modo de razonamiento configurable en esfuerzo computacional. La configuracion de muestreo recomendada por Mistral es `temperature=1.0`, `top_p=1.0` y `min_p=0.005`. Para la inferencia se recomienda el fork de vLLM mantenido por Mistral (`Mistral5-NemoChonk-Preview`), lo que sugiere que el modelo incorpora kernels o rutas de ejecucion no presentes en vLLM upstream.

## Capacidades

- Generacion de texto en modo conversacional y de un solo turno.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`low`, `high`, `max`).
- Generacion y asistencia de codigo, area destacada por el propio autor.
- Entrada multimodal de imagen: el modelo acepta imagenes junto con texto.
- Orientacion a agentes y flujos multi-paso, segun la model card.
- Contexto de 1M tokens que permite ingerir repositorios completos o documentos extensos en una sola ventana.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se listan idiomas soportados.
- Capacidad de audio: no disponible.

## Casos de uso

- Analisis de repositorios de codigo completos: con 1M de tokens de contexto el modelo puede recibir un monorepo o varios ficheros interrelacionados sin troceado, lo que reduce la perdida de dependencias cruzadas en tareas de refactorizacion o auditoria.
- Asistente de ingenieria en CI/CD: revision de pull requests y generacion de parches sobre ficheros grandes; la rama de codigo y la etiqueta de agente son las capacidades que el autor destaca explicitamente.
- Extraccion de informacion sobre documentacion extensa: contratos, normativa o expedientes de cientos de miles de tokens procesados en una unica pasada, sin pipeline de recuperacion.
- Flujos agenticos de varios pasos: tareas donde el modelo encadena planificacion, ejecucion de acciones y verificacion, aprovechando la ventana larga para mantener el estado de la tarea y el historial de herramientas.
- Analisis de documentos con imagenes: facturas, planos, capturas de pantalla o tablas escaneadas combinadas con texto de referencia en la misma consulta, gracias a la entrada multimodal.
- Atencion al cliente con historial largo: conversaciones multi-turno respaldadas por el historial completo del cliente y la base de conocimiento en el mismo contexto.
- Razonamiento de alta dificultad por lotes: activando `reasoning_effort` en `max` para tareas de matematicas, planificacion o sintesis donde el coste adicional de tokens de razonamiento se justifica frente a un ahorro en revision humana.
- Acceso gestionado por API sin infraestructura propia: a traves del endpoint compatible con OpenAI de AI/ML API, con facturacion por token, lo que permite evaluar el modelo sin reservar 8x H100.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible proceden de la model card de Mistral, que AI/ML API reproduce sin volver a ejecutar. Corresponden al indice agregado Artificial Analysis Intelligence Index v5.0.2, no a benchmarks desagregados como MMLU, HumanEval o GSM8K, que no estan disponibles.

| Modelo | Parametros totales / activos | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | 40,6 |
| Mistral 5 Flash Preview (Max) | 422,1B / 24,1B | 40,4 |
| Amazon Ergo | 1,1T / 55B | 38,0 |
| GLM-5.3 | 744B / 40B | 31,3 |

No se han publicado resultados desagregados por tarea (codigo, matematicas, multimodal) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia aritmetica de peso, 422,1B parametros en FP8/BF16 requieren del orden de cientos de GB de memoria agregada; no se han publicado cifras oficiales de VRAM ni configuraciones de cuantizacion.
- GPU recomendadas por Mistral: 8x H100, 4x H200 o 2x B200.
- GPU de consumo (RTX 4090 y similares): no cabe en una unica GPU consumer segun los requisitos publicados; no se documenta ninguna via de ejecucion en hardware consumer.
- Opciones de despliegue: fork de vLLM de Mistral (`github.com/mistral/Mistral5-NemoChonk-Preview`), que es la ruta recomendada. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Alternativa sin GPU: endpoint compatible con OpenAI de AI/ML API, con pago por token.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Indice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Flash (NemoChonk Flash 422B A24B) | 422,1B / 24,1B | 1M | 40,4 | mistral-5-ecosystem-open-weight-license | Pesos abiertos (preview) + API |
| DeepSeek V4.1 Flash 1214 (Max) | 552B / 8B-16B | no disponible | 40,6 | no disponible | no disponible |
| Amazon Ergo | 1,1T / 55B | no disponible | 38,0 | no disponible | no disponible |
| GLM-5.3 | 744B / 40B | no disponible | 31,3 | no disponible | no disponible |

La comparativa se limita al indice agregado que reproduce la model card de Mistral: para el resto de modelos no se dispone de contexto, licencia ni condiciones de acceso en la informacion proporcionada. En ese indice, Mistral 5 Flash se situa a 0,2 puntos de DeepSeek V4.1 Flash 1214 Max con un 24 % menos de parametros totales y un ratio de activacion mas alto (24,1B frente a 8B-16B).

## Limitaciones y advertencias

- Modelo en version preview: puede haber cambios de comportamiento, retirada de pesos o revisiones de licencia.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo generativo, la generacion anclada a contexto de 1M tokens no garantiza fidelidad a la fuente.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue mas alla del ingles.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia permisiva estandar y no se han detallado en la informacion disponible las restricciones de uso comercial; hay que leer el fichero LICENSE.md del modelo base antes de cualquier despliegue en produccion.
- Esta ficha corresponde a una copia subida por AI/ML API (0 descargas, 0 likes en el momento de la consulta). Para produccion conviene referenciar los pesos originales de `mistralai` y verificar la integridad de la replica.
- No se documenta soporte de tool calling ni de function calling; si el caso de uso depende de ello, hay que validarlo empiricamente antes de integrarlo en un pipeline agentico.
- El despliegue local exige configuraciones de 8x H100, 4x H200 o 2x B200, lo que descarta el autoalojamiento en un unico nodo de GPU consumer.
- El indice de referencia procede de la model card del autor y no ha sido replicado por el tercero que redistribuye los pesos.
- No se dispone de informacion sobre tipos de cuantizacion, formatos de pesos ni consumo de VRAM, lo que impide planificar el despliegue unicamente con estos datos.

## Enlaces

- Hugging Face (esta replica): https://huggingface.co/aimlapi/Mistral-5-Flash-NemoChonk-422B-A24B
- Modelo original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Endpoint en AI/ML API: https://aimlapi.com/models/mistralai-mistral-5-flash
- Comunidad (Discord): https://discord.gg/pnv9K7D3Dg
