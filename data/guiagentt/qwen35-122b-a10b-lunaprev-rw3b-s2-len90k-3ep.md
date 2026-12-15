# GUIAgentt/qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep

## Resumen

El modelo `qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep` es un ajuste fino (fine-tune) publicado por el usuario GUIAgentt sobre el modelo base Qwen/Qwen3.5-122B-A10B de Alibaba. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts), 122.562.817.776 parámetros totales y aproximadamente 10.000 millones de parámetros activos, según indica el sufijo "a10b" de su nombre. El ajuste se ha orientado a conversación y parece haber sido entrenado con una ventana de contexto de 90.000 tokens ("len90k") durante 3 épocas ("3ep"), según se deduce de la nomenclatura del identificador.

El modelo resulta relevante para desarrolladores que necesiten un asistente multimodal conversacional de gran escala con licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales. Su condición de modelo derivado de Qwen3.5-122B-A10B le confiere las capacidades del modelo base (razonamiento, generación de texto, procesamiento de imágenes) con un ajuste adicional orientado a diálogo.

El repositorio tiene un tamaño de 245,1 GB, lo que refleja los pesos completos del modelo en formato safetensors, y su acceso está restringido (gated), requiriendo aceptar las condiciones en Hugging Face antes de la descarga. La información pública disponible es escasa, por lo que muchos detalles técnicos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, tag `qwen3_5_moe` |
| Parametros totales | 122.562.817.776 (122,56 B) |
| Parametros activos | Aproximadamente 10 B (según nomenclatura "a10b") |
| Longitud de contexto | No disponible (la nomenclatura "len90k" sugiere entrenamiento con 90.000 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen3.5-122B-A10B |
| Tamano del repositorio | 245,1 GB |
| Acceso | Restringido (gated) |
| Fecha de creacion | 14 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) identificada por la etiqueta `qwen3_5_moe`, derivada de la familia Qwen3.5 de Alibaba. Con 122,56 mil millones de parámetros totales y aproximadamente 10 mil millones activos por token, sigue el patrón típico de los modelos MoE de gran escala: alta capacidad total con coste computacional de inferencia reducido al activar solo una fracción de los expertos en cada paso. Al ser un ajuste fino del modelo Qwen/Qwen3.5-122B-A10B, hereda la arquitectura y el preentrenamiento del modelo base.

Los detalles sobre el proceso de ajuste no están disponibles en la información proporcionada. La nomenclatura del identificador sugiere un entrenamiento de 3 épocas ("3ep") con una longitud de secuencia de 90.000 tokens ("len90k"), y el sufijo "lunaprev-rw3b-s2" indica alguna configuración específica de ajuste (posiblemente relacionada con recompensas o datos de preferencia), pero no se documenta en la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo según los tags `conversational`.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), lo que permite entrada de imágenes junto con texto.
- Razonamiento y generación de código y matemáticas heredados del modelo base Qwen3.5-122B-A10B (capacidades no verificadas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y coreano según los tags del repositorio.
- Capacidades especiales (modo thinking, visión, audio): visión confirmada por el pipeline image-text-to-text; modo thinking y audio no disponibles.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar diálogos multi-turno con entrada de imágenes, adecuado para aplicaciones de atención al cliente donde el usuario adjunta capturas o fotos para resolver incidencias.
- Análisis de documentos con imágenes: integración en pipelines de extracción de información donde se combinan texto e imágenes (facturas, formularios escaneados) para generar resúmenes o respuestas estructuradas.
- Generación de descripciones y respuestas sobre contenido visual: útil en herramientas de accesibilidad que describen imágenes o en sistemas de moderación que analizan contenido visual junto con texto.
- Chatbot de soporte técnico en inglés y coreano: el soporte de ambos idiomas permite desplegar asistentes bilingües para mercados anglófonos y surcoreanos.
- Prototipado de asistentes con ventana de contexto amplia: si se confirma el contexto de 90.000 tokens, podría emplearse en tareas que requieran mantener conversaciones largas o procesar documentos extensos junto con imágenes.
- Investigación en ajuste fino de modelos MoE multimodales: al ser un fine-tune público con licencia Apache 2.0, sirve como referencia para estudiar técnicas de ajuste sobre Qwen3.5-122B-A10B.
- Evaluación comparativa de modelos MoE de gran escala: útil como punto de comparación en estudios de rendimiento de modelos con ~10 B de parámetros activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general, un modelo MoE de 122 B de parámetros totales en precisión completa (bf16) requiere del orden de 245 GB de VRAM, coherente con el tamaño del repositorio (245,1 GB). Con cuantización a 8 bits se reduciría aproximadamente a la mitad, y a 4 bits a una cuarta parte, pero no se confirman cuantizaciones publicadas para este modelo.
- GPU recomendadas: no disponible. Por el tamaño, se requerirían configuraciones multi-GPU de gama alta (A100/H100 de 80 GB) para inferencia en precisión completa.
- Cabe en GPU de consumo: no disponible; improbable en una sola GPU de consumo por el tamaño total de parámetros, salvo con cuantizaciones agresivas no documentadas.
- Opciones de despliegue: no disponible. Al usar formato safetensors y arquitectura MoE de Qwen, sería compatible con frameworks como vLLM o TGI, pero no se documenta en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep | 122,56 B | ~10 B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-122B-A10B (modelo base) | 122 B (aprox.) | ~10 B | No disponible | No disponible | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (modelos MoE multimodales de ~120 B con ~10 B activos). La única comparación directa posible es con el modelo base Qwen/Qwen3.5-122B-A10B, del que este modelo es un ajuste fino y del que hereda arquitectura y tamaño, diferenciándose únicamente por el ajuste conversacional y los idiomas declarados (en, ko).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.5-122B-A10B, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de gran escala y los ajustes conversacionales presentan riesgo de generar contenido plausible pero incorrecto, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: los idiomas declarados son únicamente inglés y coreano; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto efectiva no está confirmada (la nomenclatura sugiere 90.000 tokens de entrenamiento, pero no se documenta el contexto máximo de inferencia).
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso de cambios. Sin embargo, al ser un modelo derivado, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-122B-A10B.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede limitar la automatización en pipelines de CI/CD.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin documentación técnica detallada ni benchmarks publicados; no se recomienda su uso en producción sin una evaluación propia previa. El tamaño del repositorio (245,1 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- No se documentan cuantizaciones publicadas, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/GUIAgentt/qwen35-122b-a10b-lunaprev-rw3b-s2-len90k-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
