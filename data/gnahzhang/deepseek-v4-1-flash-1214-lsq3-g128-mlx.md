# gnahzhang/DeepSeek-V4.1-Flash-1214-LSQ3-G128-MLX

## Resumen

DeepSeek V4.1 Flash 1214 · LSQ3 G128 MLX es una cuantización de precisión mixta del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek-AI, publicada por el usuario gnahzhang y empaquetada específicamente para el runtime oMLX (build oMLX 0.8.5 / 1214) sobre Apple Silicon. El modelo base es multimodal de tipo image-text-to-text, con soporte declarado de visión y tool calling, y esta conversión conserva el codificador visual y las tres etapas MTP/DSpark del checkpoint original.

La particularidad técnica de esta ficha es el esquema de cuantización: las 120 proyecciones principales de expertos enrutados usan pesos afines de 3 bits con tamaño de grupo 128 (LSQ3 G128), mientras que el embedding y la cabeza de salida mantienen 8 bits. El repositorio pesa 451,5 GB e incluye 128 shards de checkpoint MLX (223,48 GiB), 2 shards originales de Engram (189,13 GiB) y 120 ficheros de metadatos exactos de escala y sesgo (7,92 GiB).

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo de gran tamaño con tablas Engram respaldadas por disco en un Mac de 256 GiB de memoria unificada, con un payload residente de aproximadamente 215,58 GiB tras aplicar el overlay de diccionario. No obstante, la model card advierte explícitamente de que las comprobaciones de despliegue realizadas (texto, imagen, herramientas, concurrencia y replay de caché) no miden calidad del modelo ni establecen una longitud de contexto máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados (MoE), codificador visual y tres etapas MTP/DSpark; tablas Engram respaldadas por disco |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no se debe inferir de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card no declara contexto máximo; menciona codificación de prompt de 1214) |
| Tipos de cuantizacion | LSQ3 G128 (3 bits afines, grupo 128) en 120 proyecciones de expertos enrutados; 8 bits en embedding y cabeza de salida; metadatos exactos de escala y sesgo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint MLX, 128 shards) + shards Engram originales + metadatos de escala/sesgo |

## Arquitectura y entrenamiento

El checkpoint base DeepSeek-V4.1-Flash-1214 es un modelo multimodal de arquitectura transformer con mezcla de expertos (MoE), codificador de visión y tres etapas MTP/DSpark, presumiblemente orientadas a decodificación especulativa o predicción multi-token. Esta conversión no reentrena el modelo: aplica cuantización de precisión mixta sobre el checkpoint original, manteniendo intactos el codificador visual y las etapas MTP/DSpark, y conservando los ficheros Engram originales bajo el directorio `engram/`.

El esquema de cuantización combina pesos afines de 3 bits con grupo de 128 en las 120 proyecciones principales de expertos enrutados y pesos de 8 bits en embedding y cabeza de salida. El runtime oMLX 0.8.5 / 1214 soporta el layout personalizado del checkpoint, la codificación de prompt de 1214 y las tablas Engram respaldadas por disco. Un overlay de diccionario preserva los códigos de peso originales y reduce el payload residente en 8.483.059.220 bytes, hasta aproximadamente 215,58 GiB, sin contar asignaciones del runtime ni memoria del sistema. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline declarado: image-text-to-text).
- Procesamiento de imagen y texto combinados mediante el codificador visual conservado.
- Tool calling / function calling, según las etiquetas del repositorio y las comprobaciones de despliegue mencionadas.
- Razonamiento multi-paso y uso como agente: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Decodificación especulativa o predicción multi-token mediante las tres etapas MTP/DSpark.
- Ejecución con tablas Engram respaldadas por disco, pensada para ampliar capacidad efectiva en memoria unificada limitada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Apple Silicon de gama alta: el checkpoint está empaquetado para oMLX 0.8.5 / 1214 sobre un Mac de 256 GiB de memoria unificada, lo que permite ejecutar un modelo de gran tamaño con visión y tool calling sin GPU dedicada, usando disco SSD rápido para las tablas Engram.
- Asistentes conversacionales con entrada de imagen: al conservar el codificador visual y el pipeline image-text-to-text, se puede usar para responder preguntas sobre capturas, documentos escaneados o diagramas en flujos de conversación multi-turno.
- Automatización de agentes con herramientas: las etiquetas de tool-calling y las comprobaciones de despliegue de herramientas indican que el modelo puede invocar funciones externas en pipelines locales de automatización, aunque la calidad de esas llamadas no está medida en la model card.
- Evaluación e investigación de cuantización de precisión mixta: el esquema LSQ3 G128 con metadatos exactos de escala y sesgo sirve como banco de pruebas para estudiar el impacto de 3 bits en proyecciones de expertos frente a 8 bits en embedding y cabeza de salida.
- Despliegue con caché y concurrencia en estación de trabajo: la model card reporta comprobaciones de concurrencia y replay de caché superadas, lo que permite usar el modelo en servicios locales con múltiples peticiones y reutilización de prefijos.
- Prototipado de decodificación especulativa: las tres etapas MTP/DSpark conservadas permiten experimentar con predicción multi-token en el runtime oMLX para reducir latencia en generación larga.
- Flujos de visión y texto en entornos con requisitos de licencia permisiva: al mantener licencia MIT, el checkpoint es apto para integraciones comerciales internas sujetas a las condiciones del runtime oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las comprobaciones de despliegue realizadas (texto, imagen, herramientas, concurrencia y replay de caché) no miden la calidad del modelo.

## Requisitos de hardware

- Descarga: 420,53 GiB según la model card (tamaño del repo en Hugging Face: 451,5 GB), más espacio para cachés de transferencia, build nativo y cachés del runtime. Se recomienda SSD local rápido.
- Memoria: plataforma objetivo Mac Apple Silicon con 256 GiB de memoria unificada. El payload residente tras el overlay de diccionario es de aproximadamente 215,58 GiB, a lo que hay que sumar asignaciones del runtime y memoria del sistema.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete; el checkpoint es específico de MLX/oMLX para Apple Silicon y no se documenta despliegue en CUDA.
- Cabe en GPU de consumo: no. El requisito de memoria unificada de 256 GiB excluye cualquier GPU consumer.
- Opciones de despliegue: exclusivamente el runtime oMLX, build 0.8.5 / 1214, con `hf download`, verificación `shasum -a 256 -c SHA256SUMS`, `download_model.py --verify-only` y `prepare_metadata.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 · LSQ3 G128 MLX (esta ficha) | no disponible | no disponible | sin benchmarks publicados | MIT | Hugging Face, runtime oMLX en Apple Silicon |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible en la información proporcionada | MIT (según esta conversión) | Hugging Face |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas; la única referencia explícita es el checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214 y el port MLX/oMLX de tacos8me mencionado en los créditos.

## Limitaciones y advertencias

- La model card advierte de que las comprobaciones de despliegue no miden calidad del modelo ni establecen una longitud de contexto máxima para otros despliegues.
- El recuento de parámetros del repositorio no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Requisito de hardware muy restrictivo: 256 GiB de memoria unificada en Apple Silicon y unos 420,53 GiB de descarga, lo que limita el uso a estaciones de trabajo de gama muy alta.
- Dependencia estricta del runtime oMLX 0.8.5 / 1214: el layout personalizado del checkpoint, la codificación de prompt de 1214 y las tablas Engram respaldadas por disco no funcionan en otros runtimes.
- La cuantización a 3 bits en las proyecciones de expertos puede degradar la calidad respecto al checkpoint original; no hay benchmarks que cuantifiquen esa pérdida.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada, aunque son aplicables los riesgos habituales de los modelos generativos.
- Licencia MIT en el checkpoint original y en esta conversión; el uso comercial está permitido, pero conviene revisar las condiciones del runtime oMLX y del port de terceros.
- El modelo y los metadatos deben residir en el mismo sistema de ficheros para que los hardlinks de preparación funcionen correctamente.
- No se documenta soporte en CUDA ni en GPUs dedicadas, lo que excluye su uso en infraestructura de servidores convencional.

## Enlaces

- Hugging Face: https://huggingface.co/gnahzhang/DeepSeek-V4.1-Flash-1214-LSQ3-G128-MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión concreta del base citada en la model card: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Runtime oMLX (omlx-ds-256): https://github.com/gnahz/omlx-ds-256
