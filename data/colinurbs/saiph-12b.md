# colinurbs/Saiph-12B

## Resumen

Saiph-12B es un modelo de lenguaje orientado a roleplay y conversación, publicado por el usuario colinurbs en Hugging Face. Se trata de un destilado por logits (logit distillation) del modelo TheDrummer/Orion-26B-A4B-v1.1 sobre la base de google/gemma-4-12B-it, de modo que hereda el comportamiento conversacional del modelo docente pero con un tamaño mucho menor, apto para despliegue en hardware más modesto.

El modelo cuenta con 11.907.350.576 parámetros (aproximadamente 11,9 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio. El repositorio ocupa 53,6 GB e incluye pesos en safetensors y cuantizaciones GGUF con ficheros imatrix, lo que facilita su ejecución en entornos de consumo mediante llama.cpp u Ollama. La ficha técnica no documenta la longitud de contexto, los idiomas soportados ni la licencia, por lo que estos datos deben tratarse como no disponibles.

Su relevancia radica en que condensa las capacidades de un modelo MoE de 26B parámetros (con 4B activos según la nomenclatura A4B) en un transformer denso de 12B, manteniendo el estilo de escritura creativa y diálogo de Orion. Está pensado para aplicaciones de rol conversacional, narrativa interactiva y asistentes con personalidad definida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de un MoE sobre base densa Gemma 4) |
| Parámetros totales | 11.907.350.576 (≈11,9B) |
| Parámetros activos | no disponible (el modelo es denso; el docente era MoE con 4B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (incluye ficheros imatrix); safetensors en precisión nativa |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Saiph-12B es un modelo denso basado en google/gemma-4-12B-it, sobre el que se aplicó un proceso de destilación por logits tomando como docente TheDrummer/Orion-26B-A4B-v1.1. El docente es un modelo de mezcla de expertos (MoE) de 26B parámetros con 4B activos, especializado en roleplay; la destilación transfiere la distribución de probabilidad del docente al alumno, de forma que el modelo de 12B reproduce el estilo y las preferencias del de 26B con un coste de inferencia menor.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. La model card únicamente indica la técnica de destilación y el propósito (roleplay). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y narrativo, con énfasis en roleplay y diálogo multi-turno.
- Escritura creativa: ficción, descripciones de personajes y continuidad narrativa.
- Mantenimiento de personalidad y estilo consistentes a lo largo de una conversación.
- Capacidades de razonamiento y código: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Roleplay conversacional: el modelo está entrenado específicamente para mantener personajes con voz consistente, por lo que es adecuado para chatbots de entretenimiento y juegos de rol por texto.
- Narrativa interactiva: puede generar tramas ramificadas y responder a las decisiones del usuario manteniendo coherencia con el mundo ficticio establecido.
- Asistentes con personalidad definida: útil para aplicaciones donde se requiere un tono y un carácter concretos (por ejemplo, tutores con estilo propio o compañeros virtuales).
- Generación de diálogos para guiones y videojuegos: permite producir conversaciones entre personajes con matices de estilo gracias a la destilación del docente Orion.
- Prototipado de experiencias conversacionales: al ser un modelo de 12B con cuantizaciones GGUF, se puede desplegar localmente para iterar rápido sobre prompts y personajes.
- Fine-tuning posterior: su tamaño y formato safetensors lo hacen manejable para ajuste fino con LoRA en una sola GPU de gama alta, partiendo de una base ya alineada hacia el diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 24 GB solo para pesos, más overhead de contexto; requiere GPU de 40-80 GB para margen cómodo.
- Cuantización Q8: aproximadamente 12-13 GB de VRAM.
- Cuantización Q4: aproximadamente 7-8 GB de VRAM, viable en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para precisión completa; RTX 4090 (24 GB) para FP16 ajustado o Q8; RTX 3090/4080 para Q4/Q5.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 en tarjetas de 8-12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM o TGI para safetensors si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiph-12B | ≈11,9B | no disponible | Roleplay (destilado) | no disponible | Hugging Face |
| TheDrummer/Orion-26B-A4B-v1.1 | 26B (4B activos) | no disponible | Roleplay (MoE) | no disponible | Hugging Face |
| google/gemma-4-12B-it | ≈12B | no disponible | Propósito general (instruct) | no disponible | Hugging Face |

La comparación se limita a los modelos documentados en la información disponible; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es un modelo especializado en roleplay: su comportamiento fuera de ese dominio (razonamiento formal, matemáticas, código) no está documentado y puede ser inferior al de modelos de propósito general.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en afirmaciones factuales dentro de conversaciones creativas.
- No se documentan sesgos conocidos, pero al derivar de un modelo base de gran escala puede heredar sesgos de sus datos de entrenamiento.
- Idiomas soportados no disponibles: no se garantiza un rendimiento adecuado fuera del idioma principal de entrenamiento.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial, ya que las condiciones de gemma-4-12B-it y de Orion pueden imponer restricciones.
- Longitud de contexto no documentada: conviene validar empíricamente el comportamiento en conversaciones largas antes de usarlo en producción.
- El autor indica que existe una versión más reciente (Saiph 12B v1.1), por lo que esta versión puede quedar sin mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colinurbs/Saiph-12B
- Versión más reciente: https://huggingface.co/colinurbs/Saiph-12B-v1.1
- Modelo docente: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
