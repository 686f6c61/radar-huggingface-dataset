# meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF

## Resumen

Backup2026-12-08-Lffyfx-Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF es una cuantización en formato GGUF de un modelo derivado de Qwen3.5-35B-A3B, una arquitectura de mezcla de expertos (MoE) multimodal con capacidades de visión, publicada por el usuario meltingfeet en Hugging Face. El modelo base es HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive, una variante "uncensored" (sin las restricciones de alineación habituales) del Qwen3.5-35B-A3B original.

El modelo cuenta con 34.660.610.688 parámetros totales según los metadatos del Hub, lo que confirma su naturaleza MoE con aproximadamente 35B de parámetros totales (y presumiblemente ~3B activos, dado el sufijo "A3B", aunque este dato no está confirmado en la información proporcionada). Su pipeline es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto. Está orientado a usos conversacionales, con soporte declarado para inglés, chino y multilingüe.

Su relevancia radica en combinar tres características poco frecuentes en un mismo artefacto: arquitectura MoE eficiente, capacidades de visión y una variante sin censura, todo en formato GGUF cuantizado listo para inferencia local. El acceso está restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, tipo transformer; detalles internos no disponibles |
| Parámetros totales | 34.660.610.688 (~35B) |
| Parámetros activos | No disponible (el sufijo "A3B" sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF con variante BF16 (según nombre del repo); no se detallan otros niveles Q4/Q5/Q8 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 70,3 GB) |
| Pipeline | image-text-to-text |
| Modelo base | HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive |
| Acceso | Restringido (gated) |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-15 |

## Arquitectura y entrenamiento

La arquitectura es de mezcla de expertos (MoE) con capacidades multimodales, según los tags del repositorio (`moe`, `vision`, `multimodal`, `image-text-to-text`). El modelo deriva de Qwen3.5-35B-A3B, del cual hereda la estructura MoE; sin embargo, la información proporcionada no detalla el número de expertos, la dimensión de los mismos ni la estrategia de enrutamiento.

El entrenamiento del modelo base original (Qwen3.5-35B-A3B) no está descrito en la información disponible. La variante de la que deriva este GGUF es una versión "uncensored" creada por HauhauCS, lo que implica un proceso de ajuste (probablemente fine-tuning o abliteration) destinado a eliminar o reducir los mecanismos de rechazo y las restricciones de contenido del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El tag `arxiv:2605.29843` sugiere la existencia de un artículo asociado, pero no se ha incluido su contenido en la información disponible.

La cuantización a GGUF en BF16 (según el nombre del repositorio) permite la ejecución en motores de inferencia locales compatibles con este formato, como llama.cpp u Ollama, manteniendo la precisión de BF16 en lugar de comprimir a 4 o 8 bits.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`), lo que permite describir imágenes, responder preguntas sobre ellas y combinar contexto visual con texto.
- Razonamiento y generación de código: capacidades heredadas de la familia Qwen3.5, aunque no se detallan benchmarks específicos en la información disponible.
- Soporte multilingüe declarado para inglés, chino y otros idiomas (tag `multilingual`).
- Comportamiento "uncensored": el ajuste de HauhauCS reduce los rechazos ante solicitudes que el modelo original bloquearía, lo que puede ser relevante para investigación sobre alineación o para aplicaciones con requisitos de contenido permisivos.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue mediante APIs compatibles con el formato de Hugging Face.
- No se menciona soporte explícito de tool calling, function calling, modo de razonamiento (etiquetas think) ni capacidades de audio en la información disponible.

## Casos de uso

- Investigación sobre alineación y censura en modelos de lenguaje: el modelo permite estudiar el comportamiento de una variante "uncensored" frente a la versión original, comparando tasas de rechazo y calidad de respuesta en el mismo conjunto de prompts.
- Análisis de imágenes con descripción textual: gracias al pipeline image-text-to-text, puede emplearse para generar descripciones detalladas de imágenes, extraer información de capturas o documentos escaneados y responder preguntas visuales en aplicaciones de accesibilidad.
- Asistentes conversacionales locales: al estar en formato GGUF, puede desplegarse en estaciones de trabajo con GPU de consumo para prototipar chatbots multi-turno sin depender de servicios en la nube.
- Generación de contenido creativo sin restricciones temáticas: útil en entornos de escritura creativa o guiones donde las restricciones de seguridad del modelo original resultan limitantes, siempre que el uso cumpla con la legislación aplicable.
- Evaluación comparativa de cuantizaciones: al ser un GGUF en BF16, sirve como referencia de alta precisión para medir la degradación de calidad frente a cuantizaciones Q4/Q5/Q8 del mismo modelo base.
- Procesamiento multilingüe inglés-chino: aplicaciones de traducción o atención al cliente bilingüe que requieran combinar texto e imagen en la misma conversación.
- Prototipado de pipelines multimodales con APIs compatibles: el tag `endpoints_compatible` permite integrarlo en infraestructuras que consumen modelos mediante endpoints estándar, facilitando pruebas de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 70,3 GB, lo que corresponde a pesos en BF16 de ~35B parámetros (2 bytes por parámetro ≈ 69,3 GB) más metadatos. Para cargar el modelo completo en BF16 se necesitan aproximadamente 70 GB de VRAM, además del espacio para el contexto KV cache.
- GPU recomendadas: para BF16 completo, GPUs con 80 GB como A100 80GB, H100 80GB o múltiples RTX 4090 (24 GB cada una) en configuración tensor-parallel. No se dispone de datos específicos de rendimiento en estas GPUs.
- GPU de consumo: en BF16 no cabe en una única RTX 4090 (24 GB). Sería necesario recurrir a cuantizaciones adicionales (Q4/Q5/Q8) no listadas explícitamente en la información disponible para reducir el requisito a rangos de 20-25 GB.
- Opciones de despliegue: al ser GGUF, es compatible con llama.cpp y Ollama; el tag `endpoints_compatible` sugiere también compatibilidad con endpoints de Hugging Face. No se confirma compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Backup2026-12-08-Lffyfx-Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF | ~35B (MoE) | No disponible | Sí (image-text-to-text) | Apache 2.0 | Gated |
| HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive (modelo base) | ~35B (MoE) | No disponible | No confirmado | No disponible | No disponible |
| Qwen3.5-35B-A3B (original, presumible) | ~35B (MoE) | No disponible | No confirmado | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE de la familia Mixtral o DeepSeek) sin inventar datos. La comparativa se limita a las variantes de la misma familia identificadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una variante "uncensored", es previsible que presente menos rechazos ante contenido sensible, lo que puede aumentar el riesgo de generar contenido inapropiado o sesgado.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de ~35B, puede inventar información, especialmente en tareas de razonamiento complejo o con contexto visual ambiguo.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; los idiomas declarados son inglés, chino y multilingüe, sin garantía de calidad en castellano.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y el modelo base es una variante "uncensored" cuya licencia original no se detalla; conviene verificar la cadena de licencias antes de uso comercial.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; el nombre incluye "Backup2026-12-08", lo que sugiere que es un artefacto de respaldo y no una publicación oficial; no hay benchmarks ni documentación de entrenamiento; el tamaño de 70,3 GB en BF16 limita su despliegue a infraestructura con GPUs de 80 GB o configuraciones multi-GPU.
- El tag `arxiv:2605.29843` apunta a un artículo no verificado en la información disponible; no se debe asumir que el modelo implementa técnicas descritas en dicho artículo sin confirmación.

## Enlaces

- Hugging Face: https://huggingface.co/meltingfeet/Backup2026-12-08-Lffyfx-Qwen3.5-35B-A3B-Uncensored-Genesis-BF16-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-35B-A3B-Uncensored-HauhauCS-Aggressive
- Artículo referenciado (tag): arxiv:2605.29843 (no verificado)
