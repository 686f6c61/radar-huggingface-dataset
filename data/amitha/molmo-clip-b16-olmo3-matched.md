# amitha/molmo-clip-b16-olmo3-matched

## Resumen

`amitha/molmo-clip-b16-olmo3-matched` es un modelo vision-lenguaje (VLM) de tipo Molmo desarrollado por el usuario amitha. Combina un codificador visual CLIP ViT-B/16 congelado, preentrenado sobre DataComp-medium, con el modelo de lenguaje OLMo-3-7B de Ai2 (allenai/OLMo-3-1025-7B), unidos mediante un conector multimodal entrenado. El modelo recibe una imagen y texto, y genera texto descriptivo o respuestas a preguntas sobre la imagen.

Su relevancia es experimental: reproduce la receta de Molmo (codificador visual congelado + conector SwiGLU + LLM) emparejando un encoder CLIP con un LLM OLMo-3 abierto de 7B parámetros. El repositorio almacena solo el conector y los pesos del LLM; los pesos del codificador visual se referencian desde otro repositorio en tiempo de ejecución. El modelo tiene 7.364.808.696 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 117,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: vision encoder CLIP ViT-B/16 congelado + conector SwiGLU (proyector de imagen y proyector CLS) + LLM Olmo3ForCausalLM (post-norm, YaRN RoPE) |
| Parametros totales | 7.364.808.696 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card muestra carga en float32) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo sigue la receta de Molmo: un codificador visual CLIP ViT-B/16 preentrenado sobre DataComp-medium (repositorio `amitha/clip-vit-b16-datacomp-medium-matched`, entrenado sobre las mismas muestras de imagen que el encoder DINOv3 del mismo dataset) permanece congelado durante el entrenamiento. Solo se entrenan el conector —un proyector de imagen SwiGLU más un proyector CLS— y el modelo de lenguaje OLMo-3-7B. La imagen se procesa con un único recorte de 224×224, sin pooling e incluyendo el token CLS, lo que produce 197 tokens de imagen (1 CLS + 196 parches) insertados en la secuencia de texto. El preprocesado redimensiona el lado corto a 224 (bicúbico), aplica un recorte central de 224 y normaliza con las estadísticas de OpenAI CLIP.

El LLM es un `Olmo3ForCausalLM` nativo con post-norm y YaRN RoPE, con vocabulario ampliado a 100480; los 128 logits de placeholder de imagen se enmascaran durante la generación. El entrenamiento duró 4 épocas (checkpoint final `step14392` en la raíz del repositorio), con checkpoints intermedios en las subcarpetas `step7196` (2 épocas), `step13000` (~3,6 épocas) y `step14000` (~3,9 épocas). El modelo se entrenó con varios estilos de caption/QA (`long_caption`, `transcript`, `user_qa`, `synthetic_qa`), seleccionables mediante el argumento `style` del procesador. No se especifica el número de tokens de entrenamiento ni el uso de RLHF o DPO. La conversión desde los checkpoints nativos de Molmo se verificó reproduciendo la inferencia original bit a bit (mismos input ids y disposición de tokens de imagen; logits idénticos salvo ruido de ordenación en coma flotante; generaciones greedy idénticas).

## Capacidades

- Generación de texto condicionada por imagen: descripción detallada de imágenes (estilo `long_caption`), transcripciones (estilo `transcript`) y respuesta a preguntas visuales (estilos `user_qa` y `synthetic_qa`).
- Procesamiento de imagen con un solo recorte de 224×224 y 197 tokens de imagen por entrada.
- Conversación multimodal de turno único según el ejemplo de la model card (pipeline `image-text-to-text`).
- Selección de estilo de prompt mediante el argumento `style` del procesador.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Tool calling, function calling, agentes, modo de razonamiento explícito, visión de alta resolución, audio: no disponible / no documentado.

## Casos de uso

- Descripción automática de imágenes para catalogación: el modelo genera captions detallados con el estilo `long_caption`, útil para etiquetar y enriquecer metadatos de bancos de imágenes o catálogos de productos.
- Extracción de transcripciones de imágenes con texto (estilo `transcript`): adecuado para digitalizar carteles, capturas o documentos fotografiados en un pipeline de OCR asistido.
- Respuesta a preguntas visuales en prototipos de investigación: el estilo `user_qa` permite integrar el modelo en demostraciones de VQA para evaluar la combinación CLIP + OLMo-3 frente a otros emparejamientos.
- Evaluación comparativa de encoders visuales: al usar un CLIP ViT-B/16 entrenado sobre las mismas muestras que un DINOv3 del mismo dataset, sirve para estudios controlados de encoders visuales en tareas de captioning.
- Generación de datos sintéticos de QA visual: el estilo `synthetic_qa` está pensado para producir pares pregunta-respuesta sobre imágenes en pipelines de aumento de datos.
- Despliegue experimental en investigación con checkpoints intermedios: las subcarpetas `step7196`, `step13000` y `step14000` permiten analizar la evolución del entrenamiento sin reentrenar.
- Integración en pipelines de transformers: el modelo expone `AutoModelForImageTextToText` y `AutoProcessor`, por lo que se puede insertar en scripts de evaluación existentes que usen esa API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 7.364.808.696 parámetros, en float32 (el ejemplo de la card usa `dtype=torch.float32`) se requerirían aproximadamente 29,5 GB solo para los pesos, más los pesos del codificador visual CLIP ViT-B/16 referenciado y la memoria de activaciones.
- GPU recomendadas: no especificadas por el autor; por tamaño, GPU de clase A100/H100 de 40-80 GB para float32, o GPUs con menos VRAM si se cuantiza (sin datos de cuantización publicados).
- Cabe en GPU de consumo: no confirmado; en float32 no cabe en GPUs de consumo típicas de 24 GB (RTX 4090) sin cuantización, que no está documentada.
- Opciones de despliegue: transformers con `trust_remote_code=True` (único método documentado en la model card); vLLM, llama.cpp, Ollama, TGI: no documentados.
- Latencia y throughput: no disponibles.
- Requisito adicional: el repositorio `amitha/clip-vit-b16-datacomp-medium-matched` debe permanecer accesible en tiempo de ejecución, ya que los pesos del codificador visual no se almacenan en este repositorio.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| amitha/molmo-clip-b16-olmo3-matched | 7.364.808.696 | No disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| allenai/OLMo-3-1025-7B (LLM base) | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| amitha/clip-vit-b16-datacomp-medium-matched (encoder visual) | No disponible en la informacion | No aplica | No disponible en la informacion | Hugging Face |

Rendimiento comparado: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo hereda los sesgos del dataset DataComp-medium del encoder y los del corpus de entrenamiento de OLMo-3, no evaluados en la model card.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; como VLM experimental con 4 épocas de entrenamiento, las descripciones pueden contener detalles no presentes en la imagen.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y los idiomas soportados no se especifican.
- Restricción de licencia: licencia apache-2.0 en el repositorio, pero la licencia y disponibilidad del encoder visual referenciado (`amitha/clip-vit-b16-datacomp-medium-matched`) y del LLM base deben verificarse por separado para uso comercial.
- Dependencia de código remoto: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Dependencia externa de pesos: los pesos del codificador visual no se almacenan; si el repositorio referenciado se elimina o restringe, el modelo deja de ser cargable.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo con uso en producción verificado.
- Preprocesado fijo: un único recorte de 224×224 limita la resolución efectiva para imágenes con texto pequeño o detalles finos.
- Cuantización no documentada: no hay pesos GGUF ni instrucciones de cuantización, lo que complica el despliegue en hardware limitado.
- El ejemplo de la model card carga el modelo en float32; no se documenta el comportamiento en otros tipos de dato.

## Enlaces

- Hugging Face: https://huggingface.co/amitha/molmo-clip-b16-olmo3-matched
- Encoder visual: https://huggingface.co/amitha/clip-vit-b16-datacomp-medium-matched
- LLM base: https://huggingface.co/allenai/OLMo-3-1025-7B
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
