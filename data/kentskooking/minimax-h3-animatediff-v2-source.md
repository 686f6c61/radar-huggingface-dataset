# kentskooking/MiniMax-H3-AnimateDiff-V2-Source

## Resumen

MiniMax-H3-AnimateDiff-V2-Source es un repositorio de archivo abierto publicado por el usuario kentskooking que documenta el proceso completo de entrenamiento de un LoRA de transferencia de movimiento para el modelo de generación de vídeo MiniMax H3 (MiniMaxAI/MiniMax-H3). No se trata de un modelo base autónomo, sino de un kit de reproducción científica que incluye los 17 checkpoints de la progresión de entrenamiento (internamente denominada Motion-Pure V5), parches de código, el dataset y una addendum de generación con SD 1.5. El objetivo declarado es capturar el movimiento onírico y la física de cámara del AnimateDiff original de SD 1.5 preservando el fotorrealismo nativo de MiniMax H3.

El artefacto principal es un LoRA de rango 12 con 100 módulos de atención (200 tensores en F32) de 90,3 MiB, entrenado en tres fases: una fase 1 con un absorbedor de apariencia congelado (solo para entrenamiento), una fase 2 a 512p (448×576) y una fase 3 a 768p (672×864). El checkpoint recomendado para inferencia es `h3_v5_phase3_motion_768_step001000.safetensors`, byte-idéntico al publicado en el repositorio hermano `kentskooking/MiniMax-H3-AnimateDiff-LoRAs`.

El repositorio tiene 523 descargas y 5 likes, con licencia MIT, y está pensado para integrarse en ComfyUI mediante el nodepack MiniMax H3 Experiments. Su relevancia actual radica en que documenta de forma transparente el proceso de ajuste fino de un modelo de vídeo de última generación, incluyendo detalles técnicos poco habituales como el plegado de máscaras Soft-TAP y partial-RoPE en los pesos del LoRA y la problemática de mergear LoRAs finos sobre pesos cuantizados INT8/NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de atención sobre el modelo base MiniMax H3 (arquitectura del base no disponible en la información) |
| Parametros totales | No disponible (el LoRA tiene 100 módulos de atención / 200 tensores F32, r=12; el modelo base no especifica parámetros) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El base admite INT8 ConvRot y NVFP4 (según las notas del loader); el LoRA se exporta en safetensors F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT vanilla, sin alpha, con Soft-TAP y partial-RoPE plegados en `lora_B.weight` en fases 2 y 3) |

## Arquitectura y entrenamiento

El LoRA se construye sobre MiniMax H3, un modelo de generación de vídeo image-to-video (pipeline `image-to-video`, librería `minimax-h3`). El adaptador es de tipo atención únicamente, con rango 12, y se entrena en tres fases progresivas. La fase 1 emplea un "Frozen Appearance Absorber" desechable (L_app) con 108 módulos MLP+refiner y rango 16, que solo sirve para el entrenamiento y no debe usarse en inferencia. La fase 2 entrena a 512p (448×576) hasta el paso 1750, y la fase 3 continúa a 768p (672×864) hasta el paso 1000, que es el checkpoint primario.

Una innovación técnica destacable es el plegado bit-exacto de la máscara de forward Soft-TAP y partial-RoPE dentro de `lora_B.weight` en las fases 2 y 3, con EMA activo y adaptadores de entrenamiento excluidos, de modo que los safetensors exportados son PEFT vanilla sin alpha. Además, la model card advierte que mergear este LoRA directamente sobre pesos cuantizados INT8 ConvRot o NVFP4 y recuantizar de forma estocástica pierde entre el 41% y el 82% de la señal del LoRA, especialmente en las rebanadas amortiguadas de `V` y `out_proj`; por ello se recomienda el nodo `H3ExperimentsBypassLoRA`, que mantiene los pesos base intactos y computa `y = base(x) + B(A(x))` en BF16. El entrenamiento usa la etiqueta de activación exacta `AnimateDiff, ` y elimina de las captions los descriptores de estilo SD 1.5 (piel airbrushed, artefactos florales) para que no se asocien al trigger.

## Capacidades

- Transferencia de movimiento sobre image-to-video: aplica el movimiento onírico y la física de cámara del AnimateDiff de SD 1.5 a renders fotorrealistas de MiniMax H3.
- Generación image-to-video (I2V) a 672×864 (768p) y text-to-video (T2V) según la model card.
- Compatibilidad con workflows de 8 pasos (turbo) y 20 pasos en ComfyUI.
- Funciona a fuerza 1.0–1.5 tanto en I2V como en T2V.
- Preservación del fotorrealismo del base: poros reales, roll-off de iluminación natural y sensación de cámara auténtica.
- Integración con el nodepack ComfyUI-MiniMaxH3-Experiment, disponible vía ComfyUI Manager / Registry.
- Encadenamiento limpio con LoRAs de velocidad/turbo.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general ni audio (los renders de preview son zero-audio).

## Casos de uso

- Transferencia de estilo de movimiento en postproducción: aplicar la firma de movimiento de AnimateDiff a metraje fotorrealista generado o capturado, usando el LoRA a fuerza 1.0–1.5 sobre MiniMax H3 para obtener morphing onírico sin perder textura de piel ni iluminación natural.
- Generación de vídeo publicitario con cámara cinematográfica: partir de un frame inicial (I2V) y obtener clips de 672×864 con física de cámara auténtica, útil para prototipos de spots antes de rodaje real.
- Reproducción científica y auditoría de entrenamiento: investigadores pueden inspeccionar los 17 checkpoints de la progresión V5 (pasos 25, 250, 500, 750, 1000 en fase 3) para estudiar la evolución del aprendizaje de movimiento y validar la técnica de plegado Soft-TAP/partial-RoPE.
- Previsualización de animatics: convertir storyboards o keyframes en clips animados con motion transfer para validar ritmo y encuadre antes de producción.
- Integración en pipelines ComfyUI de estudio: desplegar el LoRA con `H3ExperimentsBypassLoRA` sobre checkpoints INT8 ConvRot/NVFP4 para mantener calidad sin degradar la señal del adaptador (evitando la pérdida del 41%–82%).
- Investigación sobre cuantización y LoRAs: usar el repositorio como caso de estudio de cómo el merge estocástico sobre pesos cuantizados afecta a adaptadores de bajo rango.
- Creación de contenido surrealista para redes: combinar el trigger `AnimateDiff, ` con prompts fotorrealistas para generar clips de morphing y física de cámara imposible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el LoRA en sí ocupa 90,3 MiB por checkpoint (175,5 MiB el de fase 1).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base MiniMax H3, cuyos requisitos no se detallan.
- Opciones de despliegue: ComfyUI con el nodepack ComfyUI-MiniMaxH3-Experiment (nodo `H3ExperimentsBypassLoRA`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de vídeo).
- Latencia y throughput: no disponible; la model card menciona schedules de 8 pasos (turbo) y 20 pasos, pero sin cifras de tiempo.
- Almacenamiento: repositorio de 2,2 GB (incluye 17 checkpoints, previews de vídeo y dataset).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AnimateDiff-V2-Source (este) | LoRA de motion transfer sobre MiniMax H3 | r=12, 200 tensores F32 (base no disponible) | No disponible | MIT | Hugging Face, ComfyUI Registry |
| MiniMax-H3-AnimateDiff-LoRAs (repo hermano) | LoRA listo para usar (mismo checkpoint primario) | Idéntico (byte-idéntico) | No disponible | MIT | Hugging Face |
| AnimateDiff (SD 1.5 original) | Módulo de movimiento sobre SD 1.5 | No disponible | No disponible | No disponible | Público |
| MiniMaxAI/MiniMax-H3 (base) | Modelo image-to-video | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un archivo de entrenamiento, no un modelo autónomo: requiere el modelo base MiniMax H3 para funcionar.
- El checkpoint de fase 1 (`phase1_absorber_training_only`) no debe usarse en inferencia; es un absorbedor de apariencia desechable.
- El merge directo sobre pesos cuantizados INT8 ConvRot/NVFP4 pierde entre el 41% y el 82% de la señal del LoRA; es obligatorio usar `H3ExperimentsBypassLoRA`.
- El trigger debe escribirse exactamente como `AnimateDiff, ` (A y D mayúsculas, coma y espacio); de lo contrario el LoRA no se activa correctamente.
- Se deben omitir descriptores de estilo SD 1.5 (airbrushed, floral) en los prompts para evitar arrastrar artefactos del dataset de entrenamiento.
- Riesgo de alucinación visual y artefactos de morphing excesivo a fuerzas altas; la model card recomienda el rango 1.0–1.5.
- No se documentan sesgos demográficos, culturales ni lingüísticos del adaptador ni del base.
- Idiomas soportados no disponibles; no se garantiza comportamiento multilingüe.
- Licencia MIT permite uso comercial, pero las restricciones del modelo base MiniMax H3 deben verificarse por separado (no disponibles en esta información).
- Los previews son zero-audio; no se documenta soporte de audio.
- Fecha de creación del repositorio: 2026-12-10 (metadato de Hugging Face).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- LoRA listo para usar: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Checkpoint primario: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs/blob/main/H3_AnimateDiff_V2_768.safetensors
- Nodepack ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base (variante Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
- Checksums de los 17 checkpoints: loras/SHA256SUMS.txt (dentro del repositorio)
- Papers referenciados en los tags (arXiv): 2505.03730, 2403.03206, 2411.14793, 2507.05964, 2501.16714, 2403.14572, 2506.05207, 2402.14780, 2310.08465, 2407.08674, 2312.04433, 2403.15249, 2312.00845, 2305.17493, 2307.01850
