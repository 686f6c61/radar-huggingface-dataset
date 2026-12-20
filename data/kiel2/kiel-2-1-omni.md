# kiel2/Kiel-2.1-Omni

## Resumen

Kiel-2.1-Omni es un modelo multimodal de 2.089.297.547 parámetros (aproximadamente 2,09 mil millones) publicado por el usuario kiel2 en Hugging Face, obtenido mediante un ajuste fino con currículo personalizado sobre el modelo base deepseek-ai/Janus-Pro-1B. El autor lo presenta como un modelo de doble modalidad que combina generación de imágenes texto-a-imagen y comprensión visual conversacional (image understanding y chat multimodal), con pesos ya fusionados tras un proceso de LoRA merging.

El modelo se distribuye en formatos de 16 bits y 4 bits, con licencia Apache 2.0, y se carga mediante la librería transformers usando clases del paquete janus (MultiModalityCausalLM y VLChatProcessor) con trust_remote_code activado. Su relevancia actual radica en que ofrece un pipeline unificado de visión y generación de imágenes en un tamaño compacto de unos 2.000 millones de parámetros, lo que permite desplegarlo en GPUs de consumo con cuantización de 4 bits.

No obstante, la información pública disponible es escasa: el repositorio tiene 180 descargas y 1 like, el tamaño del repo es de 49,7 GB (lo que sugiere la presencia de múltiples checkpoints o artefactos auxiliares), y no se documentan idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Janus-Pro-1B (MultiModalityCausalLM); detalles internos no disponibles |
| Parámetros totales | 2.089.297.547 (aproximadamente 2,09 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 16 bits (float16) y 4 bits (BitsAndBytes NF4 con doble cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo deriva de deepseek-ai/Janus-Pro-1B, un modelo multimodal de DeepSeek que separa el procesamiento de comprensión visual y la generación de imágenes mediante representaciones visuales desacopladas. Kiel-2.1-Omni se ha obtenido mediante ajuste fino con un "currículo personalizado" (custom curriculum) y posterior fusión de adaptadores LoRA (etiqueta lora-merged), lo que indica que el autor entrenó adaptadores de bajo rango y los integró en los pesos base.

La inferencia se realiza con la clase MultiModalityCausalLM y el procesador VLChatProcessor del paquete janus, con trust_remote_code habilitado. Para la generación de imágenes, el modelo genera tokens de imagen de forma autorregresiva a partir de un prompt de texto formateado con etiquetas especiales (image_start_tag). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales más allá de la fusión de LoRA y la cuantización de 4 bits.

## Capacidades

- Generación de texto conversacional en formato multi-turno (roles User y Assistant).
- Comprensión de imágenes (image understanding): descripción de escenas, estilos arquitectónicos, iluminación y otros atributos visuales.
- Generación de imágenes texto-a-imagen de forma autorregresiva mediante tokens de imagen.
- Chat multimodal que combina una imagen de entrada con una consulta textual.
- Procesamiento de conversaciones con plantillas SFT (apply_sft_template_for_multi_turn_prompts).
- Cuantización de 4 bits para reducir el consumo de memoria en inferencia.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni capacidades multilingües específicas.

## Casos de uso

- Descripción automática de imágenes para catálogos de producto: el modelo recibe una imagen y una consulta textual y devuelve una descripción detallada de estilo, iluminación y composición, útil para generar metadatos de fichas de producto.
- Generación de ilustraciones a partir de prompts descriptivos: el pipeline de texto-a-imagen permite crear imágenes conceptuales para prototipos, presentaciones o contenidos editoriales sin depender de servicios externos.
- Asistente visual conversacional: integrado en una interfaz de chat, el modelo mantiene conversaciones multi-turno con imágenes adjuntas, adecuado para soporte técnico que requiera interpretar capturas de pantalla o fotografías.
- Accesibilidad: generación de descripciones textuales de imágenes para usuarios con discapacidad visual, aprovechando la capacidad de image understanding.
- Enriquecimiento de datasets: el modelo puede etiquetar imágenes con descripciones textuales para construir corpus de entrenamiento de otros modelos de visión.
- Prototipado rápido de aplicaciones multimodales: al ser un modelo de unos 2.000 millones de parámetros con cuantización de 4 bits, permite experimentar en una única GPU de consumo con un pipeline unificado de visión y generación.
- Moderación de contenido visual: análisis de imágenes para detectar atributos o escenas específicas mediante consultas textuales dirigidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 4,2 GB solo para pesos (2,09 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 8-12 GB de VRAM.
- VRAM estimada en 4 bits (NF4 con doble cuantización): aproximadamente 1,1-1,5 GB para pesos, con overhead adicional; cabe en GPUs de consumo de 6-8 GB.
- GPUs recomendadas: RTX 4090, RTX 3090, A100, H100 para 16 bits; RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores para 4 bits.
- Cabe en GPU de consumo: sí, especialmente con cuantización de 4 bits.
- Opciones de despliegue: transformers con BitsAndBytesConfig (4 bits) o float16; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2.1-Omni | 2,09 mil millones | No disponible | Texto, visión, generación de imágenes | Apache 2.0 | Hugging Face (180 descargas) |
| Janus-Pro-1B (modelo base) | No disponible en la información | No disponible | Texto, visión, generación de imágenes | No disponible en la información | Hugging Face (deepseek-ai) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con el modelo base Janus-Pro-1B de DeepSeek, del que Kiel-2.1-Omni es un ajuste fino. No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un ajuste fino sobre Janus-Pro-1B hereda los posibles sesgos del modelo base y de los datos de ajuste, que no se describen.
- Riesgo de alucinación: no cuantificado; como modelo generativo de 2.000 millones de parámetros, es esperable una tasa de alucinación mayor que en modelos de mayor tamaño.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con entradas largas.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene verificar las obligaciones de la licencia del modelo base Janus-Pro-1B, no detalladas en la información disponible.
- El repositorio tiene un tamaño de 49,7 GB, muy superior a los pesos de un modelo de 2.000 millones de parámetros, lo que sugiere artefactos adicionales (posibles checkpoints intermedios o cuantizaciones); conviene revisar el contenido antes de descargar.
- El modelo requiere trust_remote_code=True, lo que implica ejecutar código remoto del repositorio; es una advertencia de seguridad relevante en producción.
- El bajo número de descargas (180) y likes (1) indica que el modelo no ha sido ampliamente validado por la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2.1-Omni
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-1B
