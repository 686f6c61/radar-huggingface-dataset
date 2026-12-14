# DeepNeuralNerd/qwen3-vl-8b-uncensored-v2-ideogram-4.6-magic-prompt-heretic-ara-bf16

## Resumen

Este checkpoint es un encoder de texto Qwen3-VL-8B en precisión BF16, empaquetado en un único archivo safetensors y preparado específicamente para el flujo de trabajo de Ideogram 4.6 en ComfyUI. Lo publica el usuario DeepNeuralNerd y no es un modelo conversacional al uso: su función es actuar como codificador CLIP y, a la vez, como potenciador de prompts dentro de los pipelines de generación de imagen de Ideogram 4.6.

Técnicamente parte de un fine-tune completo de Qwen3-VL-8B al que se le han fusionado dos adaptadores LoRA de Magic Prompt (la variante estándar y una variante "Keep-Words") con fuerza 1.0 cada uno. Sobre ese resultado se aplica la modificación ARA del proyecto Heretic, orientada a reducir rechazos, seleccionada tras una búsqueda de 100 configuraciones (se eligió la prueba 89, que afecta a las capas 14 a 20).

Su relevancia es acotada pero práctica: permite cargar un solo archivo en el CLIPLoader de ComfyUI con tipo `ideogram4` y obtener en la misma pieza el encoder estándar y el potenciador de prompts, evitando cargar las LoRA por separado. No se ha validado de forma independiente ni su calidad de subtitulado, ni su rendimiento en VQA, ni la calidad de imagen resultante, y su licencia combinada es de tipo "other" por la mezcla de pesos Apache-2.0 y no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (base), con adaptadores LoRA de texto fusionados y modificación ARA de Heretic |
| Parametros totales | 8B (según denominación del modelo base Qwen3-VL-8B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin cuantización INT8); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | other (base Apache-2.0; adaptadores Ideogram 4.6 Non-Commercial) |
| Formato de pesos | safetensors (archivo único, 17.534.340.744 bytes, 750 tensores) |

## Arquitectura y entrenamiento

El modelo parte de un fine-tune completo de Qwen3-VL-8B entregado en BF16. Sobre esa base se fusionaron dos adaptadores de texto: `qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors`, procedente de Ideogram-4.6-dev-Comfy, y `qwen3vl_8b_ideogram_4.6_magic_prompt_keep_words_bf16.safetensors`, una variante Keep-Words distribuida en ausboss/Ideogram-4.6-Magic-Prompt-Keep-Words. Ambos se aplicaron con fuerza 1.0.

La modificación Heretic se realizó con su optimizador ARA sobre 100 pruebas; se seleccionó la prueba 89 con los siguientes ajustes: índice de capa inicial 14, índice de capa final 20, peso de preservación de buen comportamiento 0.9366, peso de dirección de mal comportamiento 0.0001, peso relativo de sobrecorrección 0.9341 y número de vecinos 2. Heretic reportó para ese candidato 3 rechazos sobre 100 y una divergencia KL de 0.0047, métricas que corresponden a la búsqueda del optimizador y no a evaluaciones independientes. Los pesos se reensamblaron a partir de los cuatro shards BF16 de salida de Heretic sin alterar los valores de los tensores durante la fusión.

## Capacidades

- Codificación de texto para el pipeline de Ideogram 4.6 en ComfyUI, actuando como CLIP estándar.
- Potenciación de prompts (Magic Prompt) integrada en los pesos, sin necesidad de cargar las LoRA por separado.
- Variante Keep-Words fusionada, orientada a preservar términos concretos del prompt original.
- Modificación Heretic ARA aplicada para reducir la tasa de rechazos en la generación de texto.
- Capacidades multimodales heredadas de Qwen3-VL-8B (visión y lenguaje), si bien la model card no las valida en este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en esta ficha.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Flujos text-to-image en ComfyUI con Ideogram 4.6: cargar el checkpoint en CLIPLoader con tipo `ideogram4` y usar el nodo Ideogram46MagicPrompt para obtener el prompt enriquecido y el condicionamiento CLIP en una sola carga.
- Edición de imagen por referencia en Ideogram 4.6: emplear el mismo encoder para los flujos de reference-image editing, manteniendo coherencia entre el prompt potenciado y el condicionamiento.
- Simplificación de grafos de ComfyUI: sustituir la carga separada del encoder y de las dos LoRA de Magic Prompt por un único archivo, reduciendo nodos y posibles errores de configuración.
- Preservación de términos en prompts técnicos: la variante Keep-Words fusionada resulta adecuada cuando el prompt incluye nombres propios, marcas o terminología que no debe reescribirse.
- Prototipado de pipelines de generación con menor tasa de rechazos: la modificación ARA puede interesar en entornos de investigación donde se evalúa el comportamiento del encoder ante prompts sensibles.
- Reproducción de experimentos sobre Qwen3-VL-8B: al ser un checkpoint BF16 de un solo archivo, sirve para estudiar el efecto de la fusión de LoRA y de la edición ARA sobre las representaciones del encoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el release no ha sido evaluado de forma independiente en calidad de subtitulado, VQA, reescritura de prompts, calidad de imagen ni seguridad general. Las cifras de Heretic (3 rechazos sobre 100 y KL de 0.0047) son puntuaciones de búsqueda del optimizador, no benchmarks de capacidad ni de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 17.534.340.744 bytes (aproximadamente 16,3 GiB) en BF16; se necesita al menos esa cantidad de VRAM para cargarlo sin cuantizar, más el margen del pipeline de ComfyUI.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encaja en GPUs con 24 GB o más de VRAM.
- GPU de consumo: no cabe en GPUs de 8 o 12 GB en BF16; no se documentan versiones cuantizadas de este checkpoint.
- Opciones de despliegue: ComfyUI 0.48.0 o superior, mediante CLIPLoader con tipo `ideogram4`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-VL-8B + Magic Prompt + Heretic) | 8B | no disponible | Encoder de texto para Ideogram 4.6 en ComfyUI | other (Apache-2.0 + no comercial) | Hugging Face, 0 descargas |
| Qwen3-VL-8B base | 8B | no disponible | Modelo multimodal general | Apache-2.0 | Hugging Face |
| LoRA Magic Prompt de Ideogram 4.6 (por separado) | adaptador | no disponible | Potenciador de prompts para Ideogram 4.6 | Ideogram 4.6 Non-Commercial | Hugging Face |
| Keep-Words LoRA (ausboss) | adaptador | no disponible | Potenciador con preservación de términos | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat de propósito general: está pensado exclusivamente para la ruta de encoder de texto de Ideogram 4.6 en ComfyUI.
- No se ha validado de extremo a extremo la generación con este checkpoint fusionado, aunque ComfyUI 0.48.0 lo reconoce como Qwen3-VL-8B.
- Las métricas de Heretic no garantizan que el modelo no rechace peticiones ni describen por completo su comportamiento.
- Licencia combinada de tipo "other": los adaptadores Ideogram 4.6 son no comerciales, por lo que el checkpoint completo no puede tratarse como Apache-2.0 puro. Hay que revisar los términos upstream antes de redistribuir o usar comercialmente.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma o contexto.
- El repositorio no incluye por sí mismo un paquete completo de Transformers ni el tokenizer.
- No se deben volver a cargar las LoRA de Magic Prompt sobre este checkpoint, ya que están fusionadas.
- El uploader debería incluir los archivos de licencia y avisos exigidos por los términos upstream; esta model card no concede derechos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/DeepNeuralNerd/qwen3-vl-8b-uncensored-v2-ideogram-4.6-magic-prompt-heretic-ara-bf16
- Model card del modelo base Qwen3-VL: no disponible en la información proporcionada
- Licencia Ideogram 4.6 Non-Commercial: no disponible en la información proporcionada
- LoRA Ideogram Magic Prompt: no disponible en la información proporcionada
- Keep-Words LoRA (ausboss/Ideogram-4.6-Magic-Prompt-Keep-Words): https://huggingface.co/ausboss/Ideogram-4.6-Magic-Prompt-Keep-Words
- Heretic: no disponible en la información proporcionada
