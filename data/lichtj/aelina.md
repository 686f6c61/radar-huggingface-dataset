# lichtj/Aelina

## Resumen

Aelina es un adaptador LoRA de generación de imagen a texto (text-to-image) publicado por el usuario lichtj en Hugging Face. Se trata de una LoRA de tipo diffusion, entrenada sobre el modelo base Krea-2-Raw de krea, y distribuida con la librería diffusers bajo la plantilla estándar de LoRA de difusión. El propio autor la describe como "una persona creada mediante manipulación fotográfica como referencia artística", es decir, una LoRA de personaje (character LoRA) destinada a reproducir una identidad visual concreta en una pipeline de difusión.

Su relevancia es muy limitada en el momento de su publicación: cuenta con 0 descargas y 0 me gusta, no incluye tarjeta de modelo detallada, no declara licencia ni idiomas y no documenta parámetros de entrenamiento, pesos de activación o prompt de instancia (el campo `instance_prompt` es `null`). Para desarrolladores e investigadores, esto la convierte en un artefacto experimental o personal más que en una herramienta con garantías de trazabilidad.

La ficha siguiente refleja únicamente los datos disponibles en la información proporcionada; cualquier especificación no documentada se marca como "no disponible".

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (diffusion LoRA) sobre el modelo base krea/Krea-2-Raw |
| Parámetros totales | no disponible (no se indica el rango ni el tamaño del adaptador) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo text-to-image, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (el prompt de texto no está documentado) |
| Licencia | no disponible |
| Formato de pesos | formato de librería diffusers (no se especifica si safetensors; no se detalla) |

## Arquitectura y entrenamiento

Aelina es un adaptador LoRA que se aplica sobre el modelo de difusión krea/Krea-2-Raw. La etiqueta `base_model:adapter:krea/Krea-2-Raw` y la librería `diffusers` confirman que se trata de pesos de adaptación de bajo rango pensados para cargarse junto al modelo base, no de un modelo completo. La plantilla usada es `template:diffusion-lora`, la convención estándar de Hugging Face para publicar LoRA de difusión con ComfyUI y los pipelines de diffusers.

No se proporciona información sobre el dataset de entrenamiento, el número de pasos, la tasa de aprendizaje, la resolución de entrenamiento, la estrategia de captions ni el prompt de instancia (que aparece como `null`). El widget de la tarjeta muestra una única salida de imagen (`ComfyUI_2026-11-29_00011.png`) con el texto de prueba `'-'`, lo que sugiere que el autor no documentó el prompt de invocación ni el trigger word. No consta información sobre regularización, uso de técnicas como DreamBooth, ni sobre la procedencia exacta de las imágenes de referencia, más allá de la descripción "manipulación fotográfica".

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante la aplicación de la LoRA sobre Krea-2-Raw.
- Reproducción de una identidad visual concreta: la descripción del autor indica un personaje fijo creado por manipulación fotográfica.
- Compatibilidad con pipelines de `diffusers` y con ComfyUI (la imagen de ejemplo del widget procede de ComfyUI).
- Carga como adaptador de bajo rango: puede combinarse con el modelo base sin sustituir sus pesos.
- No se documentan capacidades de visión, audio, tool calling, agentes, razonamiento multi-paso ni multilingüismo, al no ser un modelo de lenguaje.
- Etiquetas think: no aplica; no hay evidencia de modo de razonamiento.

## Casos de uso

- Referencia artística para ilustradores: el autor la define como referencia artística de un personaje; un ilustrador puede generar bocetos consistentes de esa identidad para estudiar proporciones, paletas o iluminación antes de pintar la versión final.
- Creación de hojas de personaje para proyectos narrativos: aplicar la LoRA con diferentes prompts de pose, vestuario y entorno permite obtener variaciones coherentes de un mismo personaje para guiones o cómics.
- Integración en flujos de ComfyUI: al estar etiquetada como compatible con ComfyUI, puede añadirse como nodo LoRA en un grafo de generación para experimentar con pesos de aplicación y prompts.
- Pruebas de investigación sobre adaptadores de difusión: servir como caso de estudio de una LoRA de personaje entrenada sobre Krea-2-Raw, útil para comparar comportamiento de adaptadores y uso de tokens de activación.
- Prototipado visual en pipelines de `diffusers`: desarrolladores pueden cargar el adaptador con la API de `diffusers` para validar la carga de LoRAs de terceros sobre el modelo base.
- Generación de moodboards personalizados: combinando la LoRA con prompts estilísticos se pueden producir imágenes de referencia para dirección de arte de un proyecto concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende enteramente del modelo base Krea-2-Raw, cuyos requisitos no aparecen en la información proporcionada.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: no determinable con los datos proporcionados.
- Opciones de despliegue: `diffusers` (confirmado por la librería declarada) y ComfyUI (confirmado por la imagen de ejemplo del widget). Otras opciones como vLLM, llama.cpp, Ollama o TGI no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Aelina (lichtj) | LoRA de difusión sobre Krea-2-Raw | no disponible | no aplica | no disponible | Hugging Face, 0 descargas, 0 me gusta | Adaptador de personaje personal |
| Krea-2-Raw | Modelo de difusión text-to-image | no disponible | no aplica | no disponible | Hugging Face | Modelo base sobre el que se entrena Aelina |
| Otras LoRA de personaje | LoRA de difusión | no disponible | no aplica | variable | Hugging Face | No se dispone de datos concretos de alternativas en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas; los campos no documentados se marcan como no disponibles.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no consta permiso de uso comercial, lo que impide asumir que pueda utilizarse en productos o servicios sin consultar previamente al autor.
- No se documenta el prompt de activación ni el `instance_prompt` (`null`), por lo que reproducir la identidad del personaje puede requerir ingeniería empírica de prompts.
- No se describen los datos de entrenamiento ni la procedencia de las imágenes; esto introduce incertidumbre sobre sesgos de representación y sobre posibles derechos de terceros derivados de la manipulación fotográfica.
- Sin benchmarks ni evaluación de calidad; no hay evidencia objetiva de fidelidad al personaje ni de estabilidad de generación.
- Sin información de cuantización ni de requisitos de hardware; el coste de inferencia depende del modelo base Krea-2-Raw.
- Riesgo de sobreajuste o de generar artefactos propios de una LoRA de personaje entrenada con pocas imágenes, aunque no hay datos que lo confirmen.
- Popularidad nula (0 descargas, 0 me gusta) y actualización única el 2026-12-25: artefacto sin señales de mantenimiento ni de comunidad que lo valide en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lichtj/Aelina
- Archivos y versiones: https://huggingface.co/lichtj/Aelina/tree/main
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Imagen de ejemplo del widget: https://huggingface.co/lichtj/Aelina/blob/main/images/ComfyUI_2026-11-29_00011.png
