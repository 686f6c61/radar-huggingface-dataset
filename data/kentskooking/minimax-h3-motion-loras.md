# kentskooking/MiniMax-H3-Motion-LoRAs

## Resumen

MiniMax-H3-Motion-LoRAs es un repositorio de adaptadores LoRA de movimiento para el modelo base MiniMaxAI/MiniMax-H3, un modelo de generacion de video imagen-a-video (pipeline `image-to-video`). Lo publica el usuario kentskooking y contiene dos LoRA de atencion (`H3_Anim2D_Motion_V1_768.safetensors` y `H3_AnimateDiff_V2_768.safetensors`) entrenados para transferir dinamicas de movimiento de animacion 2D y de morphing tipo AnimateDiff sobre el modelo base MiniMax H3 FL2VA, preservando la textura fotografica, la iluminacion y el detalle nativos de H3.

El repositorio incluye ademas cuatro flujos de trabajo de ComfyUI en JSON, una extension propia (`ComfyUI-MiniMaxH3-Experiments`) y recetas de inferencia con parametros concretos de fuerza, sigma y sampler. El tamano del repositorio es de 0,2 GB y la licencia declarada de los pesos y flujos es MIT, aunque el uso con los checkpoints base de MiniMax H3 queda sujeto a la licencia comunitaria del modelo base.

Su relevancia radica en que permite controlar el estilo de movimiento en generacion de video sin reentrenar el modelo base, mediante LoRA de rango bajo y bajo coste de almacenamiento, integrables en pipelines de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atencion sobre DiT (MiniMax H3 FL2VA), 100 capas de atencion (bloques 0-49) |
| Parametros totales | no disponible (rango r=12 en adaptadores de movimiento; absorbente de apariencia r=24) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los flujos mencionan checkpoints INT8 ConvRot y NVFP4 del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos LoRA y flujos); uso con MiniMax H3 sujeto a MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de atencion de rango `r=12` aplicados sobre las 100 capas de atencion de los 50 bloques DiT del modelo base MiniMax H3 FL2VA. Se entrenaron con Ostris AI Toolkit mediante una receta de tres fases con disentanglement de apariencia: un absorbente de apariencia congelado y desechable de rango `r=24` (`L_app`), adaptadores de movimiento solo de atencion, enmascarado Soft-TAP / partial-RoPE pre-plegado, perdida Parseval de banda temporal, muestreo en sigma alto y EMA de 0,99, con el codificador de texto congelado.

Los datos de entrenamiento concretos son: Anim2D Motion V1 con 1.500 pasos a 512p mas 1.000 pasos a 768p, con suelo de sigma `>= 0.75`; AnimateDiff V2 con 1.750 pasos a 512p mas 1.000 pasos a 768p y suelo de sigma `>= 0.60`. El refinamiento a 768p se hizo con resoluciones nativas de 864x672, 960x544 y 1024x448, perdida Parseval puramente AC (`w_DC = 0.0`, `nyquist_floor = 0.90`), dropout de 0,10 y learning rate de 3e-5 a 3e-6. AnimateDiff V2 es byte a byte identico a la version publicada en el repositorio separado del autor.

## Capacidades

- Transferencia de dinamicas de movimiento 2D clasico sobre sujetos fotorrealistas o ilustrados: smears, squash-and-stretch, arcos rapidos y whip motion expresivo (LoRA Anim2D Motion V1).
- Transferencia de movimiento de morphing surrealista tipo AnimateDiff preservando el realismo y evitando deriva cerosa (LoRA AnimateDiff V2).
- Generacion de video imagen-a-video (I2V), texto-a-video (T2V) y first-last-frame-to-video (FLF2V) segun el flujo y los loaders activados.
- Control de fuerza del movimiento mediante trigger tokens en el prompt (`Anim2D, ` y `AnimateDiff, `, con coma y espacio finales).
- Ajuste fino de la fuerza y de la ventana de sigma (`start_sigma`, `end_sigma`) para equilibrar movimiento y fidelidad visual.
- Anclaje de estilo opcional (`H3ExperimentsStyleAnchor`) para fijar textura y luz del keyframe mientras el LoRA controla el movimiento.
- Flujos de bucle continuo de 8 imagenes (`H3_Multi_Image_Flow.json`) y variante con auto-prompts opcionales mediante Gemini.
- Carga en modo bypass (`H3ExperimentsBypassLoRA`) para no des-cuantizar ni re-cuantizar checkpoints INT8 ConvRot o NVFP4.

## Casos de uso

- Produccion de clips de animacion 2D sobre material fotorrealista: aplicar Anim2D Motion V1 con fuerza 1,0 y `end_sigma` entre 0,75 y 0,82 sobre una imagen fija para obtener movimiento con arcos rapidos y squash-and-stretch manteniendo la textura fotografica del keyframe.
- Efectos de morphing surrealista en piezas de video corto: usar AnimateDiff V2 con fuerza 0,75-0,80 y `end_sigma = 0.60` en flujos I2V o multi-imagen para transiciones suaves entre fotogramas sin deriva visual.
- Pipelines de bucle continuo de 8 imagenes: emplear `H3_Multi_Image_Flow.json` para generar bucles sin costura en fondos animados, cabeceras o contenido de redes sociales, con el ancla de estilo activada para mantener coherencia entre keyframes.
- Prototipado rapido de storyboards animados: combinar T2V con el flujo basico de Anim2D y 8 pasos con el LoRA Turbo FL2V para iterar ideas de movimiento en pocos pasos antes de renderizar la version final a 20 pasos.
- Integracion en ComfyUI como nodo de post-proceso creativo: instalar `ComfyUI-MiniMaxH3-Experiments` (v0.3.0+) desde el gestor de ComfyUI y arrastrar los JSON incluidos para disponer de flujos listos con samplers y sigmas personalizados.
- Control de estilo en FLF2V: en flujos de primer y ultimo fotograma, emparejar Anim2D con `H3ExperimentsStyleAnchor` (`style_attn`, bloques 12-32, `1.0 -> 0.88`, `temporal_blend = linear`, fuerza 0,26-0,60) para fijar la iluminacion del keyframe mientras el LoRA dirige la animacion.
- Automatizacion de prompts en lotes: usar la variante `H3_Multi_Image_Flow_Auto_Prompt.json` con el grupo opcional de auto-prompts Gemini para generar descripciones por lote sin intervencion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del checkpoint base MiniMax H3 y de su cuantizacion (los flujos citan variantes INT8 ConvRot y NVFP4).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con la extension `ComfyUI-MiniMaxH3-Experiments` (v0.3.0+), nodos `H3ExperimentsBypassLoRA`, `H3ExperimentsCustomSigmas`, `H3ExperimentsStyleAnchor` y `H3ExperimentsGeminiFLFBatch`; samplers `er_sde` o `euler`; atencion Sage Attention opcional.
- Latencia y throughput estimados: no disponible; los flujos proponen 8 pasos con el LoRA Turbo FL2V o 20 pasos sin Turbo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMax-H3-Motion-LoRAs (este) | LoRA de movimiento sobre H3 FL2VA | r=12 en 100 capas de atencion | no disponible | sin benchmarks publicados | MIT (pesos); base bajo licencia comunitaria | Hugging Face, 0 descargas, 0 likes |
| MiniMax-H3-AnimateDiff-LoRAs | LoRA de movimiento AnimateDiff | no disponible | no disponible | sin benchmarks publicados | MIT (segun repositorio del autor) | Hugging Face (repositorio del mismo autor) |
| MiniMax-H3-AnimateDiff-V2-Source | Kit de entrenamiento y checkpoints | no disponible | no disponible | sin benchmarks publicados | no disponible | Hugging Face (repositorio del mismo autor) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los LoRA estan entrenados especificamente sobre MiniMax H3 FL2VA; su comportamiento sobre otros checkpoints o variantes de H3 no esta documentado.
- El trigger token debe incluir coma y espacio finales (`Anim2D, `, `AnimateDiff, `) para obtener la fuerza completa de movimiento; omitirlos reduce el efecto.
- El uso con los checkpoints base de MiniMax H3 queda sujeto a la MiniMax H3 Community License Agreement, con posibles restricciones adicionales respecto a la licencia MIT de los LoRA.
- En checkpoints cuantizados INT8 ConvRot o NVFP4 debe usarse `H3ExperimentsBypassLoRA` en lugar de `LoraLoaderModelOnly` para evitar des-cuantizaciones y re-cuantizaciones no deseadas.
- Riesgo de deriva visual o artefactos si se combinan fuerzas altas con `end_sigma` bajo; el autor recomienda `end_sigma = 0.82` para mantener la limpieza fotorrealista en Anim2D.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria publica del comportamiento en produccion.
- No se documentan sesgos, cobertura idiomatica ni riesgos de alucinacion especificos del adaptador.
- La informacion sobre requisitos de hardware, latencia y benchmarks es inexistente en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-Motion-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Extension ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Flujos de ejemplo: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment/tree/main/example_workflows
- Repositorio AnimateDiff LoRAs: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Kit de entrenamiento AnimateDiff V2: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- Ostris AI Toolkit: https://github.com/ostris/ai-toolkit
