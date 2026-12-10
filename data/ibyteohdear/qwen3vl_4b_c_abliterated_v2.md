# ibyteohdear/qwen3vl_4b_c_abliterated_v2

## Resumen

Qwen3-VL-4B-Instruct-c_abliterated-v2 es un modelo multimodal de tipo imagen-texto derivado de la familia Qwen3-VL, concretamente de la variante Qwen3-VL-4B-Instruct con 4.000 millones de parámetros. Lo publica el usuario ibyteohdear en Hugging Face a partir del modelo base prithivMLmods/Qwen3-VL-4B-Instruct-abliterated-v1, que a su vez procede de la versión abliterada de huihui-ai sobre el Qwen3-VL-4B-Instruct original de Alibaba. La característica principal de esta versión es la "abliteración continua": un proceso iterativo de entrenamiento orientado a eliminar los mecanismos de rechazo del modelo, de modo que responda directamente a peticiones que un modelo alineado convencional evitaría.

El modelo resuelve el problema del rechazo sistemático en tareas de análisis visual y descripción de imágenes, y está pensado para investigación sobre seguridad, red-teaming y generación de metadatos en dominios sensibles (médico, forense, archivo histórico). Mantiene la arquitectura nativa de Qwen3-VL, con soporte de imágenes y vídeo, y conserva las capacidades de razonamiento e instrucciones del modelo original.

Es relevante ahora porque la abliteración se ha convertido en una técnica de referencia para estudiar los límites de la alineación en modelos open source, y esta variante aplica el proceso de forma continua sobre un modelo multimodal de 4B, un tamaño que cabe en hardware de consumo. La licencia Apache 2.0 facilita su uso y redistribución, aunque el autor advierte explícitamente de que no es apto para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), visión-lenguaje |
| Parámetros totales | 4.000 millones (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo ocupa 8,9 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje y que procesa imágenes y vídeo junto con texto. La clase de carga es Qwen3VLForConditionalGeneration, con procesador AutoProcessor y la utilidad qwen_vl_utils para el preprocesado de visión. El modelo base se ha re-fragmentado (re-sharded) y optimizado para versiones recientes de Transformers.

Sobre el entrenamiento no se detallan en la información disponible ni el número de tokens, ni la composición del dataset, ni si hubo RLHF o DPO. Lo único documentado es el proceso de abliteración continua: iteraciones repetidas de entrenamiento dirigidas a neutralizar los vectores de rechazo, aplicadas sobre la cadena Qwen3-VL-4B-Instruct → Huihui-Qwen3-VL-4B-Instruct-abliterated → prithivMLmods/Qwen3-VL-4B-Instruct-abliterated-v1 → esta v2. No se especifican hiperparámetros, metodología exacta de abliteración ni datos de calibración.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes, con descripciones detalladas y contexto.
- Comprensión de imagen y vídeo (pipeline image-text-to-text), incluyendo relaciones espaciales.
- Manejo flexible de relaciones de aspecto: imágenes anchas, altas, cuadradas y no estándar.
- Seguimiento de instrucciones complejas de varios pasos que combinan datos visuales y texto.
- Descripción y razonamiento de alta fidelidad sobre imágenes artísticas, técnicas y abstractas.
- Respuesta directa a peticiones que modelos alineados rechazarían (abliteración continua).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible más allá del seguimiento de instrucciones multi-paso.
- Capacidades multilingües: solo inglés declarado.
- Capacidad especial: etiquetas think (modo de razonamiento) no confirmadas en la información disponible.

## Casos de uso

- Investigación sobre rechazo y alineación: permite estudiar cómo se comporta un modelo multimodal cuando se eliminan las salvaguardas, comparando respuestas frente al modelo base alineado en el mismo conjunto de prompts.
- Red-teaming de filtros de seguridad multimodales: sirve para probar los límites de los clasificadores y guardarraíles de sistemas de moderación visual, generando descripciones que los filtros convencionales podrían bloquear.
- Etiquetado de archivos médicos o forenses: genera metadatos descriptivos de imágenes clínicas o de escenas sensibles donde un modelo alineado se negaría a describir el contenido.
- Documentación de archivo histórico controvertido: describe y contextualiza material gráfico delicado para catalogación interna en entornos controlados.
- Libertad creativa para artistas y guionistas: descripciones de conceptos visuales "edge-case" sin interferencia sintética ni rechazos.
- Análisis de imágenes técnicas y abstractas: razonamiento contextual sobre diagramas, arte abstracto o composiciones no estándar gracias al manejo flexible de relaciones de aspecto.
- Evaluación comparativa de abliteración: banco de pruebas para medir la degradación de capacidades tras iteraciones sucesivas de eliminación de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 8,9 GB en safetensors; en precisión completa (fp16/bf16) se estiman en torno a 8-9 GB de pesos, más overhead de activaciones y caché KV. En cuantización de 4 bits podría situarse en torno a 3-4 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100 o H100 para despliegue de producción con lotes grandes; RTX 4090 o A6000 para inferencia en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantización de 4 bits (no verificable con los datos disponibles).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta del repo), endpoints compatibles. vLLM, llama.cpp, Ollama y TGI: no confirmados explícitamente en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-c_abliterated-v2 | 4B | no disponible | imagen-texto | Apache 2.0 | Abliteración continua, sin rechazo |
| prithivMLmods/Qwen3-VL-4B-Instruct-abliterated-v1 | 4B | no disponible | imagen-texto | Apache 2.0 | Versión previa, base directa de esta v2 |
| Huihui-Qwen3-VL-4B-Instruct-abliterated | 4B | no disponible | imagen-texto | Apache 2.0 | Abliteración de referencia de huihui-ai |
| Qwen3-VL-4B-Instruct (original) | 4B | no disponible | imagen-texto | Apache 2.0 | Modelo alineado con rechazos estándar |

## Limitaciones y advertencias

- El modelo no rechaza peticiones según las directrices de seguridad habituales; puede generar contenido gráfico, explícito u ofensivo a partir de la imagen de entrada.
- El propio autor lo declara no apto para producción general: está pensado para investigación y entornos controlados.
- Riesgo de alucinación y de mala interpretación de imágenes muy abstractas o sintéticas, incluso con el razonamiento mejorado.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con entradas largas.
- La abliteración puede degradar capacidades del modelo base; no hay benchmarks que cuantifiquen esa pérdida.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas de moderación o políticas de plataforma; la responsabilidad recae en el desplegador.
- El modelo está marcado como not-for-all-audiences; conviene aislarlo de aplicaciones públicas sin capas de filtrado adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/qwen3vl_4b_c_abliterated_v2
- Modelo base (v1): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-abliterated-v1
- Modelo base de la cadena (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-4B-Instruct-abliterated
- Repositorio referenciado en la model card (prithivMLmods v2): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Imagen de ejemplo usada en el código de inicio rápido: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-VL/assets/demo.jpeg
