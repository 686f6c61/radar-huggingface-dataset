# DiffSynth-Studio/MiniMax-H3-TrainingAdapter

## Resumen

MiniMax-H3-TrainingAdapter es un adaptador LoRA de entrenamiento (no un modelo de inferencia) publicado por DiffSynth-Studio para el modelo generativo MiniMax-H3, un DiT (Diffusion Transformer) destilado con CFG (Classifier-Free Guidance). Su funcion es estabilizar el ajuste fino con LoRA sobre un modelo base cuya destilacion CFG hace que el entrenamiento directo de nuevas LoRAs degrade el comportamiento "free-CFG" aprendido.

El adaptador se inyecta temporalmente en el DiT durante el entrenamiento para acercar el modelo destilado a su comportamiento previo a la destilacion, ofreciendo un paisaje de optimizacion mas favorable. Una vez entrenada la nueva LoRA, el adaptador se descarta y solo se conserva la LoRA resultante para inferencia. La idea se inspira en el Differential LoRA Training de DiffSynth-Studio y en el concepto de training adapter de ai-toolkit.

El repositorio, con 310.116.352 parametros en pesos safetensors y 2,5 GB, incluye variantes para dos modos del modelo base (FL2VA y Ref2VA) y versiones adaptadas al layout de ComfyUI. Es relevante para quienes quieran hacer fine-tuning de MiniMax-H3 sin destruir su comportamiento destilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre DiT (Diffusion Transformer) de MiniMax-H3; pesos en tensores qkv_proj, out_proj, fc1, fc2 |
| Parametros totales | 310.116.352 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, model_for_comfy_dit.safetensors, model_ref2va.safetensors, model_ref2va_for_comfy_dit.safetensors) |

## Arquitectura y entrenamiento

El adaptador se disena para inyectarse en las capas de atencion y feed-forward del DiT de MiniMax-H3 (`qkv_proj`, `out_proj`, `fc1`, `fc2`). El modelo base MiniMax-H3 es un DiT destilado con CFG, lo que reduce coste de inferencia pero hace que el fine-tuning directo con LoRA sea inestable o degrade el comportamiento destilado. El adaptador actua como un "preset LoRA" que aproxima el DiT destilado a su estado previo a la destilacion durante el entrenamiento, y luego se descarta.

No se dispone de datos sobre el dataset de entrenamiento del adaptador, el numero de tokens, ni si hubo tecnicas de alineacion (RLHF/DPO). La documentacion indica que las variantes `*_for_comfy_dit` solo difieren de sus equivalentes en el orden de filas de los tensores `lora_B` de `qkv_proj` (layout `[head][role][dim]` oficial frente a `[role][head][dim]` de ComfyUI); el resto de tensores es identico byte a byte.

## Capacidades

- No es un modelo generativo autonomo: es un adaptador de entrenamiento para fine-tuning con LoRA de MiniMax-H3.
- Permite entrenar LoRAs sobre el DiT de MiniMax-H3 (modos FL2VA y Ref2VA) manteniendo el comportamiento destilado CFG.
- Compatible con el flujo de Differential LoRA Training de DiffSynth-Studio mediante `--preset_lora_path` y `--preset_lora_model dit`.
- Soporte para el layout oficial del DiT y para el layout de ComfyUI.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingue: su funcion es exclusivamente de entrenamiento.
- No se documentan modos especiales como thinking, vision o audio en el adaptador.

## Casos de uso

- Fine-tuning de MiniMax-H3 FL2VA: cargar el adaptador como preset LoRA y entrenar una LoRA sobre imagenes/video con audio de entrada, evitando degradar el comportamiento destilado CFG del modelo base.
- Fine-tuning de MiniMax-H3 Ref2VA: usar la variante `model_ref2va.safetensors` para entrenar LoRAs con referencias adicionales, adecuado para tareas de generacion condicionada por referencias.
- Integracion con ComfyUI: emplear las variantes `*_for_comfy_dit.safetensors` cuando el DiT tenga el layout de ComfyUI, garantizando compatibilidad de los tensores `lora_B`.
- Pipelines de personalizacion de estilos: entrenar LoRAs de estilo o dominio sobre MiniMax-H3 sin perder la eficiencia de inferencia del modelo destilado.
- Investigacion en Differential LoRA Training: usar el adaptador como referencia para reproducir el enfoque de preset adapter en otros modelos destilados CFG.
- Flujos de entrenamiento multi-GPU: los scripts de ejemplo usan `accelerate launch` con 8 procesos para Ref2VA, util para entornos con varias GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; es un adaptador de entrenamiento. El entrenamiento requiere cargar el DiT de MiniMax-H3 ademas del adaptador y los datos.
- GPU recomendadas: no disponible en la informacion proporcionada. Los ejemplos usan `accelerate launch` y, para Ref2VA, `--num_processes 8`, lo que sugiere entrenamiento multi-GPU.
- Cabe en consumer GPU: no disponible; depende del DiT base y del tamaño de lote (no se indica).
- Opciones de despliegue: DiffSynth-Studio (`train.py` con `--preset_lora_path`); el adaptador no esta pensado para inferencia con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-TrainingAdapter | Adaptador LoRA de entrenamiento | 310.116.352 | no disponible | no disponible | Hugging Face / ModelScope |
| Differential LoRA Training (DiffSynth-Studio) | Funcionalidad de entrenamiento | no disponible | no disponible | no disponible | GitHub / docs |
| ai-toolkit training adapter | Concepto de training adapter | no disponible | no disponible | no disponible | GitHub |

No se dispone de alternativas comparables con especificaciones detalladas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio del autor.
- Es un adaptador de entrenamiento, no un modelo de inferencia; no debe usarse para generar contenido por si mismo.
- Debe descartarse tras entrenar la LoRA: conservarlo en inferencia no es el flujo previsto y puede afectar al resultado.
- La variante de layout (`*_for_comfy_dit` frente a la oficial) debe coincidir con el DiT usado; un desajuste en el orden de filas de `lora_B` de `qkv_proj` rompe la carga.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del adaptador; hereda las del modelo base MiniMax-H3, no disponibles aqui.
- No se especifican requisitos de VRAM ni configuraciones de hardware probadas; el exito del entrenamiento depende del DiT base y de los parametros (rank 32/64, resolucion 399360 pixeles, 124 frames) usados en los ejemplos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/MiniMax-H3-TrainingAdapter
- Modelo base MiniMax-H3: https://www.modelscope.cn/models/MiniMax/MiniMax-H3
- DiffSynth-Studio (GitHub): https://github.com/modelscope/DiffSynth-Studio
- Documentacion Differential LoRA Training: https://diffsynth-studio-doc.readthedocs.io/en/latest/Training/Differential_LoRA.html#using-differential-lora-training-in-the-training-framework
- ai-toolkit (GitHub): https://github.com/ostris/ai-toolkit
