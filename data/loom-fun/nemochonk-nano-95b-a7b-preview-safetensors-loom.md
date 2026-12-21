# loom-fun/NemoChonk-Nano-95B-A7B-Preview-safetensors-loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-safetensors-loom es un paquete de conversion y servicio publicado por el usuario loom-fun para ejecutar el modelo multimodal Mistral NemoChonk Nano 95B A7B Preview en GPUs AMD mediante el runtime Loom. No es un modelo entrenado desde cero: es una redistribucion en formato safetensors que reorganiza los pesos del modelo base de Mistral (proyecciones densas en Q8_0, expertos en MXFP4 y pesos de vision en BF16) sin recuantizarlos, para su uso con `loom-serve` sobre hardware AMD con memoria unificada.

El modelo base es un Mixture-of-Experts de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token (de ahi el sufijo A7B), con capacidad de vision e image-text-to-text y soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP). El paquete anade presets de concurrencia (hasta 1.048.576 tokens compartidos con backing fijo) y normalizacion de JSON de tool calls.

Su relevancia radica en que ofrece una via de despliegue local de un MoE de gran tamano en equipos AMD Strix Halo (Radeon 8060S con 128 GB de memoria unificada), sin depender de GGUF, con resultados medidos de 62,32 tokens/s en decodificacion corta y 2.008,1 tokens/s de procesamiento de prompt a 2K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 95B (segun denominacion del modelo base) |
| Parametros activos | A7B, aproximadamente 7B activos por token |
| Longitud de contexto | Hasta 1.048.576 tokens compartidos en el preset `chat-1m` (1M); presets alternativos de 128K, 32K y 8K |
| Tipos de cuantizacion | Proyecciones densas Q8_0, expertos MXFP4, pesos de vision BF16 (conversion sin recuantizar) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other); componentes del paquete bajo MIT y Apache |
| Formato de pesos | safetensors (shards `consolidated-*-of-00004.safetensors`); sin GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de Mistral con 95B de parametros totales y unos 7B activos por token, disenado para tareas de texto e image-text-to-text. Incorpora Multi-Token Prediction (MTP) con profundidad de drafting de hasta 7 tokens, lo que permite decodificacion especulativa y acelera la generacion en inferencia local. El paquete de loom-fun no modifica la arquitectura: reordena los valores y escalas de los expertos y cambia los bindings de tensores para adaptarlos al runtime Loom, manteniendo las proyecciones densas en Q8_0, los expertos en MXFP4 y la torre de vision en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO; esos datos no aparecen en la informacion proporcionada. La innovacion tecnica destacable del paquete es la conversion local en CPU con verificacion de tamano y SHA-256 contra `source.lock.json`, la exposicion de presets de concurrencia con pool compartido dinamico y la normalizacion de JSON de tool calls con caracteres Unicode escapados.

## Capacidades

- Generacion de texto y razonamiento, con control de esfuerzo de razonamiento mediante el parametro `reasoning_effort`.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con pesos de vision en BF16.
- Tool calling / function calling, validado en seis turnos con historial Unicode escapado en distintos encodings JSON.
- Decodificacion especulativa mediante MTP con profundidad de hasta 7 tokens, con equivalencia verificada 16/16 frente a decodificacion sin drafting.
- Concurrencia multi-cliente: presets de 4 y 8 filas de peticion con hasta 1.048.576 tokens compartidos.
- Generacion de hasta 65.536 tokens de salida en los presets de contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en local: con el preset `chat-1m` el modelo mantiene hasta 1.048.576 tokens compartidos, adecuado para analizar documentos extensos o historiales de conversacion muy largos sin salir del equipo.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text con torre de vision en BF16, permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto de referencia.
- Agentes con tool calling: el soporte verificado de function calling en multiples turnos y la normalizacion de JSON escapado lo hacen apto para pipelines de agentes que invocan APIs externas.
- Servicio multiusuario en estacion de trabajo AMD: los presets `chat-8x128k` y `chat-4x256k` reparten el pool entre 8 o 4 clientes concurrentes, util para equipos que comparten una unica maquina Strix Halo.
- Generacion acelerada en produccion local: la decodificacion especulativa MTP con profundidad hasta 7 reduce la latencia de generacion, con 62,32 tokens/s en decodificacion corta y 73,72 tokens/s tras prompt de 2K.
- Procesamiento por lotes de prompts largos: el rendimiento de prefill medido (1.770,6 tokens/s a 1K y 2.008,1 tokens/s a 2K) favorece cargas de resumen o extraccion sobre documentos de decenas de miles de tokens.
- Evaluacion e investigacion de MoE en hardware AMD: el paquete permite reproducir inferencia de un MoE de 95B en memoria unificada sin GGUF, con scripts de verificacion de kernels y referencias golden incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones locales del autor en un Ryzen AI Max+ 395 con Radeon 8060S (128 GB de memoria unificada) y preset `chat-1m` con MTP activado:

| Metrica | Valor |
|---|---|
| Decodificacion codiciosa corta | 62,32 tokens/s |
| Decodificacion tras prompt de 2K | 73,72 tokens/s |
| Procesamiento de prompt a 1K | 1.770,6 tokens/s |
| Procesamiento de prompt a 2K | 2.008,1 tokens/s |

Resultados de correctitud publicados por el autor:

| Comprobacion | Resultado | Alcance |
|---|---|---|
| Kernels GPU | Pass | 18 tests de proyeccion y 4 de zero-skipping MXFP4 |
| Referencias golden | Registradas | 24 prompts de texto en llama.cpp CPU, hasta 32K |
| Comparacion con tokenizer estandar | Flagged | Un split de token en `1969` provoco un fallo |
| Comparacion text-aware | Pass | 11 coincidencias y 13 casi-empates en 24 prompts |
| Vision | Pass | 6 imagenes, incluidos 3 casi-empates |
| Consistencia concurrente | Pass | 4 clientes en `chat-1m` igualaron ejecuciones individuales |
| Equivalencia MTP | Pass | 16/16 completions identicas con y sin drafting |
| Tool calls | Pass | 6 turnos e historial Unicode escapado en varios encodings JSON |
| Muestreo | Parcial | Temperatura, top-k y semillas pasaron; sin comparacion de distribucion |
| Divergencia KL | No medida | Sin referencia float32 equivalente para estos pesos |

## Requisitos de hardware

- GPU AMD compatible con Loom; el autor probo con Radeon 8060S (Strix Halo) y 128 GB de memoria unificada.
- Espacio en disco: aproximadamente 59 GiB para los shards originales de Mistral y 55 GiB para los ficheros convertidos, mas dependencias.
- Linux, Python 3.11 o superior, `hrx-loom[hf]==0.3.0`, numpy, huggingface_hub y torch CPU.
- La primera peticion carga los pesos y puede tardar varios minutos.
- Despliegue mediante `loom-serve` con presets (`chat-1m`, `chat-128k`, `chat-32k`, `chat-8x128k`, `chat-4x256k`, `chat-8x8k`, `chat-4x8k`); no requiere GGUF ni llama.cpp para servir.
- Latencia y throughput: 62,32 tokens/s en decodificacion corta y 2.008,1 tokens/s de prefill a 2K en el hardware de referencia.
- No se indica soporte para GPUs NVIDIA ni para GPU de consumo con VRAM limitada; el modelo de 95B con expertos MXFP4 no cabe en GPUs consumer convencionales de 24 GB.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas en la informacion proporcionada. La unica referencia directa es el propio modelo base y la variante GGUF del mismo autor:

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview (base, Mistral) | 95B totales / ~7B activos | no disponible | safetensors | no disponible | mistral-5-ecosystem-open-weight |
| NemoChonk-Nano-95B-A7B-Preview-safetensors-loom (este) | 95B totales / ~7B activos | hasta 1.048.576 tokens (preset `chat-1m`) | safetensors convertido | Loom (`loom-serve`) | mistral-5-ecosystem-open-weight + MIT/Apache en componentes |
| NemoChonk-Nano-95B-A7B-Preview-loom (GGUF) | 95B totales / ~7B activos | no disponible | GGUF | Loom | no disponible |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La licencia del modelo base es `mistral-5-ecosystem-open-weight` (license: other); es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El paquete no incluye los pesos: requiere descargar los shards originales de Mistral y ejecutar una conversion local de un solo uso.
- La primera peticion puede tardar varios minutos por la carga de pesos.
- La comparacion con tokenizer estandar quedo marcada como "flagged": un split de token en `1969` provoco un fallo, lo que indica posibles discrepancias de tokenizacion frente a llama.cpp.
- El muestreo solo se valido parcialmente (temperatura, top-k y semillas), sin comparacion de distribucion; la divergencia KL no se ha medido por falta de referencia float32 equivalente.
- El preset `chat-4x8k` dispone de solo 8.192 tokens totales con backing fijo, lo que limita su uso a conversaciones muy cortas.
- No se exponen los modos de logits en host, tool calls con thinking desactivado ni decision API.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin validacion.
- El rendimiento medido corresponde exclusivamente a un Ryzen AI Max+ 395 con Radeon 8060S; no hay datos para otras GPUs AMD ni NVIDIA.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-safetensors-loom
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision de shards originales: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Variante GGUF del mismo autor: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom/tree/7b3a3e7eb8dd4b6563a4ad482ffc63a229ffc4dc
- Revision anterior del loader safetensors: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-safetensors-loom/tree/d52c790715323ea0d2ab40e957ef678dec3e9fd6
- Informe de mediciones y limitaciones: `REPORT.md` en el repositorio
- Creditos: `CREDITS.md` en el repositorio
- Licencia MIT: `LICENSE-MIT.txt` en el repositorio
- Licencia Apache: `LICENSE-APACHE.txt` en el repositorio
- Licencia Mistral: `LICENSE.md` en el repositorio
