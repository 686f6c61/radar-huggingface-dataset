# kentskooking/MiniMax-H3-Motion-LoRAs

## Resumen

MiniMax-H3-Motion-LoRAs es una coleccion de dos adaptadores LoRA de movimiento (Anim2D Motion V1 y AnimateDiff V2) desarrollados por el usuario kentskooking para el modelo base MiniMaxAI/MiniMax-H3, un modelo de generacion de video imagen-a-video (pipeline `image-to-video`) con arquitectura DiT de 50 bloques. Los LoRAs estan entrenados especificamente para transferir dinamicas de animacion (smears, squash-and-stretch, arcos expresivos, morphing surrealista) sobre sujetos fotorrealistas o ilustrados, preservando la textura fotografica, la iluminacion y el detalle nativo de H3.

El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT, con pesos en formato safetensors. Su relevancia actual radica en que permite controlar el estilo de movimiento en pipelines de generacion de video sin reentrenar el modelo base, integrándose en ComfyUI mediante el nodo `H3ExperimentsBypassLoRA` para no dequantizar pesos cuantizados INT8 ConvRot o NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (MiniMax H3 FL2VA), adaptadores attention-only en 50 bloques (capas 0-49) |
| Parametros totales | No disponible (rango LoRA r=12 en 100 capas de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (compatible con checkpoints INT8 ConvRot y NVFP4 del base) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los LoRAs son adaptadores de rango 12 aplicados exclusivamente a capas de atencion (100 capas, bloques 0-49) sobre el modelo base MiniMax H3 FL2VA. Se entrenaron con Ostris AI Toolkit mediante una receta de tres fases con disentanglement de apariencia: una fase 1 con un absorbedor de apariencia congelado `L_app` (r=24) desechable, adaptadores de movimiento attention-only r=12, enmascarado Soft-TAP / partial-RoPE pre-plegado, perdida Parseval temporal-bandpass, muestreo high-sigma y EMA 0.99, con el text encoder congelado.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset) no estan disponibles. Se conocen los pasos de entrenamiento: Anim2D Motion V1 uso 1.500 pasos a 512p mas 1.000 pasos a 768p con sigma floor >= 0.75; AnimateDiff V2 uso 1.750 pasos a 512p mas 1.000 pasos a 768p con sigma floor >= 0.60, ambos con gradient accumulation 2. Anim2D Motion V1 se refino a 768p nativo en resoluciones 864x672, 960x544 y 1024x448.

## Capacidades

- Transferencia de estilo de movimiento 2D clasico (smears, squash-and-stretch, arcos snappy, whip motion) sobre sujetos fotorrealistas o ilustrados mediante el trigger `Anim2D, `.
- Transferencia de morphing surrealista estilo AnimateDiff preservando realismo sin deriva cerosa mediante el trigger `AnimateDiff, `.
- Generacion imagen-a-video (I2V), texto-a-video (T2V) y first-last-frame-to-video (FLF2V) segun el workflow de ComfyUI empleado.
- Flujos multi-imagen con hasta 8 keyframes y loops continuos sin costuras.
- Loops audio-reactivos (v0.4.0+) mediante el LoRA `H3 Audio-Envelope LoRA (Beta)` y `H3 Audio-CFG Guidance (Beta)`, donde los beats musicales dirigen el movimiento.
- Preservacion de estilo con `H3ExperimentsStyleAnchor` (style_attn, bloques 12-32, temporal_blend linear).
- No dispone de capacidades de texto, codigo, matematicas, tool calling ni agentes; es un modelo puramente generativo de video.

## Casos de uso

- Animacion de personajes 2D sobre material fotorrealista: usando `Anim2D, ` al inicio del prompt con strength 1.0 y `end_sigma` 0.75-0.82, se obtienen smears y squash-and-stretch sobre un sujeto fotografico sin perder la textura de la piel o la iluminacion original.
- Loops musicales para redes sociales: el workflow `H3_Multi_Image_Flow_Audio_Reactive.json` combina 4-8 keyframes con audio-envelope para generar bucles sin costuras donde los beats dirigen el movimiento, adecuado para contenido de musica o moda.
- Storyboards y prevision de animacion: con `H3_Multi_Image_Flow.json` (8 imagenes) se crean transiciones continuas entre keyframes para previsualizar secuencias animadas antes de produccion.
- Efectos de morphing surrealista en postproduccion: el LoRA AnimateDiff V2 a strength 0.75-0.80 con `end_sigma` 0.60 genera transiciones organicas entre imagenes manteniendo coherencia fotografica.
- Prototipado de video para publicidad: T2V con AnimateDiff V2 a strength 1.0-1.5 para generar clips conceptuales rapidos a partir de prompts textuales.
- Integracion en pipelines ComfyUI automatizados: los JSON de workflow incluidos permiten encadenar carga de imagenes, bypass de LoRA y sampler con `H3ExperimentsCustomSigmas` sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint base MiniMax H3 FL2VA (INT8 ConvRot o NVFP4) y de la resolucion de salida (hasta 768p nativo).
- GPU recomendadas: no disponible; el base H3 soporta cuantizacion INT8 ConvRot y NVFP4, lo que sugiere despliegue en GPUs con al menos 24 GB para cuantizacion agresiva.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: ComfyUI con el plugin `ComfyUI-MiniMaxH3-Experiments` (v0.4.0+, disponible en ComfyUI Manager como `comfyui-minimaxh3-experiments`); nodo `H3ExperimentsBypassLoRA` obligatorio para checkpoints cuantizados.
- Latencia y throughput: no disponibles; los workflows sugieren 8 pasos con FL2V Turbo LoRA o 20 pasos sin Turbo.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de LoRAs de movimiento para video.

## Limitaciones y advertencias

- Los LoRAs estan entrenados exclusivamente para MiniMax H3 FL2VA; no son transferibles a otros modelos base.
- El trigger debe incluir la coma y el espacio finales (`Anim2D, ` o `AnimateDiff, `) para obtener la fuerza completa del movimiento.
- Usar `LoraLoaderModelOnly` estandar sobre checkpoints INT8 ConvRot o NVFP4 provoca dequantizacion y requantizacion de pesos, degradando la calidad; es obligatorio usar `H3ExperimentsBypassLoRA`.
- Los rangos de strength y sigma son sensibles: fuera de los valores recomendados (por ejemplo, `end_sigma` fuera de 0.75-0.82 para Anim2D) se pierde la preservacion de estilo o se produce deriva visual.
- Riesgo de alucinacion visual y artefactos en morphings con prompts ambiguos o keyframes inconsistentes; no hay datos de evaluacion cuantitativa disponibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base MiniMax H3 tiene su propia licencia que debe verificarse por separado.
- La ausencia de datos sobre idiomas, contexto y benchmarks impide garantizar comportamiento en produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-Motion-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio previo de AnimateDiff LoRAs: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Plugin ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Workflows de ejemplo: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- Ostris AI Toolkit: https://github.com/ostris/ai-toolkit
