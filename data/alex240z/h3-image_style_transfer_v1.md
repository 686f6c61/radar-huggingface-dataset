# Alex240z/H3-Image_Style_Transfer_v1

## Resumen

H3-Image_Style_Transfer_v1 (también referido como `h3style_v1`) es un adaptador LoRA de transferencia de estilo de una sola referencia para el modelo base MiniMaxAI/MiniMax-H3-Image, desarrollado por el usuario Alex240z. El adaptador resuelve un problema concreto: la escasa retención de estilo en modo zero-shot del modelo base cuando se le pide trasladar el medio, el trazo, la textura y la paleta de color de una imagen de referencia (`<Picture 1>`) a una escena completamente nueva, minimizando la fuga del sujeto o la composición originales de la referencia.

Técnicamente es un LoRA estándar de rango 16 y alpha 16, con 74.547.200 parámetros entrenables, entrenado sobre el checkpoint podado en int8 del modelo base mediante el trainer Fizgig en una única GPU RTX 5090 de 32 GB de VRAM. El repositorio ocupa 1,2 GB e incluye ocho checkpoints en formato Kohya `lora_unet_blocks_*` `.safetensors` de 142,36 MB cada uno, con EMA de 0,98.

Su relevancia es acotada pero práctica: no es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de imagen a imagen orientado a flujos de trabajo de ComfyUI y Fizgig. No tiene descargas ni likes en el momento de redactar esta ficha, y su licencia depende íntegramente del acuerdo comunitario del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMaxAI/MiniMax-H3-Image |
| Parametros totales | 74.547.200 parámetros entrenables (adaptador); pesos por checkpoint de 142,36 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado sobre `minimax_h3_image_pruned_int8_convrot.safetensors` (int8); los checkpoints LoRA se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | No disponible (modelo de imagen; los prompts de entrenamiento están en inglés) |
| Licencia | minimax-h3-image-community-license (MiniMax-H3-Image Community License Agreement) |
| Formato de pesos | `.safetensors` en formato Kohya `lora_unet_blocks_*` |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar de rango 16 y alpha 16 (74.547.200 parámetros entrenables) aplicado sobre el modelo de difusión MiniMax-H3-Image, en su variante podada y cuantizada a int8 (`minimax_h3_image_pruned_int8_convrot.safetensors`, con 0 bloques intercambiados). El entrenamiento se realizó con el trainer Fizgig en modo `minimax_image` Edit LoRA, usando el adaptador de entrenamiento `ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter` congelado a 1.0, sobre una única NVIDIA RTX 5090 de 32 GB.

El conjunto de datos consta de 384 pares imagen-objetivo disjuntos en contenido, agrupados en 64 clústeres de estilo (6 pares cruzados por estilo), derivados de `svjack/midjourney_images_sref_4611` a 1024×1024 RGB (1,05 MP). El filtrado disjunto en contenido garantiza una separación visual media de 30,9 bits de distancia de hash perceptual entre la referencia y el objetivo, de modo que el modelo aprenda estilo y no copia de composición. Las imágenes objetivo (223 fotogramas únicos) se etiquetaron localmente con Qwen3-VL-4B con instrucción estricta de solo contenido, eliminando descripciones de estilo o medio. Se reservaron 8 estilos `--sref` no vistos para validación. El entrenamiento duró 8 épocas (3.072 pasos), con resolución de 1,0 MP (bucket 992×992, `bucket_step` 32), optimizador Automagic v3 (inicio 5e-5, equilibrio ~1,44e-4–1,70e-4), EMA 0,98, `batch_size` 1, `caption_dropout` 0,0 y optimización de parecido desactivada, a ~3,0 s/it durante aproximadamente 2 h 33 min.

## Capacidades

- Transferencia de estilo de una sola referencia: traslada medio, trazo, textura y paleta de color de `<Picture 1>` a una escena nueva descrita en texto.
- Generación de imagen a imagen con prompt de texto, orientada a flujos de ComfyUI y Fizgig.
- Palabra de activación `h3style` para invocar el comportamiento aprendido.
- Etiqueta de referencia `<Picture 1>` (conectada como primera imagen de referencia / `image_1`).
- Plantillas de prompt entrenadas que delegan el estilo por completo a la imagen de referencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües documentadas; los prompts de entrenamiento están en inglés.
- No entrena explícitamente la mezcla multi-referencia (sujeto de `<Picture 1>` + estilo de `<Picture 2>`).

## Casos de uso

- Ilustración editorial: aplicar el estilo de una referencia pictórica a una escena nueva descrita en texto, manteniendo el medio y la paleta de la referencia sin arrastrar su composición.
- Concept art para videojuegos: generar variaciones de una escena (por ejemplo, una calle de adoquines lluviosa) con la técnica de renderizado de una referencia aprobada, acelerando la exploración de direcciones visuales.
- Coherencia de estilo en series: fijar una imagen de referencia de marca y producir múltiples escenas con el mismo tratamiento visual para campañas o storyboards.
- Previsualización de estilo en pipelines de ComfyUI: integrar el LoRA como nodo de transferencia de estilo dentro de un grafo mayor de edición de imagen.
- Retrato y escena concreta: generar vistas de personajes (por ejemplo, un panadero espolvoreando harina) con el estilo exacto de una referencia, útil para fichas de personaje.
- Naturaleza y paisaje: reproducir escenas como un zorro rojo junto a un arroyo helado con la técnica artística de la referencia, para ilustración o material divulgativo.
- Prototipado rápido de dirección de arte: comparar varios checkpoints (épocas 1 a 8) para elegir el equilibrio entre fidelidad de estilo y fidelidad de contenido antes de fijar uno en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta métricas de construcción del dataset (384 pares, 64 clústeres, distancia media de hash perceptual de 30,9 bits, 8 estilos reservados) y de entrenamiento (3.072 pasos, ~3,0 s/it, ~2 h 33 min), no métricas de calidad generativa.

## Requisitos de hardware

- Entrenamiento documentado: una única NVIDIA RTX 5090 de 32 GB de VRAM, con el base podado en int8.
- Inferencia: la VRAM depende del modelo base MiniMax-H3-Image y de su cuantización; no se especifica en la información disponible. El adaptador en sí pesa 142,36 MB por checkpoint.
- GPU recomendadas: no disponible de forma explícita; el entrenamiento se validó en RTX 5090. Para inferencia se requiere capacidad suficiente para el modelo base, no solo para el LoRA.
- ¿Cabe en GPU de consumo? El entrenamiento cupo en una RTX 5090 (32 GB) con el base en int8; la inferencia en GPUs de consumo dependerá de la variante del base que se cargue.
- Opciones de despliegue: ComfyUI y Fizgig (mencionados en la model card); otros runners no documentados.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3-Image_Style_Transfer_v1 | LoRA de transferencia de estilo sobre MiniMax-H3-Image | 74,5 M entrenables (rango 16) | No aplica | minimax-h3-image-community-license | Hugging Face (0 descargas) |
| MiniMaxAI/MiniMax-H3-Image (base) | Modelo de difusión imagen | No disponible | No aplica | minimax-h3-image-community-license | Hugging Face |
| Adaptadores LoRA de estilo para otros modelos de difusión (por ejemplo, familia SDXL) | LoRA de estilo | Variable | No aplica | Variable según base | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo para transferencia de estilo de una referencia más prompt de texto; la mezcla multi-referencia (contenido de `<Picture 1>` y estilo de `<Picture 2>`) no se entrenó explícitamente en v1.
- El modelo base puede presentar los sesgos propios de su dataset de entrenamiento; no se documentan sesgos específicos del LoRA.
- Riesgo de alucinación visual: al ser un modelo generativo de imagen, puede introducir elementos no solicitados o deformaciones, especialmente en escenas complejas.
- Dependencia total del modelo base: la calidad, los idiomas de prompt y las limitaciones del base MiniMax-H3-Image condicionan el resultado del adaptador.
- Restricciones de licencia: sujeto al MiniMax-H3-Image Community License Agreement; debe revisarse antes de uso comercial o redistribución.
- Sin descargas ni validación comunitaria en el momento de la ficha; el autor no publica métricas de calidad generativa.
- Los prompts de entrenamiento están en inglés; el comportamiento con prompts en castellano no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alex240z/H3-Image_Style_Transfer_v1
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Trainer Fizgig: https://github.com/ShootTheSound/Fizgig
- Adaptador de entrenamiento: https://huggingface.co/ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter
- Dataset de origen: `svjack/midjourney_images_sref_4611` (referenciado en la model card; no se proporciona URL directa)
