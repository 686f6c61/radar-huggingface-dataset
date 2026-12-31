# AXERA-TECH/Qwen3-Omni-30B-A3B-Instruct-AX8860-llama.cpp

## Resumen

Repositorio de cuantizacion y despliegue de Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal any-to-any (texto, imagen y audio) de tipo Mixture-of-Experts desarrollado por Qwen (Alibaba), adaptado por AXERA-TECH para ejecutarse integramente en la NPU del SoC AX8860 / AX8860P mediante llama.cpp y el backend ggml-axera. El paquete incluye el peso principal en GGUF Q4_K_M (17,28 GiB), el proyector multimodal bf16 con codificador visual ViT de 27 capas y codificador de audio de 32 capas (2,06 GiB), y binarios ARM64 precompilados de la familia llama.cpp (build a249d26a9).

La relevancia practica radica en que demuestra ejecucion 100 % en NPU sin retorno a CPU de un MoE de 30,5 B de parametros totales con capacidad de vision y audio, con cifras medidas de 3.079,9 tok/s en prefill de 2048 tokens, 81,44 tok/s en generacion para un solo flujo y 178,1 tok/s agregados con 8 peticiones concurrentes, todo con un pico de memoria CMM de 23,60 GiB en modo multimodal conjunto. Esto lo situa como opcion de inferencia local en placas embebidas de 48 GiB o 112 GiB, no en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con torre visual ViT y torre de audio (any-to-any) |
| Parametros totales | 30.532.646.912 (segun metadatos del Hub) |
| Parametros activos | 3B por token (nomenclatura A3B); top-8 sobre 128 expertos, 48 capas en el tronco de lenguaje |
| Longitud de contexto | No especificada en la informacion disponible; la model card reporta pruebas con ventana de 32768 tokens en configuracion de 8 flujos concurrentes |
| Tipos de cuantizacion | Q4_K_M (peso principal GGUF, 17,28 GiB) y bf16 (proyector multimodal, 2,06 GiB) |
| Idiomas soportados | Chino (zh), ingles (en) y multilingue; pruebas de ASR en chino e ingles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El tronco de lenguaje es un transformer MoE de 48 capas con 128 expertos y enrutamiento top-8, lo que da los 30,5 B de parametros totales con aproximadamente 3 B activos por token. A este tronco se le anaden dos torres independientes servidas por el proyector `mmproj`: un codificador visual ViT de 27 capas y un codificador de audio de 32 capas, ambos en bf16. La combinacion produce un pipeline any-to-any: texto, imagen y audio como entradas, y texto como salida.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo base Qwen3-Omni. La innovacion destacable de este repositorio no es arquitectonica sino de despliegue: la adaptacion Day-0 al backend ggml-axera permite cargar los GGUF estandar de la comunidad y ejecutar el MoE completo, el ViT y el codificador de audio sobre la NPU de 4 nucleos del AX8860P sin caidas a CPU ni errores, incluyendo soporte de decodificacion con atencion FlashAttention (`-fa 1`) y batching de 8 peticiones.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagen con OCR de detalle: la model card reporta lectura precisa de rotulos como `M1 SOL/SEVILLA` y `EMT MADRID` en escenas reales.
- Codificacion y recuperacion de contexto largo: se reportan aciertos en pruebas de aguja en pajar a 4K de contexto y en preguntas de retorno.
- Generacion de codigo Python y resolucion de cuestiones matematicas, segun las pruebas cualitativas del autor.
- Reconocimiento automatico de voz (ASR) en chino e ingles con transcripcion literal y consultas sobre el contenido del audio.
- Entrada any-to-any: texto, imagen y audio combinables en la misma peticion.
- Servicio compatible con la API OpenAI `/v1/chat/completions`, incluyendo contenido de tipo `input_audio` en base64 y WAV.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- **OCR y digitalizacion documental en el borde**: con `--image-max-tokens 768` el codificador ViT de 27 capas tarda 197,8 ms (185 ms de ellos en NPU) y el TTFT total es de 1.185 ms, lo que permite leer rotulos, carteles y matriculas en una placa embebida sin enviar imagenes a la nube.
- **Transcripcion de audio de larga duracion**: con una realtime factor de 0,30 sobre un audio de 30 segundos (9.210 ms de TTFT), el modelo transcribe a 3,3x la velocidad real, adecuado para procesar notas de voz o grabaciones de reuniones en local.
- **Asistente de voz con preguntas sobre el contenido**: las pruebas de QA sobre audio chino de 4,16 s muestran respuesta semantica correcta con 2.765 ms de TTFT y 61,6 tok/s de decodificacion, lo que da latencias de respuesta de segundos para dialogos cortos.
- **Servicio multiusuario en dispositivo**: con `-c 32768 -np 8` el sistema sostiene 8 peticiones simultaneas a 178,1 tok/s agregados (22,3 tok/s por flujo) con pico CMM de 22,85 GiB, suficiente para un asistente compartido en kiosco, tienda o aula.
- **Asistencia a la programacion offline**: el modelo base genera codigo Python y el despliegue no requiere conexion externa, por lo que resulta apto para entornos con requisitos de confidencialidad donde el codigo no puede salir del sitio.
- **Analisis de imagenes con descripciones detalladas**: con la configuracion de 234 tokens visuales el TTFT baja a 1.145 ms, util para clasificacion y descripcion gruesa de imagenes en flujos de inspeccion industrial o control de calidad.
- **Extraccion de informacion combinada de imagen y audio**: al cargar las tres torres en una misma instancia con 23,60 GiB de pico, se pueden procesar clips de video descompuestos en fotograma y pista de audio en una unica sesion.

## Benchmarks y rendimiento

Mediciones del autor en AX8860P (4 nucleos NPU), con Q4_K_M + mmproj bf16, `llama-bench -ngl 99 -fa 1 -b 2048 -ub 2048 -r 4`, estado termico estable:

| Prueba | Resultado | Notas |
|---|---:|---|
| pp512 | 1.790,4 tok/s | ±17,1 tok/s |
| pp2048 | 3.079,9 tok/s | ±62,0 tok/s |
| pp4096 | 2.700,3 tok/s | ±4,7 tok/s |
| tg128 | 81,44 tok/s | ±0,13 tok/s; 11,12 ms por token |
| Decode concurrente B=1 | 71,1 tok/s | — |
| Decode concurrente B=2 | 77,3 tok/s | 38,6 tok/s por flujo |
| Decode concurrente B=4 | 114,5 tok/s | 28,6 tok/s por flujo |
| Decode concurrente B=8 | 178,1 tok/s | 22,3 tok/s por flujo; 6,77 s para 128 tok por flujo |
| Codificacion ViT 27 capas (768 tokens) | 197,8 ms | 185,0 ms en NPU |
| TTFT multimodal imagen 768 tokens | 1.185 ms | Decode 70,3 tok/s |
| ASR 30 s, RTF | 0,30 | 3,3x tiempo real; 9.210 ms de TTFT |
| ASR 4,16 s chino, RTF | 0,48 | 1.976 ms de TTFT |
| Pico CMM multimodal conjunto | 23,60 GiB | VmHWM 1.677 MiB |
| Pico CMM texto pp2048 | 18,17 GiB | — |
| Pico CMM 8 flujos | 22,85 GiB | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **Plataforma objetivo**: placa AX8860 o AX8860P con al menos 48 GiB de CMM; la variante de 112 GiB es igualmente compatible. La ejecucion es 100 % en NPU con 4 nucleos.
- **Memoria**: pico de 23,60 GiB en multimodal conjunto, 22,85 GiB con 8 flujos de texto y 18,17 GiB en el benchmark de texto aislado. El consumo del host (VmHWM) se mantiene entre 1,2 y 2,1 GiB.
- **Almacenamiento**: unos 19,5 GiB entre pesos, proyector y binarios; se recomiendan 22 GiB libres para incluir la cache de compilacion `axera_cache/`.
- **GPU de consumo**: no aplica; no hay datos de ejecucion en RTX 4090 u otras GPU consumer en la informacion disponible. Sobre GPU NVIDIA el modelo base podria ejecutarse con los mismos GGUF mediante llama.cpp convencional, pero no se reportan cifras.
- **Despliegue**: llama.cpp con backend ggml-axera; el repositorio incluye `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity` en ARM64 (commit a249d26a9), ademas de `run.sh` y `bench.sh`.
- **Latencia**: 11,12 ms por token en texto; TTFT de 1.145-1.846 ms en imagen segun configuracion de tokens visuales; 1.976-9.210 ms en audio segun duracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-Instruct-AX8860-llama.cpp | 30,5 B totales / ~3 B activos | No especificada (hasta 32768 en pruebas) | Texto, imagen, audio | Apache-2.0 | Hugging Face; requiere AX8860/AX8860P |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30,5 B / ~3 B activos | No disponible en esta informacion | Texto, imagen, audio | Apache-2.0 | Hugging Face (pesos originales) |
| Otros modelos any-to-any de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo: es una adaptacion de despliegue y cuantizacion Q4_K_M del modelo base, por lo que hereda sus sesgos y errores. La cuantizacion introduce perdida adicional de precision respecto a los pesos originales.
- El binario precompilado es ARM64 especifico para AX8860 / AX8860P; en otra plataforma hay que recompilar llama.cpp con el backend correspondiente y los scripts `run.sh` y `bench.sh` dejan de ser validos.
- Requiere al menos 48 GiB de CMM disponibles: no es ejecutable en placas de gama inferior ni en GPU de consumo con memoria reducida.
- Riesgo de alucinacion en OCR de texto pequeno: con `--image-max-tokens 256` la model card reconoce menor fidelidad en detalles pequenos, por lo que no debe usarse esa configuracion para lectura fiable de rotulos.
- El soporte multilingue verificado se limita a chino e ingles; no hay evaluacion de calidad en castellano ni en otras lenguas.
- La redaccion de la model card esta en chino: parte de la informacion tecnica no esta traducida y no hay documentacion en castellano.
- No se documentan tasas de error de ASR ni evaluaciones formales de robustez, ni mitigaciones de seguridad o de filtrado de contenido.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantia alguna sobre el modelo ni sobre los binarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-Omni-30B-A3B-Instruct-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Licencia en el repositorio: https://huggingface.co/AXERA-TECH/Qwen3-Omni-30B-A3B-Instruct-AX8860-llama.cpp/blob/main/LICENSE
