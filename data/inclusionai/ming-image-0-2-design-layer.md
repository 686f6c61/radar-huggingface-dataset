# inclusionAI/Ming-Image-0.2-Design-Layer

## Resumen

Ming-Image-0.2-Design-Layer es un modelo de descomposición de imágenes en capas RGBA editables desarrollado por inclusionAI. Se trata de la evolución del modelo Ming-Image-0.1-Design-Layer y añade dos capacidades nuevas: la descomposición para *rigging* de personajes 2D (separación de ilustraciones de personajes en partes corporales y prendas con orden semántico y de oclusión) y la descomposición guiada por cajas delimitadoras (extracción de elementos de primer plano especificados mediante coordenadas `xyxy` normalizadas sin necesidad de reescribir el prompt).

El modelo se basa en una arquitectura DiT (Diffusion Transformer) de aproximadamente 6.000 millones de parámetros y se distribuye bajo licencia MIT. Su tarea principal es la descomposición de imágenes en capas editables, lo que permite flujos de trabajo de diseño gráfico donde cada elemento puede manipularse de forma independiente en herramientas de edición.

Es relevante porque aborda un problema práctico del diseño asistido por IA: convertir una imagen plana en una estructura de capas semánticamente significativa y ordenada por oclusión, algo esencial para animación, edición no destructiva y generación de presentaciones editables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), tag `bailingmm_moe_v2_lite` |
| Parámetros totales | 6B (DiT) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (precisión recomendada: BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-image |
| Tarea | layer-decomposition (RGBA) |
| Resolución de trabajo | 512 o 1024 (preserva relación de aspecto) |
| Pasos de muestreo | 12 |
| CFG scale | 2.0 |
| Tamaño del repo | 65,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de Diffusion Transformer (DiT) con aproximadamente 6.000 millones de parámetros, etiquetada internamente como `bailingmm_moe_v2_lite`. La inferencia se realiza en precisión BF16 y utiliza atención con `flash_attention_2`. El modelo opera sobre un bucket de resolución de trabajo de 512 o 1024 píxeles, preservando la relación de aspecto de la imagen de entrada.

El flujo de inferencia acepta una imagen de entrada (`--input-image`) junto con una especificación de capas mediante `--prompt`, o bien la opción `--num-layers N` para generar una petición por defecto. Cuando se proporciona un prompt, el número de capas declarado en él controla el número de capas de salida. Para la mejora de prompts (prompt enhancement) en descomposición de diseño y de rigging de personajes se pueden usar modelos auxiliares como `Ling-3.2-flash` o `qwen3.8-27B`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Descomposición de imágenes en capas RGBA editables, con orden semántico y de oclusión.
- Descomposición para *rigging* de personajes 2D: separación de ilustraciones en partes corporales y prendas para edición y animación posteriores.
- Descomposición guiada por cajas delimitadoras: extracción de elementos de primer plano mediante coordenadas `xyxy` normalizadas en escala 0–999 sobre 1000×1000, sin reescritura de prompt.
- Generación image-text-to-image como pipeline base.
- Control del número de capas de salida mediante `--num-layers` o mediante el prompt.
- Soporte de mejora de prompts con modelos de lenguaje auxiliares (Ling-3.2-flash, qwen3.8-27B).
- Preservación de la relación de aspecto de la imagen de entrada.
- No se dispone de información sobre tool calling, capacidades de agente, modo thinking, visión general o audio.

## Casos de uso

- Edición no destructiva de carteles y material gráfico: el modelo descompone un póster en capas RGBA independientes (texto, figuras, fondos) que el diseñador puede reordenar o modificar en un editor sin regenerar la imagen completa.
- Rigging de personajes para animación 2D: la descomposición semántica con orden de oclusión permite separar brazos, torso y prendas para articular el personaje en herramientas de animación por huesos o por capas.
- Generación de presentaciones editables: a partir de una imagen de diapositiva, el modelo extrae los elementos en capas que luego se convierten en objetos editables de PPT (skill `image-to-editable-ppt` del repositorio ling-cookbook).
- Extracción de elementos concretos por región: mediante cajas delimitadoras normalizadas se puede aislar un logotipo, un producto o un personaje de una composición sin reescribir el prompt, útil en pipelines de retoque y composición.
- Automatización de flujos de diseño UI: la skill `ling-ui-design` permite descomponer mockups de interfaz en capas para su posterior implementación o ajuste.
- Preparación de assets para motores de juego o web: la salida en RGBA con orden de oclusión facilita la integración directa en pipelines de assets 2D con transparencias.
- Reutilización de material gráfico existente: descomponer imágenes planas de archivo en capas permite adaptar campañas antiguas a nuevos formatos sin rediseño desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM recomendada: una GPU CUDA con 80 GiB de VRAM (configuración validada por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB u otras GPU con 80 GiB de memoria.
- No se indica compatibilidad con GPU de consumo; con 80 GiB de VRAM requeridos, no cabe en RTX 4090 (24 GB) ni en configuraciones consumer habituales sin cuantización, y no se documentan opciones de cuantización.
- Precisión de inferencia: BF16.
- Framework de despliegue recomendado: vLLM-Omni (recetas e instalación enlazadas en la model card).
- Instalación e inferencia mediante el repositorio Ming-Image (`infer.py`).
- Aceleración de atención: `flash_attention_2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Params (DiT) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer | Descomposición en capas editables (rigging + bbox) | 6B | MIT | Hugging Face, ModelScope |
| Ming-Image-0.1-Design-Layer | Descomposición en capas editables | 6B | MIT | Hugging Face, ModelScope |
| Ming-Image-0.2-Design | Generación de diseño visual | 6B | MIT | Hugging Face, ModelScope |
| Ming-Image-0.1-Design | Generación de diseño visual | 6B | MIT | Hugging Face, ModelScope |

La comparativa se limita a la propia familia Ming-Image, ya que la información disponible no incluye modelos de terceros comparables en la tarea de descomposición en capas RGBA.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo.
- Riesgo de alucinación no documentado; al tratarse de un modelo de difusión, pueden aparecer artefactos o capas mal segmentadas en imágenes complejas.
- La descomposición de personajes requiere generar previamente un plan de partes semánticas con el reescritor de prompts de character-rigging del repositorio Ming-Image.
- La descomposición guiada por cajas requiere especificar coordenadas `xyxy` normalizadas en escala 0–999 sobre 1000×1000.
- Requiere una GPU con 80 GiB de VRAM en la configuración validada, lo que limita su despliegue en entornos con hardware consumer.
- No se documentan idiomas soportados ni limitaciones de contexto.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los términos del repositorio y de los modelos auxiliares de mejora de prompts (Ling-3.2-flash, qwen3.8-27B), que pueden tener licencias propias.
- El campo `inference: false` en la model card indica que no está disponible la inferencia directa en el Hub; es necesario usar el repositorio Ming-Image o vLLM-Omni.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ming-Image-0.2-Design-Layer
- Repositorio Ming-Image: https://github.com/inclusionAI/Ming-Image
- Blog: https://mp.weixin.qq.com/s/fOt8GVj06-r3Srjf3-2fTg
- Skill de diseño UI: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/ling-ui-design
- Skill image-to-editable-ppt: https://github.com/inclusionAI/ling-cookbook/tree/main/resources/recommended-skills/image-to-editable-ppt
- Recetas vLLM-Omni: https://github.com/vllm-project/vllm-omni/blob/main/recipes/inclusionAI/Ming-Image.md
- Guía de instalación vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/getting_started/quickstart/
- Prompt de ejemplo bbox: https://github.com/inclusionAI/Ming-Image/blob/main/assets/layer_samples/bbox_prompt.txt
- Documentación de reescritura de prompts para descomposición en capas: https://github.com/inclusionAI/Ming-Image#layer-decomposition-prompt-rewriting
- Documentación de reescritura de prompts para character-rigging: https://github.com/inclusionAI/Ming-Image#character-rigging-prompt-rewriting
