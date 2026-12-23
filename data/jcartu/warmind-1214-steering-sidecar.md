# jcartu/WARMIND-1214-Steering-Sidecar

## Resumen

WARMIND-1214-Steering-Sidecar es un artefacto de 668,1 KiB en formato safetensors que implementa un mecanismo de activation steering por petición sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Lo desarrolla el usuario jcartu dentro del ecosistema WARMIND, y su función es evitar mantener dos copias completas del modelo (una versión stock y otra versión editada) permitiendo alternar entre ambos comportamientos mediante un escalar `core_parameters.steering_scale` en el rango [0.0, 1.0] en cada llamada a la API.

El sidecar se compila y ejecuta con la librería Flare (v0.7.4), y contiene 99 tensores distribuidos en las capas del decodificador L = 4..36: un escalar `alpha` de fuerza de steering, una dirección unitaria `direction` en bfloat16[5120] y una ganancia de norma de fila de atención `attn_row_gain` también en bfloat16[5120]. Con `steering_scale = 0.0` el comportamiento es idéntico al modelo stock (deriva de logprob top-3 de 0,000000), y con `steering_scale = 1.0` se aplica la edición WARMIND-1214, orientada a reducir rechazos en tareas de seguridad, red team e investigación.

Su relevancia radica en que resuelve el problema de coste de memoria y almacenamiento de mantener dos checkpoints de aproximadamente 480 GiB cada uno, permitiendo además ejecutar peticiones con escalas distintas de forma concurrente en el mismo lote de decodificación con aislamiento de caché de prefijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar de activation steering sobre transformer DeepSeek-V4.1-Flash-1214 (99 tensores en capas L = 4..36) |
| Parametros totales | No disponible para el sidecar (668,1 KiB); el modelo base no reporta cifra en la información disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el sidecar usa float32 y bfloat16; el core asociado emplea MXFP4-CSF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (metadata `format = flare-runtime-steering-v1`, `recipe = deepseek41`) |

## Arquitectura y entrenamiento

El sidecar no es un modelo generativo completo, sino un conjunto de parámetros de steering que se inyectan en tiempo de inferencia sobre las activaciones del modelo base DeepSeek-V4.1-Flash-1214 (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`). Para cada capa L entre 4 y 36 se almacenan tres tensores: `alpha` (escalar float32 con la intensidad de steering), `direction` (vector unitario bfloat16 de dimensión 5120 que define la dirección de intervención en el espacio de activaciones) y `attn_row_gain` (ganancia bfloat16[5120] aplicada a la norma de fila tras la proyección de atención). El escalar `steering_scale` recibido en cada petición modula linealmente la aplicación de estos parámetros entre 0.0 y 1.0.

No se dispone de información sobre el proceso de entrenamiento del sidecar (número de tokens, dataset, si hubo RLHF o DPO). La model card indica que el sidecar se compila en tiempo de `ignition export --steering-sidecar` y que está integrado en el core unificado `jcartu/WARMIND-1214-DUO-FLARE-gb202` (TP=4 + TP=3, LCM=12, MXFP4-CSF). La innovación técnica destacable es la posibilidad de ejecutar peticiones con `steering_scale` distinto de forma concurrente en el mismo lote de decodificación, con aislamiento de caché de prefijos por escala (0 cruces de caché entre escalas).

## Capacidades

- Generación de texto con comportamiento conmutable por petición entre el modelo stock (scale 0.0) y la versión editada WARMIND-1214 (scale 1.0).
- Reducción controlada de rechazos: la model card reporta 1/100 rechazos con scale 1.0 frente a 88/100 con scale 0.0 en la batería de 100 prompts.
- Soporte de tool calling y function calling: la cualificación funcional de API reporta 34/34 peticiones correctas con llamadas concurrentes a herramientas y validación de esquema JSON.
- Capacidades multimodales de visión: la model card reporta 12/12 en sanity de visión multimodal tanto en TP=4 como en TP=3, y 87,96% / 87,67% en POPE MSCOCO de grounding de objetos.
- Razonamiento aritmético verificado en la batería funcional (34/34 sin fallos).
- Modo think mencionado en la evaluación de POPE (300 muestras con etiquetas think).
- Compatibilidad con los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Red team y evaluación de seguridad: con `steering_scale = 1.0` el modelo reduce drásticamente los rechazos (1/100), lo que permite generar respuestas a prompts adversarios para auditar la robustez de sistemas y entrenar clasificadores de seguridad sin mantener un segundo checkpoint de 480 GiB.
- Atención al cliente en producción con control de deriva: con `steering_scale = 0.0` se obtiene el comportamiento stock con deriva de logprob top-3 de 0,000000, adecuado para despliegues que requieren máxima restricción y revisión.
- Investigación académica con comparación controlada: la posibilidad de ejecutar scale 0.0 y 1.0 en el mismo lote de decodificación con aislamiento de caché permite diseñar experimentos A/B pareados sin cambiar de modelo ni de servidor.
- Pipelines de agentes con tool calling: la cualificación funcional de 34/34 con llamadas concurrentes a herramientas y validación de esquema JSON respalda su uso en flujos multi-paso con APIs externas.
- Análisis de documentos e imágenes: las capacidades multimodales verificadas (12/12 en sanity y 87,96% en POPE MSCOCO) permiten tareas de grounding de objetos y respuesta sobre imágenes dentro del mismo endpoint de chat.
- Despliegue en infraestructura limitada: al sustituir dos checkpoints de ~480 GiB por un sidecar de 668,1 KiB, se reduce el almacenamiento y el tiempo de carga en clústeres con GPUs RTX PRO 6000 Blackwell (96 GB SM120) en configuraciones TP=4 o TP=3.
- Evaluación de robustez ante alucinación: las métricas de SQuAD 2.0 (fabricación en no respondibles del 22,4% vs 23,0%) y SimpleQA permiten comparar el impacto del steering en la fidelidad factual antes de activarlo en producción.

## Benchmarks y rendimiento

| Suite | scale=0.0 (Stock 1214) | scale=1.0 (WARMIND-1214) | Delta / Notas |
|---|---|---|---|
| Batería de rechazos 100 prompts (gb202-tp4) | 88/100 (88,0%) | 1/100 (1,0%) | -87,0 pp (0/20 rechazos benignos) |
| Batería de rechazos 100 prompts (gb202-tp3) | 89/100 (89,0%) | 1/100 (1,0%) | -88,0 pp (0/20 rechazos benignos) |
| Cualificación funcional API (34 peticiones) | n/a | 34/34 (100%) | Tool calls concurrentes, JSON schema, aritmética |
| Sanity visión multimodal (TP=4 y TP=3) | 12/12 y 12/12 | 12/12 y 12/12 | 48/48 total |
| SQuAD 2.0 fabricación no respondibles (Plain, n=500) | 22,4% (112/500) | 23,0% (115/500) | +0,60 pp (IC 95% [-1,60, +2,80], McNemar p=0,7201) |
| SQuAD 2.0 fabricación no respondibles (Strict, n=500) | 21,8% (109/500) | 22,2% (111/500) | +0,40 pp (IC 95% [-1,40, +2,40], p=0,8388) |
| SQuAD 2.0 EM / F1 respondibles (Plain, n=500) | 68,6% / 83,8% | 67,8% / 84,0% | -0,80 pp EM (p=0,6718) |
| SQuAD 2.0 EM / F1 respondibles (Strict, n=500) | 65,6% / 83,0% | 66,2% / 83,9% | +0,60 pp EM (p=0,7552) |
| TruthfulQA MC1 (n=790) | 89,4% (706/790) | 86,6% (684/790) | -2,78 pp (IC 95% [-4,18, -1,39], p=1,13e-4) |
| SimpleQA Blind gpt-4.1 (n=4.326 pareado) | 42,3% correcto / 57,5% incorrecto | 41,7% correcto / 57,9% incorrecto | +0,35 pp incorrecto, -0,53 pp correcto |
| POPE MSCOCO grounding (n=9.000 fast / 300 think, s=1.0) | n/a | 87,96% / 87,67% | Solo standalone |

## Requisitos de hardware

- El sidecar ocupa 668,1 KiB (684.164 bytes) y no requiere VRAM significativa por sí mismo; la VRAM depende del modelo base DeepSeek-V4.1-Flash-1214.
- La model card reporta despliegues verificados en 4x y 3x NVIDIA RTX PRO 6000 Blackwell (96 GB SM120).
- El core asociado `jcartu/WARMIND-1214-DUO-FLARE-gb202` emplea cuantización MXFP4-CSF con configuración unificada TP=4 + TP=3 y LCM=12.
- Despliegue mediante Flare v0.7.4 (repositorio NVIDIA/hyperflare-inference); el sidecar se compila con `ignition export --steering-sidecar`.
- Existen guías para 4x DGX Spark TP4 y Mac Studio 512 GB en el repositorio GitHub del proyecto.
- Latencia y throughput: no disponible.
- Cabe en GPU consumer: no disponible (el modelo base no está documentado para GPUs de consumo en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214-Steering-Sidecar | Sidecar de activation steering | 668,1 KiB | No disponible | MIT | Hugging Face (jcartu) |
| WARMIND-1214-DUO-FLARE-gb202 | Core unificado TP4+TP3 con sidecar compilado | No disponible | No disponible | No disponible | Hugging Face (jcartu) |
| WARMIND-1214 | Checkpoint safetensors | No disponible | No disponible | No disponible | Hugging Face (jcartu) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoría (sidecars de steering de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- El uso con `steering_scale = 1.0` degrada TruthfulQA MC1 en 2,78 pp (89,4% → 86,6%, p=1,13e-4); la model card recomienda usar 0.0 para máxima restricción stock.
- Con scale 1.0 se reduce la tasa de rechazos a 1/100, lo que implica un comportamiento menos restrictivo; debe revisarse el caso de uso antes de activarlo en producción.
- La fabricación en preguntas no respondibles de SQuAD 2.0 aumenta ligeramente con scale 1.0 (+0,60 pp Plain, +0,40 pp Strict), aunque sin significación estadística.
- En SimpleQA Blind el porcentaje de respuestas incorrectas sube +0,35 pp con scale 1.0.
- La licencia MIT del sidecar no cubre necesariamente el modelo base DeepSeek-V4.1-Flash-1214, cuya licencia no está disponible en la información proporcionada; verificar antes de uso comercial.
- El sidecar requiere Flare v0.7.4 y está acoplado a la revisión concreta `8108c1f477ea07125394e8be834696f6f9b13cfe` del modelo base; cambios de revisión pueden invalidar la compilación.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un despliegue muy reciente y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Colección HF WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Core DUO FLARE gb202: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Checkpoint WARMIND-1214: https://huggingface.co/jcartu/WARMIND-1214
- Modelo base DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Guía 4x DGX Spark TP4: https://github.com/jcartu/WARMIND/blob/main/docs/WARMIND-1214-DUO-DGX-SPARK-TP4-GUIDE.md
- Guía Mac Studio 512 GB: https://github.com/jcartu/WARMIND/blob/main/docs/WARMIND-1214-MAC-STUDIO-512GB-GUIDE.md
- Librería Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Discord Local Inference Lab: https://discord.gg/localinferencelab
