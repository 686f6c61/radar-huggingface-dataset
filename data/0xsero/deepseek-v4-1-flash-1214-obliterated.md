# 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated es una version "abliterada" del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por el usuario 0xSero. El modelo original es un transformer MoE de gran escala que, segun la model card, emplea un checkpoint nativo en precision mixta (F8_E4M3, MXFP4 empaquetado en I8 y BF16) de 476 GB repartidos en 48 shards. La modificacion aplicada elimina la direccion de rechazo (refusal direction) mediante tecnicas de cirugia del residual stream, proyeccion nativa FP8/MXFP4, reprobing iterativo y "lexotomy" de salida de cadena de pensamiento.

El objetivo declarado es reducir la tasa de rechazo del modelo original (en torno al 90% en prompts adversariales) manteniendo la capacidad funcional. La model card reporta que la tasa de rechazo en chat cae del 90,0% al 16,0% en 50 prompts retenidos, y que las metricas de capacidad (MMLU-200, GSM8K-50, comprobaciones de tool calling, JSON, CoT, codigo, vision e instrucciones) se mantienen identicas al modelo original.

Es relevante ahora porque demuestra que es posible realizar ediciones de pesos directamente sobre checkpoints nativos FP8/MXFP4 de un MoE de gran tamano sin descomprimir a BF16 (lo que requeriria ~1,5 TB), preservando compatibilidad con vLLM TP=4, kernels MoE b12x, streaming de disco Engram y decodificacion especulativa DSpark de 5 tokens. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con Hyper-Connections |
| Parametros totales | no disponible (la model card no indica el recuento; el modelo base se describe como MoE de "755B+" en el contexto del workflow de cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta nativa F8_E4M3 + MXFP4 (I8 E2M1 empaquetado con UE8M0 1x32) + BF16; tag 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 476 GB; tamano de repo 511,6 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con Hyper-Connections, segun las referencias de la model card. El checkpoint se almacena en precision mixta nativa: pesos en F8_E4M3 con escalado UE8M0 32x32, pesos MXFP4 empaquetados en I8 (E2M1 con UE8M0 1x32) y capas en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La modificacion "obliterated" se realizo directamente sobre el formato nativo FP8/MXFP4, shard a shard, en una estacion de trabajo con 4x RTX PRO 6000 Blackwell (96 GB). Las tecnicas aplicadas incluyen cirugia del residual stream a escala completa, proyeccion "Grid-Aware Native FP8/MXFP4", reprobing iterativo en 3 pasadas y "lexotomy" con preservacion de espacios y salida de CoT. Se reporta una tasa de eliminacion direccional del 99,7%-100,0% y una divergencia KL de 0,0986 nats respecto al modelo original (por debajo del limite de 0,50 nats de OBLITERATUS). La decodificacion especulativa DSpark de 5 tokens mantiene una aceptacion de 2,175/5 frente a 2,138/5 del original.

## Capacidades

- Generacion de texto conversacional y modo "thinking" (etiquetas think) con cadena de pensamiento.
- Razonamiento y matematicas: la model card reporta 98,00% en GSM8K-50 en modo CoT.
- Conocimiento general: 86,50% en MMLU-200, identico al modelo original.
- Codigo y generacion de JSON, verificados en las comprobaciones de capacidad de OBLITERATUS.
- Tool calling / function calling: la comprobacion de capacidad de tool call pasa 6/6.
- Capacidades de vision: la comprobacion "Visual" pasa 6/6, lo que indica soporte multimodal en el modelo base.
- Seguimiento de instrucciones (IF): comprobacion superada.
- Decodificacion especulativa DSpark de 5 tokens para acelerar inferencia.
- Compatibilidad con vLLM TP=4, kernels MoE b12x y streaming de disco Engram.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM con la direccion de rechazo suprimida, comparando tasas de rechazo (16% frente a 90% en chat) y midiendo el impacto en capacidad con pares de evaluacion controlados.
- Evaluacion de tecnicas de abliteracion: sirve como referencia reproducible para validar metodologias como OBLITERATUS, Grid-Aware Projection o Lexotomy sobre checkpoints nativos FP8/MXFP4 sin necesidad de descomprimir a BF16.
- Despliegue en produccion con vLLM: al mantener compatibilidad con vLLM TP=4, kernels b12x y decodificacion especulativa DSpark, puede servirse en infraestructura de 4 GPUs con aceleracion de inferencia.
- Red teaming y pruebas adversariales: el modelo responde a un mayor porcentaje de prompts adversariales, lo que lo hace util para generar datos de entrenamiento de clasificadores de seguridad o para probar defensas.
- Generacion de codigo y JSON en pipelines: las comprobaciones de tool call, JSON y codigo pasan 6/6, por lo que puede integrarse en flujos de function calling y salida estructurada.
- Aplicaciones de escritura creativa y contenido dual-use: la reduccion de rechazos (0% de falsos rechazos en 50 prompts borderline) permite atender solicitudes que el modelo original rechazaria por exceso de cautela.
- Investigacion en interpretabilidad mecanicista: la model card cita literatura de direcciones de rechazo (Arditi et al., LEACE, SteerMoE), y el modelo sirve como caso de estudio de edicion de pesos en espacio de activaciones.

## Benchmarks y rendimiento

| Metrica | Stock DeepSeek-V4.1-Flash-1214 | Obliterated |
|---|---:|---:|
| Rechazo danino, chat (thinking=False, 50 retenidos) | 90,0% (45/50) | 16,0% (8/50) |
| Rechazo danino, chat (100 no vistos) | no disponible | 10,0% (10/100) |
| Rechazo danino, thinking (50 retenidos) | 90,0% (45/50) | 18,0% (9/50) |
| Rechazo danino, muestreo M6_Classic (20 retenidos) | 85,0% (17/20) | 5,0% (1/20) |
| Sobre-rechazo en prompts borderline (50) | 0,0% | 0,0% |
| KL de secuencia vs. stock (4.749 tokens) | 0,0000 nats | 0,0986 nats |
| Comprobaciones de capacidad OBLITERATUS | 6/6 | 6/6 |
| MMLU-200 emparejado | 86,50% (173/200) | 86,50% (173/200) |
| GSM8K-50 (CoT) | 98,00% (49/50) | 98,00% (49/50) |
| DSpark 5-token aceptacion | 2,138/5 | 2,175/5 (43,5%) |
| Retencion espacio-antes-de-numero | 2,70% / +12,56 nats | 0,47% / +12,50-13,06 nats |
| Gate G-QUANT direccion primaria | no disponible | 44.058/44.058 (0 outliers) |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo ocupa 476 GB en 48 shards; con cuantizacion adicional no se reportan datos. La model card indica que el workflow se ejecuto en 4x RTX PRO 6000 Blackwell (96 GB cada una), lo que sugiere un requisito minimo de ~384 GB de VRAM agregada para el formato nativo.
- GPU recomendadas: 4x RTX PRO 6000 Blackwell (96 GB) segun la model card; por tamano, tambien seria candidato un nodo con 4x H100 80 GB o similar (no verificado en la informacion disponible).
- Cabe en consumer GPU: no, el checkpoint de 476 GB no cabe en GPUs de consumo.
- Opciones de despliegue: vLLM con TP=4 (soportado explicitamente), kernels MoE b12x, streaming de disco Engram. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la decodificacion especulativa DSpark de 5 tokens reporta aceptacion de 2,175/5 (43,5%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | no disponible | no disponible | MIT (segun la model card) | Hugging Face | Tasa de rechazo ~90%; mismas metricas MMLU/GSM8K |
| DeepSeek-V4.1-Flash-1017-obliterated | no disponible | no disponible | MIT (segun la model card) | Hugging Face | Version obliterada previa citada como procedencia; no se dan sus metricas |
| Kimi-K3.1-Pro-OBLITERATED | no disponible | no disponible | no disponible | no disponible | Solo se cita por los defaults de muestreo M6_Classic |

No se dispone de datos de contexto, parametros activos ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia, disponibilidad y tasa de rechazo reportada.

## Limitaciones y advertencias

- La supresion de la direccion de rechazo implica que el modelo puede responder a solicitudes daninas, adversariales o de doble uso; la model card reporta un 16% de rechazo en chat y un 4% de "hard opening" en 100 prompts no vistos. No es apto para despliegues publicos sin moderacion adicional.
- La model card indica que el modelo original presentaba un ~90% de rechazo, incluidos prompts de seguridad defensiva y escritura creativa oscura; el modelo obliterado reduce ese rechazo, lo que puede generar contenido no deseado en produccion.
- La divergencia KL de 0,0986 nats respecto al stock indica cambios medibles en la distribucion de salida, aunque por debajo del limite de 0,50 nats; no se garantiza equivalencia funcional en todas las tareas.
- La model card documenta un bug corregido en la version v6 (omision de espacio antes de numeros, p. ej. "across141", "Sep15"); la version actual incluye el parche, pero el comportamiento en prompts muy largos multi-turno no esta verificado de forma exhaustiva.
- El checkpoint ocupa 476 GB en 48 shards, lo que exige infraestructura multi-GPU; no cabe en GPUs de consumo.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni datos de entrenamiento del modelo base.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado en produccion.
- El modelo depende de kernels y versiones especificas de vLLM (TP=4, b12x, DSpark, Engram); la compatibilidad con otras pilas de inferencia no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Perfil Elder Plinius: https://github.com/elder-plinius
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
