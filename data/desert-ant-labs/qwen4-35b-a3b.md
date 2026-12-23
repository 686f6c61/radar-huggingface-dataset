# desert-ant-labs/qwen4-35b-a3b

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, desarrollado por el equipo Qwen de Alibaba Cloud. Este repositorio de desert-ant-labs no contiene el modelo original, sino una conversion de sus pesos al formato propietario `.antk` para el SDK Desert Ant, orientado a ejecucion local en macOS, Linux y Windows sobre Apple Silicon (Metal), GPU NVIDIA (CUDA), Vulkan y CPU.

La relevancia del paquete reside en que reduce el modelo a ediciones cuantizadas de 24,72 GB (Desert Ant Silver, con expertos enrutados en 3 y 4 bits) y 27,89 GB (Standard 4-bit MXFP4/NL4), lo que permite ejecutar un MoE multimodal de 35B en equipos con 32 GB de memoria unificada o VRAM. Incluye codificador de vision Q8 embebido y decodificacion especulativa mediante el modulo MTP nativo, con velocidades declaradas de hasta 688 tokens/s en una RTX 5090 y 105 tokens/s en un Mac mini M6.

El modelo base es multimodal (texto e imagen), conversacional, con soporte de razonamiento en varios pasos, codigo y modo de pensamiento. La licencia Apache-2.0 del modelo original se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal texto-imagen, con modulo MTP nativo para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Desert Ant Silver sub-4-bit (3-bit NL3 en proyecciones `gate_up` enrutadas, 4-bit NL4 en `down_proj` y capas densas, embeddings 8-bit); Standard 4-bit MXFP4/NL4; codificador de vision Q8 embebido en ambas |
| Idiomas soportados | Ingles (`en` segun la model card); no disponible informacion sobre otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El paquete de desert-ant-labs anade un modulo MTP (multi-token prediction) nativo embebido que se usa como borrador para decodificacion especulativa, y un codificador de vision cuantizado a Q8 que anade 484 MB a cada archivo y se carga de forma perezosa en la primera imagen en Metal y Vulkan.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original paso por fases de RLHF o DPO. La model card tampoco detalla innovaciones de atencion mas alla de la propia arquitectura MoE y el MTP. La conversion a `.antk` se genero desde el repositorio `desert-ant-core` y fija la version v0.2.4 del formato.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de sesiones multi-turno.
- Razonamiento multi-paso y modo de pensamiento (thinking mode) segun la guia del SDK.
- Generacion y asistencia en codigo, matematicas y redaccion.
- Comprension de imagenes: entrada de texto e imagen (pipeline `image-text-to-text`), con preguntas sobre el contenido visual.
- Decodificacion especulativa mediante MTP nativo para acelerar la inferencia.
- Ejecucion local multiplataforma: Apple Silicon (Metal), NVIDIA (CUDA), Vulkan y CPU.
- Streaming de tokens mediante la API Swift del SDK.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con 3B parametros activos y 688 tokens/s en RTX 5090, el modelo puede autocompletar y revisar codigo en local sin depender de la nube, integrandose en editores o pipelines de desarrollo.
- Analisis de imagenes en escritorio: el codificador de vision Q8 permite responder preguntas sobre capturas, diagramas o documentos escaneados; el tiempo hasta el primer token en una imagen de 1 MP es de 4,18 s en RTX 5090 y 10,5 s en Mac Studio M3 Ultra.
- Razonamiento multi-paso en local para tareas de analisis: el modo de pensamiento y el MTP permiten cadenas de razonamiento largas con latencia reducida en equipos de 32 GB o mas.
- Procesamiento de documentos con texto e imagen: extraccion y resumen de informacion de PDFs escaneados o capturas en un flujo local, sin enviar datos a servicios externos.
- Generacion de texto y redaccion asistida en portatiles Apple Silicon: 157 tokens/s en MacBook Pro M4 Max y 84,2 tokens/s en M1 Max lo hacen viable para escritura interactiva.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU, Vulkan o GPU local con licencia Apache-2.0, es adecuado para organizaciones que no pueden usar APIs en la nube.
- Evaluacion comparativa de motores de inferencia: el repositorio publica mediciones frente a llama.cpp y MLX, util para decidir el backend en funcion del hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican datos de velocidad de decodificacion (tokens/s, Desert Ant SDK 7.1.0, edicion Silver, 256 tokens generados por prompt, greedy):

| Dispositivo | Desert Ant | llama.cpp | MLX |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 688 | 404 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 204 | 124 | 66,1 |
| MacBook Pro M4 Max (36 GB) | 157 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 105 | 79,0 | no disponible |
| MacBook Pro M1 Max (32 GB) | 84,2 | no disponible | no disponible |
| AMD Radeon 780M (30 GB, Vulkan) | 25,5 | no disponible | no disponible |

Sin decodificacion especulativa, Desert Ant decodifica a 494 tokens/s en RTX 5090, 157 tokens/s en Mac Studio M3 Ultra, 121 tokens/s en MacBook Pro M4 Max, 65,1 tokens/s en Mac mini M6, 72,9 tokens/s en MacBook Pro M1 Max y 25,5 tokens/s en AMD Radeon 780M. Tiempo hasta el primer token con imagen de 1 MP (1024x1024): 4,18 s en RTX 5090 (0,15 s en seguimiento de texto), 10,5 s en Mac Studio M3 Ultra (0,65 s) y 18,4 s en AMD Radeon 780M.

## Requisitos de hardware

- Memoria: la edicion Silver ocupa 24,72 GB y la Standard 4-bit 27,89 GB; la model card recomienda equipos con 32 GB o mas de memoria.
- Apple Silicon: Mac mini M6 (32 GB), MacBook Pro M1 Max (32 GB), MacBook Pro M4 Max (36 GB) y Mac Studio M3 Ultra (96 GB) con Metal.
- GPU NVIDIA: RTX 5090 (32 GB) con CUDA; no se detallan otros modelos.
- Otras GPU: AMD Radeon 780M (30 GB) mediante Vulkan.
- CPU: soportado, sin cifras de rendimiento publicadas.
- Despliegue: SDK Desert Ant (CLI `da run` / `da bench` y API Swift `LLM.load`); tambien se ofrecen comparativas con llama.cpp y MLX.
- Throughput y latencia: ver tabla de benchmarks; el tiempo hasta el primer token con imagen es de 4,18 s en RTX 5090 y 10,5 s en Mac Studio M3 Ultra.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones detalladas del modelo base Qwen/Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparativa se limita a los aspectos documentados.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| desert-ant-labs/qwen4-35b-a3b | 35B totales, 3B activos | no disponible | `.antk` (SDK Desert Ant) | Apache-2.0 | Hugging Face, 841 descargas |
| Qwen/Qwen4-35B-A3B (upstream) | 35B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete usa un formato propietario `.antk` y requiere el SDK Desert Ant; no es directamente cargable en vLLM, llama.cpp, Ollama o TGI.
- La model card solo declara ingles como idioma soportado; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- Estado beta (v0.2.4): pueden producirse cambios incompatibles en el formato o en la API.
- La cuantizacion sub-4-bit de los expertos enrutados puede degradar la calidad frente al modelo base en tareas sensibles; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de seguridad ni de sesgos.
- El codificador de vision se carga de forma perezosa en Metal y Vulkan, lo que anade latencia en la primera imagen.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del SDK Desert Ant y del modelo base upstream.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/desert-ant-labs/qwen4-35b-a3b
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos v0.2.4: https://huggingface.co/desert-ant-labs/qwen4-35b-a3b/tree/v0.2.4
- SDK Desert Ant Core: https://github.com/Desert-Ant-Labs/desert-ant-core
- CLI Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Guia del LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- Instalador macOS/Linux: https://desertant.com/install.sh
- Instalador Windows: https://desertant.com/install.ps1
- Grafica de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/qwen4-35b-a3b/speed-sdk-7.1.0.png
