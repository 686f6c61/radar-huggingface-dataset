# Malbit-M/Qwen3-ASR-0.6B-OpenVINO

## Resumen

Qwen3-ASR-0.6B-OpenVINO es una conversion a formato OpenVINO IR del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen y exportado por Malbit-M para inferencia local con OpenVINO GenAI. El modelo original es un sistema ASR de 0,6 x 10^9 parametros disenado para transcribir audio a texto; esta version no es un modelo reentrenado, sino una conversion de pesos de 0,6 B de parametros con dos variantes de cuantizacion, INT8 y FP16, pensadas para ejecutarse en CPU e Intel GPU.

La relevancia de esta ficha esta en que permite desplegar ASR de tamano reducido sin GPU dedicada, con artefactos OpenVINO que incluyen encoder y decoder compilados, tokenizador y detokenizador en IR, y una tuberia especifica, `ASRPipeline`, del runtime OpenVINO GenAI. La metadata del repositorio destaca coreano e ingles como idiomas principales, dado que son los idiomas principales en la validacion registrada; no obstante, se aclara que no es la lista completa de idiomas soportados por el modelo base.

El repo ocupa 2,4 GB y se ha publicado bajo licencia Apache-2.0. Las pruebas de humo realizadas por el autor con los ficheros FP16 en CPU e Intel GPU han pasado, y las sumas SHA-256 de los 35 ficheros de ambas variantes estan documentadas. Es un candidato util para aplicaciones de transcripcion local en escritorio y para integraciones que necesitan un modelo pequeno, sin dependencia de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversión OpenVINO IR de Qwen3-ASR-0.6B; encoder/decoder con soporte de past) |
| Parametros totales | 0,6 B (segun nombre del modelo base) |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (compresion de pesos) y FP16 |
| Idiomas soportados | Coreano y ingles destacados en la metadata de la conversion; el autor indica que no es la lista completa del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino`), variantes `int8/` (18 ficheros) y `fp16/` (17 ficheros) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base mas alla de indicar que se trata de Qwen3-ASR-0.6B y que la exportacion se realiza con la tarea `automatic-speech-recognition-with-past`, lo que implica un modelo encoder-decoder con gestion de estados pasados durante la decodificacion. En concreto, cada variante incluye pares de ficheros IR para encoder, decoder, tokenizer y detokenizer, junto con los ficheros de configuracion, preprocesado y, en el caso INT8, compresion.

No se proporcionan datos de entrenamiento del modelo original: no consta numero de tokens de audio, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La exportacion INT8 se realizo con `optimum-cli export openvino --task automatic-speech-recognition-with-past --weight-format int8`, usando `nncf` 3.4.0 y `openvino` 2026.4.1; la FP16 se exporto con `weight_format: fp16` y `extra_args: []`. No se llevo a cabo ningun entrenamiento ni ajuste fino en esta conversion.

## Capacidades

- Transcripcion de voz a texto (ASR) sobre audio mono a 16 kHz.
- Inferencia local en CPU e Intel GPU mediante OpenVINO GenAI `ASRPipeline`.
- Soporte de decodificacion con `max_new_tokens` para controlar la longitud de la salida.
- Idiomas destacados: coreano e ingles, segun la validacion registrada por el autor.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta soporte de vision, audio generativo ni multimodalidad mas alla del ASR.
- No consta un modo de razonamiento ni etiquetas think propias.

## Casos de uso

- Transcripcion local de reuniones en escritorio: integracion de `ASRPipeline` en una aplicacion de escritorio que procesa audio mono a 16 kHz y guarda el texto resultante, sin necesidad de GPU CUDA.
- Servicios de subtitulado en tiempo casi real con CPU: al ser un modelo de 0,6 B con variante INT8, puede atender flujos de audio en servidores sin acelerador, delegando el encolado y el streaming de audio a la aplicacion.
- Aplicaciones offline de dictado en escanear y editar: la variante FP16 ofrece mayor fidelidad numerica y cabe en portatiles con CPU moderna; util en entornos con restricciones de conectividad.
- Integracion en pipelines de transcripcion en lote sobre Intel GPU: la tuberia OpenVINO GenAI permite usar el dispositivo `GPU` en tarjetas integradas Intel para procesar lotes de audios en segundo plano.
- Validacion y auditoria de audio en coreano e ingles: el modelo cubre estos dos idiomas con verificacion registrada por el autor, adecuado para sistemas de atencion al cliente que operen en esos idiomas.
- Prototipado de aplicaciones ASR dentro de un runtime comun: al usar IR de OpenVINO, el mismo despliegue puede ejecutarse en distintos equipos Intel con una unica configuracion de runtime.
- Preproduccion de pruebas de regresion de audio: el repositorio facilita hashes SHA-256 para verificar integridad de ficheros, util en pipelines de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 0,6 B de parametros y se ejecuta en CPU, por lo que en tarjetas Intel integradas cabe en memoria compartida con holgura.
- GPU recomendadas: el autor indica soporte de CPU e Intel GPU; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad en GPU de consumo: consta prueba de humo satisfactoria en CPU e Intel GPU; no consta prueba en RTX 4090 ni en otras GPUs NVIDIA.
- Opciones de despliegue: OpenVINO GenAI `ASRPipeline` (runtime compatible con IR de la version 2026.4.1); no consta soporte de vLLM, llama.cpp ni Ollama en la documentacion.
- Latencia y throughput estimados: no disponibles. Las pruebas consistieron en un smoke test, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Malbit-M/Qwen3-ASR-0.6B-OpenVINO | 0,6 B | no disponible | Apache-2.0 | Hugging Face (repo privado durante la redaccion, con revision fijada) | OpenVINO IR INT8/FP16 |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | Apache-2.0 | Hugging Face | no disponible en la busqueda |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y al artefacto exportado.

## Limitaciones y advertencias

- No es una version oficial de Qwen; la conversion la realiza Malbit-M y puede introducir diferencias de tokenizer o configuracion no auditadas internamente.
- El repositorio estaba marcado como privado en la documentacion, y la descarga requiere autenticacion y fijar la revision del commit Malbit-M correspondiente.
- Cada variante tiene su propio conjunto de directorios: no se debe copiar `openvino_config.json` de INT8 al directorio FP16 ni descargar solo los ficheros `.bin`.
- La cuantizacion INT8 puede reducir la precision de transcripcion en audio ruidoso o con acentos; la FP16 es la opcion mas conservadora.
- La metadata de idiomas destaca coreano e ingles; otras lenguas del modelo base no estan verificadas en esta conversion.
- No constan datos de sesgos, alucinaciones ni evaluaciones de calidad ASR en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar `LICENSE` y `NOTICE` y verificar hashes con `SHA256SUMS`.
- El codigo de inferencia de ejemplo requiere `openvino-genai` y `librosa`; el dispositivo `GPU` solo debe usarse en hardware Intel compatible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Malbit-M/Qwen3-ASR-0.6B-OpenVINO
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Fichero de procedencia (referenciado en el repo): `PROVENANCE.md`
- Hashes de integridad (referenciado en el repo): `SHA256SUMS`
