# larsboschrng/CUE_text_context_models

## Resumen

CUE_text_context_models es un repositorio de artefactos de investigación publicado por el usuario larsboschrng en Hugging Face, no un modelo único. Forma parte del proyecto CUE, un sistema de planificación de trayectorias para conducción autónoma que combina un modelo visión-lenguaje (VLM), un modelo de vídeo generativo y cabezas de planificación. El repositorio reúne adaptadores LoRA, modelos fusionados y pesos de planificadores derivados de la familia Qwen3.5 (0.8B, 2B y 4B).

La idea central es que un VLM describa en texto la escena a partir de fotogramas pasados de la cámara frontal; esa descripción se inyecta como condicionamiento textual en un modelo de vídeo, y una cabeza planificadora lee las características del vídeo para predecir la trayectoria del vehículo. El repositorio ocupa aproximadamente 90 GB e incluye tres tipos de artefactos: adaptadores LoRA del VLM generador de descripciones, LoRA de condicionamiento textual para el modelo de vídeo Wan y pesos de cabezas planificadoras de 35 ejecuciones.

Es relevante porque documenta un pipeline completo de integración texto-vídeo-planificación en conducción autónoma, con variantes de entrenamiento supervisado (SFT) y por refuerzo (GRPO), aunque no se trata de un modelo listo para uso general fuera del ecosistema de código `cue` y `tide`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos VLM Qwen3.5-0.8B/2B/4B; LoRA de condicionamiento textual sobre el modelo de vídeo Wan; cabezas planificadoras (heads.pt) |
| Parametros totales | No disponible (depende del artefacto; los modelos fusionados SFT sobre Qwen3.5-4B ocupan 8,46 GiB cada uno) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; los modelos fusionados se cargan en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors; heads.pt (PyTorch) para planificadores; adapter.safetensors + lora_config.json para el LoRA de Wan |

## Arquitectura y entrenamiento

El repositorio agrupa tres componentes diferenciados. Primero, adaptadores LoRA del VLM que redacta descripciones, con r = 16 y alpha = 32, aplicados a las proyecciones `q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z` y `out_proj`. Existen variantes supervisadas (`sft_*`) y variantes de aprendizaje por refuerzo (`grpo_*`, `wan*`, `wanrw_*`) con distintos esquemas de recompensa y semillas; algunas de estas últimas se entrenaron sobre los modelos fusionados `sft_true` o `sft_true_long`. Segundo, nueve modelos fusionados (`prompter_merged_sft/<run>`) que integran el adaptador en Qwen3.5-4B y son cargables directamente con `from_pretrained`. Tercero, LoRA de condicionamiento textual para el modelo de vídeo Wan, con r = 32 y alpha = 32 sobre la atención cruzada (`attn2.to_q/k/v/out`), y cabezas planificadoras (`ip` y `lora`) de 35 ejecuciones con sus ficheros de configuración (`run_config.json`, `cue_args.json`, `state.json`).

El entrenamiento se realizó en el marco de los paquetes Python `cue` y `tide`, no incluidos en el repositorio. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni detalles de RLHF/DPO. Se menciona el uso de GRPO para las variantes de refuerzo y la existencia de scripts como `scripts/gen_prompts.py` para generar descripciones sobre un split de NAVSIM. El VLM se invoca con la plantilla de chat de Qwen3.5 con `enable_thinking=False`.

## Capacidades

- Generación de descripciones textuales de escenas de conducción a partir de fotogramas de cámara frontal (VLM multimodal imagen-texto).
- Condicionamiento textual de un modelo de vídeo generativo (Wan) mediante LoRA en atención cruzada.
- Predicción de trayectoria del vehículo (ego trajectory) mediante cabezas planificadoras que leen características del modelo de vídeo.
- Variantes de entrenamiento supervisado (SFT) y por refuerzo (GRPO) con distintos esquemas de recompensa.
- Soporte de carga mediante PEFT (`PeftModel.from_pretrained`) y `AutoModelForImageTextToText` de transformers 5.x.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación en planificación de trayectorias para conducción autónoma: el pipeline completo (VLM → descripción → modelo de vídeo → cabeza planificadora) permite evaluar cómo el contexto textual mejora la predicción de trayectoria en el benchmark NAVSIM.
- Experimentación con condicionamiento textual de modelos de vídeo: los LoRA de `wan_text_lora/<run>` permiten inyectar descripciones de escena en la atención cruzada de Wan sin reentrenar el modelo base.
- Comparación de estrategias de entrenamiento: las variantes SFT frente a GRPO con distintos esquemas de recompensa y semillas permiten estudiar el efecto del refuerzo en la calidad de las descripciones generadas.
- Reproducción de experimentos: los ficheros `run_config.json`, `cue_args.json`, `state.json` y `manifest.json` (con tamaños y sha256) facilitan la reproducibilidad de las 35 ejecuciones de planificadores.
- Evaluación de VLM de distintos tamaños: los adaptadores sobre Qwen3.5-0.8B, 2B y 4B permiten estudiar el compromiso entre tamaño del modelo y calidad de las descripciones.
- Integración en pipelines de investigación con `cue` y `tide`: los scripts `scripts/gen_prompts.py` y `scripts/plan_infer_ip2.py` permiten generar descripciones y ejecutar inferencia de planificación sobre splits de NAVSIM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los modelos fusionados SFT sobre Qwen3.5-4B ocupan 8,46 GiB cada uno en disco y se cargan en bfloat16, lo que implica un requisito de VRAM del orden de 8-10 GB solo para el VLM.
- El repositorio completo ocupa aproximadamente 90 GB, por lo que se recomienda almacenamiento suficiente para descargar todos los artefactos.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentación.
- Cabida en GPU de consumo: no disponible. Un modelo de 4B en bfloat16 podría caber en GPUs de consumo con 12-16 GB de VRAM, pero no se confirma en la información proporcionada.
- Opciones de despliegue: carga mediante `transformers` 5.20.2, `peft` 0.19.1 y `torch` 2.7.1; el modelo de vídeo y los planificadores requieren el entorno de `environment/requirements_planners.txt` y el modelo base de `larsboschrng/TIDE_wan_pretrain`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de rendimiento ni modelos comparables en la información disponible. Como referencia estructural, los adaptadores se construyen sobre la familia Qwen3.5 (0.8B, 2B, 4B), pero no se ofrecen métricas comparativas.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere los paquetes Python `cue` y `tide` (no incluidos) y el modelo de vídeo de `larsboschrng/TIDE_wan_pretrain` para los planificadores.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- La longitud de contexto no está documentada.
- El VLM se invoca con `enable_thinking=False`; no se documenta el comportamiento con modo de razonamiento activado.
- Algunos adaptadores tienen como base Qwen3.5-2B o 0.8B, y la model card advierte de que hay que verificar que el identificador del Hub exista bajo ese nombre, ya que las copias locales usadas en el entrenamiento tenían nombres distintos.
- Riesgo de alucinación en las descripciones generadas por el VLM: no se documentan métricas de fidelidad de las descripciones.
- El repositorio está orientado a investigación en conducción autónoma (NAVSIM) y no se documenta su validez fuera de ese dominio.
- Las fechas de creación y actualización (2026) y el número de descargas y likes (0) indican que es un repositorio reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsboschrng/CUE_text_context_models
- Modelo de vídeo relacionado: https://huggingface.co/larsboschrng/TIDE_wan_pretrain
- Cabezas planificadoras relacionadas: https://huggingface.co/larsboschrng/TIDE_planner_heads
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
