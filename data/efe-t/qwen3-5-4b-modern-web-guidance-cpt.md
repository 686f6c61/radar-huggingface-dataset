# efe-T/Qwen3.5-4B-modern-web-guidance-CPT

## Resumen

Qwen3.5-4B Modern Web Guidance CPT es un ajuste fino por preentrenamiento continuado (continued pretraining, CPT) de parámetros completos sobre el backbone de lenguaje del checkpoint post-entrenado oficial Qwen3.5-4B, desarrollado por el usuario efe-T. El objetivo es especializar el modelo en la guía Modern Web Guidance de Google Chrome, un corpus de documentación sobre prácticas modernas de desarrollo web. El resultado es un modelo multimodal (image-text-to-text) que conserva la configuración, el tokenizador, la plantilla de chat, la torre de visión y los tensores MTP del modelo base, pero con los pesos del backbone de texto modificados por el preentrenamiento.

El modelo tiene 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y se distribuye en formato safetensors bajo licencia Apache 2.0. El entrenamiento se realizó sobre un corpus pequeño: 298 documentos y 518.515 tokens originales, con 518.217 objetivos de predicción procesados en un solo epoch (paso 85). Es, por tanto, un ajuste ligero y de nicho, no un modelo nuevo desde cero.

Su relevancia es acotada: sirve como experimento de especialización en documentación web moderna sobre una base multimodal reciente, pero no se han publicado benchmarks de retención de razonamiento ni de capacidades generales, y el número de descargas es muy bajo (30). Debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; incluye torre de visión y tensores MTP |
| Parámetros totales | 4.659.865.088 (~4,66 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint post-entrenado oficial Qwen3.5-4B y aplica un preentrenamiento continuado de parámetros completos únicamente sobre el backbone de lenguaje. La configuración del modelo, el tokenizador, la plantilla de chat, la torre de visión y los tensores MTP se conservan del checkpoint original; la torre de visión y los tensores MTP se copian sin modificar porque el objetivo de predicción de siguiente token sobre texto no ejercita esas ramas. No se usaron adaptadores (LoRA u otros): es un ajuste completo.

El entrenamiento empleó predicción causal estándar de siguiente token con Transformers Trainer, precisión mixta BF16 con actualizaciones de parámetros en FP32, AdamW con estados del optimizador en 8 bits, tasa de aprendizaje constante de 1e-6 y una única GPU NVIDIA H100 de 80 GB. El corpus contiene 298 documentos y 518.515 tokens originales procedentes del texto fuente de Google Chrome Modern Web Guidance, conservando Markdown nativo, ejemplos de código y repeticiones. El checkpoint publicado corresponde al paso 85, epoch 1.0000, con 518.217 objetivos de predicción procesados. Los conjuntos de evaluación, soluciones de referencia y archivos de corrección quedaron fuera del corpus de entrenamiento. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá de la herencia de la arquitectura base.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de visión copiada del checkpoint original.
- Conocimiento especializado en la guía Modern Web Guidance de Google Chrome, incluyendo Markdown y ejemplos de código del corpus.
- Razonamiento y código: presumiblemente heredados del modelo base, aunque la retención de razonamiento no ha sido evaluada por el autor.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el autor no declara idiomas).
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de documentación web: responder preguntas sobre prácticas modernas de desarrollo web (APIs del navegador, guías de Chrome) usando el conocimiento inyectado en el preentrenamiento continuado, con ejemplos de código en Markdown.
- Generación de snippets de código web: producir ejemplos de código alineados con la guía Modern Web Guidance para tareas de frontend, aprovechando que el corpus conserva ejemplos de código nativos.
- Revisión de compatibilidad y buenas prácticas: analizar fragmentos de código web y señalar desviaciones respecto a las recomendaciones modernas documentadas en el corpus.
- Chat técnico multi-turno para desarrolladores: mantener conversaciones con contexto sobre APIs web, apoyándose en la plantilla de chat original de Qwen3.5.
- Prototipado de asistentes con entrada de imagen: al conservar la torre de visión, puede emplearse en escenarios que combinen capturas de pantalla de interfaces web con preguntas textuales, aunque la especialización del corpus es solo textual.
- Base para nuevos ajustes de nicho: servir como punto de partida (con licencia Apache 2.0) para preentrenamientos continuados adicionales sobre documentación técnica, dado su bajo coste de entrenamiento (un solo epoch, 85 pasos).
- Experimentación académica sobre CPT: estudiar el efecto de un corpus pequeño y especializado sobre un modelo multimodal reciente, con trazabilidad de corpus (manifiesto con rutas y hashes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la retención de razonamiento no ha sido evaluada ("Reasoning retention has not been benchmarked").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (4,66 mil millones de parámetros), en BF16 los pesos ocupan aproximadamente 9,3 GB; en FP16, lo mismo; en cuantización de 8 bits, unos 4,7 GB; en 4 bits, unos 2,3 GB. Estas cifras son estimaciones por tamaño y no datos publicados por el autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H100 de 80 GB. Para inferencia, una GPU con al menos 16-24 GB de VRAM en precisión completa resulta razonable por tamaño, aunque no está verificado por el autor.
- ¿Cabe en GPU de consumo? Por tamaño, sí es probable en tarjetas con 12-24 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantización, pero no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI; al publicarse solo en safetensors, sería necesario convertir a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Modern Web Guidance CPT (efe-T) | ~4,66 mil M | no disponible | Documentación web moderna (CPT) | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3.5-4B (base) | ~4,66 mil M (según este derivado) | no disponible | Generalista multimodal | Apache 2.0 | Hugging Face (oficial) |
| Alternativas de ~4B especializadas en código | no disponible | no disponible | Código / web | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría. La comparación más directa es con el checkpoint base Qwen3.5-4B, del que este modelo solo difiere en los pesos del backbone de texto.

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (298 documentos, 518.515 tokens, un solo epoch, 85 pasos): el efecto de especialización es limitado y puede no generalizar fuera de la guía Modern Web Guidance.
- Retención de razonamiento no evaluada: el preentrenamiento continuado puede degradar capacidades generales del modelo base; el autor no aporta benchmarks.
- La torre de visión y los tensores MTP no fueron entrenados (se copiaron del checkpoint original), por lo que las capacidades multimodales no se han adaptado al nuevo corpus.
- Idiomas soportados no declarados: no hay garantía de comportamiento multilingüe más allá de lo heredado del modelo base.
- Longitud de contexto no documentada en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; mayor si se le consulta sobre APIs web no cubiertas por el corpus.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar las condiciones del checkpoint base y del corpus fuente (Google Chrome Modern Web Guidance, también Apache 2.0 según el autor).
- Modelo con muy poca tracción (30 descargas, 0 likes, creado y actualizado el mismo día): no hay validación comunitaria ni informes de uso en producción.
- No se documentan cuantizaciones ni formatos alternativos (GGUF), lo que limita el despliegue en entornos ligeros sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/efe-T/Qwen3.5-4B-modern-web-guidance-CPT
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Corpus fuente (Google Chrome Modern Web Guidance): https://github.com/GoogleChrome/modern-web-guidance-src/tree/562019ef7f4d5931373e74111b35c99621ee726f
