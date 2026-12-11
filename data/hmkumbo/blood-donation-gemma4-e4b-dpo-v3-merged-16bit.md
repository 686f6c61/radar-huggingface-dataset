# HMkumbo/blood-donation-gemma4-e4b-dpo-v3-merged-16bit

## Resumen

blood-donation-gemma4-e4b-dpo-v3-merged-16bit es un ajuste fino (fine-tuning) del modelo Gemma 4 E4B, desarrollado por el usuario HMkumbo y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en el dominio de la donación de sangre, según indica su nombre, y se ha entrenado mediante la técnica DPO (Direct Preference Optimization) sobre una base Gemma 4 E4B, para después fusionar los pesos resultantes en precisión de 16 bits.

El modelo cuenta con aproximadamente 8.000 millones de parámetros totales (7.996.156.490 según los pesos en safetensors) y está orientado a tareas multimodales de imagen-texto a texto (pipeline image-text-to-text), lo que sugiere capacidad para procesar tanto texto como imágenes. El repositorio ocupa 16 GB, coherente con pesos en FP16/BF16 sin cuantizar.

La relevancia de este modelo es limitada en el panorama general: se trata de un ajuste fino de nicho, con cero descargas y cero likes en el momento de la consulta, y con una model card mínima que no aporta detalles sobre datos de entrenamiento, benchmarks ni evaluación. Es útil como ejemplo de fine-tuning con Unsloth y TRL sobre arquitecturas Gemma, pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B, imagen-texto a texto) |
| Parámetros totales | 7.996.156.490 (~8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4 E4B, una arquitectura transformer multimodal de la familia Gemma de Google, adaptada para entrada de imagen y texto y salida de texto. El autor ha aplicado un ajuste fino supervisado seguido de DPO (Direct Preference Optimization) para alinear las respuestas hacia el dominio de donación de sangre, y posteriormente ha fusionado los pesos (merged) en precisión de 16 bits. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según la model card, lo que permitió un entrenamiento aproximadamente 2 veces más rápido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF adicional ni innovaciones técnicas específicas más allá del flujo estándar de fine-tuning con DPO y fusión de pesos. La model card no documenta hiperparámetros, épocas ni tamaño del conjunto de preferencias.

## Capacidades

- Generación de texto conversacional en inglés, orientada al dominio de donación de sangre.
- Procesamiento multimodal imagen-texto a texto (pipeline image-text-to-text), según los tags del repositorio.
- Ajuste por preferencias (DPO) para alinear respuestas con el dominio objetivo.
- Compatibilidad con text-generation-inference (TGI) y transformers.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): visión inferida por el pipeline, no documentada explícitamente.

## Casos de uso

- Atención a donantes de sangre: el modelo puede gestionar conversaciones multi-turno sobre requisitos, elegibilidad y preparación para la donación, aprovechando el ajuste DPO para respuestas alineadas con el dominio.
- Educación y concienciación sobre donación: generación de respuestas informativas a preguntas frecuentes de donantes potenciales, con un tono adecuado aprendido del ajuste por preferencias.
- Triaje informativo de elegibilidad: el modelo puede responder preguntas sobre criterios básicos de elegibilidad (edad, peso, intervalos entre donaciones) siempre que se valide contra fuentes oficiales.
- Asistente para personal de centros de donación: apoyo en la redacción de respuestas a consultas recurrentes, reduciendo carga en atención telefónica.
- Procesamiento de formularios o imágenes relacionadas con donación: gracias a su naturaleza imagen-texto, podría emplearse para interpretar documentos o capturas en el contexto del dominio.
- Prototipado de chatbots de nicho sanitario: base para experimentar con fine-tuning DPO en dominios regulados, sirviendo como ejemplo reproducible con Unsloth y TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 20-24 GB para contexto moderado).
- VRAM estimada en cuantización 8 bits: ~8-9 GB; en 4 bits: ~4-5 GB (estimaciones, no verificadas para este modelo).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16 con contexto limitado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 con contexto reducido, y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (verificar compatibilidad con arquitectura Gemma 4), llama.cpp/Ollama (requiere conversión a GGUF, no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| blood-donation-gemma4-e4b-dpo-v3-merged-16bit | ~8B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning de nicho, sin benchmarks |
| Gemma 2 9B (Google) | 9B | 8K | Gemma Terms | Amplia | Modelo base generalista, con evaluación pública |
| Llama 3.1 8B (Meta) | 8B | 128K | Llama 3.1 Community License | Amplia | Generalista, con benchmarks publicados |
| Qwen2.5 7B (Alibaba) | 7B | 128K | Apache 2.0 | Amplia | Generalista, multilingüe |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes: no ha sido validado por la comunidad ni evaluado con benchmarks públicos.
- Model card mínima: no documenta datos de entrenamiento, hiperparámetros, evaluación ni limitaciones conocidas.
- Riesgo de alucinación elevado en un dominio sanitario: las respuestas sobre elegibilidad o seguridad de donación deben validarse contra fuentes oficiales.
- Sesgos potenciales heredados del modelo base Gemma 4 y del dataset de ajuste, no documentados.
- Soporte limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada; puede ser insuficiente para conversaciones largas o documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede tener términos adicionales que conviene revisar.
- No apto para uso clínico o diagnóstico sin supervisión profesional y validación regulatoria.
- El nombre del modelo base coincide con el propio ID del repositorio, lo que sugiere una cadena de fine-tuning poco documentada.

## Enlaces

- Hugging Face: https://huggingface.co/HMkumbo/blood-donation-gemma4-e4b-dpo-v3-merged-16bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
