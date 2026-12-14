# linoyts/Qwen-Image-2.1-DMD2-1step

## Resumen

Qwen-Image-2.1-DMD2-1step es un adaptador LoRA de destilación para el modelo base Qwen/Qwen-Image-2.1, publicado por el usuario linoyts en Hugging Face. Su objetivo es reducir drásticamente el coste de inferencia del modelo de generación de imágenes: permite muestrear en un único paso (sigma 1.0) y sin CFG, tanto para text-to-image como para edición de imágenes, frente a los 40 pasos que requiere el modelo base.

El adaptador se ha entrenado con DMD2 (sin término GAN) a partir del modelo base con CFG 4 y solo con prompts. El repositorio incluye dos variantes de pesos: una con crítico de doble timestep y otra que añade un warm start de regresión. El tamaño del repositorio es de 0,1 GB, coherente con un LoRA y no con un modelo completo.

Es relevante ahora porque la destilación a un paso es una de las vías activas para llevar modelos de difusión de gran calidad a escenarios de baja latencia (demos en tiempo real, generación interactiva), y este LoRA está integrado en un Space de tiempo real con kernels AOTI precompilados para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión Qwen/Qwen-Image-2.1 (flow matching, scheduler FlowMatchEulerDiscreteScheduler) |
| Parametros totales | no disponible (repositorio de 0,1 GB; pesos LoRA en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base se ejecuta en bfloat16 en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (LoRA: `qwen21_1step_dual_critic.safetensors` y `qwen21_1step_dual_critic_warmstart.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA que se carga sobre el pipeline `QwenImage21Pipeline` del modelo base Qwen/Qwen-Image-2.1. La destilación se realizó con DMD2 sin término GAN, partiendo del modelo base con CFG 4 y entrenando únicamente con prompts. El muestreo resultante es de un solo paso con sigma 1.0 y sin CFG (`true_cfg_scale=1.0`), y el scheduler debe configurarse con `use_dynamic_shifting=False`, `shift=1.0` y `shift_terminal=None`, ya que el entrenamiento se hizo con un sigma fijo.

Se publican dos variantes. La primera, `qwen21_1step_dual_critic.safetensors`, usa un crítico de doble timestep: el crítico ve cada token de imagen a uno de dos niveles de ruido y se mantiene en fp32 durante 2.000 pasos; es la variante usada en el Space de tiempo real. La segunda, `qwen21_1step_dual_critic_warmstart.safetensors`, aplica la misma receta pero con un warm start de regresión: antes de DMD, el estudiante aprende a reproducir 1.000 imágenes del profesor desde su ruido inicial exacto durante 500 actualizaciones. El propio autor advierte de que el crítico de doble timestep es experimental y que aún no se ha confirmado que mejore los resultados.

## Capacidades

- Generación de texto a imagen (text-to-image) en un único paso de inferencia.
- Edición de imágenes: el pipeline acepta imágenes de entrada mediante el parámetro `image=[PIL images]`.
- Muestreo sin CFG (`true_cfg_scale=1.0`) con sigma fijo 1.0 y `num_inference_steps=1`.
- Compatibilidad con el pipeline de diffusers `QwenImage21Pipeline` y con PEFT.
- Uso de caché KV para imágenes de condición (`use_kv_cache=True`) en el flujo del Space de tiempo real.
- Fusión del LoRA en los pesos (`fuse_lora`) para reutilizar kernels AOTI precompilados del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; el modelo es de generación de imágenes.

## Casos de uso

- Generación interactiva en tiempo real: al muestrear en un solo paso sin CFG, el LoRA reduce el coste de inferencia lo suficiente para alimentar demos de tiempo real como el Space `qwen-image-2-1-realtime-1step`, donde la latencia es crítica.
- Edición de imágenes en aplicaciones de escritorio o web: el pipeline acepta imágenes de condición y permite aplicar ediciones con una sola pasada, adecuado para herramientas donde el usuario espera respuesta inmediata.
- Prototipado rápido de prompts: permite iterar sobre prompts con coste mínimo antes de validar con el modelo base a 40 pasos.
- Despliegue con kernels AOTI: al fusionar el LoRA en los pesos se pueden reutilizar los kernels precompilados de `hugging-apps/qwen-image-2-1-aoti` sin recompilar, lo que simplifica el despliegue en producción.
- Generación masiva por lotes en entornos con GPU limitada: el ahorro de pasos (1 frente a 40) multiplica el throughput por unidad de cómputo, útil para generar grandes volúmenes de imágenes de baja latencia.
- Investigación sobre destilación de modelos de difusión: las dos variantes publicadas (crítico de doble timestep y warm start de regresión) sirven como puntos de comparación reproducibles para estudiar recetas DMD2 a un paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparativa visual (`assets/base_vs_2step_vs_1step.png`) entre el modelo base a 40 pasos, el LoRA de 2 pasos (V1.5) y el LoRA de 1 paso, con la misma semilla por columna y prompts Parti sin CFG, pero sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen/Qwen-Image-2.1, que en los ejemplos se carga en bfloat16 en CUDA.
- GPU recomendadas: no disponible; los ejemplos usan `torch_dtype=torch.bfloat16` y `.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (versión de desarrollo con el commit `da1d3829cf08d4f329b526d89e17cc035c049d8d`), transformers >= 5.17.0 y peft; fusión del LoRA con kernels AOTI precompilados de `hugging-apps/qwen-image-2-1-aoti`; Space de tiempo real con `aoti_load_pipeline`.
- Latencia y throughput estimados: no disponible; la ventaja declarada es el muestreo en 1 paso frente a 40 del modelo base, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos de muestreo | CFG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-DMD2-1step (este) | LoRA de destilación DMD2 | 1 | No | qwen-research | Hugging Face (linoyts) |
| Qwen-Image-2.1-DMD2-2steps (V1.5) | LoRA de destilación DMD2 | 2 | No | no disponible | Hugging Face (linoyts) |
| Qwen/Qwen-Image-2.1 (base) | Modelo de difusión completo | 40 | Sí (CFG 4 en entrenamiento) | qwen-research | Hugging Face (Qwen) |

No se dispone de datos de parámetros, contexto ni benchmarks numéricos para establecer una comparativa cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- El crítico de doble timestep es experimental: el autor indica que aún no ha confirmado que mejore los resultados.
- La licencia es `qwen-research` (etiquetada como "other" en Hugging Face); hay que revisar el enlace de licencia del modelo base antes de cualquier uso comercial.
- El LoRA requiere configuración específica del scheduler (`use_dynamic_shifting=False`, `shift=1.0`, `shift_terminal=None`) y muestreo con `sigmas=[1.0]`; no funciona correctamente con la configuración por defecto.
- Requiere versiones concretas de diffusers (commit de desarrollo), transformers >= 5.17.0 y peft, lo que puede complicar la reproducibilidad en entornos fijados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de vista previa (preview) sin validación comunitaria.
- No se documentan sesgos, tasas de alucinación visual, idiomas soportados ni limitaciones de contexto; al ser un LoRA de generación de imágenes, estos conceptos aplican de forma distinta al modelo base.
- El modelo base Qwen/Qwen-Image-2.1 no está incluido en este repositorio; el LoRA por sí solo no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/linoyts/Qwen-Image-2.1-DMD2-1step
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- LoRA de 2 pasos (V1.5): https://huggingface.co/linoyts/Qwen-Image-2.1-DMD2-2steps
- Space de tiempo real: https://huggingface.co/spaces/linoyts/qwen-image-2-1-realtime-1step
- Kernels AOTI: https://huggingface.co/hugging-apps/qwen-image-2-1-aoti
- Commit de diffusers usado en los ejemplos: https://github.com/huggingface/diffusers@da1d3829cf08d4f329b526d89e17cc035c049d8d
