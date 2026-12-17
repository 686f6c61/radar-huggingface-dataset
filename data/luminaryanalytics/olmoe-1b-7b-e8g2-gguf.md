# LuminaryAnalytics/OLMoE-1B-7B-E8G2-GGUF

## Resumen

OLMoE-1B-7B-E8G2-GGUF es una cuantizacion de 2 bits del modelo instructivo allenai/OLMoE-1B-7B-0125-Instruct, publicada por LuminaryAnalytics. Se trata de una mezcla de expertos (MoE) de 6.919.161.856 parametros totales con aproximadamente 1.000 millones de parametros activos por token, disenada originalmente por el Allen Institute for AI (AI2) para investigacion abierta en modelos de lenguaje.

La relevancia de esta version concreta reside en el formato de cuantizacion E8G2 (2.0625 bits por peso, con codebook esferico de 8 dimensiones en FP16 y transformada RHT-256 fusionada en el kernel CUDA gate+up+GLU), que reduce el modelo a 1,78 GiB y permite ejecutarlo integramente en una unica GPU de consumo como la RTX 5090. El autor la presenta como una release de verificacion rapida de 30 segundos del runtime que tambien emplea en sus releases de mayor tamano.

Es un artefacto de nicho orientado a validar el backend llama-cpp-e8g2 y a medir throughput de inferencia en hardware consumer, no un modelo base nuevo: la arquitectura, los datos de entrenamiento y las capacidades subyacentes son las del OLMoE-1B-7B-0125-Instruct original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, derivada de OLMoE-1B-7B-0125-Instruct |
| Parametros totales | 6.919.161.856 |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo base indica 1B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | E8G2 (2.0625 bpw, codebook esferico 8D FP16 de 4 KB, RHT-256) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,9 GB (archivo GGUF de 1,78 GiB) |
| Libreria | gguf / llama.cpp (fork llama-cpp-e8g2) |
| Modelo base | allenai/OLMoE-1B-7B-0125-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es OLMoE-1B-7B-0125-Instruct, un transformer con capas de mezcla de expertos desarrollado por AI2. El modelo tiene 6.919.161.856 parametros totales, de los cuales solo una fraccion se activa por token (el identificador del modelo base indica 1B activos). La model card de esta publicacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo base de AI2 y no se reproduce aqui.

La innovacion tecnica de esta release es exclusivamente de inferencia: el formato E8G2 combina un codebook esferico de 8 dimensiones en FP16 (4 KB) con una transformada RHT-256 ejecutada en registros warp y un kernel CUDA fusionado gate+up+GLU. El autor publica el codigo de compilacion (build_llama_cpp_e8g2.sh) con soporte para CUDA (sm_120), Metal y CPU x86_64/ARM64, y un paper tecnico con DOI en Zenodo. No se documentan cambios en los pesos mas alla de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento y respuesta a instrucciones heredados del modelo instructivo base OLMoE-1B-7B-0125-Instruct.
- Ejecucion en llama.cpp con servidor compatible con la API de OpenAI (llama-server).
- Benchmarking de throughput con llama-bench (prefill pp512 y decode tg128).
- Soporte de despliegue en CUDA, Metal y CPU mediante el fork llama-cpp-e8g2.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Verificacion de la cadena de compilacion E8G2: el modelo sirve como prueba rapida de 30 segundos para validar que build_llama_cpp_e8g2.sh compila correctamente en CUDA, Metal o CPU antes de desplegar releases mayores del mismo autor.
- Benchmark de hardware consumer: con 1,78 GiB y un throughput medido de 9.273,44 tok/s en prefill y 686,91 tok/s en decode sobre RTX 5090, es util para caracterizar el rendimiento del kernel fusionado gate+up+GLU en GPUs sm_120.
- Servidor local de chat en ingles: llama-server expone una API compatible con OpenAI, lo que permite integrarlo en prototipos de aplicaciones conversacionales que corran en una sola GPU de consumo.
- Evaluacion de cuantizacion a 2 bits: investigadores pueden comparar la calidad de E8G2 frente a otras cuantizaciones del mismo modelo base para medir la degradacion introducida por 2.0625 bpw.
- Entornos con memoria muy limitada: al ocupar menos de 2 GiB, cabe en GPUs de gama media y en CPUs, lo que facilita pruebas en portatiles o nodos sin acelerador.
- Pipeline de CI para el runtime llama-cpp-e8g2: el modelo y sus comandos de benchmark documentados permiten comprobar regresiones de rendimiento en cada cambio del fork.

## Benchmarks y rendimiento

| Modelo | Tamano | Backend | pp512 (prefill) | tg128 (decode) |
|---|---|---|---|---|
| OLMoE-1B-7B-0125-Instruct-E8G2 | 1,78 GiB | RTX 5090 CUDA (sm_120, gate+up+GLU fusionado) | 9.273,44 ± 163,89 tok/s | 686,91 ± 30,82 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son los de throughput anteriores, medidos con llama-bench (-ngl 99 -t 14 -p 512 -n 128) sobre una compilacion fresca con --cuda.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para los pesos (1,78 GiB) mas la cache KV y overhead del runtime; el modelo cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: RTX 5090 (unica GPU con medicion publicada, 686,91 tok/s en decode); por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia poder cargarlo integramente.
- Cabe en GPU consumer: si, al ocupar menos de 2 GiB es viable en practicamente cualquier GPU dedicada y tambien en CPU.
- Opciones de despliegue: llama.cpp mediante el fork llama-cpp-e8g2 (llama-server, llama-bench), con backends CUDA (sm_120), Metal y CPU x86_64/ARM64.
- Latencia y throughput: 9.273,44 tok/s en prefill y 686,91 tok/s en decode sobre RTX 5090 con -ngl 99 -t 14; no hay mediciones publicadas para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-E8G2-GGUF (esta release) | 6,92B totales (MoE) | No disponible | 686,91 tok/s decode en RTX 5090 (E8G2) | Apache 2.0 | GGUF, requiere fork llama-cpp-e8g2 |
| allenai/OLMoE-1B-7B-0125-Instruct | 6,92B totales (MoE) | No disponible | No disponible en esta informacion | Apache 2.0 | Safetensors, transformers |
| Otras cuantizaciones GGUF del mismo modelo base | 6,92B totales (MoE) | No disponible | No disponible en esta informacion | Apache 2.0 | GGUF estandar, llama.cpp mainline |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. La ventaja de esta release es el tamano (1,78 GiB) y el soporte del kernel E8G2; la desventaja es que exige un fork especifico de llama.cpp en lugar del runtime estandar.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- La cuantizacion a 2,0625 bpw introduce degradacion de calidad frente al modelo en precision completa; no se publican evaluaciones que cuantifiquen esa perdida.
- Requiere el fork llama-cpp-e8g2 y compilar con build_llama_cpp_e8g2.sh; no es compatible con llama.cpp mainline ni con Ollama o vLLM en su estado actual.
- La model card no documenta sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la release se autodefine como verificacion rapida, no como artefacto listo para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento debe verificarse tambien respecto al modelo base de AI2.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el comportamiento del modelo tras la cuantizacion en tareas de razonamiento largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/OLMoE-1B-7B-E8G2-GGUF
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- Release frontier 2.8T del mismo autor: https://huggingface.co/LuminaryAnalytics/Kimi-K3.1-Pro-E8G2-GGUF
- Release companion 552B: https://huggingface.co/LuminaryAnalytics/DeepSeek-V4.1-Flash-1214-E8G2
- Paper tecnico y artefactos (Zenodo DOI): https://doi.org/10.5281/zenodo.25259531
