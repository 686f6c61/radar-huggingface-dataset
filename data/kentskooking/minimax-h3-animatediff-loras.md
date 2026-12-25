# kentskooking/MiniMax-H3-AnimateDiff-LoRAs

## Resumen

MiniMax-H3-AnimateDiff-LoRAs es una coleccion de adaptadores LoRA para el modelo de generacion de video MiniMax-H3 (modelo base MiniMaxAI/MiniMax-H3), publicada por el usuario kentskooking. Su proposito es inyectar movimiento de tipo AnimateDiff —morphing surrealista y transiciones fluidas entre imagenes— en los flujos de trabajo de MiniMax-H3, manteniendo el realismo fotografico nativo del modelo base (textura de piel, iluminacion y sensacion de camara) sin derivas hacia un aspecto ceroso o plastico. La coleccion se distribuye bajo licencia MIT y esta orientada a ComfyUI.

Incluye dos generaciones de LoRA. La V2 consta de dos adaptadores de rango 12 centrados unicamente en atencion: `H3_AnimateDiff_V2_768.safetensors`, para los modos T2V, I2V y Multi-Image Flow sobre H3 FL2VA, y `H3_AnimateDiff_V2_Ref2VA_768.safetensors`, adaptacion para H3 Ref2VA. La V1 aporta dos LoRA de rango 16 que adaptan el transformador completo y el refiner: `H3_i2v_General_AnimateDiff_FLF_768.safetensors` (primer y ultimo fotograma) y `H3_i2v_Single_AnimateDiff_Loop_768.safetensors` (bucle a partir de una sola imagen).

La relevancia practica reside en que desacopla el control de movimiento del modelo base: el LoRA actua sobre los pesos de atencion de los 50 bloques del transformador principal, de modo que el usuario puede regular la intensidad del movimiento (por ejemplo, 0,75-0,80 para morphs suaves o 1,0-1,5 para movimiento T2V mas marcado) sin reentrenar y combinando con checkpoints Turbo de 8 pasos o el modelo base de 20 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax-H3 (adaptadores de atencion en transformador de difusion para video); no disponible arquitectura del modelo base en detalle |
| Parametros totales | No disponible (el LoRA V2 adapta 100 capas con rango 12; el LoRA V1 adapta 208 capas con rango 16) |
| Parametros activos | No aplica (no es MoE; dato del modelo base no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con checkpoints INT8 ConvRot y NVFP4 del modelo base (requiere la carga mediante bypass para evitar perdida por recuantizacion); no se listan cuantizaciones del LoRA en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los LoRA se entrenaron con Ostris AI Toolkit sobre MiniMax-H3, con el codificador de texto congelado. El adaptador V2 (`H3_AnimateDiff_V2_768.safetensors`) emplea adaptadores de rango 12 exclusivamente de atencion (`attn.qkv_proj` y `attn.out_proj`) en los 50 bloques del transformador principal (0-49), lo que suma 100 capas adaptadas y excluye `mlp.fc1`, `mlp.fc2` y los dos bloques `token_refiner`. Se entreno en dos fases, 1.750 pasos a 512p y 1.000 pasos a 768p, con acumulacion de gradiente 2, usando un absorbedor de apariencia congelado desechable en la fase 1, mascaras Soft-TAP y partial-RoPE preplegadas, una perdida de temporal bandpass tipo Parseval, muestreo de bandas sigma de ruido alto a medio (0 % por debajo de 0,60) y EMA de 0,99.

El adaptador V2 Ref2VA se inicializo en caliente desde el V2 (con Soft-TAP desplegado) y se entreno 750 pasos adicionales a 768p con acumulacion de gradiente 2, misma configuracion de 100 capas de atencion y rango 12. Los LoRA de V1 son mas anchos: General AnimateDiff FLF 768 se entreno durante 2.500 pasos y Single AnimateDiff Loop 768 durante 2.000, ambos adaptando 208 capas (transformador completo y refiner) con rango 16. El repositorio complementario `kentskooking/MiniMax-H3-AnimateDiff-V2-Source` publica el kit de entrenamiento completo: parches sobre ai-toolkit, el dataset de 27 clips, el articulo tecnico en tres fases, adiciones al dataset SD 1.5, citas de investigacion y los 17 checkpoints de progresion.

## Capacidades

- Generacion de video a partir de texto (T2V), de imagen a video (I2V) y de flujo entre multiples imagenes (Multi-Image Flow), incluyendo bucles continuos de hasta 8 imagenes.
- Control de morphing surrealista y transiciones fluidas entre fotogramas clave (FLF, primer y ultimo fotograma) con el LoRA General AnimateDiff FLF 768.
- Generacion de bucles de movimiento a partir de una sola imagen con Single AnimateDiff Loop 768.
- Disparadores de prompt especificos: `AnimateDiff, ` (con coma y espacio) para V2; `admv2` para V2 Ref2VA; `animatediff` opcional en V1 FLF; `pinkmorph` documentado como disparador con efecto secundario de tinte rosado en V1 Loop.
- Compatibilidad con workflows estandar de ComfyUI para MiniMax-H3 y con checkpoints Turbo de 8 pasos o base de 20 pasos.
- Composicion con otros modulos: refiner de realismo late-MLP de Kijai, `bypass_turbo`, Fast Preview (KJNodes), SageAttention y generacion automatica de prompts por lotes mediante Gemini (`H3ExperimentsGeminiFLFBatch`).
- No se documentan capacidades de tool calling, agentes, razonamiento multilingue, vision ni audio en la informacion disponible.

## Casos de uso

- Transiciones fluidas entre imagenes clave en produccion audiovisual: con `H3_AnimateDiff_V2_768.safetensors` a fuerza 0,75-0,80 y `end_sigma = 0,60`, se generan morphs I2V/FLF suaves entre dos fotogramas de referencia manteniendo la textura fotografica del modelo base.
- Creacion de bucles continuos de 8 imagenes para vinetas sociales o fondos animados: el workflow `H3_Multi_Image_Flow.json` encadena 8 imagenes en un bucle sin costuras, util para contenido de formato corto reproducible.
- Generacion de video a partir de texto con movimiento estilizado: con fuerza 1,0-1,5 y el preset `T2V - Safest` en `H3ExperimentsCustomSigmas`, se obtiene movimiento surrealista controlado sin sobrecocer la escena con presets mas agresivos.
- Prototipado rapido en ComfyUI: la integracion con checkpoints Turbo de 8 pasos permite iterar en pocos pasos de muestreo antes de pasar a 20 pasos del modelo base para la version final.
- Flujos multi-referencia sobre H3 Ref2VA: con el adaptador V2 Ref2VA y el disparador `admv2`, se incorpora movimiento AnimateDiff a workflows que utilizan imagenes de referencia, encajando con el LoRA Turbo Ref2V cuando se muestrea en 8 pasos.
- Investigacion y reproduccion de entrenamiento de LoRA para video: el kit de `MiniMax-H3-AnimateDiff-V2-Source` (dataset de 27 clips, parches de ai-toolkit y 17 checkpoints de progresion) permite reproducir el entrenamiento y analizar el efecto de cada fase y del muestreo de sigmas.
- Integracion en pipelines de generacion de video con prompts automatizados: el workflow `H3_Multi_Image_Flow_Auto_Prompt.json` cablea prompts por pares de imagenes a traves de la API de ComfyUI, reduciendo la redaccion manual en lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,8 GB; el requisito de VRAM real lo determina el modelo base MiniMax-H3, cuyas dimensiones no se detallan en la informacion disponible.
- La carga recomendada en checkpoints INT8 ConvRot y NVFP4 es mediante el nodo `H3ExperimentsBypassLoRA` (en lugar de `LoraLoaderModelOnly`) para evitar perdida por recuantizacion en los pesos de atencion.
- La mayoria de checkpoints MiniMax-H3 indicada (INT8 ConvRot, NVFP4) sugiere despliegue en GPU con cuantizacion de 8 y 4 bits; no se especifican modelos de GPU concretos en la informacion disponible.
- Opciones de despliegue documentadas: ComfyUI (workflows incluidos en el repositorio y en `ComfyUI-MiniMaxH3-Experiments` v0.2.0+, instalable desde ComfyUI Manager como `comfyui-minimaxh3-experiments`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El muestreo puede reducirse a 8 pasos con checkpoint Turbo frente a 20 pasos del modelo base, lo que reduce el coste de inferencia de forma proporcional en pasos de denoising.
- Aceleradores opcionales citados en los workflows: Fast Preview (KJNodes) y SageAttention.

## Comparativa con modelos similares

| Aspecto | MiniMax-H3-AnimateDiff-LoRAs (V2) | LoRA V1 (General FLF / Single Loop) | Alternativas AnimateDiff de la comunidad |
|---|---|---|---|
| Tipo | LoRA de atencion sobre MiniMax-H3 | LoRA sobre transformador + refiner | No disponible |
| Rango / capas adaptadas | Rango 12, 100 capas (solo atencion) | Rango 16, 208 capas | No disponible |
| Pasos de entrenamiento | 1.750 (512p) + 1.000 (768p); Ref2VA +750 | 2.500 y 2.000 | No disponible |
| Licencia | MIT | MIT | No disponible |
| Disponibilidad | Hugging Face + ComfyUI | Hugging Face + ComfyUI | No disponible |
| Base requerida | MiniMax-H3 FL2VA / Ref2VA | MiniMax-H3 FL2VA | No disponible |

## Limitaciones y advertencias

- El adaptador V2 Ref2VA se distribuye como adaptacion en pruebas: el autor indica que las guias detalladas de uso y ajuste aun estan en validacion.
- Los presets agresivos como `T2V - Max Surreal` pueden "sobrecocer" la generacion con el LoRA V2; se recomiendan `T2V - Safest` y `I2V - Safe Surreal`.
- En el LoRA V1 Single AnimateDiff Loop 768, el disparador `pinkmorph` puede teñir la escena de rosa; usar prompt vacio ayuda a preservar los colores originales.
- El disparador de V2 (`AnimateDiff, `) requiere la coma y el espacio finales para obtener la fuerza completa.
- Cargar el LoRA con el nodo estandar `LoraLoaderModelOnly` sobre checkpoints INT8 ConvRot o NVFP4 puede provocar perdida por recuantizacion en los pesos de atencion.
- Los requisitos de VRAM, contexto y rendimiento del modelo base MiniMax-H3 no estan documentados en la informacion disponible, por lo que no se pueden garantizar despliegues en hardware concreto.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas; al tratarse de un modelo de generacion de video, los artefactos visuales y las derivas de coherencia temporal son riesgos habituales no cuantificados aqui.
- La licencia MIT es permisiva y no restringe el uso comercial del adaptador, pero el uso del modelo base MiniMax-H3 queda sujeto a su propia licencia, no incluida en esta informacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Kit de entrenamiento y dataset: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- Pack de nodos ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Workflows de ejemplo: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- Ostris AI Toolkit: https://github.com/ostris/ai-toolkit
- Workflow `H3_Multi_Image_Flow.json`: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs/blob/main/H3_Multi_Image_Flow.json
- Workflow `H3_Multi_Image_Flow_Auto_Prompt.json`: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs/blob/main/H3_Multi_Image_Flow_Auto_Prompt.json
- Workflow `example_workflow_h3_animatediff_lora.json`: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs/blob/main/example_workflow_h3_animatediff_lora.json
