# nativ-community/Muse-Glimmer-1.5-30B-4bit

## Resumen

Muse-Glimmer-1.5-30B-4bit es una cuantizacion de 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por la comunidad nativ-community y optimizada para su ejecucion en Apple silicon mediante la libreria MLX y MLX-VLM. El modelo acepta entradas de texto, imagen y video, y genera texto, por lo que se encuadra en la categoria de vision-language models (VLM) con capacidad de razonamiento multimodal.

La cuantizacion reduce el checkpoint original en BF16 a un total de 19,51 GB repartidos en cuatro shards, aplicando cuantizacion affine de 4 bits en grupos de 64 a las proyecciones del modelo de lenguaje, los embeddings de tokens y la cabeza de salida, mientras que el encoder de vision, el adaptador, la proyeccion y las normalizaciones se mantienen en BF16. El repositorio incluye soporte opcional para decodificacion especulativa mediante un modelo asistente DFlash-2 en BF16.

Su relevancia actual radica en que permite ejecutar un modelo de 30.000 millones de parametros con capacidades multimodales en equipos Apple con memoria unificada, algo inviable con el checkpoint original en BF16, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision + modelo de lenguaje); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con grupos de 64 (proyecciones del LM, embeddings y cabeza de salida); BF16 en encoder de vision, adaptador, proyeccion y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye Muse Glimmer Usage Policy) |
| Formato de pesos | safetensors (MLX), 4 shards, 19,51 GB en total |

## Arquitectura y entrenamiento

El modelo base es un VLM de Meta que combina un encoder de vision con un modelo de lenguaje de 30.000 millones de parametros, capaz de procesar texto, imagenes y video y de generar texto. La model card de esta cuantizacion no detalla la arquitectura interna del modelo base (tipo de atencion, profundidad, dimensiones), el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; toda esa informacion remite a la model card original de Meta, no disponible en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la conversion a MLX mediante cuantizacion round-to-nearest con grupos de 64, que preserva en BF16 los componentes sensibles del pipeline visual (encoder, adaptador, proyeccion y normalizaciones) para limitar la perdida de calidad en tareas de imagen y video. Ademas, el ecosistema incluye un modelo asistente DFlash-2 en BF16 para decodificacion especulativa: el asistente propone tokens y el modelo de 30B los verifica, anadiendo 5,54 GB de pesos.

## Capacidades

- Generacion de texto a partir de prompts textuales.
- Comprension de imagenes (image-text-to-text): responder preguntas sobre fotografias y describir contenido visual.
- Comprension de video (video-text-to-text): analizar clips y responder preguntas sobre ellos.
- Razonamiento con control de esfuerzo mediante el parametro `--reasoning-effort` (valores como `low`), lo que sugiere un modo de razonamiento configurable.
- Generacion de codigo: la model card incluye como ejemplo la escritura de una funcion Python.
- Decodificacion especulativa opcional con el modelo asistente DFlash-2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en Mac: ejecutar el modelo con MLX-VLM para generar funciones y fragmentos de codigo en local, aprovechando el ejemplo de la model card (encontrar el primer duplicado en una lista de enteros) sin enviar codigo a servicios externos.
- Analisis de imagenes en local para privacidad: pasar fotografias con `--image` y formular preguntas sobre su contenido, util en entornos donde los datos visuales no pueden salir del dispositivo, como documentacion medica o auditoria interna.
- Revision de clips de video: usar `--video` para resumir o responder preguntas sobre grabaciones, por ejemplo para catalogar material de archivo o extraer informacion de grabaciones de reuniones.
- Prototipado de aplicaciones multimodales en Apple silicon: desarrolladores que quieran integrar entrada de imagen y video en apps de escritorio macOS pueden usar MLX-VLM como backend sin depender de APIs en la nube.
- Evaluacion de cuantizacion: investigadores que comparen la calidad del checkpoint 4-bit frente al BF16 original en tareas de vision-lenguaje, usando el mismo prompt y parametros de generacion.
- Aceleracion de inferencia interactiva: en solicitudes individuales, activar el asistente DFlash-2 con `--draft-model` para reducir la latencia de generacion; para lotes grandes o prompts largos conviene comparar con y sin asistente, ya que el modelo objetivo solo puede ser mas rapido.
- Razonamiento controlado por coste: ajustar `--reasoning-effort` a `low` en tareas simples para reducir tokens generados y latencia, reservando esfuerzo mayor para problemas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 19,51 GB en disco; la memoria en tiempo de ejecucion depende ademas de la longitud de contexto, el tamano de lote y las entradas visuales (no se da una cifra concreta).
- Con decodificacion especulativa: anadir 5,54 GB de pesos del asistente DFlash-2 en BF16.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que el hardware objetivo es Apple silicon (Mac con memoria unificada); no se proporcionan requisitos para GPUs NVIDIA.
- Cabe en consumer GPU: no disponible para GPUs de consumo; en Apple silicon, la viabilidad depende de la memoria unificada del equipo, que debe acomodar los 19,51 GB de pesos mas el contexto y las entradas visuales.
- Opciones de despliegue: MLX-VLM (>=0.8.6) mediante `python -m mlx_vlm generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la decodificacion especulativa puede acelerar solicitudes interactivas individuales y que, en lotes grandes o prompts largos, el modelo objetivo solo puede ser mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-4bit (esta ficha) | 30B (sin verificar) | no disponible | Texto, imagen, video | Apache 2.0 | MLX safetensors 4-bit |
| Muse-Glimmer-1.5-30B (base, BF16) | 30B (sin verificar) | no disponible | Texto, imagen, video | Apache 2.0 | safetensors BF16 |
| Muse-Glimmer-1.5-30B-assistant-BF16 (DFlash-2) | no disponible | no disponible | Asistente de decodificacion especulativa | no disponible | safetensors BF16 |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision en el modelo de lenguaje; no se han publicado evaluaciones que cuantifiquen esa degradacion frente al BF16 original.
- El recuento de parametros de 30B proviene del nombre del modelo y no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de memoria a partir de el.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas con prompts largos o conversaciones multi-turno extensas.
- No se documentan los idiomas soportados ni sesgos conocidos; se remite a la model card original de Meta.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion para esta cuantizacion.
- Restricciones de licencia: Apache 2.0, pero el repositorio incluye ademas la Muse Glimmer Usage Policy, que debe revisarse antes de un uso comercial en produccion.
- El modelo esta empaquetado exclusivamente para MLX; no hay pesos GGUF ni soporte documentado para otros runtimes, lo que limita su despliegue fuera de Apple silicon.
- La decodificacion especulativa anade 5,54 GB de pesos y no siempre mejora el rendimiento: en lotes grandes o prompts largos el modelo objetivo solo puede ser mas rapido.
- El repositorio tiene un uso muy reducido (36 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia comunitaria de validacion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-4bit
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint BF16 de origen: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Modelo asistente DFlash-2 BF16: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Sitio de Nativ: https://runnativ.ai/
