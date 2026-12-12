# Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato Q4_K_M del modelo Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated, una variante "abliterated" (con los mecanismos de rechazo suprimidos) del Qwen3.8 de 27B, especializada en generacion de codigo y con modo de razonamiento eficiente. Lo publica el usuario Atlas3D, no el desarrollador original del modelo base, y su interes principal es que empaqueta los pesos en un unico fichero de 16,8 GB que cabe en una GPU de consumo de 24 GB manteniendo una ventana de contexto de 65.536 tokens.

El modelo base procede de huihui-ai, que a su vez deriva de la familia Qwen3.5 (arquitectura declarada en la cabecera GGUF como `qwen35`). Cuenta con 27.320.697.856 parametros totales y una innovacion destacable: conserva los tensores de prediccion multi-token (MTP, `nextn_predict_layers = 1`), lo que permite decodificacion especulativa autocontenida en llama.cpp sin un modelo borrador separado.

Es relevante ahora porque demuestra un patron de publicacion cada vez mas comun: cuantizaciones comunitarias de modelos derivados, con documentacion honesta sobre lo que no se ha medido. El autor declara explicitamente que no existen metricas de fidelidad de cuantizacion (KL, perplejidad, benchmarks de codigo) frente a los pesos BF16 originales, y que el comportamiento multimodal no esta verificado porque el repositorio no incluye proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35` (familia Qwen3.5) con MTP (`nextn_predict_layers = 1`) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion recomendada; limite declarado en metadatos GGUF de 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, 866 tensores, `general.file_type = 15` (Q4_K_M) |
| Tamano del fichero | 16.810.715.136 bytes (SHA-256 `299b3c3d0e8713a99b0c926ebb85d79370fce27cee166decc3e3a7217c06fed6`) |
| Proyector de vision | no incluido en el repositorio (`--mmproj` externo necesario) |
| Libreria | llama.cpp / GGUF |
| Descargas | 684 |
| Fecha de creacion | 2026-11-09 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5 con 27.320 millones de parametros. La cabecera GGUF declara `qwen35.nextn_predict_layers = 1` y 15 tensores `blk.64.*` (incluidos los `blk.64.nextn.*`), lo que habilita la decodificacion especulativa MTP dentro de llama.cpp mediante `--spec-type draft-mtp`. El modelo base incorpora un modo de razonamiento "EfficientThink" y un ajuste orientado a codigo ("Coder390"), y ha sido sometido a abliteration, un proceso de edicion de pesos que elimina direcciones de activacion asociadas al rechazo de peticiones.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se documenta el proceso de cuantizacion: el autor reconoce que no archiva el log de conversion ni dispone de evaluacion de fidelidad frente a BF16. La cuantizacion es Q4_K_M simple, sin imatrix calibrada, decision tomada para encajar en 24 GB de VRAM con 65.536 tokens de contexto. El campo `general.base_model.0.repo_url` de la cabecera apunta al repositorio upstream de `nerkyor` y no al checkpoint abliterated de `huihui-ai`.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en programacion (sufijo "Coder390").
- Razonamiento con modo de pensamiento eficiente ("EfficientThink"), que segun la denominacion del modelo base reduce el coste de tokens de razonamiento.
- Decodificacion especulativa MTP autocontenida: el propio modelo actua como borrador de si mismo en llama.cpp.
- Soporte de conversacion multi-turno (tag `conversational`).
- Tool calling y function calling: no confirmado en la informacion disponible; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, pero no se detalla.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente.
- Multimodal (image-text-to-text): declarado en el pipeline tag, pero sin proyector incluido; requiere un `.mmproj-f16.gguf` externo (por ejemplo, el de mradermacher) y no hay benchmark multimodal archivado.
- Multilingue: no disponible.
- Modo sin censura (abliterated): el autor advierte que no se ha medido la tasa de rechazo ni existe evaluacion de seguridad sobre esta cuantizacion.

## Casos de uso

- Asistencia de programacion local: con 27B parametros en Q4_K_M y 65.536 tokens de contexto, el modelo puede mantener conversaciones largas sobre un repositorio de codigo en una sola GPU de 24 GB, sin depender de servicios en la nube.
- Generacion de codigo en pipelines de CI/CD: el formato GGUF permite desplegarlo con llama.cpp o llama-server en infraestructura propia; la decodificacion MTP acelera la generacion de parches y tests en entornos con GPU modesta.
- Razonamiento sobre documentacion tecnica extensa: la ventana de 65.536 tokens admite cargar manuales, especificaciones o ficheros README completos y hacer preguntas sobre ellos en una sola pasada.
- Prototipado de agentes de codigo: la combinacion de modo de razonamiento y contexto largo permite iteraciones multi-paso sobre tareas de refactorizacion, aunque el soporte de tool calling no esta confirmado y habria que validarlo.
- Investigacion sobre abliteration y seguridad: util para estudiar el comportamiento de modelos con los rechazos suprimidos en un entorno controlado y con pesos abiertos, comparando respuestas frente a la variante no abliterated.
- Despliegue en estaciones de trabajo con RTX 3090 o 4090: el fichero de 16,8 GB cabe en 24 GB de VRAM dejando margen para cache KV; el autor reporta cargas exitosas con `-ngl 999 -c 65536 -np 1`.
- Experimentacion con decodificacion especulativa: sirve como banco de pruebas para medir la aceptacion de borradores MTP en llama.cpp sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente la ausencia de metricas de calidad (KL divergence, acuerdo top-1, perplejidad, benchmarks de codigo) frente a los pesos BF16 upstream, y marca esa afirmacion como `untested`.

Los unicos datos de rendimiento son logs de servidor no archivados, en un unico RTX 3090 (24 GB) con llama.cpp master `f74e2fa`, con peticiones de menos de 100 tokens y buckets de aceptacion `0-40%` y `55-80%` omitidos:

| Metrica | Valor reportado |
|---|---|
| Throughput en bandas de aceptacion reportadas | 42,5 / 56,6 / 62,9 tokens/s |
| Throughput con peticiones de >= 2.000 tokens | 74 tokens/s |
| Hardware | RTX 3090 24 GB, `-ngl 999 -c 65536 -np 1 --spec-type draft-mtp --spec-draft-n-max 2` |

Estos valores no estan validados de forma aislada ni controlada y no deben extrapolarse a otras GPU, drivers, caches KV cuantizadas o commits de llama.cpp.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 16,8 GB; con cache KV para 65.536 tokens y overhead de llama.cpp, se necesita una GPU de 24 GB para la configuracion recomendada.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para la configuracion validada por el autor; A100 40/80 GB o H100 para contextos cercanos al limite de 262.144 tokens o mayor paralelismo (`-np > 1`).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB; en 16 GB no cabe el modelo completo y requeriria offload parcial a CPU, con caida de rendimiento no medida.
- Opciones de despliegue: llama.cpp (llama-server, `--spec-type draft-mtp`), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio) aunque la decodificacion MTP puede no estar soportada en todas las versiones.
- Latencia y throughput: 42,5 a 62,9 tokens/s en peticiones cortas y 74 tokens/s en peticiones de 2.000 tokens o mas, segun logs no archivados en RTX 3090; sin datos para otras GPU.
- Vision: requiere proyector externo `.mmproj-f16.gguf`; el autor lo ejecuto en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Atlas3D, Q4_K_M) | 27,3B | 65.536 (recomendado) / 262.144 (metadatos) | GGUF Q4_K_M | Apache 2.0 | Abliterated, MTP, sin proyector de vision |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated | 27,3B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base de este GGUF; pesos completos |
| Qwen3.5 27B original (upstream) | 27,3B | no disponible | safetensors | no disponible | Sin abliteration; comportamiento de rechazo intacto |
| Otras cuantizaciones comunitarias del mismo base (p. ej. repos GGUF de huihui-ai o mradermacher) | 27,3B | variable | GGUF (varios niveles) | Apache 2.0 | Pueden incluir proyector `.mmproj` o niveles Q5/Q6/Q8 |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de evaluacion de calidad: no hay KL divergence, acuerdo top-1, perplejidad ni benchmarks de codigo frente a BF16; el autor lo marca como `untested`.
- Comportamiento multimodal no verificado: el repositorio no incluye proyector de vision y solo existe una comprobacion puntual no archivada con una imagen de prueba.
- Abliteration sin auditoria de seguridad: no se ha medido la tasa de rechazo ni existe evaluacion de seguridad sobre esta cuantizacion; no se puede afirmar ni eliminacion completa de rechazos ni existencia de limites de seguridad.
- Riesgo de alucinacion: inherente a los modelos de 27B, agravado por la falta de benchmarks que permitan acotarlo.
- Idiomas soportados no documentados: no hay lista oficial de lenguas ni evaluacion multilingue.
- Limitaciones de contexto: los 262.144 tokens son el limite declarado en metadatos; la configuracion validada es de 65.536 y no hay pruebas de estabilidad mas alla.
- Metadatos inconsistentes: el campo `general.base_model.0.repo_url` de la cabecera GGUF apunta al repositorio de `nerkyor`, no al checkpoint abliterated de `huihui-ai`.
- Dependencia de version de llama.cpp: `--spec-type draft-mtp` puede no existir o comportarse distinto en builds anteriores o posteriores a `f74e2fa`.
- Logs de rendimiento no archivados ni aislados: las cifras de tokens/s proceden de un servidor compartido con otras cargas.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterated traslada al usuario la responsabilidad sobre el contenido generado y su adecuacion regulatoria.
- Repositorio de autor unico con 684 descargas y 1 like: soporte y mantenimiento comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Proyector de vision externo mencionado (mradermacher, `.mmproj-f16.gguf`): no disponible como enlace directo en la informacion proporcionada
- llama.cpp (build de referencia `f74e2fa`): https://github.com/ggml-org/llama.cpp
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
