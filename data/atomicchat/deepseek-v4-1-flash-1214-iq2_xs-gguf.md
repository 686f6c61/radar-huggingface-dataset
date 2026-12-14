# AtomicChat/DeepSeek-V4.1-Flash-1214-IQ2_XS-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por DeepSeek. Esta ficha describe la cuantizacion IQ2_XS en formato GGUF realizada por AtomicChat, orientada a ejecucion local con llama.cpp. El modelo original cuenta con 748.494.643.824 parametros totales, lo que lo situa en la categoria de modelos de gran escala, y la cuantizacion reduce el peso en disco a 231,8 GB.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de casi 750.000 millones de parametros en hardware de gama alta pero no de datacenter exclusivo, mediante cuantizacion agresiva a 2 bits con matriz de importancia (imatrix). AtomicChat incluye una tabla de calibracion Q2_K Engram y comparativas de fidelidad (KL, perplexity) frente a otra cuantizacion IQ2_XS de Xylolabs.

El modelo base esta publicado bajo licencia MIT, lo que facilita su uso comercial y su integracion en pipelines de produccion. La cuantizacion concreta esta etiquetada como compatible con endpoints y con la libreria llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del repo |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (115 proyecciones de expertos enrutados), Q2_K (5 proyecciones down en bloques 0, 2, 3, 4 y 5; tabla Engram Q2_K) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE, segun los tags del repositorio (`moe`, `deepseek`). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del modelo base no se incluye en la informacion proporcionada.

La cuantizacion IQ2_XS de AtomicChat se genero con una matriz de importancia (imatrix) calculada sobre 456 ventanas de calibracion de 4.096 tokens cada una. El build "Balanced" ajusta las escalas de bloque FP16 en las 115 proyecciones IQ2_XS de expertos enrutados usando los pesos MXFP4 originales y la media y varianza de las entradas enrutadas. Las cinco proyecciones down de los bloques 0, 2, 3, 4 y 5 usan Q2_K, y el resto de proyecciones de expertos enrutados usan IQ2_XS. La tabla Engram Q2_K se incluye completa en la descarga. Del total de 231,76 GB, 64,51 GB corresponden a la tabla Engram Q2_K, 158,01 GB a expertos enrutados y 9,23 GB a atencion, expertos compartidos, embeddings, cabeza de salida y metadatos.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline: text-generation, conversational).
- Razonamiento y generacion de codigo, segun la evaluacion de fidelidad sobre corpus de texto y codigo.
- Compatible con llama.cpp y con endpoints (tag `endpoints_compatible`).
- Capacidades de agente y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Ejecucion local de un modelo MoE de gran escala en estaciones de trabajo con multiples GPU: la cuantizacion IQ2_XS reduce el peso a 231,8 GB, lo que permite desplegar el modelo en configuraciones como 8 x A100 40 GB, el hardware usado por AtomicChat para las pruebas.
- Experimentacion e investigacion en entornos con presupuesto de memoria limitado: permite evaluar el comportamiento de un modelo de ~748.000 millones de parametros sin necesidad de infraestructura de datacenter completa, a cambio de una perdida de fidelidad controlada y medida (KL y perplexity).
- Integracion en aplicaciones de escritorio o servidores locales mediante llama.cpp: el formato GGUF es el estandar de llama.cpp, y la model card incluye ejemplos de lanzamiento y un script de descarga con la CLI de Hugging Face.
- Generacion de codigo asistida en local: la evaluacion de AtomicChat sobre corpus de codigo muestra una fidelidad top-1 del 90,653 % y una perplexity de 2,11570, lo que indica que la cuantizacion preserva razonablemente la distribucion de tokens en codigo.
- Despliegue en pipelines de inferencia con endpoints compatibles: el tag `endpoints_compatible` sugiere que el modelo puede servirse a traves de infraestructura de endpoints existente, aunque no se detalla que servidor concreto.
- Comparacion y seleccion de cuantizaciones: la model card publica metricas de fidelidad (top-1, KL medio, KL p99, perplexity) frente a otra cuantizacion IQ2_XS, lo que permite a un equipo decidir que build usar segun su tolerancia a la perdida de calidad.

## Benchmarks y rendimiento

AtomicChat publica una evaluacion de fidelidad de siguiente token (no de precision en tareas) comparando tres builds IQ2_XS con la misma revision de llama.cpp, las mismas secuencias de tokens y los mismos logits de referencia en 8 x A100 40 GB. Cada corpus tiene 12 ventanas de 4.096 tokens con 2.047 posiciones puntuadas por ventana.

| Corpus | Build | Top-1 ↑ | Mean KL ↓ | p99 KL ↓ | PPL ↓ |
|---|---|---:|---:|---:|---:|
| Texto | Xylolabs IQ2_XS | 87,889 % | 0,148806 | 1,76419 | 2,74775 |
| Texto | AtomicChat standard scales | 87,771 % | 0,145037 | 1,71324 | 2,75436 |
| Texto | AtomicChat Balanced (descarga) | 88,377 % | 0,134281 | 1,56828 | 2,72089 |
| Codigo | Xylolabs IQ2_XS | 90,490 % | 0,141079 | 1,97052 | 2,13603 |
| Codigo | AtomicChat standard scales | 90,372 % | 0,141505 | 2,10612 | 2,13538 |
| Codigo | AtomicChat Balanced (descarga) | 90,653 % | 0,134542 | 2,02664 | 2,11570 |

Comparativa de la descarga frente a Xylolabs (intervalos bootstrap pareados al 95 % con 50.000 remuestreos de ventanas completas):

| Corpus | Cambio Top-1 (pp) | Cambio Mean KL (nats) | Ventanas con KL menor |
|---|---:|---:|---:|
| Texto | +0,488 [+0,142, +0,830] | -0,014525 [-0,018918, -0,010469] | 12 / 12 |
| Codigo | +0,163 [-0,028, +0,358] | -0,006537 [-0,009972, -0,003126] | 9 / 12 |

En codigo, el intervalo al 95 % del cambio en top-1 incluye cero y el percentil 99 de KL aumento pese a la bajada de la media. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en disco es de 231,76 GB; el propio autor advierte de que el tamano en disco y la memoria en tiempo de ejecucion difieren y que hay que reservar espacio adicional para contexto, buffers de computo y runtime. No se da una cifra exacta de VRAM.
- GPU recomendadas: AtomicChat probo el modelo en 8 x A100 40 GB (320 GB de VRAM agregada). No se indican otras configuraciones.
- Cabe en GPU de consumo: no disponible; el tamano de la cuantizacion (231,8 GB) hace improbable que quepa en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (revision a1029209 con CUDA, segun la model card), descarga con la CLI de Hugging Face (`hf download`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AtomicChat DeepSeek-V4.1-Flash-1214 IQ2_XS (esta ficha) | 748.494.643.824 | no disponible | MIT | GGUF | Build Balanced con imatrix de 456 ventanas |
| Xylolabs DeepSeek-V4.1-Flash-1214 IQ2_XS | mismo modelo base | no disponible | MIT (heredada del base) | GGUF | Referencia de comparacion en la evaluacion pareada |
| AtomicChat DeepSeek-V4.1-Flash-1214 GSQ/RCO | mismo modelo base | no disponible | MIT | GGUF | Build alternativa del mismo autor |
| DeepSeek-V4.1-Flash-1214 (base) | 748.494.643.824 | no disponible | MIT | safetensors (presumible) | Modelo original en `deepseek-ai/DeepSeek-V4.1-Flash-1214` |

No se dispone de datos de contexto, benchmarks de tareas ni parametros activos para establecer una comparativa mas alla de las cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion IQ2_XS es agresiva (2 bits): la propia model card mide perdida de fidelidad (KL, perplexity) frente a los logits de referencia, y en codigo el percentil 99 de KL empeora respecto a la build de Xylolabs.
- Los paneles de evaluacion tienen solo 12 ventanas cada uno y se han reutilizado durante el desarrollo, por lo que los intervalos no contabilizan seleccion de modelo; los resultados no establecen precision en tareas ni ranking de mercado.
- El autor no proporciona datos de sesgos, alucinacion, idiomas soportados ni longitud de contexto.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los terminos del modelo original `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de desplegar en produccion.
- El tamano en disco (231,8 GB) y la memoria en tiempo de ejecucion difieren; hay que reservar espacio adicional para contexto y buffers.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una publicacion reciente y sin validacion comunitaria amplia.
- La model card no detalla parametros activos ni contexto, datos relevantes para planificar costes de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-IQ2_XS-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- GitHub de AtomicChat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de AtomicChat: https://x.com/atomic_chat_hq
- Otras cuantizaciones IQ2_XS de referencia (Xylolabs): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Otras tallas de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Builds GSQ/RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Revision de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4
