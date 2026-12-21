# cody-li/gemma4-31b-atc-finetune-32-64-v3-merged-16bit

## Resumen

`cody-li/gemma4-31b-atc-finetune-32-64-v3-merged-16bit` es un ajuste fino (fine-tuning) del modelo multimodal Gemma 4 de 31B en su variante instruct, partiendo del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/gemma-4-31B-it-unsloth-bnb-4bit`). El modelo resultante se ha fusionado (merged) y exportado en precisión de 16 bits, con un total de 31.273.088.876 parámetros y un repositorio de 62,6 GB. Lo publica el usuario cody-li bajo licencia Apache 2.0.

El pipeline declarado es `image-text-to-text`, lo que indica que conserva la capacidad multimodal de entrada (imagen y texto) del modelo base Gemma 4. El sufijo `atc-finetune-32-64-v3` sugiere un ajuste orientado a una tarea o dominio concreto (posiblemente "ATC", aunque la model card no lo detalla), con una configuración de entrenamiento de 32 a 64 pasos o épocas y versión 3.

La relevancia de esta ficha es limitada: se trata de un modelo derivado de un base ampliamente conocido (Gemma 4), con cero descargas y cero likes en el momento de la consulta, y una model card mínima que no documenta datos de entrenamiento, benchmarks ni casos de uso específicos. Es útil como referencia de un checkpoint fusionado en 16 bits listo para inferencia con transformers, pero no aporta innovaciones técnicas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), detalles de capas no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en 16 bits (merged-16bit); el base de partida estaba en 4 bits (bnb-4bit) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 de 31B en su variante instruct, un transformer multimodal capaz de procesar entradas de imagen y texto (`image-text-to-text`). No se dispone de información sobre el número de capas, dimensiones de atención, mecanismo de atención (estándar o lineal) ni sobre innovaciones específicas de la arquitectura, ya que la model card no las documenta.

El entrenamiento se realizó mediante ajuste fino con Unsloth y la librería TRL de Hugging Face, según indica la propia model card ("trained 2x faster with Unsloth"). El checkpoint de partida fue `unsloth/gemma-4-31B-it-unsloth-bnb-4bit`, es decir, una versión cuantizada en 4 bits del Gemma 4 instruct de 31B. Tras el ajuste, los pesos se fusionaron y se exportaron en 16 bits. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO en esta fase de ajuste. El nombre del repositorio (`atc-finetune-32-64-v3`) sugiere un entrenamiento con 32 a 64 pasos o épocas y una tercera iteración, pero es una inferencia no confirmada por la documentación.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 instruct.
- Procesamiento de entradas multimodales imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código y matemáticas: capacidades del base Gemma 4, no verificadas específicamente tras el ajuste.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Preguntas y respuestas sobre imágenes en inglés: el pipeline `image-text-to-text` permite enviar una imagen junto con una pregunta y obtener una respuesta textual, adecuado para tareas de descripción, extracción de información o VQA básica.
- Asistente conversacional especializado en un dominio concreto ("ATC"): si el ajuste se orientó a un dominio específico, el modelo puede usarse como chatbot de soporte para ese ámbito, aunque la model card no detalla cuál es.
- Prototipado de aplicaciones multimodales con transformers: al estar en formato safetensors y 16 bits, se puede cargar directamente con la librería transformers para experimentación en investigación.
- Generación de descripciones o resúmenes de contenido visual: útil para indexar o etiquetar imágenes en inglés.
- Evaluación comparativa de ajustes finos sobre Gemma 4: sirve como referencia para investigadores que quieran medir el efecto de un fine-tuning con Unsloth sobre el base cuantizado.
- Integración en pipelines de TGI (text-generation-inference): el tag `text-generation-inference` y `endpoints_compatible` indican compatibilidad con despliegues de inferencia gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 62-64 GB solo para pesos (31,27B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (2× RTX 4090 24GB o 2× A6000 48GB) para inferencia en 16 bits.
- En consumer GPU: no cabe en una sola RTX 4090 en 16 bits; sería necesario cuantizar a 8 bits (~32 GB) o 4 bits (~16-18 GB) para caber en una RTX 4090 o RTX 3090, o repartir entre varias GPUs.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (tag declarado), y potencialmente vLLM o llama.cpp si se generan conversiones GGUF/AWQ (no confirmado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cody-li/gemma4-31b-atc-finetune-32-64-v3-merged-16bit | 31,27B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-31B-it-unsloth-bnb-4bit (base) | ~31B | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 31B instruct (modelo original de Google) | ~31B | no disponible | Apache 2.0 (según la ficha) | Hugging Face / Google |

La comparativa con otros modelos de la misma categoría (p. ej. Llama 3.1 70B, Qwen 2.5 32B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Model card mínima: no documenta datos de entrenamiento, benchmarks ni evaluación, por lo que el rendimiento real tras el ajuste es desconocido.
- Sesgos: hereda los sesgos del modelo base Gemma 4, no evaluados en esta versión.
- Riesgo de alucinación: presente como en cualquier LLM; no hay evaluación específica.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4 de Google, que puede imponer restricciones adicionales de uso aceptable.
- Cero descargas y cero likes: no hay evidencia comunitaria de uso ni validación externa.
- El nombre del repositorio sugiere un ajuste específico ("ATC") sin documentar; usar en producción sin evaluación propia es arriesgado.
- El proceso de fusión desde un base cuantizado en 4 bits a 16 bits puede introducir degradación respecto al Gemma 4 original en 16 bits, no medida en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-31b-atc-finetune-32-64-v3-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
