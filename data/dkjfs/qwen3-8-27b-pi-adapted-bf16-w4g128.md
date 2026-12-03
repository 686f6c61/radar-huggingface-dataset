# dkjfs/Qwen3.8-27B-pi-adapted-bf16-w4g128

## Resumen

`Qwen3.8-27B-pi-adapted-bf16-w4g128` es un checkpoint cuantizado en formato w4g128 (W4A16, grupos de 128) derivado de `prithivMLmods/Qwen3.8-27B-pi-adapted-bf16`, que a su vez procede de la cadena `Qwen/Qwen3.8-27B` → `harness-hub/Qwen3.8-27B-pi-adapted` → `prithivMLmods/Qwen3.8-27B-pi-adapted-bf16`. Lo publica el usuario `dkjfs` como artefacto listo para ejecutar con el stack HyperQwen sobre vLLM 0.33.0 parcheado, sin necesidad de pasos de preparacion adicionales. Es un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3.5 segun los tags de Hugging Face.

El checkpoint incorpora ya el `lm_head` en int8, los `embed_tokens` en int8, el modulo MTP (multi-token prediction) en int8 y los tensores de vocabulario del drafter, lo que permite activar decodificacion especulativa con `SPEC=mtp` directamente. Su interes practico es que reduce un modelo de la familia Qwen3.8 a un tamano manejable en una GPU de consumo: el autor lo ha servido en una RTX 3090 con prompts de texto, codigo e imagen.

Aunque el nombre comercial indica "27B", los pesos reales en safetensors suman 6.260.690.960 parametros (aproximadamente 6,26 mil millones), dato que debe tomarse como referencia frente a la denominacion del repositorio. El repositorio ocupa 16,8 GB, esta licenciado bajo Apache-2.0 y declara unicamente el idioma ingles. Es un checkpoint de comunidad, no afiliado a syv-ai, y solo ha superado comprobaciones de humo, sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), con modulo MTP para decodificacion especulativa |
| Parametros totales | 6.260.690.960 (segun safetensors); el nombre del repo indica 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 con grupos de 128 (w4g128); `lm_head`, `embed_tokens` y MTP en int8; formato `compressed-tensors` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con `transformers` y con vLLM 0.33.0 parcheado de HyperQwen) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.8 y se distribuye con el tag de arquitectura `qwen3_5`. El pipeline declarado es `image-text-to-text`, lo que implica un codificador visual acoplado a un decodificador de lenguaje; no se detalla en la informacion disponible la configuracion exacta de capas, dimensiones ocultas ni el mecanismo de atencion. La cadena de linaje incluye un paso de adaptacion ("pi-adapted") del que no se especifican los datos ni el procedimiento, y un posterior conversion a bf16 antes de la cuantizacion.

La innovacion tecnica destacable de este checkpoint concreto es la cuantizacion W4A16 con grupos de 128 mediante `compressed-tensors`, combinada con la preservacion del modulo MTP en int8 y de los tensores de vocabulario del drafter. Esto habilita decodificacion especulativa multi-token sobre pesos de 4 bits, un esquema poco habitual en checkpoints de comunidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno (tag `conversational`).
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`): el autor confirma respuestas correctas a prompts de imagen en pruebas en vivo.
- Generacion de codigo: verificado con prompts de codigo en la RTX 3090 del autor.
- Decodificacion especulativa mediante MTP (`SPEC=mtp`), con soporte adicional de un drafter separado `dflash2` que debe descargarse aparte.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el checkpoint esta pensado para servirse en una RTX 3090 con el stack HyperQwen y vLLM 0.33.0 parcheado, lo que permite montar un servidor de inferencia multimodal en hardware de gama alta para consumidor sin pasos de preparacion.
- Asistencia sobre capturas y documentos escaneados: al aceptar entradas image-text, puede responder preguntas sobre imagenes en flujos de soporte o revision documental, siempre que el contenido este en ingles.
- Generacion de codigo en entornos con VRAM limitada: la cuantizacion W4A16 reduce la huella de memoria y permite mantener un asistente de codigo local con latencia mejorada por la decodificacion especulativa MTP.
- Prototipado de pipelines multimodales: util para validar integraciones de vision-lenguaje antes de migrar a checkpoints mayores o sin cuantizar, gracias a que el formato `compressed-tensors` es consumible por vLLM.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para medir el impacto del MTP en int8 sobre un modelo cuantizado en 4 bits, comparando con `SPEC=dflash2` usando el drafter separado.
- Chatbot conversacional de un solo idioma: adecuado para asistentes internos en ingles donde el coste de infraestructura sea prioritario frente a la cobertura multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas son "smoke checks only" y que el checkpoint no ha sido benchmarkeado en la maquina de referencia de HyperQwen.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,8 GB en disco; con pesos W4A16 y componentes int8, la inferencia requiere un margen adicional para cache KV y buffers de activacion. No se publica una cifra exacta de VRAM en la informacion disponible.
- GPU verificada: RTX 3090 (24 GB), unica configuracion confirmada por el autor para servir el modelo en vivo.
- GPU recomendadas: no disponible mas alla de la RTX 3090; por tamano de pesos, cabria esperar compatibilidad con GPUs de 24 GB o mas, pero no esta confirmado.
- Despliegue: exclusivamente mediante el stack vLLM 0.33.0 parcheado incluido en el repositorio HyperQwen (`single-user/start_qwen.sh`). La carga con Transformers generico no es el objetivo soportado. No se mencionan llama.cpp, Ollama ni TGI.
- Verificacion previa: `verify.sh --no-server` realiza comprobaciones a nivel de fichero.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| dkjfs/Qwen3.8-27B-pi-adapted-bf16-w4g128 | 6,26 mil millones (segun safetensors) | no disponible | W4A16 g128 + int8 en lm_head/embeddings/MTP | Apache-2.0 | Requiere HyperQwen + vLLM 0.33.0 parcheado; solo smoke checks |
| prithivMLmods/Qwen3.8-27B-pi-adapted-bf16 | no disponible | no disponible | bf16 | Apache-2.0 | Modelo base directo; mayor huella de memoria |
| harness-hub/Qwen3.8-27B-pi-adapted | no disponible | no disponible | no disponible | no disponible | Paso intermedio de adaptacion del linaje |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Modelo original de la familia Qwen3.8 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de comunidad: no esta afiliado a syv-ai ni al equipo de Qwen, y no ha sido validado en la maquina de referencia de HyperQwen.
- Ausencia total de benchmarks: solo se han ejecutado comprobaciones de humo (texto, codigo e imagen responden), sin mediciones de calidad ni de rendimiento.
- Dependencia estricta del stack: requiere vLLM 0.33.0 parcheado desde el repositorio HyperQwen; la carga con Transformers generico no esta soportada y puede fallar.
- El drafter para `SPEC=dflash2` no esta incluido y debe descargarse por separado con `prepare/fetch_dflash2.py`.
- Discrepancia de nomenclatura: el nombre indica 27B pero los safetensors suman 6,26 mil millones de parametros; conviene verificar la configuracion antes de dimensionar infraestructura.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo adaptado y cuantizado, la cuantizacion W4 puede degradar la calidad respecto al base en bf16.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones de los modelos del linaje deben revisarse en cada repositorio de origen.
- No hay informacion sobre longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/dkjfs/Qwen3.8-27B-pi-adapted-bf16-w4g128
- Modelo base directo: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16
- Paso intermedio del linaje: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
