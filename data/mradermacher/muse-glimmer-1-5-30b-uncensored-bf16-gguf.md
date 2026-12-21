# mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF es una recopilación de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B-UNCENSORED-BF16, publicado por el usuario mradermacher a partir del modelo base de dealignai. El modelo original es un modelo multimodal de vision-lenguaje (vision-language) de aproximadamente 27.850 millones de parámetros, con capacidades declaradas de razonamiento, tool calling y conversación multilingüe en nueve idiomas (inglés, español, francés, alemán, ruso, chino, japonés, coreano y tailandés).

La variante "UNCENSORED" indica que el modelo base ha sido sometido a un proceso de dealineación (eliminación o reducción de los mecanismos de rechazo y alineamiento de seguridad), lo que lo orienta a casos de uso donde se requiere menor restricción en las respuestas. Esta ficha describe la versión GGUF, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, incluyendo un suplemento multimodal (mmproj) para las capacidades de visión.

La relevancia de esta publicación radica en que ofrece cuantizaciones estáticas listas para usar (desde Q2_K hasta Q8_0, además de f16), lo que facilita el despliegue local de un modelo de ~28B parámetros con capacidades multimodales y de razonamiento sin necesidad de GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-language; detalles de la arquitectura no especificados en la información disponible) |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; suplemento multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (licencia "other") |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, número de capas o dimensiones ocultas). Los metadatos indican que se trata de un modelo multimodal de vision-language con capacidades de razonamiento y tool calling, lo que sugiere una arquitectura de transformer con un codificador visual acoplado, aunque no se especifican los detalles del acoplamiento ni del entrenamiento.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La etiqueta "uncensored" y la referencia a "dealignai" indican que el modelo base ha pasado por un proceso de dealineación, pero no se documenta la metodología empleada. La cuantización GGUF fue realizada por mradermacher mediante conversión desde el formato Hugging Face (convert_type: hf), con cuantizaciones estáticas; no había cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversacional).
- Razonamiento (etiqueta "reasoning"; la model card no detalla si emplea etiquetas think).
- Capacidades multimodales de visión-lenguaje, con suplemento mmproj para procesar imágenes.
- Tool calling / function calling.
- Capacidades multilingües en nueve idiomas: inglés, español, francés, alemán, ruso, chino, japonés, coreano y tailandés.
- Modo "uncensored": respuestas con menor restricción de alineamiento de seguridad.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Asistente conversacional local multilingüe: el modelo puede gestionar conversaciones multi-turno en nueve idiomas, adecuado para despliegues en estaciones de trabajo con GPU de consumo mediante llama.cpp.
- Análisis de imágenes con descripción textual: gracias al suplemento mmproj, puede procesar imágenes y generar descripciones o responder preguntas sobre ellas en entornos locales.
- Automatización de agentes con tool calling: puede integrarse en flujos de agentes que requieran invocar funciones externas, aprovechando su soporte declarado de function calling.
- Generación de contenido sin filtros de seguridad restrictivos: orientado a casos donde se necesita menor tasa de rechazos, como investigación creativa o análisis de contenido sensible, con la debida supervisión humana.
- Procesamiento de documentos en varios idiomas: útil para tareas de resumen o extracción en inglés, español, francés, alemán, ruso, chino, japonés, coreano y tailandés.
- Evaluación de modelos de razonamiento en investigación: permite comparar el comportamiento de una variante dealineada frente a modelos alineados en tareas de razonamiento y multilingüismo.
- Despliegue en hardware limitado: las cuantizaciones Q4_K_S (16,2 GB) y Q2_K (10,8 GB) permiten ejecutar el modelo en GPUs de consumo con VRAM reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~10,8 GB; Q4_K_S ~16,2 GB; Q8_0 y f16 requieren más VRAM (el repo completo ocupa 62,3 GB, incluyendo todas las cuantizaciones y los mmproj).
- Suplemento multimodal: mmproj-Q8_0 añade 2,2 GB y mmproj-f16 añade 3,9 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, las cuantizaciones Q4_K_S y Q2_K son compatibles con GPUs de consumo de 16-24 GB de VRAM (por ejemplo, RTX 4090), mientras que las cuantizaciones mayores requieren GPUs de datacenter (A100, H100) o múltiples GPUs.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_S o inferiores en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio, etc.); la model card remite a las instrucciones de TheBloke para el uso de archivos GGUF y la concatenación de archivos multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UNCENSORED (GGUF) | ~27,85B | no disponible | dealignai-community-v0.3 | GGUF |
| Modelo base dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16 | ~27,85B | no disponible | dealignai-community-v0.3 | safetensors/BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "uncensored": el proceso de dealineación reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, sesgado o dañino; requiere supervisión humana y filtros adicionales en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo de lenguaje, puede generar información incorrecta con apariencia plausible.
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que dificulta planificar casos de uso con documentos largos.
- Licencia dealignai-community-v0.3: es una licencia "other" con términos específicos de la comunidad dealignai; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Idiomas: aunque se declaran nueve idiomas, no hay datos sobre la calidad relativa en cada uno; el tailandés y el coreano podrían tener un rendimiento inferior al inglés.
- Cuantizaciones: las cuantizaciones de baja precisión (Q2_K) degradan la calidad; la model card recomienda Q4_K_S como opción rápida y equilibrada. No había cuantizaciones ponderadas/imatrix disponibles.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF
- Modelo base: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Página de descargas del cuantizador: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-UNCENSORED-BF16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
