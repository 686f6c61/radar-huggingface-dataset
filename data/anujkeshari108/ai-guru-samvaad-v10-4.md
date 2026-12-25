# AnujKeshari108/ai-guru-samvaad-v10-4

## Resumen

AI Guru Samvaad v10.4 es un ajuste fino por QLoRA del modelo google/gemma-4-e4b-it, orientado a generar respuestas conversacionales con el estilo de los discursos espirituales (satsang, Ekantik Vartalap) de Pujya Sant Shri Hit Premanand Govind Sharan Ji Maharaj. Lo desarrolla AnujKeshari108 como proyecto educativo independiente y no comercial, y su propósito es ofrecer un compañero espiritual que responda en hindi en escritura devanagari, con apoyo de inglés y sánscrito.

El modelo parte de la familia Gemma 4 (arquitectura multimodal image-text-to-text de Google) y se ha entrenado con pares de preguntas y respuestas bilingües extraídos de discursos públicos mediante un pipeline de curación con cuatro agentes CrewAI. El resultado se ha fusionado en pesos bfloat16 de 9,30 GB, con una variante GGUF cuantizada publicada aparte para inferencia en CPU.

Es relevante como ejemplo de adaptación de dominio de un modelo base moderno a un caso de uso cultural y religioso muy específico, con un conjunto de datos construido de forma semi-automática y una aplicación web asociada (Samvaad AI) que combina el modelo con recuperación aumentada (RAG) sobre escrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (`Gemma4ForConditionalGeneration`), transformer multimodal image-text-to-text |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de los pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (max_seq_length usado en el entrenamiento) |
| Tipos de cuantizacion | bfloat16 (pesos fusionados), GGUF Q8_0 (8,03 GB) y Q4_K_M (5,34 GB); entrenamiento en 4-bit (bitsandbytes/QLoRA) |
| Idiomas soportados | hindi (devanagari), ingles y sanscrito (segun la model card) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (`model.safetensors`, 9,30 GB) y GGUF en el repo cuantizado |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-e4b-it`, un transformer multimodal de la familia Gemma 4 con pipeline image-text-to-text. El ajuste se realizó mediante QLoRA en 4 bits sobre la versión `unsloth/gemma-4-e4b-it-bnb-4bit`, con rango r = 16, lora_alpha = 16, lora_dropout = 0 y bias = "none". Los módulos objetivo fueron `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Los hiperparámetros incluyen max_seq_length = 4096, learning rate 2e-4 con planificador coseno, warmup_ratio = 0.05, optimizador adamw_8bit, weight_decay = 0.01, batch_size = 2 y acumulación de gradiente de 4. Tras el entrenamiento, los adaptadores se fusionaron en pesos bfloat16.

El conjunto de datos son pares de preguntas y respuestas bilingües de satsang, construidos a partir de discursos públicos mediante un pipeline de curación con cuatro agentes CrewAI (segmenter, question_refiner, discourse_extractor y critic). No se indica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La model card no menciona innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en hindi (devanagari), inglés y sánscrito, con registro devocional y tono de maestro espiritual.
- Respuestas de orientación espiritual y reflexión sobre escrituras, en particular el Bhagavad Gita.
- Formato de chat mediante plantilla Jinja (`chat_template.jinja`) con mensaje de sistema para fijar la persona.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque el ajuste se centra en texto.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento explícito.

## Casos de uso

- Compañero espiritual conversacional: el modelo mantiene diálogos multi-turno con un mensaje de sistema que define la persona del maestro, respondiendo en devanagari con tono de satsang; es adecuado porque el ajuste se hizo exactamente sobre ese dominio.
- Estudio de escrituras con RAG: la model card recomienda emparejarlo con un recuperador sobre escrituras para citar shlokas textuales, ya que la generación aislada puede fallar en números de versículo; sirve como capa de redacción sobre pasajes recuperados.
- Aplicación web de satsang (Samvaad AI): integrado en la demo pública del proyecto, que combina el modelo con recuperación documental para preguntas de devotos.
- Investigación en ajuste fino de dominio: como referencia reproducible de QLoRA en 4 bits sobre Gemma 4 con fusión a bfloat16 y publicación de GGUF, útil para estudiar pipelines de datos con agentes.
- Generación de contenido devocional en hindi: redacción de respuestas, paráfrasis o explicaciones de pasajes en devanagari para boletines o foros comunitarios.
- Evaluación de adaptación cultural y lingüística: caso de estudio para medir cómo un QLoRA pequeño desplaza el estilo de un modelo generalista hacia un registro religioso concreto.
- Despliegue en CPU con llama.cpp u Ollama: la variante GGUF Q4_K_M (5,34 GB) permite ejecutar el modelo en equipos sin GPU para prototipos y demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos bfloat16 ocupan 9,30 GB, por lo que se necesitan aproximadamente 10-12 GB de VRAM contando caché KV y overhead; con GGUF Q8_0 (8,03 GB) se reduce a unos 9-10 GB y con Q4_K_M (5,34 GB) a unos 6-7 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño de pesos, una RTX 4090 (24 GB) o una A100/H100 permiten ejecutar la versión bfloat16 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con la versión bfloat16 o Q8_0, y en tarjetas de 8 GB con Q4_K_M.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM`), llama.cpp y Ollama mediante el repo GGUF; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Guru Samvaad v10.4 | no disponible (base Gemma 4 e4b) | 4096 | Satsang espiritual en hindi/ingles/sanscrito | Gemma Terms of Use | Hugging Face + GGUF + demo web |
| google/gemma-4-e4b-it | no disponible | no disponible | Modelo generalista multimodal | Gemma Terms of Use | Hugging Face |
| AnujKeshari108/ai-guru-samvaad-v10-4-GGUF | no disponible | 4096 | Misma variante cuantizada para CPU | Gemma Terms of Use | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos de la misma categoría (ajustes de dominio espiritual en hindi) en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en citas: la generación aislada puede recordar mal números de versículo; la model card recomienda acompañarlo de un recuperador RAG sobre escrituras para shlokas textuales.
- Sesgos y persona: el modelo imita la voz de una persona real concreta; su uso debe respetar la imagen y la obra del maestro y evitar suplantaciones engañosas.
- Restricciones de licencia: los pesos heredan los Gemma Terms of Use, que imponen obligaciones de uso y distribución; el proyecto se declara no comercial y no afiliado a ningún ashram o trust.
- Ámbito: no es sustituto de consejo médico, psiquiátrico ni legal; no debe usarse para diagnóstico o tratamiento.
- Cobertura lingüística: el ajuste se centra en hindi y sánscrito; el rendimiento en otros idiomas no está documentado.
- Contexto limitado a 4096 tokens, suficiente para conversación pero no para documentos largos sin troceado.
- Proyecto con 59 descargas y 0 likes en el momento de la consulta: poca validación comunitaria y sin benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4
- Repo GGUF cuantizado: https://huggingface.co/AnujKeshari108/ai-guru-samvaad-v10-4-GGUF
- Repo de la aplicación: https://github.com/Cdbrain108/samvaad-ai
- Repo del ajuste fino: https://github.com/Cdbrain108/samvaad-gemma4-finetuned
- Demo en vivo: https://cdbrain108.github.io/samvaad-ai/
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
