# Chungulus/Qwen4-35B-A3B-Q2_K-GGUF

## Resumen

Qwen4-35B-A3B-Q2_K-GGUF es una cuantización GGUF de tipo Q2_K del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La cuantización la ha publicado el usuario Chungulus usando llama.cpp directamente sobre los pesos originales, y está pensada para ejecutar el modelo en entornos con recursos limitados de memoria. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto y genera texto.

El modelo base es un modelo de mezcla de expertos (MoE) con 35B parámetros nominales y aproximadamente 3B parámetros activos por token, según indica el propio nombre. El repositorio cuantizado ocupa 25,6 GB y se distribuye en tres fragmentos GGUF más un fichero independiente para los embeddings n-gram del modelo original y un fichero mmproj para el procesamiento de imágenes. La licencia es Apache 2.0.

Es relevante porque permite probar un modelo multimodal de gran tamaño en hardware de consumo mediante cuantización agresiva a 2 bits, a costa de una pérdida de calidad que el autor no documenta con métricas. El repositorio no incluye resultados de benchmarks ni detalles de entrenamiento más allá de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mezcla de expertos (MoE), segun el nombre del modelo base; detalles no disponibles |
| Parametros totales | 35B nominales (nombre del modelo); el campo safetensors del repo indica 20.480.458.752 parametros |
| Parametros activos | aproximadamente 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K para los tensores principales; Q4_0 para el fichero de embeddings n-gram; F16 para el mmproj de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 fragmentos) mas fichero de embeddings y mmproj separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, segun la nomenclatura, un transformer con mezcla de expertos de 35B parametros totales y unos 3B activos por token. La model card de esta cuantizacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco detalla innovaciones de atencion o decodificacion.

La model card menciona que el GGUF conserva el embedding n-gram original de Qwen4, almacenado en un fichero propio (ple-Qwen4-35B-A3B-Q4_0.gguf) para permitir su colocacion independiente en disco. La cuantizacion se genero con llama.cpp sobre una revision concreta del modelo base y el autor afirma haber verificado las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos, ademas de una prueba corta de generacion de texto.

## Capacidades

- Generacion de texto y razonamiento, con un modo de razonamiento que puede desactivarse mediante el flag `--reasoning off` en llama-cli.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada de imagenes a traves del fichero mmproj en F16.
- Soporte de conversacion multimodal al combinar el fichero mmproj con `--image`.
- Capacidades de codigo y matematicas: no documentadas en la informacion disponible.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking: la model card menciona un flag de razonamiento, pero no detalla el formato de las etiquetas think.

## Casos de uso

- Pruebas de concepto en hardware de consumo: la cuantizacion Q2_K reduce el peso a unos 25,6 GB, lo que permite evaluar un MoE multimodal de 35B en equipos con suficiente RAM o VRAM sin necesidad de infraestructura de datacenter.
- Experimentacion con modelos multimodales en local: el fichero mmproj permite pasar imagenes junto con texto usando llama.cpp, util para prototipos de descripcion de imagenes o respuesta a preguntas visuales.
- Evaluacion comparativa de cuantizaciones: sirve para medir la degradacion de calidad de un Q2_K frente a cuantizaciones mayores del mismo modelo base en tareas de texto y vision.
- Desarrollo offline y entornos sin conectividad: al ser GGUF ejecutable con llama.cpp, puede desplegarse en maquinas aisladas para pruebas de generacion de texto.
- Investigacion sobre MoE de bajo numero de parametros activos: con unos 3B activos por token, es util para estudiar el equilibrio entre coste computacional y calidad en inferencia local.
- Generacion de texto asistida por imagen en flujos de trabajo de escritorio: integrable en herramientas que consumen GGUF y admiten entrada multimodal, como interfaces de linea de comandos basadas en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que una prueba corta de generacion de texto paso con llama.cpp, sin cifras de calidad ni de rendimiento.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 25,6 GB, por lo que se necesita al menos esa cantidad de memoria para cargar todos los ficheros; con offloading parcial puede reducirse, pero el autor no documenta requisitos minimos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un despliegue completo en GPU requiere tarjetas con 24 GB o mas (por ejemplo, RTX 4090, A100 o H100) o bien repartir entre RAM y VRAM.
- GPU de consumo: puede intentarse en tarjetas de 24 GB con offloading parcial de capas a CPU, aunque no hay datos de rendimiento que lo confirmen.
- Opciones de despliegue: llama.cpp (llama-cli segun la model card); otras herramientas compatibles con GGUF como Ollama o servidores basados en llama.cpp no se mencionan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q2_K-GGUF (este) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | GGUF Q2_K | Cuantizacion agresiva, multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors | Pesos originales, sin perdida por cuantizacion |
| Otras cuantizaciones del mismo base | 35B nominales, ~3B activos | no disponible | Apache 2.0 | GGUF Q4/Q5/Q8 | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q2_K es muy agresiva y puede degradar de forma notable la calidad respecto a los pesos originales; el autor no publica metricas de esa perdida.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles.
- Riesgo de alucinacion inherente a los modelos generativos; no cuantificado en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no procede del equipo oficial de Qwen, sino de un tercero; conviene validar los pesos antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; debe revisarse la licencia y model card originales.
- El campo de parametros del repo (20.480.458.752) no coincide con los 35B del nombre, lo que sugiere que el conteo corresponde a otra representacion; conviene verificarlo antes de dimensionar el hardware.
- No se documentan limitaciones de contexto ni el formato exacto del modo de razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q2_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revision de llama.cpp citada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
