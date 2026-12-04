# Chungulus/Qwen4-35B-A3B-Q3_K_S-GGUF

## Resumen

Qwen4-35B-A3B-Q3_K_S-GGUF es una cuantización de tipo Q3_K_S en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con un total de 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token (de ahí el sufijo A3B). Está diseñado para tareas de imagen-a-texto (image-text-to-text) y conversación multimodal.

Esta ficha describe la variante cuantizada, no el modelo original. El propósito de esta publicación es ofrecer una versión comprimida a Q3_K_S que pueda ejecutarse con llama.cpp en hardware más modesto, manteniendo el pipeline multimodal del modelo base. El repositorio incluye además un fichero separado con los embeddings n-gram originales de Qwen4 y un proyector multimodal (mmproj) en F16 para entrada de imágenes.

La relevancia de esta ficha radica en que permite evaluar si una cuantización Q3_K_S de un MoE multimodal de 35B es viable para despliegue local. No obstante, la información publicada por el autor es mínima: no se documentan resultados de benchmarks, idiomas soportados ni detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), segun tags del modelo base |
| Parametros totales | 20.480.458.752 (dato real de safetensors del repo); nominal 35B segun nombre del modelo base |
| Parametros activos | ~3B (sufijo A3B del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_S (esta publicacion); embeddings n-gram en fichero separado; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards: 00001-of-00003, etc.) + fichero PLE separado + mmproj F16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada de imagen y salida de texto, segun el pipeline_tag `image-text-to-text`. El nombre indica 35B parámetros totales con ~3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El recuento real de parámetros en safetensors del repositorio cuantizado es de 20.480.458.752, discrepancia que probablemente refleja la diferencia entre el recuento nominal y el almacenado tras excluir componentes o por el formato del checkpoint.

La cuantización Q3_K_S se generó directamente desde el modelo base mediante llama.cpp (commit 59b71652). El autor indica que verificó todas las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos. Una particularidad técnica es que el GGUF contiene los embeddings n-gram originales de Qwen4 almacenados en su propio fichero (`ple-Qwen4-35B-A3B-Q4_0.gguf`), lo que permite colocarlos de forma independiente en disco. Para entrada de imagen se usa un proyector multimodal separado (`mmproj-Qwen4-35B-A3B-F16.gguf`). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes: entrada de imagen mediante `--mmproj` y `--image` en llama.cpp.
- Razonamiento: el flag `--reasoning off` en el ejemplo de uso sugiere que el modelo base dispone de un modo de razonamiento que puede activarse o desactivarse.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, audio, visión): visión confirmada por el pipeline; thinking mode probable por el flag de razonamiento; audio no disponible.

## Casos de uso

- Asistente multimodal local con imágenes: el modelo puede recibir una imagen y una pregunta de texto y generar una descripción o respuesta, usando el mmproj F16 y el flag `--image` en llama.cpp. Adecuado para entornos sin conexión donde no se puede enviar datos a la nube.
- Análisis de documentos escaneados: al aceptar entrada de imagen, puede extraer y describir contenido de capturas o páginas escaneadas, integrándose en un pipeline local de procesamiento documental.
- Prototipado de aplicaciones de visión-lenguaje: desarrolladores que quieran experimentar con un MoE multimodal de 35B en hardware de consumo pueden usar esta cuantización Q3_K_S para validar ideas antes de pasar a infraestructura mayor.
- Generación de descripciones de imágenes para accesibilidad: el modelo puede producir texto alternativo o descripciones detalladas de imágenes en un flujo batch con llama-cli o llama-server.
- Evaluación comparativa de cuantizaciones: esta publicación sirve para medir la degradación de calidad de Q3_K_S frente al modelo original en tareas de imagen-a-texto, usando el mismo prompt y la misma imagen.
- Despliegue en estaciones de trabajo con GPU de gama alta de consumo: el tamaño del repo (27,8 GB) permite alojar los shards en un SSD y cargar el modelo con llama.cpp en equipos con suficiente VRAM o con offloading a RAM.
- Investigación sobre MoE multimodal eficiente: el fichero PLE separado permite estudiar el impacto de colocar los embeddings n-gram en disco de forma independiente, útil para experimentos de memoria y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los shards Q3_K_S suman aproximadamente 27,8 GB en disco; en VRAM se requiere un orden de magnitud similar para carga completa, más el mmproj F16 y el fichero PLE. No se dispone de cifra oficial del autor.
- GPU recomendadas: para carga completa, GPU con 24-48 GB de VRAM (A100 40/80 GB, H100, RTX A6000, o dos RTX 4090 en paralelo). Con offloading parcial a RAM, una RTX 4090 (24 GB) o RTX 3090 puede ejecutar el modelo con menor throughput.
- Cabe en GPU de consumo: parcialmente, mediante offloading con llama.cpp; no cabe entero en una GPU de 24 GB sin dividir capas entre VRAM y RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) es el soporte documentado por el autor. vLLM, TGI y Ollama no están confirmados para este formato y arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar; referencia de calidad |
| Qwen4-35B-A3B-Q3_K_S-GGUF (esta ficha) | 20,48B en safetensors, ~3B activos | no disponible | Apache 2.0 | GGUF Q3_K_S | Cuantización de 3 bits; menor calidad, menor huella |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización Q3_K_S es agresiva (3 bits) y puede degradar la calidad de generación y la fidelidad en tareas de imagen-a-texto frente al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El autor no documenta sesgos conocidos ni evaluación de seguridad del modelo base ni de esta cuantización.
- Riesgo de alucinación inherente a modelos generativos; no hay datos específicos para este checkpoint.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano ni en otros idiomas sin evaluación propia.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta sin consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los componentes (mmproj, embeddings n-gram) en sus repositorios originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- El uso requiere pasar el fichero PLE separado y, para imágenes, el mmproj; una invocación incorrecta de llama.cpp puede producir errores o resultados degradados.
- No se confirma soporte en vLLM, TGI u Ollama; el despliegue está limitado a llama.cpp según la documentación del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q3_K_S-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
