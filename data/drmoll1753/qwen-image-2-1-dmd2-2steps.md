# Drmoll1753/Qwen-Image-2.1-DMD2-2steps

## Resumen

Qwen-Image-2.1-DMD2-2steps es un adaptador LoRA de destilación para el modelo de generación y edición de imágenes Qwen-Image-2.1, desarrollado por el usuario Drmoll1753 (la model card referencia pesos publicados bajo el espacio `linoyts`). Su función es reducir el coste de muestreo del modelo base: convierte una generación de 20 pasos en una pasada de 2 pasos mediante DMD2 (Distribution Matching Distillation), manteniendo la fidelidad de edición y la calidad de texto-a-imagen cerca del profesor de pasos completos.

El adaptador es de rango 32 (alpha 32) y está restringido a los módulos de atención (`to_q`, `to_k`, `to_v`, `to_out.0`), lo que preserva mejor la imagen de entrada en tareas de edición. Se entrenó con 2000 pasos sobre una única H100 con imágenes multi-aspecto de aproximadamente 1 MP. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors para la librería `diffusers`.

Su relevancia actual radica en que habilita pipelines de imagen interactivos y en tiempo real (2 pasos por generación, sin CFG en inferencia) sobre un modelo de edición por instrucciones con soporte de múltiples imágenes de referencia, algo habitualmente inviable con el modelo base a 20 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen-Image-2.1; rango 32, alpha 32, solo atención (`to_q`, `to_k`, `to_v`, `to_out.0`) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 32; el modelo base no reporta cifra en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base se carga en bfloat16 en los ejemplos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement): solo investigación y evaluación, uso no comercial |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors` y `pytorch_lora_weights_v1_5.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen-Image-2.1, un modelo de difusión de flujo (Flow Match) para texto-a-imagen y edición por instrucciones. La destilación emplea DMD2 (Distribution Matching Distillation con correspondencia de distribución on-policy, sin pérdida de regresión ni GAN) y guiado CFG del profesor, de modo que el estudiante integra el guidance en una única pasada condicional por paso. El LoRA es de rango 32 con alpha 32 y adapta únicamente los bloques de atención, lo que, según la model card, mantiene alta la fidelidad de condicionamiento y preserva la imagen de entrada mejor que adaptar también los bloques feed-forward.

El entrenamiento se realizó con imágenes multi-aspecto de aproximadamente 1 MP durante 2000 pasos en una sola H100. La inferencia está fijada a 2 pasos con sigmas `[1.0, 0.5]`, `true_cfg_scale=1.0` y un scheduler `FlowMatchEulerDiscreteScheduler` con `use_dynamic_shifting=False`, `shift=1.0` y `shift_terminal=None`, para que los nodos de sigma se usen tal cual y no se desplacen por resolución. Existe un checkpoint V1.5 (2026-10-30) con mejor adherencia al prompt y fidelidad de edición, que se carga con `weight_name="pytorch_lora_weights_v1_5.safetensors"`.

## Capacidades

- Generación de texto-a-imagen (text-to-image) con 2 pasos de inferencia.
- Edición de imágenes por instrucciones (image-to-image): sketch-to-photo, cambio de peinado, expresión facial, restauración de fotos.
- Composición multi-referencia: acepta una lista de imágenes de condición referidas en el prompt como "Picture 1", "Picture 2", etc.
- Inferencia sin CFG (`true_cfg_scale=1.0`), con una sola pasada condicional por paso.
- Compatibilidad con el pipeline `QwenImage21Pipeline` de `diffusers` (rama de desarrollo, no publicada en PyPI).
- No se documentan capacidades de tool calling, agentes, visión de entrada en texto, audio ni modo de razonamiento.

## Casos de uso

- Edición interactiva en tiempo real: con 2 pasos y sin CFG, el modelo permite aplicar instrucciones de edición (peinado, expresión, restauración) en una interfaz donde la latencia por iteración es crítica, algo que el base a 20 pasos no permite.
- Prototipado rápido de concepto visual: generar variantes de una escena con texto-a-imagen en 2 pasos para explorar direcciones creativas antes de renderizar una versión final de mayor calidad.
- Composición multi-referencia: combinar elementos de varias imágenes ("coloca el gato de Picture 1 en la playa de Picture 2") en una sola pasada de 2 pasos, útil en herramientas de collage o diseño asistido.
- Restauración fotográfica: aplicar el LoRA sobre el pipeline de edición para reparar fotos antiguas o dañadas en 2 pasos, apto para aplicaciones de consumo con hardware limitado.
- Sketch-to-photo en flujos de diseño: convertir bocetos en imágenes fotorrealistas dentro de una herramienta de diseño, aprovechando que la adaptación solo en atención preserva la estructura del boceto.
- Investigación en destilación de modelos de difusión: el checkpoint sirve como referencia reproducible de DMD2 con LoRA de atención sobre un modelo de flujo, para estudiar el equilibrio entre pasos y fidelidad de edición.
- Evaluación comparativa de calidad: comparar el resultado a 2 pasos frente al profesor a 20 pasos con la misma entrada, prompt y semilla, como banco de pruebas para métricas de fidelidad de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una comparación visual cualitativa (2 pasos frente a 20 pasos del base) en `assets/edit_space_examples.png`, pero sin métricas numéricas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco; el requisito real lo marca el modelo base Qwen-Image-2.1, que en los ejemplos se carga en `bfloat16` sobre CUDA.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende del modelo base y de la resolución, aproximadamente 1 MP en entrenamiento).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una única H100.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `diffusers` con `QwenImage21Pipeline` y el scheduler `FlowMatchEulerDiscreteScheduler`; se requiere instalar `diffusers` desde la rama `qwenimage21-lora-training` de GitHub (no está en PyPI). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; la ventaja declarada es pasar de 20 pasos a 2 pasos y eliminar el CFG en inferencia, lo que reduce el coste por generación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de destilación few-step sobre Qwen-Image-2.1 ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: el adaptador es obra derivada de Qwen-Image-2.1 y queda sujeto a la Qwen Research License, solo para investigación y evaluación; el uso comercial requiere una licencia separada de Qwen.
- Dependencia de una rama de desarrollo de `diffusers` (`qwenimage21-lora-training`), no publicada en PyPI; la API puede cambiar.
- El schedule de sigmas `[1.0, 0.5]` es fijo y el LoRA se entrenó con él; usar `use_dynamic_shifting=True` o cambiar el shift altera el resultado.
- Requiere `true_cfg_scale=1.0`; no se debe aplicar CFG adicional en inferencia.
- Al ser una destilación a 2 pasos, la fidelidad puede degradarse frente al profesor de 20 pasos en prompts complejos o ediciones finas; la model card solo ofrece comparación visual, sin métricas.
- Riesgo de alucinación visual y de sesgos heredados del modelo base; no se documentan análisis de sesgo en la información disponible.
- Idiomas soportados no disponibles; no hay garantía documentada de adherencia a prompts en castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, y discrepancia entre el autor del repo (Drmoll1753) y el espacio referenciado en el código de ejemplo (`linoyts`); conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Drmoll1753/Qwen-Image-2.1-DMD2-2steps
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Repositorio diffusers (rama de desarrollo): https://github.com/huggingface/diffusers/tree/qwenimage21-lora-training
