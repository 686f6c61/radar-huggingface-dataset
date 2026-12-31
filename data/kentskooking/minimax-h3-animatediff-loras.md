# kentskooking/MiniMax-H3-AnimateDiff-LoRAs

## Resumen

MiniMax-H3-AnimateDiff-LoRAs es una coleccion de adaptadores LoRA de movimiento tipo AnimateDiff para el modelo generativo MiniMax-H3, publicada por el usuario kentskooking. Su funcion es inyectar transiciones y morfologias surrealistas entre imagenes manteniendo la textura fotografica y la iluminacion nativas de H3, evitando el aspecto plastico o "encerado" habitual en este tipo de efectos. No es un modelo base, sino un conjunto de pesos diferenciales (0,8 GB en total) que se montan sobre los checkpoints FL2VA y Ref2VA de MiniMax-H3.

El repositorio agrupa dos generaciones de adaptadores: la V2, de rango 12 y solo atencion, entrenada en dos fases de resolucion (512p y 768p) con el text encoder congelado mediante Ostris AI Toolkit, y la V1, de rango 16 y 208 capas adaptadas incluyendo el refinador. Todo el material esta pensado para el ecosistema ComfyUI, con workflows JSON listos para arrastrar y un nodo especifico (`H3ExperimentsBypassLoRA`) que evita perdidas de recuantizacion sobre checkpoints INT8 ConvRot y NVFP4.

Es relevante ahora porque demuestra un flujo de trabajo reproducible y abierto (licencia MIT, dataset de 27 clips, 17 checkpoints intermedios y codigo de entrenamiento publicados) para adaptar un modelo de video estado del arte con muy pocos recursos: 1.750 + 1.000 pasos de optimizacion en la fase principal de la V2. Para desarrolladores e investigadores ofrece una referencia practica de como aplicar LoRA de movimiento sobre un transformer de video moderno sin degradar el realismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de baja graduacion) sobre transformer de difusion MiniMax-H3; atencion solo en V2 (`attn.qkv_proj` y `attn.out_proj`), transformer completo + refinador en V1 |
| Parametros totales | no disponible (pesos LoRA: rango 12, 100 capas en V2; rango 16, 208 capas en V1) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | no disponible para los LoRA; se integra con checkpoints INT8 ConvRot y NVFP4 via `H3ExperimentsBypassLoRA` |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder congelado de MiniMax-H3) |
| Licencia | MIT |
| Formato de pesos | safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

Los adaptadores se entrenaron con Ostris AI Toolkit sobre MiniMax H3 (variante FL2VA, mas una adaptacion Ref2VA iniciada en caliente desde la V2) con el text encoder congelado. La V2 usa adaptadores de rango 12 en modo "attention-only": solo `attn.qkv_proj` y `attn.out_proj` de los 50 bloques principales del transformer (bloques 0 a 49), lo que suma 100 capas adaptadas y excluye explicitamente `mlp.fc1`, `mlp.fc2` y los dos bloques `token_refiner`. La V1, en cambio, adapta 208 capas e incluye el refinador.

El presupuesto de entrenamiento es compacto: la V2 acumula 1.750 pasos a 512p y 1.000 pasos a 768p con acumulacion de gradientes de 2; la variante Ref2VA anade 750 pasos a 768p partiendo de la V2; la V1 emplea 2.500 pasos (General AnimateDiff FLF) y 2.000 pasos (Single AnimateDiff Loop). El autor ha publicado el kit de entrenamiento completo (parches sobre `ai-toolkit`, dataset de 27 clips, ampliacion con datos SD 1.5, tres fases documentadas y 17 checkpoints de progresion) en el repositorio espejo `kentskooking/MiniMax-H3-AnimateDiff-V2-Source`. El checkpoint `H3_AnimateDiff_V2_768.safetensors` es identico byte a byte a `loras/phase3_768/h3_v5_phase3_motion_768_step001000.safetensors`. La model card menciona tambien un "absorber" de apariencia congelado en la fase 1 y tecnicas de Soft-TAP, aunque la descripcion queda truncada en la informacion disponible.

## Capacidades

- Generacion y transformacion de video a partir de texto (T2V), una imagen (I2V) o pares de imagenes (FLF2V), usando siempre el modelo base MiniMax-H3.
- Control de movimiento y morfismo temporal mediante LoRA: transiciones suaves entre imagen inicial y final, bucles continuos de 8 imagenes y efectos surrealistas de morphing.
- Preservacion del realismo fotografico nativo de H3: textura de piel, iluminacion y sensacion de camara, sin deriva "encerada" ni plastica segun la model card.
- Compatibilidad con dos familias de checkpoints de H3: FL2VA (LoRA `H3_AnimateDiff_V2_768.safetensors`) y Ref2VA (LoRA `H3_AnimateDiff_V2_Ref2VA_768.safetensors`).
- Sampling configurable: 8 pasos con Turbo LoRA o 20 pasos en base, con presets de sigmas (`T2V - Safest`, `I2V - Safe Surreal`) via `ModelSamplingMiniMaxH3`.
- Mecanismos de disparo por prompt: `AnimateDiff, ` (con coma y espacio final, para V2 FL2VA) y `admv2` (para Ref2VA); la V1 usa `animatediff` o `pinkmorph` como disparadores opcionales.
- Funcionamiento con prompt vacio: los LoRA V1 pueden operar sin texto guia, lo que ayuda a conservar los colores de la imagen de origen.
- Integracion en ComfyUI mediante workflows JSON incluidos (flujo multi-imagen de 8 fotogramas, bucle continuo con auto-prompts por Gemini y flujo basico T2V/I2V).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, vision de entrada analitica ni audio.

## Casos de uso

- Transiciones de morphing entre dos imagenes en piezas de marketing: con un primer y un ultimo fotograma y el LoRA General AnimateDiff FLF 768 (fuerza 1,0 a 2,0) se generan interpolaciones de movimiento que conservan la textura fotografica del producto sin retoque manual frame a frame.
- Bucles infinitos para fondos y banners web: el workflow `H3_Multi_Image_Flow.json` encadena 8 imagenes en un ciclo continuo y sin costuras, adecuado para cabeceras animadas o pantallas de tienda online con prompt vacio y el LoRA Single AnimateDiff Loop.
- Prototipado de secuencias oniricas para cine o videoclip: el preset `I2V - Safe Surreal` con fuerza 0,75-0,80 y `end_sigma = 0.60` produce transiciones surrealistas controladas que no degradan el grano de camara, utile en previsualizacion de planos.
- Pipelines de animacion de storyboard: generacion de movimiento T2V con fuerza 1,0-1,5 y preset `T2V - Safest` para convertir bocetos o renders estaticos en clips cortos antes de la produccion final.
- Investigacion reproducible en adaptacion de modelos de video: el kit de entrenamiento publicado (codigo, dataset de 27 clips y 17 checkpoints) permite replicar el ajuste en un solo nodo GPU con presupuesto de pasos reducido y estudiar tecnicas como Soft-TAP o la absorcion de apariencia.
- Automatizacion de contenido con auto-prompts: el workflow `H3_Multi_Image_Flow_Auto_Prompt.json` conecta la generacion por pares a la API de Gemini para redactar prompts por transicion, habilitando lotes desatendidos de clips para redes sociales.
- Revision de calidad de checkpoints cuantizados: el nodo `H3ExperimentsBypassLoRA` permite comparar la aplicacion del LoRA frente a `LoraLoaderModelOnly` sobre modelos INT8 ConvRot o NVFP4 y medir el impacto de la recuantizacion en las capas de atencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de entrenamiento y efecto: pasos de optimizacion (1.750 a 512p y 1.000 a 768p para V2), rango y numero de capas adaptadas y valores de fuerza recomendados (0,75-0,80 para I2V/FLF, 1,0-1,5 para T2V). No hay evaluaciones objetivas de FVD, CLIP score ni comparativas numericas con otros LoRA de movimiento.

## Requisitos de hardware

- El repositorio de LoRA ocupa 0,8 GB en disco con los cuatro adaptadores, los workflows y la documentacion. La VRAM real la determina el modelo base MiniMax-H3, no los LoRA; la cuantizacion concreta de VRAM para H3 no esta disponible en la model card.
- La model card menciona explicitamente checkpoints de H3 en INT8 ConvRot y NVFP4, lo que apunta a despliegues cuantizados de baja precision para reducir huella de memoria; no se publican cifras exactas de VRAM resultantes.
- GPU: no disponible. No se indican A100, H100 ni RTX 4090 en la informacion proporcionada, ni si el flujo cabe en GPU de consumo.
- Despliegue: ComfyUI como entorno principal. Se recomienda instalar `ComfyUI-MiniMaxH3-Experiments` (v0.2.0 o superior, disponible en ComfyUI Manager como `comfyui-minimaxh3-experiments`) y usar `H3ExperimentsBypassLoRA`, `H3ExperimentsCustomSigmas` y `ModelSamplingMiniMaxH3`. Los workflows incluyen opciones de KJNodes Fast Preview y SageAttention.
- Latencia y throughput: no disponible de forma directa. Se documenta el regimen de sampling: 8 pasos con Turbo LoRA o 20 pasos con base H3, mas un refinador de realismo late-MLP opcional de Kijai.

## Comparativa con modelos similares

No se dispone de datos numericos de otros modelos en la informacion proporcionada. La comparativa cualitativa se limita al propio conjunto:

| Aspecto | AnimateDiff V2 768 | AnimateDiff V2 Ref2VA 768 | General AnimateDiff FLF 768 (V1) | Single AnimateDiff Loop 768 (V1) |
|---|---|---|---|---|
| Checkpoint destino | H3 FL2VA | H3 Ref2VA | H3 FL2VA | H3 FL2VA |
| Rango | 12 | 12 | 16 | 16 |
| Capas adaptadas | 100 (solo atencion, bloques 0-49) | 100 (solo atencion) | 208 (transformer + refinador) | 208 (transformer + refinador) |
| Pasos de entrenamiento | 1.750 (512p) + 1.000 (768p), GA=2 | +750 (768p), partiendo de V2 | 2.500 | 2.000 |
| Disparador | `AnimateDiff, ` | `admv2` | `animatediff` (opcional) | `pinkmorph` (opcional) |
| Uso principal | T2V, I2V y flujo multi-imagen | Adaptacion Ref2VA | Interpolacion entre primer y ultimo fotograma | Bucle a partir de una imagen |
| Fuerza recomendada | 0,75-0,80 (I2V/FLF) o 1,0-1,5 (T2V) | no disponible (en pruebas) | 1,0 a 2,0 | no disponible |
| Licencia | MIT | MIT | MIT | MIT |

Alternativas de la misma categoria (otros LoRA de movimiento para modelos de difusion de video): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los LoRA son adaptadores, no modelos autonomos: sin los checkpoints base MiniMax-H3 (FL2VA o Ref2VA) no generan nada. El pipeline declarado es `image-to-video`.
- Requieren el disparador correcto en el prompt: en la V2 FL2VA la fuerza total solo se obtiene con `AnimateDiff, ` incluyendo coma y espacio final; omitirlo o anadir mal el space reduce el efecto.
- Riesgo de "sobrecocinar" el resultado: el autor advierte que la V2 es lo bastante fuerte como para que presets agresivos como `T2V - Max Surreal` produzcan artefactos, y recomienda mantenerse en `T2V - Safest` o `I2V - Safe Surreal`.
- Cargar los LoRA con `LoraLoaderModelOnly` sobre checkpoints INT8 ConvRot o NVFP4 introduce perdida por recuantizacion en los pesos finos de atencion; hay que usar `H3ExperimentsBypassLoRA`.
- La adaptacion Ref2VA se describe como experimental: el autor indica que la guia de uso y ajuste "sigue en pruebas", por lo que su comportamiento es menos predecible.
- En la V1, el token `pinkmorph` puede teñir la escena de rosa, un sesgo de datos documentado.
- El modelo base es de video y no de texto: no hay evaluacion de idiomas, sesgos sociales ni seguridad de contenido en la informacion disponible. La generacion de video implicita riesgos de alucinacion visual (morphs no fisicos) por diseno.
- Uso comercial: la licencia del repositorio es MIT, pero se aplica sobre los adaptadores; las condiciones de los checkpoints base MiniMax-H3 no se detallan y deben verificarse aparte.
- El flujo con auto-prompts de Gemini requiere creditos de la API de ComfyUI; viene desactivado por defecto en el workflow.
- Varios detalles tecnicos de la model card aparecen truncados (descripcion de Soft-TAP y del absorber de apariencia), por lo que la documentacion de entrenamiento completa debe consultarse en el repositorio espejo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Kit de entrenamiento y checkpoints: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- Repositorio de nodos ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Workflows de ejemplo: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- AI Toolkit (Ostris): https://github.com/ostris/ai-toolkit
- Instagram del autor: https://instagram.com/kentskooking
- X del autor: https://x.com/kentskooking
