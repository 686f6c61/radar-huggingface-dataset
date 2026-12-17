# Liquidgenius/basalt-cyber-tiel-coder-35b-a3b-mtp

## Resumen

Basalt Cyber Tiel Coder 35B-A3B MTP es un empaquetado en formato `.basalt` (NVFP4) de los pesos abliterated de Huihui Ornith-1.5-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario Liquidgenius dentro del ecosistema del motor de inferencia Basalt, orientado a GPUs NVIDIA Blackwell (RTX 50-series y DGX Spark con GB10), y combina los pesos base con la plantilla de chat Sharp v22.5.0 empleada por Cyber-Tiel-Coder para orientar el formato conversacional hacia tareas de programacion y ciberseguridad.

El pack integra tokenizer, plantilla de chat, seccion de vision y un cabezal de prediccion multi-token (MTP) para decodificacion especulativa, con una longitud de contexto nativa declarada de 262.144 tokens. Su relevancia radica en ofrecer una distribucion de un solo archivo (22,6 GB) optimizada para inferencia rapida en hardware Blackwell consumer y de escritorio, con soporte de decodificacion especulativa y vision dinamica, aunque el propio autor advierte que la calidad de generacion de codigo y las capacidades de vision no han sido validadas exhaustivamente.

Al tratarse de un modelo abliterated, puede responder a peticiones que otros modelos rechazan, lo que exige un entorno controlado y restricciones estrictas de acceso a ejecucion de codigo, ficheros e internet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con cabezal MTP (multi-token prediction) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | A3B (aproximadamente 3.000 millones) |
| Longitud de contexto | 262.144 tokens nativos (sin escalado YaRN) |
| Tipos de cuantizacion | NVFP4 (formato `.basalt`); KV cache en int8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT (pesos segun metadatos del checkpoint Huihui); plantilla Sharp Apache-2.0 |
| Formato de pesos | `.basalt` (pack NVFP4 de 22.642.626.590 bytes) |
| SHA-256 del pack | `e9c438f307e79a355bb5747bed13963b834a21a42d3d1e4e787621ef610a1463` |
| Modelo base | huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated (revision `7269f0953054d68b3cacbd9ad729921258732007`) |
| Pipeline | image-text-to-text |
| Libreria | basalt |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Ornith-1.5-35B-A3B, con 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por paso de decodificacion frente a un modelo denso de tamano equivalente. Sobre esos pesos, Huihui aplico un proceso de abliteration al checkpoint, eliminando direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo. Liquidgenius convierte posteriormente ese checkpoint a NVFP4 dentro de un pack `.basalt` que anade la plantilla de chat Sharp v22.5.0 (SHA-256 `b629ec1ffdcf88bd8b547f3eb7d5dbde61002fe2a2727c5720b2f48f5b6545e7`), una seccion de vision y datos MTP.

La innovacion tecnica principal es la decodificacion especulativa mediante el cabezal MTP: el modelo propone varios tokens siguientes y Basalt los verifica contra el modelo principal, aceptando los correctos para reducir el numero de pasos de decodificacion. El parametro `--spec 8` fija la ventana de borrador, aunque no garantiza que se acepten ocho tokens en cada paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Programacion y asistencia de codigo, con plantilla de chat orientada a flujos de coding agentico.
- Soporte de tool calling / function calling (el autor confirma que una llamada a herramienta en modo solo lectura paso por OpenCode).
- Capacidades de vision declaradas (pipeline image-text-to-text, seccion de vision en el pack, activable con `--vision dynamic`), aunque el autor indica que la entrada de imagen permanece sin probar y desactivada.
- Decodificacion especulativa mediante cabezal MTP para acelerar la generacion.
- Modo sin censura (abliterated), con menor tasa de rechazos que el modelo base.
- Contexto largo nativo de hasta 262.144 tokens.
- Orientacion a ciberseguridad y tareas de hacking etico (segun los tags del repositorio).

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con 3.000 millones de parametros activos y decodificacion especulativa MTP, el modelo puede servir autocompletado y generacion de codigo en tiempo real sobre una RTX 50-series o un DGX Spark, manteniendo los datos en local.
- Revision de codigo en pipelines de CI/CD: el soporte de tool calling y el formato de chat Sharp permiten integrar el modelo como paso de analisis estatico asistido, generando sugerencias de parche y explicaciones de vulnerabilidades.
- Analisis de seguridad ofensiva controlado: los tags de ciberseguridad y el modelo abliterated lo hacen adecuado para entornos de pentesting donde se necesita que el modelo no rechace peticiones tecnicas sobre exploits o tecnicas de ataque, siempre en un laboratorio aislado.
- Procesamiento de documentacion tecnica multilingue ingles-chino: el soporte nativo de ambos idiomas permite resumir y traducir manuales, RFCs o documentacion de APIs sin modelos auxiliares.
- Agentes de codigo multi-paso: el contexto de 262.144 tokens y el soporte de tool calling permiten mantener el estado de una tarea de refactorizacion o migracion a lo largo de muchas interacciones sin truncar el historial.
- Inferencia de bajo coste en hardware Blackwell de escritorio: al ser un pack NVFP4 de 22,6 GB, cabe en GPUs consumer de 24 GB o mas (RTX 5090) y en DGX Spark, habilitando despliegues locales que no requieren A100/H100.
- Analisis de imagenes tecnicas (diagramas, capturas de codigo): la seccion de vision, aunque no validada, esta pensada para entrada image-text-to-text y puede usarse experimentalmente con `--vision dynamic`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este pack en la informacion disponible. El autor indica explicitamente que el pack no ha sido probado en los benchmarks de Cyber-Tiel (que reporta 15 de 43 tareas de Cybench resueltas y 3-4x mas rapidez que un modelo denso de 27B), y que esos resultados pertenecen al modelo y receta completos de Cyber-Tiel, no a este empaquetado.

Si se publican mediciones de velocidad de inferencia con el preset `community-1` de Basalt 0.7.3, KV int8 y una ejecucion en frio por medicion, sobre un sistema GB10:

| Medicion | Tokens por segundo |
|---|---|
| Prefill, 16K | 5.818,6 |
| Prefill, 64K | 4.733,3 |
| Decode, conversacion | 93,7 |
| Decode, salida estructurada | 130,9 |
| Decode, prosa | 91,5 |
| Decode, agregado | 119,5 |

El autor cita tambien una comparacion publicada en una RTX 5090 donde Basalt alcanzo hasta 6,8x la velocidad de motores de proposito general en cargas seleccionadas, con resultados dependientes del modelo, el prompt y el hardware.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 22,6 GB en disco en NVFP4; en inferencia se necesita espacio adicional para la KV cache en int8, que crece con la longitud de contexto (hasta 262.144 tokens).
- GPU recomendadas: NVIDIA Blackwell, incluyendo RTX 50-series (RTX 5090 con 32 GB es el caso citado en la comparativa) y DGX Spark con GB10.
- Cabe en GPU consumer: si, en tarjetas Blackwell con al menos 24 GB de VRAM, siempre que se reserve margen para la KV cache.
- Opciones de despliegue: motor Basalt (`basalt serve`), con flags `--kv int8`, `--spec 8`, `--max-context 262144` y `--vision dynamic`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Latencia y throughput: segun la tabla anterior, prefill de 5.818,6 tok/s a 16K y 4.733,3 tok/s a 64K; decode agregado de 119,5 tok/s en GB10 con el preset `community-1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Basalt Cyber Tiel Coder 35B-A3B MTP (este) | 35B totales / 3B activos | 262.144 | MIT (pesos) / Apache-2.0 (plantilla) | Hugging Face, formato `.basalt` NVFP4 | Abliterated, MTP, vision no validada |
| Huihui Ornith-1.5-35B-A3B abliterated | 35B totales / 3B activos | no disponible | segun checkpoint Huihui | Hugging Face | Modelo base sin empaquetar; sin plantilla Sharp ni MTP |
| Cyber-Tiel-Coder-35B-A3B-GGUF-MTP | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, formato GGUF | Referencia de diseno y plantilla; reporta 15/43 en Cybench |
| Ornith-1.5-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo original sin abliteration |

No se dispone de datos suficientes para comparar rendimiento de calidad con alternativas densas o MoE de tamano similar; el autor solo cita la comparacion de velocidad de Basalt frente a motores de proposito general.

## Limitaciones y advertencias

- Modelo abliterated: puede responder a peticiones que otros modelos rechazan; el autor recomienda entorno controlado y restringir acceso a ejecucion de codigo, ficheros e internet.
- Entrada de imagen no probada y desactivada por defecto; la seccion de vision existe pero su calidad no esta validada.
- Flujos de tool calling con escritura o shell no probados; solo se verifico una llamada de solo lectura a traves de OpenCode.
- Calidad de generacion de codigo y ejecucion de codigo sin validar en benchmarks; el pack no ha sido evaluado en los benchmarks de Cyber-Tiel.
- Contexto nativo de 262.144 tokens; el autor aclara que la ejecucion YaRN a 500K solo midio prefill sintetico y no establece calidad ni soporte de servicio mas alla del contexto nativo.
- Idiomas limitados a ingles y chino; no hay soporte declarado de espanol.
- Licencia MIT en los pesos segun metadatos del checkpoint Huihui, pero deben revisarse `THIRD_PARTY_NOTICES.md` y `LICENSES/` para obligaciones de terceros (plantilla Sharp Apache-2.0).
- Dependencia del motor Basalt y de GPUs Blackwell: el formato `.basalt` NVFP4 no es portable a motores genericos sin conversion.
- Riesgo de alucinacion y sesgos no cuantificados en la informacion disponible; al ser un modelo abliterated, los filtros de seguridad del modelo original pueden estar degradados.

## Enlaces

- Hugging Face: https://huggingface.co/Liquidgenius/basalt-cyber-tiel-coder-35b-a3b-mtp
- Modelo base (Huihui Ornith-1.5-35B-A3B abliterated): https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original Ornith-1.5: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Referencia de plantilla y diseno (Cyber-Tiel-Coder): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF-MTP
- Motor Basalt: https://basaltllm.com/
- Comparativa de motores Basalt: https://basaltllm.com/showcase/engine-comparison/
- Resultados de comunidad Basalt: https://basaltllm.com/community/
- PR de conversion Basalt #1393: https://github.com/jesdga95/basalt/pull/1393
