# afanasjev/Hy-MT3-7B-W4A16-Marlin

## Resumen

Hy-MT3-7B-W4A16-Marlin es una cuantizacion GPTQ de 4 bits (pesos W4, activaciones A16) del modelo de traduccion multilingue tencent/Hy-MT3-7B, tercera generacion de la familia Hy de Tencent orientada a traduccion automatica en 102 idiomas. El checkpoint lo publica el usuario afanasjev y no introduce cambios arquitectonicos: es una conversion del modelo base para reducir su huella de memoria y habilitar kernels Marlin en GPU NVIDIA de consumo.

El modelo base emplea la arquitectura densa `hunyuan_v1_dense` con aproximadamente 7.500 millones de parametros y una ventana de contexto que el autor del checkpoint configura hasta 32.768 tokens en vLLM. La cuantizacion se realiza con `llmcompressor` en formato `compressed-tensors`, con grupo de 128 y la capa `lm_head` preservada en precision original, lo que permite ejecutar un modelo de traduccion de 7B en tarjetas de 24 GB de VRAM como la RTX 3090 o la RTX 4090.

Su relevancia practica es doble: por un lado, abarata el despliegue de un traductor multilingue de calidad en hardware consumer; por otro, sirve como referencia reproducible de un pipeline de cuantizacion orientado a cargas de traduccion, con un dataset de calibracion especifico de pares de frases en lugar de texto generico. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 7.504.568.320 (~7,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM por el autor del checkpoint) |
| Tipos de cuantizacion | W4A16 GPTQ, group size 128, formato compressed-tensors con kernels Marlin; `lm_head` en precision original |
| Idiomas soportados | 102 idiomas (modelo base Hy-MT3); el listado completo no esta disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / GPTQ) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo denso tencent/Hy-MT3-7B, de arquitectura `hunyuan_v1_dense`, con unos 7.500 millones de parametros. No hay informacion en la documentacion disponible sobre la composicion exacta del dataset de preentrenamiento del modelo base, el numero de tokens utilizados ni las etapas de alineacion (RLHF/DPO) aplicadas por Tencent; esos datos corresponden a la model card original de Hy-MT3-7B y no se detallan en este repositorio.

La innovacion tecnica del checkpoint reside en el proceso de cuantizacion: GPTQ W4A16 con grupo de 128 ejecutado mediante `llmcompressor`, dentro del wrapper reproducible vllm-quant. La calibracion emplea 6.144 pares de frases multilingues extraidos de Helsinki-NLP/opus-100 (12 pares / 24 direcciones), con `max_seq_length=2048` y empaquetado, renderizados en el formato de chat propio del modelo (instruccion de traduccion seguida de la traduccion de referencia como turno del asistente). La cobertura incluye lenguas germanicas, romances, eslavas y turquicas, CJK, arabe, devanagari, tailandes y vietnamita, de modo que las estadisticas de cuantizacion reflejan tanto la lectura de la peticion como la escritura de la traduccion en los alfabetos de uso real. La capa `lm_head` se mantiene en su precision original para preservar la distribucion de salida del vocabulario.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con foco en pares de lenguas con alfabetos diversos (latino, cirilico, arabe, devanagari, CJK, thai, vietnamita).
- Generacion de texto condicionada por instrucciones de traduccion en formato de chat.
- Manejo de contextos largos de hasta 32.768 tokens en la configuracion de despliegue recomendada, util para documentos completos o parrafos extensos.
- Ejecucion eficiente en GPU consumer mediante kernels Marlin y el formato compressed-tensors.
- Compatibilidad con vLLM, incluyendo prefix caching, chunked prefill, scheduling asincrono y KV cache cuantizada en int8 por cabeza (`int8_per_token_head`).
- Soporte nativo en transformers a partir de la version 5.6.0 (requisito declarado por el autor).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede procesar secciones completas de manuales o guias dentro de su ventana de 32.768 tokens, manteniendo coherencia terminologica a lo largo del texto y traduciendo entre pares de lenguas europeas y asiaticas.
- Localizacion de interfaces y cadenas de producto: al ser un modelo de traduccion dedicado y cuantizado a 4 bits, permite desplegar un servicio de traduccion por lotes en una sola RTX 4090, con coste de infraestructura bajo y latencia adecuada para pipelines nocturnos.
- Atencion al cliente multilingue: integrado en vLLM con prefix caching y chunked prefill, puede gestionar conversaciones multi-turno en varios idiomas sobre un mismo backend, traduciendo mensajes entrantes y salientes en tiempo casi real.
- Traduccion de articulos y contenido editorial: la calibracion sobre pares de frases de opus-100 cubre estilos variados, lo que resulta adecuado para textos narrativos e informativos en lenguas romances, germanicas, eslavas y turquicas.
- Procesamiento de corpus de investigacion: investigadores en linguistica computacional pueden generar traducciones de referencia a gran escala en una unica GPU, con throughput alto gracias a `--max-num-seqs=64` y `--max-num-batched-tokens=16384`.
- Servicio de traduccion autohospedado con API compatible con OpenAI: el tag `endpoints_compatible` y el comando `vllm serve` documentado permiten exponer el modelo como endpoint HTTP y sustituir APIs comerciales en flujos internos.
- Traduccion de subtitulos y transcripciones: la ventana de contexto amplia y el soporte de alfabetos no latinos lo hacen util para subtitulado en idiomas como arabe, hindi, tailandes o vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del checkpoint no incluye metricas BLEU, COMET, MMLU ni comparaciones cuantitativas con otros modelos; unicamente describe el proceso de cuantizacion y la configuracion de despliegue.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 14,0 GB en disco; en inferencia con vLLM y `--gpu-memory-utilization=0.95` esta pensado para tarjetas de 24 GB, incluyendo cache KV y overhead del runtime.
- GPU recomendadas por el autor: NVIDIA RTX 3090 y RTX 4090 (24 GB), con `--tensor-parallel-size=1`.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090 y, previsiblemente, en cualquier GPU con 24 GB o mas que soporte kernels Marlin. No se documenta su comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: vLLM es la via soportada y documentada, con `--dtype=half`, `--max-model-len=32768`, `--enable-chunked-prefill`, `--enable-prefix-caching`, `--async-scheduling`, `--kv-cache-dtype=int8_per_token_head` y `--trust-remote-code`. Requiere `transformers>=5.6.0`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afanasjev/Hy-MT3-7B-W4A16-Marlin | ~7,5B | 32.768 (config. vLLM) | W4A16 GPTQ + Marlin | Apache 2.0 | Hugging Face, 93 descargas |
| tencent/Hy-MT3-7B (base) | ~7,5B | no disponible en esta ficha | BF16/FP16 original | Apache 2.0 | Hugging Face |
| Otros traductores multilingues de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa de calidad de traduccion frente a alternativas no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de pesos: el checkpoint cuantizado reduce el espacio en disco a 14,0 GB y habilita ejecucion en GPU de 24 GB, a cambio de una posible perdida de calidad no cuantificada en la documentacion.

## Limitaciones y advertencias

- No se han publicado evaluaciones de la perdida de calidad introducida por la cuantizacion W4A16; el autor no incluye metricas comparativas frente al modelo base en BF16.
- El modelo esta especializado en traduccion; no se documentan capacidades de razonamiento general, codigo o matematicas, por lo que no deberia emplearse como modelo de proposito general.
- No se detalla la lista completa de los 102 idiomas ni la calidad relativa por par de lenguas; la calibracion cubre un subconjunto (24 direcciones de opus-100), lo que puede implicar un comportamiento desigual en pares no representados.
- Riesgo de alucinacion y de omisiones en textos largos: como todo modelo generativo de traduccion, puede inventar contenido o saltarse segmentos, especialmente con entradas muy extensas o ruidosas.
- Sesgos: no se documentan analisis de sesgo del modelo base ni del checkpoint cuantizado; es previsible que herede los sesgos de los corpus de entrenamiento de Hy-MT3.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base tencent/Hy-MT3-7B y de los datos de calibracion (opus-100) para usos derivados.
- Requisito de version: necesita `transformers>=5.6.0` para el soporte nativo de `hunyuan_v1_dense`; versiones anteriores fallaran al cargar el modelo.
- Dependencia de vLLM: el rendimiento declarado asume kernels Marlin y la configuracion de vLLM indicada; otros runtimes no estan soportados ni documentados.
- El repositorio tiene un volumen de descargas bajo (93) y cero likes en el momento de la consulta, lo que reduce la validacion comunitaria disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/afanasjev/Hy-MT3-7B-W4A16-Marlin
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Repositorio de cuantizacion vllm-quant: https://github.com/afanasjev82/vllm-quant
- Dataset de calibracion: https://huggingface.co/datasets/Helsinki-NLP/opus-100
