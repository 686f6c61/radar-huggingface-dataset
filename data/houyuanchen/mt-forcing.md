# houyuanchen/MT-Forcing

## Resumen

MT Forcing es un modelo de edición de imágenes multi-turno desarrollado por houyuanchen sobre la base de SenseNova U1.5 8B MoT. Su función es aplicar una secuencia de instrucciones de edición sobre una misma imagen, de forma que cada turno tenga en cuenta las instrucciones e imágenes anteriores para construir sobre los cambios previos y preservar los detalles que quedan fuera de la edición solicitada. Resuelve el problema de la degradación acumulada que sufren los modelos de edición de imagen cuando se encadenan varias modificaciones sobre un mismo original.

El modelo se distribuye en formato diffusers y safetensors, con un checkpoint específico para ComfyUI, y emplea pesos en BF16. El repositorio ocupa 140,3 GB e incluye 17.532.854.464 parámetros según los metadatos de safetensors, aunque la model card describe la base como un modelo de 8B (MoT, mezcla de transformers). La licencia es Apache 2.0.

Es relevante ahora porque aborda un caso de uso poco cubierto por los editores de imagen de un solo paso: sesiones de edición iterativas y largas sobre la misma imagen, con métricas publicadas en un benchmark propio (MTEdit-Bench) que muestran una mejora sustancial de la consistencia de contenido en turnos avanzados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova U1.5 8B MoT (mezcla de transformers); pipeline image-to-image basado en diffusers |
| Parametros totales | 17.532.854.464 (segun safetensors); la model card describe la base como 8B MoT |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos distribuidos); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint original y checkpoint ComfyUI v0.1, ambos BF16) |

## Arquitectura y entrenamiento

MT Forcing se construye sobre SenseNova U1.5 8B MoT, una arquitectura de mezcla de transformers orientada a generación y edición de imágenes. El modelo opera como un pipeline image-to-image: recibe la imagen actual junto con el historial de instrucciones e imágenes de turnos anteriores y genera la imagen editada del turno en curso. La innovación principal es el condicionamiento multi-turno, que mantiene la coherencia entre ediciones sucesivas y limita la pérdida de detalle en las regiones no editadas.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificación o mecanismos de atención más allá de la denominación MoT. Los detalles técnicos completos se remiten al paper asociado (arXiv:2610.25404).

## Capacidades

- Edición de imágenes multi-turno: aplica secuencias de instrucciones sobre una misma imagen manteniendo el contexto de los turnos previos.
- Preservación de contenido: conserva los detalles fuera de la región editada a lo largo de cadenas largas de ediciones (la model card muestra una secuencia de 15 ediciones sobre la misma imagen).
- Edición image-to-image: transforma una imagen de entrada según una instrucción textual.
- Integración con ComfyUI mediante un checkpoint dedicado y el nodo SenseNova Conditioning con la opción de edición multi-turno.
- Integración con diffusers para uso programático.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de edición de imagen, no de texto).
- Capacidades multilingües: no disponible.
- Capacidades especiales: comparación cualitativa publicada frente a SenseNova U1.5 en cadenas de 15 ediciones.

## Casos de uso

- Edición iterativa de producto en e-commerce: un operador aplica cambios sucesivos sobre la foto de un producto (fondo, iluminación, color, encuadre) sin perder la fidelidad del artículo; el condicionamiento multi-turno evita que las ediciones previas se degraden.
- Retoque fotográfico por fases: un fotógrafo ajusta una imagen en varias pasadas (piel, color, composición) manteniendo intactas las zonas ya corregidas, gracias a la preservación de detalles fuera de la edición.
- Flujos de trabajo en ComfyUI: estudio pequeño o creador individual que monta un grafo con el checkpoint ComfyUI v0.1 y el nodo SenseNova Conditioning para encadenar ediciones sin escribir código.
- Prototipado de variaciones de diseño gráfico: aplicar una batería de instrucciones sobre un mismo boceto para explorar alternativas manteniendo la identidad visual del original.
- Iteración asistida en pipelines de contenido: integrar el modelo vía diffusers en un servicio que recibe instrucciones encadenadas de un usuario y devuelve la imagen editada en cada turno.
- Investigación en edición de imagen multi-turno: usar el modelo y MTEdit-Bench como referencia para evaluar la consistencia de contenido en cadenas largas de ediciones.

## Benchmarks y rendimiento

La model card reporta resultados en MTEdit-Bench, un benchmark propio, comparando MT Forcing con SenseNova U1.5 en consistencia de contenido en el octavo turno de edición.

| Benchmark | Metrica | SenseNova U1.5 | MT Forcing |
|---|---|---|---|
| MTEdit-Bench | Consistencia de contenido en la edicion 8 (sobre 10) | 3,22 | 7,68 |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de edición de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 35,07 GB por checkpoint, por lo que se necesita al menos esa cantidad de VRAM más el margen para activaciones y el codificador de texto; en la práctica, se recomienda una GPU con 40 GB o más.
- GPU recomendadas: A100 40 GB/80 GB, H100, o GPUs profesionales con 48 GB o más. No se detalla compatibilidad con GPUs de consumo.
- Cabe en consumer GPU: no disponible; con 35,07 GB de pesos en BF16 no cabe en GPUs de consumo de 24 GB sin cuantización, y la model card no ofrece variantes cuantizadas.
- Opciones de despliegue: diffusers (checkpoint original) y ComfyUI (checkpoint v0.1 en `ComfyUI/models/checkpoints/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | MTEdit-Bench (turno 8) | Licencia |
|---|---|---|---|---|---|
| MT Forcing | 17.532.854.464 (base 8B MoT) | no disponible | Edicion multi-turno | 7,68/10 | Apache 2.0 |
| SenseNova U1.5 | 8B MoT | no disponible | Edicion de imagen | 3,22/10 | no disponible |

No se dispone de información sobre otros modelos comparables de edición de imagen multi-turno en la documentación proporcionada.

## Limitaciones y advertencias

- El benchmark de referencia (MTEdit-Bench) es propio del autor, por lo que los resultados deben interpretarse con cautela hasta que exista validación independiente.
- No se documentan sesgos conocidos ni el comportamiento del modelo con rostros, contenido sensible o imágenes de personas reales.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede introducir cambios no solicitados o reinterpretar la instrucción; la preservación de detalles fuera de la edición está medida solo en el benchmark del autor.
- No se especifican los idiomas soportados en las instrucciones de edición, lo que impide garantizar un rendimiento uniforme fuera del inglés.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la base SenseNova U1.5 sobre la que se construye.
- El tamaño del repositorio (140,3 GB) y de los pesos (35,07 GB por checkpoint) exigen infraestructura de almacenamiento y GPU considerable.
- No se publican datos de latencia, throughput ni requisitos mínimos de hardware, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/houyuanchen/MT-Forcing
- Paper: https://arxiv.org/pdf/2610.25404
- Galería del proyecto: https://houyuanchen111.github.io/mt-forcing.github.io/
- Resultados por turno: https://houyuanchen111.github.io/mt-forcing.github.io/#results
- Código de inferencia: https://github.com/houyuanchen111/MT-Forcing
- Documentación de inferencia: https://github.com/houyuanchen111/MT-Forcing/blob/main/docs/INFERENCE.md
- Checkpoint original (safetensors, 35,07 GB): https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/model.safetensors?download=true
- Checkpoint ComfyUI v0.1 (35,07 GB): https://huggingface.co/houyuanchen/MT-Forcing/resolve/main/SenseNova-U1.5-8B-MoT-MT-Forcing-BF16-v0.1-ComfyUI.safetensors?download=true
