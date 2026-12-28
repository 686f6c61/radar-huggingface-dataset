# amitha/molmo-clip-b16-1b-olmo3

## Resumen

`amitha/molmo-clip-b16-1b-olmo3` es un modelo de visión-lenguaje (VLM) de tipo Molmo publicado por el usuario amitha en Hugging Face. Combina tres piezas: un codificador visual CLIP ViT-B/16 congelado durante el entrenamiento (preentrenado sobre el subconjunto medium de DataComp-1B), un conector multimodal entrenado (proyector de imagen SwiGLU más proyector CLS) y el modelo de lenguaje OLMo-3-7B de AI2 (`Olmo3ForCausalLM`). El resultado es un pipeline `image-text-to-text` capaz de describir imágenes y responder preguntas sobre ellas.

El modelo sigue la receta Molmo: el codificador visual no se ajusta, y solo se entrenan el conector y el LLM. Cada imagen se procesa con un único recorte de 224×224 píxeles y se insertan 197 tokens de imagen (1 token CLS más 196 parches) en la secuencia de texto, sin agrupación de tokens (pooling). Los pesos completos ocupan 7.364.808.704 parámetros según los metadatos del Hub, con un repositorio de 117,8 GB.

Es relevante como ejemplo abierto y reproducible de construcción de un VLM mediante un conector sobre un LLM moderno y un codificador CLIP estándar, con licencia Apache 2.0 y pesos en safetensors compatibles con `transformers`. El autor indica que la conversión desde los checkpoints nativos de entrenamiento de Molmo reproduce la inferencia original bit a bit (mismos ids de entrada, mismo diseño de tokens de imagen y generaciones greedy idénticas). El uso en producción exige `trust_remote_code=True` y acceso al repositorio del codificador visual, que no se almacena en este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual CLIP ViT-B/16 congelado + conector (proyector SwiGLU y proyector CLS) + LLM OLMo-3-7B (`Olmo3ForCausalLM`, post-norm, YaRN RoPE) |
| Parametros totales | 7.364.808.704 (metadatos del Hub; incluye codificador visual referenciado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de la model card usa `torch.float32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda el diseño de Molmo. El codificador visual es un CLIP ViT-B/16 congelado preentrenado sobre DataComp-1B (subconjunto medium), cargado en tiempo de ejecución desde `amitha/clip-vit-b16-datacomp-1b-medium-subset`, por lo que ese repositorio debe seguir siendo accesible. El preprocesado de imagen redimensiona el lado corto a 224 píxeles con interpolación bicúbica, aplica un recorte central de 224×224 y normaliza con las estadísticas de OpenAI CLIP. La imagen genera 197 tokens (1 CLS más 196 parches) que se insertan en el flujo de texto sin pooling.

El conector es un proyector de imagen SwiGLU más un proyector CLS; tanto el conector como el LLM OLMo-3-7B se entrenaron, mientras que el codificador visual permaneció congelado. El LLM usa `Olmo3ForCausalLM` con post-norm y YaRN RoPE, y su vocabulario se rellenó hasta 100480, enmascarando los 128 logits de los marcadores de imagen durante la generación. El entrenamiento duró 4 épocas: la raíz del repo es el checkpoint final `step14392`, y hay checkpoints anteriores en subcarpetas (`step7196` a 2 épocas, `step13000` a ~3,6 épocas y `step14000` a ~3,9 épocas). La model card no ofrece el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de imágenes: descripción detallada y respuestas a preguntas sobre el contenido visual (pipeline `image-text-to-text`).
- Estilos de indicación entrenados: el procesador expone un argumento opcional `style` que antepone un prefijo `"{style}: "` coherente con el entrenamiento; los estilos conocidos son `long_caption`, `transcript`, `user_qa` y `synthetic_qa`.
- Conversación multimodal: la etiqueta `conversational` figura entre los tags del Hub.
- Generación determinista disponible: el ejemplo oficial usa `do_sample=False` y `max_new_tokens=200`.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Soporte de audio: no disponible.
- Control de los pesos del codificador visual: el ejemplo de la model card usa float32, sin tipos de cuantización documentados.

## Casos de uso

- Descripción automática de imágenes: el modelo genera leyendas detalladas con el estilo `long_caption`, útil para etiquetar catálogos de producto o bases de datos de imágenes con un VLM de pesos abiertos.
- Preguntas y respuestas sobre imágenes: con el estilo `user_qa` se pueden construir interfaces de consulta visual (por ejemplo, un asistente que responde sobre capturas de pantalla o fotografías), usando `processor(..., images=[...])` y `generate` con decodificación greedy.
- Transcripción visual de documentos: el estilo `transcript` está pensado para extraer el texto visible en una imagen (recibos, carteles, páginas escaneadas), y el dominio se puede adaptar con indicaciones concretas.
- Investigación y reproducción de VLM: al seguir la receta Molmo y ofrecer checkpoints intermedios (`step7196`, `step13000`, `step14000`), sirve para estudiar el efecto del número de épocas en un conector sobre un LLM fijo.
- Evaluación de codificadores visuales: al estar el CLIP ViT-B/16 congelado y referenciado aparte, permite sustituir el codificador y medir el impacto en tareas de visión-lenguaje sin reentrenar el LLM.
- Generación de datos sintéticos: con el estilo `synthetic_qa` se pueden producir pares pregunta-respuesta sobre imágenes para aumentar datasets de entrenamiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7.364.808.704 parámetros, la carga en `torch.float32` (como indica el ejemplo) exige del orden de decenas de gigabytes, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText.from_pretrained(..., trust_remote_code=True)` y `AutoProcessor.from_pretrained(..., trust_remote_code=True)`; vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: el codificador visual se carga desde `amitha/clip-vit-b16-datacomp-1b-medium-subset` en tiempo de ejecución, por lo que hay que prever acceso y espacio para ese repositorio además de los 117,8 GB del repo principal.
- Los checkpoints alternativos se cargan con `subfolder="step13000"` (o el que corresponda) en `from_pretrained`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amitha/molmo-clip-b16-1b-olmo3 | CLIP ViT-B/16 congelado + conector + OLMo-3-7B | 7.364.808.704 | No disponible | Apache 2.0 | HF (26 descargas, 0 likes) |
| Modelos Molmo originales (comparativa no disponible) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otros VLM construidos sobre OLMo-3 (comparativa no disponible) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos comparables con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Dependencia en tiempo de ejecución del repositorio `amitha/clip-vit-b16-datacomp-1b-medium-subset`: si se retira o restringe, el modelo deja de cargar. Los pesos de visión no están almacenados en este repo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar ese código antes de producción.
- Entrenado con un único recorte de 224×224 y 197 tokens de imagen, sin pooling; imágenes de alta resolución o texto pequeño pueden perder detalle.
- El vocabulario está rellenado hasta 100480 y los 128 logits de los marcadores de imagen se enmascaran durante la generación; conviene usar el procesador oficial para evitar discrepancias.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingüe concreto.
- El LLM base OLMo-3-7B puede heredar sesgos y alucinaciones; no hay datos de evaluación publicados para este modelo.
- Licencia Apache 2.0 permite uso comercial, pero no hay información sobre las condiciones adicionales del repositorio referenciado del codificador CLIP.
- Datos de cuantización, contexto y hardware no disponibles: hay que medirlos antes de comprometer un despliegue en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/amitha/molmo-clip-b16-1b-olmo3
- Codificador visual: https://huggingface.co/amitha/clip-vit-b16-datacomp-1b-medium-subset
- Modelo base LM: https://huggingface.co/allenai/OLMo-3-1025-7B
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
