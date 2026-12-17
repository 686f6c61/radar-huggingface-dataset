# DollasAndSpence/Huihui-Qwen3-VL-8B-Instruct-abliterated

## Resumen

Huihui-Qwen3-VL-8B-Instruct-abliterated es una variante "abliterada" (sin filtros de rechazo) del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen. El proceso de abliteration se aplica únicamente a la parte textual del modelo, no al codificador de visión, de modo que el modelo deja de emitir negativas del tipo "no puedo describir o analizar esta imagen" ante contenido que el modelo original rechazaría. La ficha en Hugging Face está publicada bajo el usuario DollasAndSpence, aunque la model card referencia el trabajo original de huihui-ai.

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal de tipo image-text-to-text con aproximadamente 8.767 millones de parámetros (8,77 B), pesos en safetensors y una ventana de contexto que la documentación del modelo base describe como amplia (hasta 256 K tokens en la familia Qwen3-VL, aunque este dato no se detalla en la información proporcionada para esta variante concreta). La relevancia de esta versión radica en que elimina las capas de rechazo del modelo original, lo que la hace útil para investigación sobre alineación, análisis de contenido sensible en entornos controlados y evaluación de sesgos, pero también la expone a riesgos legales y éticos si se despliega sin supervisión.

Se distribuye bajo licencia Apache 2.0 y es compatible con transformers, Ollama (a partir de la versión 0.12.7) y endpoints compatibles. El repositorio ocupa 17,5 GB, coherente con pesos en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, image-text-to-text) |
| Parametros totales | 8.767.123.696 (~8,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; Ollama ofrece versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF via Ollama |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 17,5 GB |

## Arquitectura y entrenamiento

El modelo es una modificación del Qwen3-VL-8B-Instruct de Alibaba Qwen, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La arquitectura concreta del modelo base (número de capas, dimensiones, mecanismo de atención, etc.) no se detalla en la información proporcionada. El proceso de abliteration, documentado en el repositorio `Sumandora/remove-refusals-with-transformers`, modifica los pesos del modelo para eliminar la dirección de rechazo en el espacio de activaciones, técnica que suele aplicarse sobre las capas de atención y MLP del decodificador textual.

Un detalle técnico relevante es que la abliteration se aplicó solo a la parte textual, no al codificador de visión. Esto significa que el modelo conserva la capacidad de procesar imágenes del Qwen3-VL original, pero su comportamiento de rechazo ante contenido visual sensible se ha reducido únicamente en la fase de generación de texto. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia abliteration.

## Capacidades

- Generación de texto multimodal: descripción, análisis y respuesta a preguntas sobre imágenes.
- Procesamiento de múltiples imágenes y vídeo (según la documentación del modelo base Qwen3-VL, aunque no se detalla en esta ficha).
- Conversación multi-turno con historial de chat.
- Capacidad de razonamiento y respuesta a instrucciones en formato chat (apply_chat_template).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo "thinking": no disponible.
- Visión: sí, entrada de imagen y texto (pipeline image-text-to-text).
- Audio: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas en tareas de visión-lenguaje, comparando con el Qwen3-VL-8B-Instruct original en entornos controlados.
- Análisis de contenido sensible en entornos de moderación: equipos de confianza y seguridad pueden usar el modelo para generar descripciones de imágenes que el modelo base rechazaría, con el fin de entrenar clasificadores de contenido o auditar datasets.
- Evaluación de sesgos en modelos multimodales: al eliminar los filtros de rechazo, se facilita la exposición de sesgos latentes en la representación visual y textual, útil para auditorías de fairness.
- Generación de descripciones automáticas de imágenes en pipelines internos: en flujos de trabajo donde el filtrado de contenido no es deseable (por ejemplo, catalogación de imágenes médicas o forenses), el modelo puede describir contenido que el modelo base rechazaría.
- Prototipado de asistentes visuales en investigación: desarrolladores que necesitan un VLM sin restricciones de rechazo para experimentar con prompts y flujos de razonamiento visual antes de decidir si usan un modelo con filtros.
- Análisis de imágenes en entornos educativos o de periodismo de investigación: descripción de material gráfico sensible (conflictos, accidentes) donde el rechazo automático del modelo base impediría el análisis.
- Integración vía Ollama para pruebas locales: el modelo está disponible como `huihui_ai/qwen3-vl-abliterated:8b-instruct` en Ollama, lo que facilita el despliegue en estaciones de trabajo para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB de pesos, por lo que se necesitan al menos 20-24 GB de VRAM para cargar el modelo completo sin cuantizar.
- VRAM estimada con cuantización de 8 bits: alrededor de 9-10 GB.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): alrededor de 5-6 GB.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB) para bfloat16; RTX 3090 (24 GB) también es suficiente en bfloat16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bfloat16; en GPUs de 8-12 GB (RTX 3080, RTX 4070) es necesario cuantizar a 4 u 8 bits.
- Opciones de despliegue: transformers (con `Qwen3VLForConditionalGeneration` y `AutoProcessor`), Ollama (versión 0.12.7 o superior), endpoints compatibles con la API de Hugging Face. No se documenta soporte explícito para vLLM, TGI o llama.cpp en la información proporcionada, aunque el formato GGUF de Ollama implica compatibilidad con llama.cpp.
- Latencia y throughput estimados: no disponible.
- Recomendación del autor: habilitar `flash_attention_2` para acelerar la inferencia y ahorrar memoria, especialmente en escenarios con múltiples imágenes o vídeo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3-VL-8B-Instruct-abliterated | ~8,77 B | no disponible | Apache 2.0 | Variante abliterada del Qwen3-VL-8B-Instruct; sin filtros de rechazo en la parte textual |
| Qwen/Qwen3-VL-8B-Instruct | ~8,77 B | no disponible | Apache 2.0 | Modelo base original con filtros de seguridad y rechazo |
| Huihui-Qwen3-VL-235B-A22B-Instruct-abliterated | ~235 B (MoE, 22 B activos) | no disponible | Apache 2.0 | Variante abliterada del modelo grande de la familia; requiere hardware mucho mayor |
| Otros VLM abliterados de 7-8 B (p. ej. variantes abliteradas de LLaVA o InternVL) | ~7-8 B | no disponible | variable | Alternativas de la misma categoría; no se dispone de datos comparativos en la información proporcionada |

La comparativa se limita a los datos disponibles; no se han publicado benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Riesgo de contenido sensible o controvertido: el filtrado de seguridad se ha reducido significativamente, por lo que el modelo puede generar contenido inapropiado, ofensivo o ilegal.
- No apto para todas las audiencias: los outputs pueden ser inapropiados para entornos públicos, usuarios menores de edad o aplicaciones que requieran alta seguridad.
- Responsabilidad legal y ética: el usuario debe asegurarse de que su uso cumple la legislación local y los estándares éticos; el contenido generado puede conllevar riesgos legales.
- Uso recomendado solo para investigación, pruebas o entornos controlados; se desaconseja su uso directo en producción o en aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de los outputs para evitar la difusión de contenido inapropiado.
- Sin garantías de seguridad por defecto: el modelo no ha pasado por optimizaciones de seguridad rigurosas; huihui.ai no se responsabiliza de las consecuencias de su uso.
- La abliteration solo afecta a la parte textual; el comportamiento del codificador de visión no se ha modificado, lo que puede generar inconsistencias entre la percepción visual y la generación de texto.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque es un riesgo inherente a los VLM de 8 B.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente el uso en producción o aplicaciones comerciales públicas debido a la falta de filtros de seguridad.
- Caveat importante para producción: la ausencia de filtros de rechazo puede violar políticas de contenido de plataformas y legislaciones sobre contenido generado, además de exponer a la organización a responsabilidad legal.

## Enlaces

- Hugging Face: https://huggingface.co/DollasAndSpence/Huihui-Qwen3-VL-8B-Instruct-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://ollama.com/huihui_ai/qwen3-vl-abliterated:8b-instruct
- Release de Ollama v0.12.7: https://github.com/ollama/ollama/releases/tag/v0.12.7
- Ko-fi del autor: https://ko-fi.com/huihuiai
