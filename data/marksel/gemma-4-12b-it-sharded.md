# marksel/gemma-4-12B-it-sharded

## Resumen

`marksel/gemma-4-12B-it-sharded` es un espejo (mirror) sin pérdida del modelo `google/gemma-4-12B-it`, publicado por el usuario marksel. No se trata de un fine-tuning ni de una variante entrenada: la model card indica explícitamente que los tensores son idénticos bit a bit al modelo original y que únicamente se han dividido en 7 shards de safetensors para facilitar la réplica y la descarga fiable. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

El modelo subyacente, Gemma 4 12B IT, es un modelo de lenguaje instruido de Google con 11.959.730.224 parámetros totales (según los safetensors del repositorio), lo que lo sitúa en la gama de 12B. Según el informe técnico de Gemma 4, esta variante de 12B emplea una arquitectura unificada sin codificadores separados (encoder-free): proyecta directamente fragmentos de audio de 40 ms e imágenes en el espacio de embeddings del LLM, en lugar de usar encoders de visión y audio independientes.

La relevancia de este repositorio es fundamentalmente práctica: ofrece una copia particionada del modelo original con licencia Apache 2.0 declarada en el repositorio, útil para pipelines de descarga por partes o entornos con límites de tamaño por fichero. Para cualquier uso real conviene remitirse al repositorio oficial de Google, ya que este es un espejo sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con arquitectura unificada encoder-free (audio e imagen proyectados directamente al espacio de embeddings del LLM, según el informe técnico de Gemma 4) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en el formato original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (7 shards) |

## Arquitectura y entrenamiento

El repositorio no aporta información sobre el entrenamiento: es un espejo bit a bit del modelo `google/gemma-4-12B-it` (referencia de commit `43c9d014b231`), dividido en 7 shards de safetensors. Por tanto, la arquitectura y el proceso de entrenamiento corresponden íntegramente al modelo original de Google.

Según el informe técnico de Gemma 4, la variante de 12B introduce una arquitectura unificada sin encoder: los fragmentos de audio crudos de 40 ms y los parches de imagen se proyectan directamente en el espacio de embeddings del LLM, eliminando la necesidad de codificadores separados. El informe también menciona mejoras en los codificadores de visión y audio para todos los tamaños de modelo. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en modo instruido (sufijo IT del modelo base).
- Procesamiento de imagen: el modelo base ingiere parches de imagen proyectados al espacio de embeddings del LLM.
- Procesamiento de audio: ingesta de fragmentos de audio crudos de 40 ms según la arquitectura unificada del informe técnico.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Réplica y distribución controlada del modelo: el repositorio permite descargar el modelo en 7 ficheros safetensors independientes, útil en entornos con límites de tamaño por artefacto o con espejos internos que verifican integridad bit a bit.
- Verificación de integridad de pesos: al ser un espejo sin pérdida, sirve para comprobar checksums frente al repositorio oficial de Google en pipelines de validación de artefactos.
- Despliegue de inferencia multimodal en local: al tratarse del modelo Gemma 4 12B IT, puede servirse con frameworks que carguen safetensors (por ejemplo vLLM o TGI, sujeto a soporte de la arquitectura Gemma 4) para tareas de texto, imagen y audio.
- Asistencia conversacional con contexto multimodal: el modelo base acepta imágenes y audio además de texto, lo que permite construir asistentes que respondan a capturas de pantalla o fragmentos de voz.
- Experimentación académica con arquitecturas encoder-free: investigadores pueden estudiar cómo se comporta la proyección directa de audio e imagen al espacio de embeddings del LLM sin depender de codificadores separados.
- Base para fine-tuning posterior: el repositorio puede servir como punto de partida para ajustes con licencia Apache 2.0 declarada, aunque conviene verificar la licencia del modelo original de Google antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (BF16/FP16): aproximadamente 24 GB solo para pesos (11,96 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- Cuantización a 8 bits: en torno a 12 GB de VRAM para pesos; a 4 bits, en torno a 6-7 GB, aunque el repositorio no distribuye versiones cuantizadas.
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, al límite y con riesgo de OOM según longitud de contexto).
- GPU de consumo: posible en RTX 4090 con cuantización; en GPUs de 16 GB o menos probablemente requiera cuantización agresiva y contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, sujeto a que soporten la arquitectura `gemma4_unified`; el tag del repositorio indica ese identificador de arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marksel/gemma-4-12B-it-sharded | 11,96 B | no disponible | audio e imagen (arquitectura encoder-free) | apache-2.0 (declarada en el repo) | espejo comunitario, 0 descargas |
| google/gemma-4-12B-it | 11,96 B | no disponible | audio e imagen | no disponible en la información | repositorio oficial de Google |
| Alternativas de ~12B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo nuevo ni ajustado: los tensores son idénticos al modelo original, por lo que hereda todas sus limitaciones y sesgos, que no se detallan en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan tasas ni evaluaciones en el repositorio.
- El repositorio no documenta longitud de contexto, idiomas soportados ni capacidades de tool calling; es necesario consultar la documentación oficial de Gemma 4.
- La licencia Apache 2.0 figura en el repositorio, pero conviene verificar los términos del modelo original de Google antes de uso comercial, ya que los modelos Gemma han tenido históricamente condiciones de uso específicas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni de validación comunitaria de los shards.
- El pipeline no está declarado y los tags indican `gemma4_unified`; algunos frameworks pueden no reconocer la arquitectura todavía.
- Al estar dividido en 7 shards, la carga requiere que el runtime soporte carga multi-fichero de safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marksel/gemma-4-12B-it-sharded
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Informe técnico de Gemma 4 (referencia citada en la búsqueda): http://go/v1/AefZ_GPKosDtaxPTCAG0N_yCBdUUqWveQm3DOzn0gHASnTejxaAEFYAQBSYpWG1DQFDx8ASzwJya8EBt0ZWuqnM-c-Sq8nF_Iu0c_kH6fmSahL3Wv0j1pwRJx8zxHMJY5p0U_IgSMzNlRcdqsGOlL2Qb0aOPkVTDQIh7EyBsI3tCSYpTlhwrlua4iTHmL4QnsB8cCg
