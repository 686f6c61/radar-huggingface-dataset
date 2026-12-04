# Chungulus/Qwen4-35B-A3B-Q3_K_M-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba). La ficha que nos ocupa no es el modelo original, sino una cuantizacion GGUF en formato Q3_K_M publicada por el usuario Chungulus, generada directamente a partir de los pesos oficiales con llama.cpp. El modelo emplea una arquitectura MoE (mixture of experts) con 35.000 millones de parametros nominales y aproximadamente 20.480 millones de parametros reales almacenados en safetensors, lo que sugiere una nomenclatura comercial basada en parametros totales del checkpoint y no en los efectivos por token.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de gran tamano en hardware de consumo mediante cuantizacion agresiva (Q3_K_M) y llama.cpp, con soporte de entrada de imagen a traves de un proyector multimodal separado (mmproj). El repositorio incluye ademas un fichero independiente con el embedding n-gram original de Qwen4, disenado para poder ubicarse en disco de forma separada.

El modelo base declara licencia Apache 2.0, lo que facilita su uso comercial. No obstante, la informacion disponible sobre idiomas, datos de entrenamiento y benchmarks es muy limitada en esta ficha, por lo que muchos campos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 35B nominales (20.480.458.752 reales en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (este repo); mmproj en F16; embedding n-gram en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards Q3_K_M + fichero PLE Q4_0 + mmproj F16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) y capacidad multimodal de entrada de imagen y texto, segun el pipeline declarado (image-text-to-text). La cuantizacion aqui publicada conserva la estructura original y anade un fichero separado con el embedding n-gram (PLE) de Qwen4 en Q4_0, lo que permite colocarlo de forma independiente en disco y gestionar la memoria de forma mas flexible. El proyector multimodal se distribuye como mmproj en F16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones especificas de atencion o decodificacion. La model card de esta cuantizacion solo documenta el proceso de conversion con llama.cpp (commit 59b7165) y la verificacion de codificaciones de tensores, estructura de ficheros y digests SHA-256.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto combinados (image-text-to-text): acepta imagenes mediante `--mmproj` y `--image`.
- Modo de razonamiento conmutable: el ejemplo de la model card usa `--reasoning off`, lo que implica soporte de etiquetas think en el modelo base.
- Ejecucion local mediante llama.cpp con soporte de sharding en multiples ficheros GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo: cargar los tres shards Q3_K_M junto con el mmproj F16 permite describir imagenes y responder preguntas sobre ellas sin depender de la nube, usando llama-cli o llama-server.
- Prototipado de asistentes de vision en hardware de consumo: la cuantizacion Q3_K_M reduce el peso a unos 29,4 GB de repositorio, lo que hace viable probar el modelo en GPUs con 24-32 GB de VRAM o en configuraciones con offload a CPU.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando entrada de imagen y prompts de texto largos, siempre que el contexto del modelo base lo permita.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de la cuantizacion facilita su integracion en productos comerciales internos.
- Evaluacion comparativa de cuantizaciones: al estar generada directamente desde los pesos oficiales y con digests verificados, sirve como referencia reproducible para medir la perdida de calidad de Q3_K_M frente a otros niveles.
- Experimentacion con modos de razonamiento: el flag `--reasoning off` permite alternar entre respuestas directas y cadenas de razonamiento, util para estudiar el coste/beneficio en tareas de matematicas o logica.
- Integracion en pipelines de investigacion con llama.cpp: el formato GGUF y la separacion del embedding n-gram facilitan la orquestacion en scripts y la colocacion de ficheros en distintos dispositivos de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 29,4 GB; en Q3_K_M se necesita aproximadamente esa cifra para cargar todos los shards, mas el mmproj F16 y el fichero PLE Q4_0, por lo que conviene prever 32 GB o mas de memoria total (VRAM + RAM con offload).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de gama alta con 24 GB (RTX 3090/4090) usando offload parcial a CPU; con 32 GB (RTX 5090 o similar) cabe con mas holgura.
- Cabe en GPU de consumo: si, de forma parcial; en 24 GB requerira offload de capas a CPU y penalizara la latencia.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, frontends como Ollama o LM Studio si admiten el modelo y el mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (Q3_K_M, este repo) | 35B nominales / 20,48B reales | no disponible | Si (image-text-to-text) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (original) | 35B nominales | no disponible | Si | Apache 2.0 | safetensors |
| Otras cuantizaciones Q3_K_M del mismo base | 35B nominales | no disponible | Si | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria. La comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M es agresiva: es esperable una perdida de calidad frente a los pesos originales en tareas de razonamiento y vision, aunque no se han publicado mediciones en esta ficha.
- El autor de la cuantizacion es un tercero (Chungulus), no el equipo Qwen; la responsabilidad sobre la fidelidad de la conversion recae en el publicador, si bien declara verificacion de tensores y digests SHA-256.
- No hay informacion sobre sesgos, tasas de alucinacion ni comportamiento multilingue del modelo base en la informacion proporcionada.
- La longitud de contexto no esta documentada aqui; no debe asumirse un valor concreto sin consultar la model card oficial de Qwen.
- El uso del modo de razonamiento (etiquetas think) puede incrementar notablemente el consumo de tokens y la latencia; el ejemplo oficial lo desactiva con `--reasoning off`.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero LICENSE del repositorio y la model card del modelo base para confirmar terminos aplicables a la cuantizacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
