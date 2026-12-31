# amitha/molmo-clip-b16-1b-olmo3-matched

## Resumen

amitha/molmo-clip-b16-1b-olmo3-matched es un modelo vision-language de tipo Molmo publicado en Hugging Face por el usuario amitha. Combina un codificador visual CLIP ViT-B/16 congelado (preentrenado sobre el subconjunto medium de DataComp-1B), un conector multimodal entrenado y el modelo de lenguaje OLMo-3-7B de Ai2 (arquitectura `Olmo3ForCausalLM`). El resultado es un modelo de 7.364.808.704 parámetros que acepta imagen y texto y genera texto, con pipeline `image-text-to-text`.

El modelo sigue la receta Molmo: la torre de visión permanece congelada durante el entrenamiento y solo se entrenan el conector (un proyector de imagen SwiGLU más un proyector CLS) y el modelo de lenguaje. Se entrenó durante 4 épocas (checkpoint final `step14392`), y el repositorio incluye además tres checkpoints intermedios en subcarpetas (`step7196`, `step13000`, `step14000`).

Es relevante ahora porque documenta una conversión desde checkpoints nativos de entrenamiento Molmo al formato de Hugging Face verificada para reproducir la inferencia original bit a bit (mismos input ids, mismo layout de tokens de imagen, features y logits con diferencias de orden de coma flotante y generaciones greedy idénticas), lo que lo hace útil como referencia reproductible para investigar el acoplamiento entre codificadores visuales CLIP y LLMs OLMo-3. El repositorio no almacena los pesos de visión: estos se referencian en tiempo de ejecución desde `amitha/clip-vit-b16-datacomp-1b-medium-subset-matched`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer: codificador visual CLIP ViT-B/16 congelado + conector multimodal (proyector de imagen SwiGLU y proyector CLS) + LLM `Olmo3ForCausalLM` (post-norm, YaRN RoPE) |
| Parametros totales | 7.364.808.704 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo muestra inferencia en `torch.float32`; los pesos se distribuyen en safetensors) |
| Idiomas soportados | No disponible (los metadatos del Hub no listan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 29,5 GB; los pesos de visión no se almacenan en el repo y se cargan en tiempo de ejecución) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de imagen-a-texto de tipo Molmo. La torre visual es un CLIP ViT-B/16 preentrenado sobre el subconjunto medium de DataComp-1B y congelado durante todo el entrenamiento. La imagen se procesa como un único recorte de 224×224 (redimensionado del lado corto a 224 con interpolación bicúbica, recorte central de 224 y normalización con estadísticas OpenAI CLIP), sin pooling y con el token CLS incluido, lo que produce 197 tokens de imagen (1 CLS más 196 parches) que se insertan en el flujo de texto. El modelo de lenguaje es `Olmo3ForCausalLM` nativo, con vocabulario ampliado a 100480 y enmascaramiento de los 128 logits de placeholder de imagen durante la generación.

El entrenamiento duró 4 épocas (step14392) y solo actualizó el conector y el modelo de lenguaje, siguiendo la receta Molmo. El codificador CLIP se entrenó sobre las mismas muestras de imagen que el codificador DINOv3 del mismo dataset. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La conversión al formato Hugging Face se realizó con un convertidor verificado para reproducir la inferencia Molmo original bit a bit.

## Capacidades

- Generación de texto condicionada por imagen: descripción detallada de imágenes, transcripción y respuesta a preguntas visuales.
- Múltiples estilos de prompt entrenados: `long_caption`, `transcript`, `user_qa` y `synthetic_qa`, seleccionables mediante el argumento `style` del procesador (por defecto, ninguno).
- Conversación multimodal de un turno con formato conversacional (tag `conversational`).
- Razonamiento y generación de texto heredados del LLM OLMo-3-7B (no se documentan capacidades específicas adicionales en la model card).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales adicionales (modo thinking, visión de audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes para catalogación y accesibilidad: el modelo acepta un prompt con estilo `long_caption` y genera descripciones detalladas de una imagen de 224×224, útil para pipelines de generación de texto alternativo en producción.
- Transcripción de contenido visual (OCR aproximado y lectura de escenas): con el estilo `transcript` el modelo fue entrenado para transcribir lo que aparece en la imagen, lo que permite extraer texto y elementos de capturas o documentos escaneados.
- Sistemas de respuesta visual a preguntas (VQA) en atención al cliente: con el estilo `user_qa`, permite responder preguntas sobre imágenes enviadas por usuarios, por ejemplo en soporte técnico con capturas de errores.
- Evaluación comparativa de codificadores visuales: al estar acoplado a un CLIP congelado concreto y tener checkpoints intermedios, sirve para estudios controlados sobre cómo afecta la torre de visión a la calidad de la generación multimodal.
- Generación sintética de datos de entrenamiento multimodal: el estilo `synthetic_qa` indica que el modelo fue entrenado para producir pares pregunta-respuesta sintéticos a partir de imágenes, lo que permite generar datasets de VQA a escala.
- Prototipado de investigación reproducible: el convertidor verifica inferencia bit a bit frente a Molmo original, lo que permite reproducir resultados de investigación sobre la receta Molmo con OLMo-3-7B como base.
- Generación condicionada por imagen en entornos de desarrollo con `transformers`: integrable mediante `AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 7,36 mil millones de parámetros, la estimación orientativa en float32 (el tipo usado en el ejemplo de la model card) ronda los 29 GB de pesos más overhead; en fp16/bf16 sería aproximadamente la mitad, pero no se documenta soporte ni cuantización.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que requiera GPUs de centro de datos (A100, H100) en precisión completa; no se documenta.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada. No se documentan cuantizaciones (GGUF, bitsandbytes) que permitan inferencia en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (requiere `trust_remote_code=True`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 29,5 GB y no incluye los pesos de visión, que se descargan en tiempo de ejecución desde `amitha/clip-vit-b16-datacomp-1b-medium-subset-matched`, por lo que ese repositorio debe permanecer accesible.
- El ejemplo de uso genera hasta 200 tokens nuevos con decodificación greedy (`do_sample=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| amitha/molmo-clip-b16-1b-olmo3-matched | 7.364.808.704 | No disponible | apache-2.0 | Peso en Hugging Face (visión referenciada) | Molmo con CLIP ViT-B/16 congelado y OLMo-3-7B |
| allenai/OLMo-3-1025-7B | No disponible en la información | No disponible | No disponible en la información | Hugging Face (`allenai/OLMo-3-1025-7B`) | Modelo base de lenguaje usado como LLM del modelo descrito; sin visión |
| amitha/clip-vit-b16-datacomp-1b-medium-subset-matched | No disponible en la información | No aplica (visión) | No disponible en la información | Hugging Face | Codificador CLIP congelado usado como torre de visión; no es un modelo de generación de texto |
| Otros modelos Molmo (no documentados en la información) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de comparación |

No se dispone de modelos comparables de la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo de lenguaje generativo acoplado a un codificador visual CLIP, puede generar descripciones detalladas que no correspondan a la imagen; no se documenta ninguna medida específica de mitigación.
- Sesgos conocidos: no se documentan en la model card; el modelo hereda los sesgos de DataComp-1B (CLIP) y de OLMo-3-7B, no evaluados en la información disponible.
- Limitaciones de visión: el procesamiento de imagen se restringe a un único recorte de 224×224 sin pooling, lo que limita la resolución efectiva y el detalle de imágenes grandes o textos pequeños.
- Limitación de contexto: la longitud de contexto no está disponible, por lo que no se puede garantizar el manejo de conversaciones o documentos largos.
- Idiomas: no se listan idiomas soportados; el comportamiento multilingüe no está documentado.
- Dependencia de código remoto: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio.
- Dependencia de otro repositorio: los pesos de visión se referencian desde `amitha/clip-vit-b16-datacomp-1b-medium-subset-matched`; si ese repositorio deja de estar accesible o cambia, el modelo no podrá cargarse.
- Restricción de licencia: la licencia declarada es apache-2.0, pero el uso comercial podría verse condicionado por la licencia del codificador visual y del modelo base, que no se detallan en la información proporcionada.
- Pertinencia para producción: el repo tiene 0 descargas y 0 likes y fue creado el 2026-12-30, sin benchmarks publicados; no hay evidencia en la información disponible de validación en entornos de producción.
- La decodificación en el ejemplo usa float32 y puede requerir mucha memoria; no se documentan opciones de cuantización.

## Enlaces

- Repositorio del modelo: https://huggingface.co/amitha/molmo-clip-b16-1b-olmo3-matched
- Codificador visual referenciado: https://huggingface.co/amitha/clip-vit-b16-datacomp-1b-medium-subset-matched
- Modelo base de lenguaje: https://huggingface.co/allenai/OLMo-3-1025-7B
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg
- Hojas de datos, papers, blogs, repos de código y demos adicionales: no disponibles en la información proporcionada.
