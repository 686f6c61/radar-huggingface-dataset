# kentskooking/MiniMax-H3-AnimateDiff-V2-Source

## Resumen

MiniMax-H3-AnimateDiff-V2-Source es un repositorio de archivo abierto publicado por el usuario kentskooking que documenta el proceso completo de entrenamiento de un LoRA de transferencia de movimiento (motion transfer) para el modelo de generación de vídeo MiniMax H3, en su iteración interna denominada Motion-Pure V5. No es un modelo fundacional, sino un kit de reproducción de ciencia abierta: incluye los 17 checkpoints intermedios del entrenamiento, el registro de progresión por fases, parches de código y datos del conjunto de entrenamiento.

El objetivo declarado es capturar el movimiento surrealista y las físicas de cámara de AnimateDiff sobre SD 1.5 manteniendo el realismo fotográfico nativo de MiniMax H3 (poros de piel, caída natural de la luz, sensación de cámara auténtica) sin heredar la piel cerosa de SD 1.5 ni sus alucinaciones florales. El resultado principal es un LoRA de rango 12, solo atención, de 90,3 MiB, entrenado en dos fases (512p y 768p) sobre el modelo base MiniMaxAI/MiniMax-H3.

Es relevante ahora porque democratiza el ajuste fino de un modelo de vídeo de última generación: publica todos los pasos intermedios, checksums SHA-256 y un nodo de ComfyUI que evita la pérdida de señal del LoRA al fusionarlo sobre pesos cuantizados INT8 ConvRot o NVFP4 (pérdida estimada del 41 % al 82 % con el cargador estándar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, solo atención) sobre MiniMax H3, modelo de difusión con rectified flow para image-to-video |
| Parametros totales | No disponible (el LoRA tiene 200 tensores F32, r=12; el modelo base no se cuantifica en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base admite INT8 ConvRot y NVFP4; los LoRA se exportan en F32/PEFT sin alfa |
| Idiomas soportados | No disponibles (el prompt de texto se infiere en inglés; no se documenta soporte multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT vanilla, sin alfa; checksums en loras/SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El repositorio contiene 17 checkpoints organizados en tres fases. La fase 1 ("absorber") entrena un módulo Frozen Appearance Absorber (L_app) desechable, con 108 módulos MLP+refiner, 216 tensores F32 y rango 16 (175,5 MiB por checkpoint), entrenado a 512p (448×576) y no destinado a inferencia. La fase 2 entrena el LoRA de movimiento a 512p con 9 checkpoints (hasta el paso 1750), y la fase 3 continúa el entrenamiento a 768p (672×864) con 5 checkpoints, siendo el paso 1000 el release principal.

Todos los LoRA de fase 2 y 3 tienen 100 módulos solo de atención, 200 tensores F32, rango 12, con la máscara forward de Soft-TAP y RoPE parcial plegada de forma bit-exacta en lora_B.weight, EMA activo y adaptadores de entrenamiento excluidos. El entrenamiento usa captions en los que se etiquetaron explícitamente los artefactos de SD 1.5 (piel cerosa, flores) para que no se asocien al trigger, y se aplica el prefijo exacto "AnimateDiff, " en la inferencia.

## Capacidades

- Transferencia de movimiento en generación imagen-a-vídeo: aplica patrones de movimiento y físicas de cámara inspirados en AnimateDiff sobre MiniMax H3.
- Preservación del realismo fotográfico del modelo base: textura de piel, iluminación y sensación de cámara.
- Integración en ComfyUI mediante el nodepack ComfyUI-MiniMaxH3-Experiment.
- Carga segura sobre pesos cuantizados INT8 ConvRot y NVFP4 mediante el nodo H3 Bypass LoRA Loader.
- Encadenamiento con LoRA de velocidad/turbo sin re-cuantización.
- Reproducción completa del entrenamiento: checkpoints intermedios, checksums y registro de progresión.
- Vídeos silenciosos (zero-audio) de 672×864 en los ejemplos publicados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (no disponible).

## Casos de uso

- Efectos de morphing y transiciones surrealistas en postproducción: el LoRA inyecta el movimiento onírico de AnimateDiff sobre tomas fotorrealistas generadas con MiniMax H3, manteniendo la coherencia de piel y luz en 672×864.
- Transferencia de cámara entre clips: aplicar movimientos de cámara (órbita, dolly, paneo) de un vídeo de referencia a una imagen fija generada, usando el LoRA como capa de motion transfer en ComfyUI.
- Prototipado de pipelines de vídeo generativo en ComfyUI: el nodepack y el cargador especializado permiten experimentar con LoRA de rango 12 sin perder señal en modelos cuantizados INT8/NVFP4.
- Investigación reproducible en ajuste fino de modelos de vídeo: los 17 checkpoints intermedios permiten analizar la evolución del aprendizaje fase a fase y validar técnicas como Soft-TAP o Frozen Appearance Absorber.
- Producción de contenido para redes sociales a 768p: los vídeos de ejemplo (Ocean Surfer, Courtyard Cellist) muestran clips verticales 672×864 aptos para formatos de móvil, con prompt de cámara y luz natural.
- Auditoría y verificación de artefactos: los checksums SHA-256 de los 17 ficheros permiten integrar el LoRA en pipelines con control de integridad en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de los LoRA: 90,3 MiB por checkpoint (fase 2 y 3) y 175,5 MiB (fase 1, solo entrenamiento).
- El modelo base MiniMax H3 no se cuantifica en la ficha; la VRAM total depende de la configuración del modelo base, no disponible.
- Se mencionan pesos base cuantizados en INT8 ConvRot y NVFP4, lo que indica despliegue en GPUs con soporte de cuantización de bajo bit.
- GPU concretas recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: ComfyUI con el nodepack ComfyUI-MiniMaxH3-Experiment (instalable vía ComfyUI Manager / Registry como comfyui-minimaxh3-experiments); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| MiniMax-H3-AnimateDiff-V2-Source (este) | LoRA I2V sobre MiniMax H3 | 200 tensores F32, r=12 (90,3 MiB) | no disponible | MIT | Kit de reproducción con 17 checkpoints |
| MiniMaxAI/MiniMax-H3 | Modelo base difusión I2V | no disponible | no disponible | no disponible en la ficha | Dependencia del LoRA |
| H3_AnimateDiff_V2_768 (repo hermano kentskooking/MiniMax-H3-AnimateDiff-LoRAs) | LoRA listo para usar | idéntico al paso 1000 de fase 3 | no disponible | MIT | Mismo fichero byte a byte (SHA-256 b78a360e…) |
| AnimateDiff sobre SD 1.5 | Modelo de movimiento SD 1.5 | no disponible | no disponible | no disponible | Fuente de la estética de movimiento; el LoRA busca evitar su piel cerosa |

## Limitaciones y advertencias

- Es un archivo de entrenamiento, no un modelo autónomo: requiere MiniMax H3 como base y el nodepack de ComfyUI para funcionar.
- El checkpoint de fase 1 (absorber) está marcado explícitamente como solo entrenamiento y no debe usarse en inferencia.
- Usar el LoraLoaderModelOnly estándar de ComfyUI sobre pesos INT8 ConvRot o NVFP4 pierde entre el 41 % y el 82 % de la señal del LoRA; es obligatorio usar H3ExperimentsBypassLoRA.
- El trigger exacto es "AnimateDiff, " (con mayúsculas y coma+espacio); omitirlo o variarlo degrada el efecto.
- Los vídeos de ejemplo son silenciosos (zero-audio); no se documenta generación de audio.
- Riesgo de alucinación y sesgos: no documentados en la ficha; se advierte que los captions de entrenamiento excluyeron artefactos florales de SD 1.5, por lo que el modelo puede no reproducir bien ese tipo de contenido.
- Idiomas soportados no documentados; los prompts de ejemplo están en inglés.
- Licencia MIT en el repositorio del LoRA, pero la licencia del modelo base MiniMax H3 no aparece en la ficha y debe verificarse antes de uso comercial.
- Resoluciones de entrenamiento limitadas a 512p (448×576) y 768p (672×864); no se documenta soporte para otras resoluciones o duraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-V2-Source
- LoRA listo para usar: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs/blob/main/H3_AnimateDiff_V2_768.safetensors
- Repositorio hermano de LoRA: https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Nodepack de ComfyUI: https://github.com/Kentskooking/ComfyUI-MiniMaxH3-Experiment
- Instagram del autor: https://instagram.com/kentskooking
- X del autor: https://x.com/kentskooking
- Papers citados en las etiquetas (arXiv 2505.03730, 2403.03206, 2411.14793, 2507.05964, 2501.16714, 2403.14572, 2506.05207, 2402.14780, 2310.08465, 2407.08674, 2312.04433, 2403.15249, 2312.00845, 2305.17493, 2307.01850), referenciables en https://arxiv.org/abs/<id>
