# moonbox-dev/Ministral-3-8B-Instruct-2512-GGUF

## Resumen

Ministral 3 8B Instruct 2512 GGUF es una distribucion cuantizada del modelo multimodal Ministral 3 8B Instruct 2512 de Mistral AI, publicada por moonbox-dev para su uso con llama.cpp en entornos on-device (Metal, CUDA, Vulkan y CPU). El modelo base es un transformer de 8.489.553.920 parametros (aproximadamente 8,5 mil millones) que combina un modelo de lenguaje con un codificador de vision Pixtral, lo que permite entrada de imagen y texto y salida de texto (pipeline image-text-to-text).

El repositorio ofrece seis precisiones de pesos (F16, BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) mas un fichero `mmproj` compartido de 857,1 MB que contiene el codificador de vision y su proyector. La cuantizacion Q6_K, Q5_K_M y Q4_K_M se ha realizado con matriz de importancia (importance matrix) calibrada sobre WikiText-2 train, y el autor publica metricas de divergencia KL frente a BF16 para cada fichero.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de 8B con licencia Apache 2.0 en hardware de consumo, con ficheros de entre 5,20 GB (Q4_K_M) y 16,99 GB (F16/BF16), y con un servidor compatible con la API de chat de llama.cpp. El autor marca Q4_K_M como experimental por superar su umbral de calidad (KL 0,0218 frente al limite de 0,01).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Ministral 3 + codificador de vision Pixtral con proyector) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (las tres ultimas con importance matrix) |
| Idiomas soportados | no disponible (los prompts de evaluacion del autor son 8 en ingles y 4 en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero `mmproj` separado para vision |

## Arquitectura y entrenamiento

El modelo base es Ministral 3 8B Instruct 2512 de Mistral AI, un transformer denso de unos 8,5 mil millones de parametros. La version GGUF conserva la parte de lenguaje en el fichero principal y separa el codificador de vision Pixtral y su proyector en `mmproj-ministral-3-8b-instruct-F16.gguf`, que es comun a todas las precisiones y solo se necesita para entrada de imagen. El modelo es un instruct sin modo de razonamiento: responde directamente, sin etiquetas think.

La conversion se realizo con llama.cpp `b12621` a partir de la revision `f6fae97957` del checkpoint original: `convert_hf_to_gguf.py` genero los ficheros BF16 y mmproj, y `llama-quantize` produjo el resto de precisiones con sus mezclas estandar. Q6_K, Q5_K_M y Q4_K_M se cuantizaron con importance matrix calculada con `llama-imatrix` sobre 200 x 512 tokens de WikiText-2 train usando el fichero Q8_0. El autor verifico que los 531 de 531 tensores del checkpoint original aparecen con los mismos valores en el BF16 y en el mmproj, y aplico un parche de una linea al conversor para incluir la fila de embedding del token [IMG_BREAK], que llama.cpp necesita y que el conversor de b12621 omitia para este formato de checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en formato instruct, con respuesta directa sin modo de razonamiento.
- Entrada de imagen y texto (image-text-to-text) mediante el codificador Pixtral y el fichero mmproj; el autor valida la descripcion de una foto de escritorio con objetos y cables.
- Razonamiento y respuesta a preguntas factuales (el smoke test de Q4_K_M responde correctamente a una pregunta factual).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion del autor usa prompts en ingles y chino, pero no se documenta la cobertura de idiomas.
- Capacidades especiales (audio, codec): el autor menciona que el fichero mmproj contiene el codificador del modelo (audio, vision o codec) cuando lo tiene; en este caso el codificador documentado es el de vision Pixtral.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con `llama-server` y atender peticiones por `/v1/chat/completions` en una maquina de escritorio, sin depender de la nube, gracias a los ficheros de 5,20-6,97 GB en Q4_K_M, Q5_K_M y Q6_K.
- Descripcion y analisis de imagenes en local: con el mmproj cargado y partes `image_url` en la peticion, se pueden generar descripciones de fotos, inventario de objetos o revision de capturas; el autor lo valida con una foto de escritorio con auriculares, raton y teclado.
- Prototipado de aplicaciones multimodales: al ser compatible con la API de chat de llama.cpp, sirve para desarrollar y probar interfaces de vision-lenguaje antes de pasar a un despliegue mayor.
- Procesamiento por lotes en CPU: la disponibilidad de builds para CPU, Vulkan, CUDA y Metal permite ejecutar tareas de generacion de texto o descripcion de imagenes en servidores sin GPU dedicada, usando Q4_K_M o Q5_K_M.
- Evaluacion de cuantizaciones: las metricas de KL y coincidencia de token superior publicadas por el autor permiten elegir la precision segun la memoria disponible y el margen de degradacion aceptable en una aplicacion concreta.
- Educacion e investigacion: un modelo de 8B con licencia Apache 2.0 y pesos GGUF facilita experimentos de ajuste, evaluacion de sesgos o comparativas de cuantizacion en laboratorios con hardware limitado.
- Integracion en herramientas de escritorio: al ejecutarse con llama.cpp en Metal o CUDA, puede incorporarse a aplicaciones de escritorio que necesiten resumir texto o interpretar imagenes sin conexion.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Publica una evaluacion propia de fidelidad de cuantizacion frente a BF16: 12 prompts cortos (8 en ingles, 4 en chino) en la plantilla de chat del modelo, referencia BF16 con decodificacion greedy hasta 64 tokens (642 en total), y cada fichero evaluado con teacher forcing en `llama-server` sobre CUDA (RTX 3080 Laptop, algunas capas en CPU).

| Precision | Tamano | Peso respecto a BF16 | KL de chat | Token superior coincidente |
|---|---|---|---|---|
| F16 | 16,99 GB | igual a BF16 | 0,00004 | 99,8 % |
| BF16 | 16,99 GB | referencia | referencia | referencia |
| Q8_0 | 9,03 GB | 0,54 % | 0,0004 | 99,8 % |
| Q6_K | 6,97 GB | 1,79 % | 0,0022 | 99,2 % |
| Q5_K_M | 6,06 GB | 3,25 % | 0,0054 | 98,3 % |
| Q4_K_M | 5,20 GB | 6,13 % | 0,0218 | 95,3 % |

El umbral de calidad del autor es KL <= 0,01 nats y token superior coincidente >= 90 %; F16, Q8_0, Q6_K y Q5_K_M lo cumplen, y Q4_K_M queda marcado como experimental. Sin importance matrix, Q5_K_M y Q4_K_M empeoran (KL 0,0067 y 0,023 respectivamente).

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero mas el mmproj (857,1 MB) y el contexto; Q4_K_M ronda 5,20 GB de pesos, Q5_K_M 6,06 GB, Q6_K 6,97 GB, Q8_0 9,03 GB y F16/BF16 16,99 GB.
- GPU recomendadas: el autor valida la evaluacion en una RTX 3080 Laptop con algunas capas en CPU; para F16/BF16 conviene una GPU de 24 GB o mas (RTX 4090, A100, H100), y para Q4_K_M/Q5_K_M basta una GPU de consumo de 8-12 GB.
- Cabe en GPU de consumo: si, en Q4_K_M y Q5_K_M con GPUs de 8 GB o mas, y en Q6_K con 12 GB o mas; F16/BF16 requiere 24 GB o descarga de capas a CPU.
- Opciones de despliegue: llama.cpp `b12621` o superior (`llama-server`), con soporte de Metal, CUDA, Vulkan y CPU; el autor documenta el endpoint `/v1/chat/completions` compatible con la API de chat.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que la evaluacion se ejecuto en una RTX 3080 Laptop con capas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral 3 8B Instruct 2512 GGUF (este) | 8,49 B | no disponible | Si (vision Pixtral) | Apache 2.0 | GGUF |
| Ministral 3 8B Instruct 2512 BF16 (base) | 8,49 B | no disponible | Si (vision Pixtral) | Apache 2.0 | safetensors/BF16 |
| Otras cuantizaciones GGUF del mismo base | 8,49 B | no disponible | Si (segun mmproj) | Apache 2.0 | GGUF |

No se dispone en la informacion proporcionada de datos de rendimiento ni de contexto de modelos alternativos de la misma categoria, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Q4_K_M esta marcado como experimental por el autor: su KL de 0,0218 supera el umbral de 0,01, con un 95,3 % de coincidencia de token superior frente a BF16; no es recomendable para produccion que exija alta fidelidad.
- La evaluacion de cuantizacion se basa en solo 12 prompts cortos (642 tokens de referencia) y en un unico hardware (RTX 3080 Laptop con capas en CPU); los resultados pueden no generalizar a otros dominios o idiomas.
- No hay datos publicados de sesgos, riesgo de alucinacion ni cobertura de idiomas del modelo base en la informacion disponible.
- La longitud de contexto no esta documentada en esta ficha; debe consultarse la model card del modelo base antes de usarlo con entradas largas.
- El modelo es instruct sin modo de razonamiento; no se debe esperar un modo thinking ni etiquetas think.
- La licencia Apache 2.0 se hereda del modelo base y se copia en el repositorio; el uso comercial esta permitido bajo esos terminos, pero el fichero mmproj incluye un parche del conversor de llama.cpp que conviene verificar si se regeneran los pesos.
- El modelo base es de Mistral AI; esta publicacion es una derivacion no oficial de moonbox-dev, por lo que la responsabilidad de la cuantizacion y de los ficheros recae en el autor de la derivacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/moonbox-dev/Ministral-3-8B-Instruct-2512-GGUF
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Modelo base (referencia): https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper citado en tags: arxiv:2601.08584 (no verificado en la informacion proporcionada)
