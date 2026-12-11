# FastFlowLM/Gemma4-E4B-MTP-NPU2

## Resumen

Gemma4-E4B-MTP-NPU2 es un paquete de pesos auxiliares publicado por FastFlowLM: se trata del asistente de decodificacion especulativa por prediccion multi-token (MTP) del modelo Gemma 4 E4B de Google, convertido para ejecutarse en la NPU de los procesadores AMD Ryzen AI mediante el runtime FastFlowLM (`flm`). No es un modelo autonomo: carece de tokenizer, plantilla de chat y torres de vision y audio, y depende del paquete principal `gemma4-it:e4b` (Gemma4-E4B-IT-NPU2), que no modifica.

Su relevancia es practica: actua como "draft model" de un modelo objetivo mayor y permite acelerar la decodificacion entre 1,68x y 2,18x en cargas predecibles (codigo, matematicas, tool calls) sobre una NPU de consumo, sin alterar la distribucion de salida del modelo principal cuando se muestrea con temperatura mayor que cero. El asistente es una red de 4 capas en BF16 de unos 80 millones de parametros, con KV compartida con el modelo objetivo y una cabeza de vocabulario dispersa de centroides en dos etapas.

El paquete se distribuye bajo licencia Apache-2.0, con los pesos reempaquetados de forma bit-exacta en el layout de tiles BF16 `n32_k256_kmajor` de la NPU. Requiere FastFlowLM 1.0.16 o superior y su ventana de drafting se limita a contextos de hasta 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Asistente de decodificacion especulativa multi-token (MTP); transformer de 4 capas con KV compartida con el modelo objetivo y cabeza de vocabulario dispersa de centroides en dos etapas |
| Parametros totales | ~80 millones (asistente); el modelo objetivo Gemma 4 E4B se distribuye aparte en `gemma4-it:e4b` |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | ventana de drafting de 1.024 tokens; mas alla, decodificacion token a token con el contexto completo conservado por el modelo principal |
| Tipos de cuantizacion | pesos en BF16 reempaquetados en tiles `n32_k256_kmajor`; fichero `mtp_weight.q4nx` de 159.138.408 bytes |
| Idiomas soportados | no disponible (heredados del modelo principal Gemma 4 E4B) |
| Licencia | Apache-2.0 |
| Formato de pesos | `mtp_weight.q4nx` (formato propio de FastFlowLM para NPU), derivado de `model.safetensors` upstream |

## Arquitectura y entrenamiento

El asistente es una red de 4 capas en BF16 entrenada por Google (upstream `google/gemma-4-E4B-it-assistant`, revision `8d0031ea8c2109e2b1e86bb9368a4539b537f80a`) para predecir varios tokens futuros a la vez. Comparte la cache KV con el modelo objetivo y emplea una cabeza de vocabulario dispersa de centroides en dos etapas, lo que reduce el coste de proyectar sobre el vocabulario completo en cada paso de drafting. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el asistente.

La conversion a NPU se realizo con el conversor `convert_gemma4_mtp.py` del FastFlowLM dev kit (contribuido en el PR FastFlowLM#1252), en un entorno fijado con Python 3.12 y torch 2.13.0+cpu. Las matrices se reempaquetaron bit-exactamente en el layout de tiles de la NPU; las normas, escalares de capa, el embedding/head atado y el `token_ordering` se conservaron exactos. El checker `check_gemma4_mtp_q4nx.py` reporta cero violaciones contra los safetensors upstream. Como el orden de las claves de metadatos de safetensors no es fijo, otra ejecucion produce los mismos tensores pero puede generar un SHA-256 distinto; `MANIFEST.sha256` lista los hashes del paquete.

## Capacidades

- Decodificacion especulativa: propone K tokens borrador por paso (por defecto 3; `FLM_MTP_K` permite de 1 a 7) que el modelo principal verifica en una pasada fusionada en NPU.
- Verificacion con preservacion de distribucion: con sampler (temperatura mayor que 0) cada posicion se muestrea y compara con el borrador, de modo que la salida sigue la distribucion del modelo principal.
- Aceleracion de generacion de codigo, matematicas y tool calls en cargas con alta predictibilidad.
- No realiza generacion autonoma: no tiene tokenizer, plantilla de chat ni torres de vision o audio propias; estas capacidades dependen de `gemma4-it:e4b`.
- Desactivacion de la especulacion mediante `FLM_DFLASH=0`, con decodificacion identica a `gemma4-it:e4b`.
- Sin soporte propio de tool calling, agentes, multilingueismo ni modo thinking: son capacidades del modelo principal.

## Casos de uso

- Aceleracion de inferencia local en portatiles con Ryzen AI: desplegar `flm run gemma4-mtp:e4b` para obtener entre 1,68x y 1,86x mas throughput en generacion de codigo y matematicas sobre la NPU, sin GPU dedicada.
- Asistentes de codigo en el editor: la carga de `merge_sort` (256 tokens, contexto 32k) pasa de 14,38 a 24,10 tok/s, lo que reduce la latencia percibida en autocompletado y explicacion de fragmentos.
- Razonamiento matematico interactivo: en GSM8K con contexto de 1k el rendimiento sube de 14,29 a 26,54 tok/s con longitud de aceptacion 3,33, adecuado para tutoria o resolucion paso a paso.
- Pipelines de tool calling: con contexto de 32k el rendimiento alcanza 31,48 tok/s (2,18x), el mejor caso medido, util para agentes que emiten llamadas estructuradas de forma repetitiva.
- Despliegue en entornos sin conectividad: al ejecutarse sobre NPU local con FastFlowLM, permite inferencia privada en portatiles AMD Ryzen AI sin depender de la nube.
- Evaluacion y desarrollo de tecnicas de decodificacion especulativa: el paquete sirve como referencia reproducible (converter y checker incluidos) para estudiar aceptacion de borradores y layouts de tiles en NPU.
- Procesamiento de documentos largos con contexto de hasta 32k: mas alla de los 1.024 tokens el modelo sigue funcionando a velocidad base (13,21 tok/s), por lo que es viable para resumenes y QA sobre textos extensos aunque sin ganancia de especulacion.

## Benchmarks y rendimiento

Mediciones del contribuidor (FastFlowLM#1252) en AMD Ryzen AI 9 HX 370, Linux XRT, `--pmode performance`, greedy, `think=false`, `FLM_MTP_K=3`:

| Carga | Contexto | `gemma4-it:e4b` | `gemma4-mtp:e4b` | Aceleracion |
|---|---:|---:|---:|---:|
| GSM8K, 32 preguntas | 1k | 14,29 tok/s | 26,54 tok/s (aceptacion 3,33) | 1,86x |
| GSM8K, 5 preguntas | 32k | 14,27 tok/s | 25,00 tok/s (aceptacion 3,16) | 1,75x |
| Codigo Python (`merge_sort`, 256 tokens) | 32k | 14,38 tok/s | 24,10 tok/s | 1,68x |
| Tool call | 32k | ~14,4 tok/s | 31,48 tok/s | 2,18x |
| Chat multi-turno, prompt por encima de 1.024 tokens | 32k | ~13,2 tok/s | 13,21 tok/s (decodificacion simple) | 1,00x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en porcentaje de acierto) en la informacion disponible; las cifras anteriores miden throughput, no precision.

## Requisitos de hardware

- NPU AMD Ryzen AI (probado en Ryzen AI 9 HX 370 con Linux XRT); no es un paquete para GPU CUDA ni CPU generica.
- Runtime FastFlowLM 1.0.16 o superior; el comando `flm pull gemma4-mtp:e4b` descarga tanto el asistente como el modelo principal `gemma4-it:e4b`.
- Espacio en disco: 0,2 GB para este paquete (159.138.408 bytes el fichero de pesos), mas el paquete principal `gemma4-it:e4b` que debe acompanarlo.
- VRAM: no aplica en el sentido de GPU dedicada; el asistente reside en la NPU y comparte KV con el modelo objetivo. No se dispone de cifras de memoria del sistema requeridas.
- No cabe en GPU consumer por diseno: esta empaquetado exclusivamente para el layout de tiles de la NPU de Ryzen AI.
- Opciones de despliegue: FastFlowLM (`flm`) exclusivamente; no hay versiones para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: de 13,21 a 31,48 tok/s segun carga y contexto; la ganancia desaparece fuera de la ventana de 1.024 tokens.
- Variables de control: `FLM_MTP_K` (1 a 7, por defecto 3) y `FLM_DFLASH=0` para desactivar la especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-MTP-NPU2 (este) | ~80 M (asistente) | drafting hasta 1.024 tokens | Acelerar decodificacion en NPU Ryzen AI | Apache-2.0 | Hugging Face, via FastFlowLM |
| `gemma4-it:e4b` (Gemma4-E4B-IT-NPU2) | no disponible | no disponible | Modelo principal sin especulacion | Apache-2.0 (heredada) | FastFlowLM |
| `google/gemma-4-E4B-it-assistant` | ~80 M | no disponible | Asistente MTP upstream en safetensors | Apache-2.0 | Hugging Face (Google) |

No se dispone de datos publicados de otros asistentes de decodificacion especulativa para NPU AMD Ryzen AI que permitan una comparacion de rendimiento directa.

## Limitaciones y advertencias

- No es un modelo autonomo: sin `gemma4-it:e4b` no genera nada; instalarlo por separado es inutil.
- La ventana de drafting se limita a 1.024 tokens de contexto; por encima, la aceleracion cae a 1,00x y el rendimiento iguala al modelo base.
- La ganancia depende de la predictibilidad del texto: tool calls y codigo se benefician mas que chat libre o texto creativo.
- Solo funciona en NPU AMD Ryzen AI con FastFlowLM 1.0.16 o superior y Linux XRT; no hay soporte para CUDA, ROCm generico ni CPU.
- El SHA-256 del fichero de pesos no es estable entre ejecuciones del conversor (los tensores si son identicos); verificar contra `MANIFEST.sha256`.
- Las cifras de rendimiento proceden de un unico contribuidor y un unico equipo (Ryzen AI 9 HX 370); pueden no reproducirse en otros modelos de NPU.
- Riesgo de alucinacion y sesgos: heredados del modelo principal Gemma 4 E4B, no caracterizados en esta ficha.
- Idiomas soportados: no documentados en el paquete; dependen de `gemma4-it:e4b`.
- Uso comercial permitido por Apache-2.0, pero conviene revisar las condiciones del modelo principal de Google antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Gemma4-E4B-MTP-NPU2
- Modelo upstream: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Repositorio FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- PR de contribucion (converter y checker): https://github.com/ROCm/FastFlowLM/pull/1252
