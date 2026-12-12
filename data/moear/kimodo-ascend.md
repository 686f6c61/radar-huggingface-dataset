# Moear/Kimodo-Ascend

## Resumen

Kimodo-Ascend es un repositorio de despliegue e inferencia optimizada del modelo de generación de movimiento humano NVIDIA Kimodo-SOMA-RP-v1.2, adaptado para ejecutarse sobre aceleradores Ascend 910C mediante el stack CANN y torch-npu. No se trata de un modelo nuevo entrenado desde cero, sino de una puesta a punto (runtime) que reutiliza los pesos originales de NVIDIA sin modificar parámetros y traslada las optimizaciones al código de servicio. El autor, Moear, publica junto al modelo el servicio Kimodo-API, un plugin de Blender y los datos de validación del rendimiento obtenido.

El modelo subyacente resuelve la generación de secuencias de movimiento esquelético a partir de prompts en inglés, admitiendo también condicionamiento por primer frame o por par de frames inicial y final. La arquitectura combina un codificador de texto basado en Llama 3 8B Instruct con adaptadores LLM2Vec (MNTP y Supervised) y un modelo de difusión de movimiento de aproximadamente 1.130 millones de parámetros (1.133.177.724 bytes en el checkpoint safetensors). El contexto de generación se expresa en frames: los ejemplos publicados cubren 30, 77 y 90 frames a 30 fps.

La relevancia actual reside en dos frentes: por un lado, demuestra que un modelo de difusión de movimiento puede ejecutarse en hardware Ascend con latencias competitivas frente a CUDA; por otro, publica un conjunto reproducible de benchmarks, checksums y scripts de verificación que permiten auditar los resultados sin descargar los pesos. El repositorio declara inferencia desactivada en el Hub (`inference: false`), por lo que el uso requiere el despliegue del servicio propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de movimiento (checkpoint Kimodo-SOMA-RP-v1.2) con codificador de texto Llama 3 8B Instruct + adaptadores LLM2Vec (MNTP y Supervised); optimizaciones de runtime para Ascend 910C con torch-npu |
| Parametros totales | 1.133.177.724 bytes en el checkpoint de movimiento (model.safetensors); el codificador de texto anade un Llama 3 8B Instruct con dos adaptadores |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en tokens; en generacion de movimiento se han validado secuencias de 30, 77 y 90 frames a 30 fps |
| Tipos de cuantizacion | no disponible; el despliegue en Ascend opera en FP32 con HF32 desactivado y GELU exacto |
| Idiomas soportados | zh, en (los prompts de generacion de movimiento documentados estan en ingles) |
| Licencia | NVIDIA Open Model License (license: other, license_name: nvidia-open-model-license) |
| Formato de pesos | safetensors (model.safetensors), config.yaml y seis arrays de normalizacion en stats/; manifiesto assets.json y verificacion WEIGHTS.sha256 |

## Arquitectura y entrenamiento

El modelo base es un generador de movimiento por difusion (DDIM en el proceso de muestreo) que toma embeddings de texto y, opcionalmente, restricciones de frames iniciales o finales para producir secuencias esqueleticas. El condicionamiento textual no lo realiza un encoder ligero, sino un Llama 3 8B Instruct con dos adaptadores LLM2Vec: uno de MNTP (masked next token prediction) y otro supervisado. Esto implica que el pipeline completo de inferencia necesita, ademas de los pesos de movimiento, unos 20 archivos adicionales procedentes de Meta y McGill-NLP, sumando un total de 29 archivos y unos 17,55 GB verificados tanto en CUDA como en Ascend 910C.

El repositorio no documenta el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles. La contribucion tecnica de esta publicacion es el runtime: se anaden cache de tiempo, proyeccion de texto y orientacion, reutilizacion de coeficientes DDIM, fusion de las dos ramas de guiado equivalentes cuando no hay restricciones (tres ramas cuando las hay) y llamadas explicitas a GELU exacto. En un perfilado de 50 pasos, las tareas de computo por paso en dispositivo bajaron de 1.120 a 670. Los pesos originales se mantienen intactos y todas las optimizaciones viven en el codigo de servicio (Kimodo-API).

## Capacidades

- Generacion de movimiento humano a partir de prompts de texto en ingles, con salida en formato BVH descargable desde el servicio HTTP.
- Condicionamiento por primer frame (validado con esqueletos de 30 huesos) y por par de frames inicial y final (validado con 77 huesos).
- Control de duracion y tasa de muestreo: los ejemplos usan 30 fps y secuencias de 3 segundos (90 frames) o 30/77 frames segun el caso.
- Generacion determinista mediante semilla (seed 42 en los benchmarks publicados), con ruido inicial FP32 fijado para comparaciones reproducibles.
- Servicio HTTP con API FastAPI, integrable en pipelines externos.
- Plugin de Blender (Blender-Kimodo-NeDO v1.0.0) para visualizar y aplicar el movimiento generado en escenas 3D.
- Soporte de dos backends de ejecucion con los mismos pesos: NVIDIA CUDA y Ascend 910C.
- Capacidades multilingues limitadas a zh y en segun los metadatos; los prompts documentados son en ingles.
- No se documentan capacidades de tool calling, agentes, vision ni audio; el modelo no es un LLM de proposito general.

## Casos de uso

- Previsualizacion de animaciones en Blender: el plugin Blender-Kimodo-NeDO consume el servicio y aplica el BVH generado a un rig, permitiendo iterar sobre prompts de texto sin salir del entorno de modelado y con latencias de unos 500 ms por peticion en caliente.
- Prototipado de animacion para videojuegos: dado un prompt como "A person walks." y una duracion de 3 segundos a 30 fps, el servicio devuelve una secuencia BVH lista para retargetizar sobre esqueletos de 30 o 77 huesos, adecuada para generar variantes de locomocion de forma masiva.
- Generacion de movimiento con restricciones de keyframes: el modo de primer y ultimo frame permite fijar poses concretas y rellenar la transicion, util para encadenar clips que deben casar con animaciones existentes en un pipeline de produccion.
- Despliegue en infraestructura Ascend: organizaciones con aceleradores Ascend 910C y stack CANN pueden servir el modelo con el mismo peso que en CUDA, evitando depender de GPUs NVIDIA para la inferencia, con latencias medidas de 435 ms (texto) y 398 ms (primer y ultimo frame) en muestreo optimizado.
- Investigacion en generacion de movimiento: el repositorio incluye scripts de verificacion offline (inspect_results.py) y registros JSON de benchmarks que permiten reproducir y auditar las cifras sin descargar los pesos, lo que facilita la comparacion entre backends.
- Servicio interno de generacion de animacion bajo demanda: la API FastAPI con descarga completa de BVH y correccion de movimiento integrada permite montar un microservicio que otros equipos consuman via HTTP, con cache de embeddings de texto para prompts repetidos.
- Benchmarking de portabilidad de modelos de difusion: el conjunto de datos de validacion (service-validation.json, sampling-50.json, ghcr.json) sirve como referencia para medir el coste de portar modelos de difusion de CUDA a Ascend.

## Benchmarks y rendimiento

Datos de muestreo publicados por el autor (prompt "A person walks.", seed 42, 30 fps, 3 segundos, FP32, mediana de 3 ejecuciones tras 1 calentamiento; el tiempo incluye muestreo y retorno, excluye carga, encoding, correccion y exportacion):

| Dispositivo y restriccion | Muestreo upstream | Muestreo optimizado | Aceleracion | Distancia media a referencia CPU |
|---|---:|---:|---:|---:|
| Ascend, texto | 709,04 ms | 435,08 ms | 1,63x | 0,00547 mm |
| Ascend, primer y ultimo frame | 660,35 ms | 397,93 ms | 1,66x | 0,00168 mm |
| NVIDIA CUDA, texto | 480,16 ms | 344,62 ms | 1,39x | 0,00862 mm |
| NVIDIA CUDA, primer y ultimo frame | 466,55 ms | 388,46 ms | 1,20x | 0,00159 mm |

Latencia HTTP extremo a extremo del servicio en Ascend 910C (incluye HTTP en loopback, MotionCorrection y descarga completa de BVH):

| Entrada de prueba | Primera peticion | Mediana de las 3 siguientes |
|---|---:|---:|
| Solo texto | 52,436 s | 494,8 ms |
| Primer frame, 30 huesos | 509,4 ms | 503,2 ms |
| Primer y ultimo frame, 77 huesos | 508,3 ms | 503,4 ms |

La primera peticion de la tabla incluye la carga en frio del modelo y la validacion de pesos (unos 52 s). Sin restricciones, la distancia media por articulacion frente a la implementacion nativa en la misma tarjeta es de aproximadamente 4,74 mm (pico de 14,7 mm), medida sobre 77 articulaciones antes de la correccion de movimiento; el autor advierte que esta metrica no evalua la naturalidad del movimiento. No se han publicado resultados de benchmarks estandar de generacion de movimiento (por ejemplo, FID, diversity o precision) en la informacion disponible.

## Requisitos de hardware

- El despliegue validado usa Ascend 910C con Linux ARM64, CANN 9.2.1, torch 2.12.0+cpu y torch-npu 2.12.0.post3; la alternativa validada es NVIDIA CUDA sobre Linux x86-64 con torch 2.8.0+cu128.
- El conjunto completo de pesos ocupa unos 17,55 GB (29 archivos verificados), incluyendo el Llama 3 8B Instruct y los dos adaptadores LLM2Vec; el checkpoint de movimiento solo pesa aproximadamente 1,1 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del pipeline (encoder de 8B en FP32 mas modelo de difusion) se requiere una GPU o NPU de clase servidor, no se documenta ejecucion en GPUs de consumo.
- GPUs recomendadas: no se publican recomendaciones concretas; los datos de referencia son Ascend 910C y una configuracion CUDA no especificada con torch 2.8.0+cu128.
- Cabe en GPU de consumo: no disponible; no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: Docker Compose v2 con el archivo compose.verified.yaml (imagen fijada en v0.1.0), CANN montado en solo lectura y el comando `weights` del contenedor para descargar y verificar los 29 archivos; tambien se puede ejecutar desde el entorno Pixi del repositorio Kimodo-API (`pixi run --locked weights` y `--verify`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: unas 0,50 s por peticion HTTP en caliente (90 frames, 30 pasos, prompt con cache), 435 ms de muestreo en Ascend con texto y 398 ms con restricciones de primer y ultimo frame; la carga en frio ronda los 52 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo-Ascend (esta ficha) | 1,13 B en checkpoint de movimiento + Llama 3 8B como encoder | Secuencias de 30 a 90 frames a 30 fps | Ascend 910C y CUDA | NVIDIA Open Model License | Hugging Face (inference: false), servicio en GitHub |
| nvidia/Kimodo-SOMA-RP-v1.2 | 1,13 B en checkpoint de movimiento + encoder Llama 3 8B | no disponible | CUDA (referencia upstream) | NVIDIA Open Model License | Hugging Face, requiere acceso |
| Moear/NeDO-Ascend | no disponible | no disponible | Ascend | no disponible | Hugging Face, mismo autor |

La comparacion con alternativas de generacion de movimiento de otros autores (por ejemplo, modelos texto-a-movimiento de la familia MDM o MLD) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base de NVIDIA es la portabilidad a Ascend y las optimizaciones de runtime, no cambios en pesos ni en calidad del modelo.

## Limitaciones y advertencias

- El repositorio declara `inference: false` en el Hub: no se puede usar el widget de inferencia y requiere desplegar el servicio Kimodo-API.
- Los pesos no se modifican; cualquier mejora de calidad depende del modelo base de NVIDIA, no de esta publicacion.
- El condicionamiento textual esta documentado en ingles; los metadatos listan zh y en, pero no se aportan ejemplos de prompts en chino.
- La evaluacion publicada mide latencia y distancia de articulaciones, no naturalidad del movimiento; no hay metricas estandar de calidad de animacion.
- La distancia media de 4,74 mm (pico 14,7 mm) frente a la implementacion nativa sin restricciones indica una desviacion no nula en la salida optimizada.
- El despliegue en Ascend exige Linux ARM64, Docker Compose v2, driver Ascend compatible y CANN 9.2.1; no es un entorno trivial ni portable a cualquier maquina.
- Se requiere acceso autorizado a los repositorios de NVIDIA Kimodo, Meta Llama 3 8B Instruct y McGill-NLP LLM2Vec, cada uno con sus propios terminos; el token de Hugging Face es necesario durante la descarga.
- La licencia NVIDIA Open Model License no es una licencia open source permisiva; conviene revisar sus condiciones antes de un uso comercial.
- No se documentan sesgos del modelo base ni tasas de alucinacion; al ser un generador de movimiento, el riesgo equivalente es producir animaciones fisicamente implausibles o que no correspondan al prompt.
- El rendimiento medido corresponde a una unica configuracion de hardware y a prompts con cache; prompts nuevos, colas de espera y encoding en CPU pueden incrementar la latencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moear/Kimodo-Ascend
- README en ingles: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/README.en.md
- Modelo base NVIDIA: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Revision fijada del modelo base: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2/tree/0e3c89024d896064b6851201373f7834784a386b
- Servicio Kimodo-API: https://github.com/Moeary/Kimodo-API
- Plugin de Blender: https://github.com/Moeary/Blender-Kimodo-NeDO/releases/tag/v1.0.0
- Modelo NeDO-Ascend: https://huggingface.co/Moear/NeDO-Ascend
- Release v0.1.0 de Kimodo-API: https://github.com/Moeary/Kimodo-API/releases/tag/v0.1.0
- Compose verificado: https://github.com/Moeary/Kimodo-API/blob/v0.1.0/compose.verified.yaml
- Metodologia de validacion: https://github.com/Moeary/Kimodo-API/blob/main/docs/VALIDATION.md
- Manifiesto de assets: https://github.com/Moeary/Kimodo-API/blob/main/kimodo_api/assets.json
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Meta Llama 3 8B Instruct: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- LLM2Vec MNTP: https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp
- LLM2Vec Supervised: https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised
- Datos de validacion del servicio: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/benchmarks/service-validation.json
- Experimento temprano de 50 pasos: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/benchmarks/sampling-50.json
- Datos de latencia HTTP: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/benchmarks/ghcr.json
- Resumen de imagenes: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/images.json
- Script de verificacion offline: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/inspect_results.py
- Manifiesto completo: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/assets.json
- Checksums de pesos: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/WEIGHTS.sha256
- Peticion de ejemplo solo texto: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/requests/free.json
- Peticion de ejemplo primer frame 30 huesos: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/requests/first30.json
- Peticion de ejemplo primer y ultimo frame 77 huesos: https://huggingface.co/Moear/Kimodo-Ascend/blob/main/requests/pair77.json
