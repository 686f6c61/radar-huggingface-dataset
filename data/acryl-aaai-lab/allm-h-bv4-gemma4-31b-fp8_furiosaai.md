# acryl-aaai-lab/ALLM.H-Bv4-Gemma4-31B-FP8_FuriosaAI

## Resumen

ALLM.H-Bv4-Gemma4-31B-FP8_FuriosaAI es un modelo multimodal de generación de texto e imagen-a-texto desarrollado por acryl-aaai-lab, especializado en el dominio médico y en el examen de licencia médica coreano (KMLE). Se trata de una cuantización en FP8 del modelo base ALLM.H-Bv4-Gemma4-31B-BF16_FuriosaAI, que a su vez deriva de la familia Gemma 4 de Google, con aproximadamente 31.273 millones de parámetros totales. El modelo está orientado a aplicaciones sanitarias y conversacionales en coreano e inglés.

La relevancia de esta variante radica en su compresión a FP8 mediante `compressed-tensors` y `llm-compressor`, lo que reduce el tamaño del repositorio a 33,3 GB frente a los pesos BF16 originales, facilitando el despliegue en hardware con memoria limitada. El sufijo "FuriosaAI" sugiere compatibilidad o adaptación para aceleradores de FuriosaAI. El acceso al modelo está restringido (gated) y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors / llm-compressor) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Gemma (acceso restringido, requiere aceptación) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Gemma 4 y sigue una arquitectura transformer multimodal capaz de procesar entradas de imagen y texto (`image-text-to-text`). La variante aquí descrita es una cuantización FP8 del checkpoint BF16 `ALLM.H-Bv4-Gemma4-31B-BF16_FuriosaAI`, realizada con `llm-compressor` y el formato `compressed-tensors`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La especialización médica y el enfoque en el examen KMLE indican un ajuste fino orientado al dominio sanitario coreano, aunque los detalles concretos del proceso de ajuste no están disponibles. El sufijo "FuriosaAI" apunta a una adaptación para el hardware de aceleradores de FuriosaAI, si bien no se especifican los detalles técnicos de dicha integración.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Razonamiento y respuesta a preguntas en el dominio médico, con especial orientación al examen de licencia médica coreano (KMLE).
- Aplicaciones sanitarias y de atención al paciente (`healthcare`).
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Formación y preparación del examen KMLE: el modelo puede generar preguntas tipo test, explicar conceptos médicos y resolver casos clínicos en coreano, aprovechando su ajuste específico al dominio.
- Asistencia clínica documental: interpretación de imágenes médicas acompañadas de texto para generar descripciones o resúmenes orientativos, gracias a su capacidad imagen-a-texto.
- Atención al paciente en coreano: gestión de conversaciones multi-turno con terminología sanitaria, adecuado por su entrenamiento en el dominio médico.
- Traducción y adaptación de contenido sanitario entre coreano e inglés: el soporte bilingüe permite trasladar material clínico entre ambos idiomas.
- Sistemas de triaje o cuestionarios médicos automatizados: generación de preguntas de seguimiento y clasificación de síntomas en un contexto conversacional.
- Investigación y educación médica: generación de resúmenes de literatura clínica o material didáctico en coreano, con la ventaja de la cuantización FP8 para reducir requisitos de memoria en entornos de investigación.
- Despliegue en infraestructura FuriosaAI: integración en entornos con aceleradores de FuriosaAI gracias a la adaptación indicada por el sufijo del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 de ~31,3 B parámetros, el modelo ocupa aproximadamente 33,3 GB en disco; en memoria se estima un requisito cercano a 32-35 GB para los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, se requerirían GPU con 40-80 GB de VRAM (por ejemplo, A100 40/80 GB, H100) o aceleradores FuriosaAI.
- Cabe en consumer GPU: no de forma nativa; una RTX 4090 (24 GB) no es suficiente para los pesos FP8 completos sin técnicas adicionales de offloading.
- Opciones de despliegue: compatible con `transformers` y `endpoints_compatible`; no se especifican vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALLM.H-Bv4-Gemma4-31B-FP8_FuriosaAI | ~31,3 B | No disponible | Gemma (gated) | Hugging Face (acceso restringido) |
| ALLM.H-Bv4-Gemma4-31B-BF16_FuriosaAI (base) | ~31,3 B | No disponible | Gemma (gated) | Hugging Face |
| Gemma 4 31B (familia base) | ~31 B | No disponible | Gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre el modelo FP8 y su base BF16 es la cuantización, que reduce el tamaño de los pesos a costa de una posible pérdida de precisión numérica.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia Gemma en Hugging Face para descargar el modelo.
- Licencia Gemma: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de desplegar en producción.
- Idiomas limitados a coreano e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información médica incorrecta; en un contexto sanitario esto supone un riesgo crítico que exige supervisión humana.
- Dominio médico: el ajuste específico al KMLE puede reducir la generalización fuera del ámbito sanitario coreano.
- Cuantización FP8: puede introducir degradación de precisión respecto al modelo BF16 original.
- No se dispone de información sobre sesgos conocidos, longitud de contexto ni detalles de entrenamiento.
- No se especifican capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos sin verificación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/acryl-aaai-lab/ALLM.H-Bv4-Gemma4-31B-FP8_FuriosaAI
- Modelo base: https://huggingface.co/acryl-aaai-lab/ALLM.H-Bv4-Gemma4-31B-BF16_FuriosaAI
