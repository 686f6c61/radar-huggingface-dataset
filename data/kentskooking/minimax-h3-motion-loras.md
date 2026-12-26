# kentskooking/MiniMax-H3-Motion-LoRAs

## Resumen

MiniMax-H3-Motion-LoRAs es una coleccion de adaptadores LoRA de movimiento (attention-only) para el modelo de generacion de video MiniMax H3 de MiniMaxAI, publicada por el usuario kentskooking. Su proposito es transferir dinamicas de animacion concretas (animacion 2D clasica, stop-motion/claymation y morphing estilo AnimateDiff) sobre los modos FL2VA (first-last-frame to video+audio) y Ref2VA del modelo base, manteniendo la textura fotografica, la iluminacion y el nivel de detalle nativos de H3.

El paquete incluye cuatro adaptadores (Anim2D Motion V1, StopMot Motion V1, AnimateDiff V2 y AnimateDiff V2 Ref2VA) con disparadores de prompt especificos, junto con flujos de trabajo JSON para ComfyUI y una extension de nodos propia (ComfyUI-MiniMaxH3-Experiments, v0.4.0+) que permite cargar los LoRA en modo bypass sobre checkpoints cuantizados INT8 ConvRot o NVFP4 sin de-cuantizar ni re-cuantizar los pesos base.

Es relevante ahora porque demuestra un patron de personalizacion ligera (repo de 0,4 GB, licencia MIT) sobre un modelo de video con audio integrado, con recetas de sigma, samplers y anclaje de estilo documentadas de forma reproducible. No es un modelo autonomo: requiere el checkpoint base MiniMaxAI/MiniMax-H3 y, para la mayoria de flujos, ComfyUI con los nodos experimentales del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA attention-only sobre el modelo base MiniMax H3 (arquitectura del base: no disponible) |
| Parametros totales | No disponible (repo de 0,4 GB; el paquete agrupa 4 adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para los LoRA; el base se usa con checkpoints INT8 ConvRot y NVFP4 segun la model card |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (ficheros `*_768.safetensors`) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de atencion (attention-only) entrenados sobre MiniMax H3 en los modos FL2VA y Ref2VA. Cada uno esta especializado en una dinamica de movimiento distinta: Anim2D Motion V1 reproduce smears, squash-and-stretch, arcos rapidos y latigazos expresivos propios de la animacion 2D clasica; StopMot Motion V1 impone una cadencia escalonada y tactil de stop-motion y claymation; AnimateDiff V2 busca morphing surrealista sin deriva "cerosa" sobre sujetos realistas; y la variante Ref2VA traslada ese mismo comportamiento al modo de referencia de H3.

La model card menciona fases de entrenamiento (por ejemplo, "Phase 3's exact training floor" para `end_sigma = 0.75`), pero no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO; esos datos son no disponibles. Tecnicamente lo destacable es el diseno de inferencia: los LoRA se aplican con una ventana de sigmas acotada (`start_sigma = 1.0`, `end_sigma` entre 0,60 y 0,82 segun adaptador), se combinan con un nodo de anclaje de estilo (`H3ExperimentsStyleAnchor`, bloques 12-32, `temporal_blend = linear`) para fijar textura e iluminacion del keyframe, y en modo audio-reactivo se acoplan con un LoRA de envolvente de audio y una guia Audio-CFG (`audio_cfg = 2.5`, `time_reversed`) para que los golpes musicales dirijan el movimiento.

## Capacidades

- Transferencia de estilo de movimiento sobre image-to-video (I2V) y first-last-frame-to-video (FLF2V) con el modelo base MiniMax H3.
- Tres familias de movimiento: animacion 2D clasica (Anim2D), stop-motion/claymation (StopMot) y morphing estilo AnimateDiff (AnimateDiff V2).
- Activacion por disparador de prompt: `Anim2D, `, `StopMot, ` y `AnimateDiff, ` (con coma y espacio finales) y `admv2` sin coma para la variante Ref2VA.
- Generacion de video con audio integrado a traves de los modos FL2VA y Ref2VA del modelo base.
- Flujos audio-reactivos para bucles sin costura a partir de varios keyframes (hasta 8 imagenes en el flujo de ejemplo) y una pista de audio.
- Preservacion de estilo fotografico mediante anclaje de atencion en bloques tardios.
- Compatibilidad con muestreo rapido: 8 pasos usando el LoRA Turbo FL2V del base (samplers `er_sde` o `euler`) o 20 pasos sin Turbo.
- Integracion con ComfyUI mediante nodos propios (`H3ExperimentsBypassLoRA`, `H3ExperimentsCustomSigmas`, `H3ExperimentsStyleAnchor`, `H3 Audio-Envelope LoRA (Beta)`, `H3 Audio-CFG Guidance (Beta)`).
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes ni razonamiento multi-paso: no disponibles.

## Casos de uso

- Postproduccion publicitaria con movimiento 2D: aplicar Anim2D Motion V1 sobre una imagen de producto o un personaje fotorrealista para obtener smears y arcos energeticos propios de la animacion dibujada, manteniendo el aspecto fotografico del keyframe gracias al nodo Style Anchor.
- Videoclips y bucles musicales: usar el flujo `H3_Multi_Image_Flow_Audio_Reactive.json` con 4-8 keyframes y una cancion para que los golpes de la envolvente de audio controlen la cadencia del movimiento en un bucle sin costura.
- Animacion stop-motion estilizada: aplicar StopMot Motion V1 con fuerza 1,0-1,25 y `end_sigma` 0,80-0,82 para conseguir ritmo escalonado y textura de plastilina en piezas de marca o cortos.
- Transiciones surrealistas entre imagenes: encadenar varios keyframes con AnimateDiff V2 en modo multi-image flow (`I2V - Safe Surreal`, fuerza 0,75-0,80) para morphs entre escenas sin deriva plastica.
- Prototipado de previsualizaciones en estudio: generar animaticos de 8 pasos con el LoRA Turbo FL2V y `er_sde` para validar direccion de arte antes de renderizar a 20 pasos.
- Flujos de referencia para consistencia de personaje: emplear la variante AnimateDiff V2 Ref2VA sobre checkpoints Ref2VA para mantener la identidad de un personaje de referencia mientras se anima con morphing.
- Integracion en pipelines de ComfyUI reproducibles: arrastrar los JSON incluidos en el repo o en `example_workflows` de la extension para estandarizar parametros de sigma, sampler y fuerza entre artistas y entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo de LoRA ocupa 0,4 GB, pero la VRAM real la determina el checkpoint base MiniMax H3, cuyas especificaciones no se detallan en la informacion disponible.
- La model card referencia checkpoints base cuantizados en INT8 ConvRot y NVFP4, lo que sugiere despliegues de baja precision; no se indica la VRAM minima necesaria.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con la extension ComfyUI-MiniMaxH3-Experiments v0.4.0+ (disponible en ComfyUI Manager como `comfyui-minimaxh3-experiments`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card recomienda 8 pasos con Turbo o 20 pasos sin Turbo, y nodos opcionales de Sage Attention y Fast Preview, sin cifras de tiempo.
- Nota de despliegue: cargar los LoRA con `H3ExperimentsBypassLoRA` en lugar de `LoraLoaderModelOnly` para no de-cuantizar ni re-cuantizar pesos base en checkpoints INT8 ConvRot o NVFP4.

## Comparativa con modelos similares

| Modelo | Tipo | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Motion-LoRAs (este) | Coleccion de 4 LoRA de movimiento sobre MiniMax H3 | FL2VA, Ref2VA | MIT | Hugging Face (kentskooking) |
| MiniMax-H3-AnimateDiff-LoRAs | Repositorio previo del mismo autor, origen de AnimateDiff V2 | FL2VA | no disponible en la informacion | Hugging Face (kentskooking) |
| MiniMaxAI/MiniMax-H3 | Modelo base image-to-video con audio | FL2VA, Ref2VA | no disponible en la informacion | Hugging Face (MiniMaxAI) |
| ComfyUI-MiniMaxH3-Experiments | Extension de nodos, no modelo | Soporte de los anteriores | no disponible en la informacion | GitHub y ComfyUI Manager |

No se dispone de datos de rendimiento cuantitativo (benchmarks, FVD, metricas de movimiento) para establecer comparaciones numericas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al depender del modelo base, hereda los sesgos del mismo (no disponibles).
- Riesgo de alucinacion: no disponible; en generacion de video se traduce en artefactos de movimiento o deriva de textura, mitigables con `end_sigma` mas bajo y Style Anchor.
- Restricciones de fuerza y sigmas: fuera de los rangos recomendados (por ejemplo `end_sigma` 0,75-0,82 en Anim2D y StopMot, 0,60 en AnimateDiff V2) el resultado puede degradar textura o perder el estilo de movimiento.
- Sensibilidad al disparador: `Anim2D, `, `StopMot, ` y `AnimateDiff, ` exigen coma y espacio finales para la fuerza completa; omitirlos reduce el efecto.
- Dependencia de software: requiere la extension ComfyUI-MiniMaxH3-Experiments v0.4.0+ y el checkpoint base correcto (FL2VA o Ref2VA segun adaptador).
- Los flujos audio-reactivos y la variante Ref2VA se describen como beta o en pruebas, con guias de ajuste aun incompletas.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada, pero la licencia y condiciones comerciales del modelo base MiniMaxAI/MiniMax-H3 no se indican en la informacion disponible y deben verificarse antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-Motion-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio previo de AnimateDiff LoRAs: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Extension ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Flujos de ejemplo de la extension: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- Flujos incluidos en el repo: `H3_Anim2D_Lora_Basic_Workflow.json`, `H3_Multi_Image_Flow_Audio_Reactive.json`, `H3_AnimateDiff_Lora_Basic_Workflow.json`, `H3_Multi_Image_Flow.json`
- Adaptadores: `H3_Anim2D_Motion_V1_768.safetensors`, `H3_StopMot_Motion_V1_768.safetensors`, `H3_AnimateDiff_V2_768.safetensors`, `H3_AnimateDiff_V2_Ref2VA_768.safetensors`
