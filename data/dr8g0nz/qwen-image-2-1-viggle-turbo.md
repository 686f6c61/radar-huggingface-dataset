# Dr8g0nZ/Qwen-Image-2.1-viggle-turbo

## Resumen

Qwen-Image-2.1-viggle-turbo es un adaptador LoRA de destilación («turbo») desarrollado por Viggle sobre el modelo base Qwen/Qwen-Image-2.1, un modelo de difusión texto-a-imagen con capacidad de edición por instrucciones. Su función es reducir el coste de inferencia: genera imágenes con 6 pasos de muestreo en lugar de los 40 del modelo base y sin classifier-free guidance (CFG), lo que se traduce en una aceleración aproximada de 5× de extremo a extremo. La versión actual es la v0.3 (2026-09-29).

El adaptador se publica como LoRA de rango 256 en bf16 (1,3 GB) que se carga en tiempo de ejecución sobre el transformer del modelo base, junto con variantes de rango 128, formatos fusionados (int8, fp8 e4m3fn y GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M) y flujos de trabajo para ComfyUI. Incluye además un modo de 9 pasos que aplica 7 pasos con el turbo y desactiva el LoRA para que el modelo base complete los 2 últimos, a cambio de un coste de 1,4–1,5× respecto a los 6 pasos.

Es relevante porque permite desplegar un modelo de generación y edición de imágenes de alta calidad con una reducción drástica de pasos y de VRAM efectiva (gracias a las variantes cuantizadas), manteniendo una calidad muy cercana al base en la mayoría de prompts, con brechas claras en texto pequeño y denso y en ediciones complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) con adaptador LoRA de destilación; pipeline text-to-image / image-to-image / image-editing |
| Parametros totales | No disponible (adaptador LoRA: rango 256, 1,3 GB en bf16; rango 128, 0,7 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; el modelo base admite 1–3 imágenes de referencia en edición) |
| Tipos de cuantizacion | bf16 (LoRA), int8_convrot, fp8_e4m3fn, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (licencia «other», enlace LICENSE en el repo) |
| Formato de pesos | safetensors (LoRA y transformer fusionado), GGUF, peft (carpeta peft_v0.3) |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Libreria | diffusers (requiere instalación desde git; QwenImage21Pipeline no está en release) |
| Tamano del repositorio | 104,9 GB |
| Pasos de inferencia | 6 pasos (por defecto) o 9 pasos (modo turbo + cola base) |
| CFG | Desactivado (true_cfg_scale = 1.0) |
| Scheduler | FlowMatchEulerDiscreteScheduler con shift_terminal: null |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de destilación few-step sobre el transformer de difusión de Qwen-Image-2.1. La destilación reduce el número de pasos de muestreo de 40 a 6 y elimina la necesidad de classifier-free guidance, mediante un LoRA de rango 256 (o 128 en la variante reducida) que se carga sobre el transformer base. El scheduler empleado es FlowMatchEulerDiscreteScheduler con una configuración específica (shift_terminal: null) y una secuencia de sigmas fija para 6 pasos: [1.0, 0.9375, 0.875, 0.75, 0.5, 0.25].

La v0.3 introduce un modo de 9 pasos en el que se ejecutan 7 pasos con el LoRA activo y, a continuación, se desactiva el LoRA para que el modelo base complete los 2 últimos pasos; además, se fuerza la reextracción del caché K/V de texto y referencias en el primer paso del modelo base, ya que el caché previo proviene del turbo. No se dispone de información sobre el número de tokens, la composición del dataset de destilación ni sobre si se emplearon técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones como 1024×1024.
- Edición de imágenes por instrucciones con 1–3 imágenes de referencia (orden de la lista fija las etiquetas de imagen).
- Modo few-step de 6 pasos sin CFG, con aceleración aproximada de 5× frente al modelo base de 40 pasos.
- Modo de 9 pasos (7 turbo + 2 base) para mayor detalle fino y mejor precisión en texto pequeño, con coste de 1,4–1,5× respecto a 6 pasos.
- Soporte de cuantización int8, fp8 y GGUF para despliegue en ComfyUI y entornos con VRAM limitada.
- Integración con diffusers (QwenImage21Pipeline) y con nodos personalizados de ComfyUI incluidos en el repositorio.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni otras modalidades (audio, vídeo).

## Casos de uso

- Generación de imágenes en producción con latencia reducida: el modelo produce imágenes en 6 pasos sin CFG, lo que permite servir peticiones texto-a-imagen con una aceleración aproximada de 5× respecto al modelo base de 40 pasos, adecuado para APIs de generación de contenido.
- Edición de imágenes por instrucciones en flujos creativos: admite 1–3 imágenes de referencia y permite tareas como cambiar el fondo manteniendo el sujeto, con el orden de las imágenes fijando las etiquetas de referencia.
- Despliegue en ComfyUI: el repositorio incluye nodos personalizados, flujos de trabajo de texto-a-imagen y edición, y ejemplos de entrada, además de variantes GGUF e int8/fp8 fusionadas para entornos con VRAM limitada.
- Prototipado rápido de pipelines de difusión: al ser un LoRA cargable en tiempo de ejecución sobre Qwen-Image-2.1, permite alternar entre turbo y base sin descargar pesos adicionales del transformer.
- Generación de imágenes con texto pequeño cuando la precisión importa: el modo de 9 pasos (7 turbo + 2 base) mejora la precisión en texto pequeño y el detalle fino respecto a los 6 pasos, a cambio de un coste de 1,4–1,5×.
- Evaluación comparativa de calidad: el Space de demostración incluye una pestaña de comparación entre el modelo turbo y el base, útil para validar prompts propios antes de integrar el adaptador en producción.
- Investigación en destilación few-step: el repositorio publica versiones v0.2, v0.2.1 y v0.3 con distintas compensaciones (granulado, suavidad, diversidad), lo que permite estudiar el equilibrio entre pasos y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones cualitativas: aceleración aproximada de 5× frente al modelo base de 40 pasos, calidad muy competitiva en la mayoría de prompts, y brechas claras en texto pequeño y denso y en ediciones complejas. El modo de 9 pasos tarda aproximadamente 1,4–1,5× respecto a 6 pasos y sigue siendo unas 3,5× más rápido que el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 104,9 GB e incluye múltiples variantes; el LoRA en sí ocupa 1,3 GB (r256) o 0,7 GB (r128) y se carga sobre el transformer del modelo base.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible; las variantes GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) e int8/fp8 están pensadas para reducir requisitos, pero no se especifican cifras de VRAM.
- Opciones de despliegue: diffusers (instalación desde git, con QwenImage21Pipeline y peft), ComfyUI (nodos personalizados y flujos incluidos), formatos GGUF para entornos compatibles.
- Latencia y throughput: no disponible; solo se indica la aceleración relativa (≈5× frente al base de 40 pasos; ≈3,5× en modo de 9 pasos).

## Comparativa con modelos similares

| Modelo | Pasos | CFG | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-viggle-turbo v0.3 | 6 (o 9 en modo turbo+base) | No | qwen-research | Hugging Face (Dr8g0nZ), Space de Viggle |
| Qwen/Qwen-Image-2.1 (base) | 40 | Sí | qwen-research | Hugging Face |
| Qwen-Image-2.1-viggle-turbo v0.2.1 | 6 | No | qwen-research | Incluido en el mismo repositorio |
| Qwen-Image-2.1-viggle-turbo v0.2 | 6 | No | qwen-research | Incluido en el mismo repositorio |

No se dispone de información sobre otros modelos comparables de la misma categoría (destilaciones few-step de modelos de difusión) en la información proporcionada.

## Limitaciones y advertencias

- Brechas de calidad frente al modelo base en texto pequeño y denso y en ediciones complejas.
- La v0.3 no es una mejora estricta respecto a v0.2.1: reduce el granulado y limpia superficies, pero suaviza ligeramente la textura fina; la v0.2.1 sigue disponible en el repositorio para quien prefiera un aspecto más nítido.
- El autor considera que 6 pasos está cerca de su capacidad: cada mejora en 6 pasos implica una contrapartida (más nitidez con más granulado, menos granulado con aspecto más suave); para más calidad hay que recurrir al modo de 9 pasos.
- El modo de 9 pasos solo funciona en diffusers y en el Space de demostración, no en los flujos de ComfyUI.
- Requiere una instalación de diffusers desde un commit concreto de git, ya que QwenImage21Pipeline no está en una release publicada; también requiere peft.
- Licencia qwen-research: es una licencia de investigación, por lo que el uso comercial puede estar restringido; debe revisarse el archivo LICENSE del repositorio.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la model card.
- Idiomas soportados: no disponible; no se documenta el comportamiento multilingüe de los prompts.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dr8g0nZ/Qwen-Image-2.1-viggle-turbo
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio original de Viggle: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
- Space de demostración: https://huggingface.co/spaces/Viggle/Qwen-Image-2.1-viggle-turbo
- Vídeo promocional: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo/resolve/main/assets/viggle_turbo_promo.mp4
- diffusers (commit fijado): https://github.com/huggingface/diffusers/commit/80c7ed262aeffbeb43ef13ae04baeb9b84515a69
