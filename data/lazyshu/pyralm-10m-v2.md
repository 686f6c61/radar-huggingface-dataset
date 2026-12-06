# Lazyshu/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje causal (decoder-only) en ingles de 9.974.350 parametros, desarrollado por Lazyshu y entrenado desde cero sobre la arquitectura propietaria PyraLMNext. Se trata de un checkpoint de entrenamiento de una sola trayectoria, sin promediado de pesos ni fusion de modelos, pensado como referencia dentro de la categoria de modelos por debajo de 10M de parametros. Su relevancia radica en que explora tecnicas de mezcla residual y convoluciones locales en un regimen de parametros extremadamente reducido, donde cada decision arquitectonica pesa de forma desproporcionada.

El modelo emplea un transformer denso de 12 capas con SwiGLU, atencion GQA (9 cabezas de consulta y 3 de clave-valor), Partial RoPE al 50 por ciento, normalizacion QK por cabeza y un tokenizador BPE a nivel de byte con vocabulario de 5.120 tokens. Incorpora innovaciones como Token Smear causal con mascara de documento, Block Attention Residuals y Layer-0 Value Residual, orientadas a mejorar la mezcla de informacion sin incrementar el numero de parametros.

Con una ventana de contexto de 1.024 tokens y licencia MIT, esta version publica resultados locales en cero disparos que superan a su predecesor PyraLM-10M en la mayoria de tareas evaluadas. La verificacion independiente en los leaderboards de modelos pequenos (Open SLM y BETU SLM) sigue pendiente, por lo que las cifras deben tratarse como declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso de 12 capas (PyraLMNextForCausalLM) |
| Parametros totales | 9.974.350 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura PyraLMNext es un transformer denso de una sola pasada con 12 capas, tamano oculto de 288 y FFN SwiGLU con dimensiones [560x9, 544x3]. La atencion usa GQA con 9 cabezas de consulta, 3 cabezas de clave-valor y head_dim de 32, Partial RoPE con fraccion 0,5 y theta 10.000, normalizacion QK por cabeza y una compuerta de salida por cabeza. La capa 0 aplica una ventana de atencion local de 16 tokens. La mezcla residual combina Block Attention Residuals (block_attnres_size = 3) y Layer-0 Value Residual, mientras que la mezcla local usa Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C con kernel de 4.

El tokenizador es un BPE a nivel de byte personalizado con vocabulario de 5.120 tokens (bos_token nulo, pad = 0, eos = 1). El modelo se distribuye como un checkpoint unico sin promediar, sin fusion de pesos ni bucleo de parametros, y la inferencia es densa y de una sola pasada. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la estrategia de decodificacion especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto causal en ingles con ventana de 1.024 tokens.
- Razonamiento de sentido comun basico y respuesta a preguntas de opcion multiple (HellaSwag, ARC, PIQA, OpenBookQA).
- Aritmetica simple dentro de los limites propios de un modelo de 10M de parametros (ArithMark-3).
- Comprension lectora elemental (RACE, QuaRTz, BoolQ, SciQ).
- Modelado de lenguaje y prediccion de siguiente token (WikiText-2, LAMBADA, SWAG).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en arquitecturas de modelos pequenos: sirve como banco de pruebas reproducible para estudiar el efecto de Token Smear, Block Attention Residuals y Partial RoPE en regimenes de menos de 10M de parametros, comparando contra el checkpoint previo PyraLM-10M.
- Educacion y divulgacion: permite ilustrar el funcionamiento interno de un transformer causal completo con un coste computacional minimo, ejecutable en cualquier portatil sin GPU dedicada.
- Generacion de texto acotada en dispositivos embebidos: con 1.024 tokens de contexto y pesos de ~40 MB en FP32, puede integrarse en demos de autocompletado o generacion de frases cortas en entornos con recursos muy limitados.
- Evaluacion de pipelines de benchmark: util para validar implementaciones de evaluacion cero disparos (HellaSwag, ARC, PIQA) antes de escalar a modelos mayores, dado que el autor documenta protocolos FP32 y contexto de 512 o 1.024 tokens.
- Filtrado y clasificacion ligera de texto: mediante puntuaciones de verosimilitud, puede emplearse para descartar continuaciones improbables en tareas de seleccion de candidatos.
- Prototipado de tokenizadores: su BPE de byte con vocabulario de 5.120 tokens permite experimentar con tokenizacion personalizada y estudiar su impacto en tareas de modelado de lenguaje.
- Base para fine-tuning experimental: al estar bajo licencia MIT y en formato safetensors, es adecuado para experimentos de ajuste supervisado en dominios muy especificos con presupuestos de computo minimos.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluacion local en FP32, TF32 desactivado, sin token BOS. No verificados de forma independiente.

| Modelo | Parametros | HellaSwag (acc_norm) | ARC-Easy (acc_norm) | ARC-Challenge (acc_norm) | PIQA (acc_norm) | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|
| PyraLM-10M-v2 | 9,97M | 29,37 | 44,82 | 23,46 | 60,55 | 63,10 |

Evaluaciones adicionales locales (FP32, TF32 desactivado, sin BOS):

| Benchmark | Metrica | PyraLM-10M-v2 | PyraLM-10M (version previa) |
|---|---|---:|---:|
| WikiText-2 (test) | PPL por byte (menor es mejor) | 2,8282 | 2,9075 |
| LAMBADA (5.153 items) | exact match greedy | 25,54% | 23,56% |
| BoolQ (2.195 items) | exactitud | 57,86% | 46,97% |
| SWAG (2.000 items) | exactitud por log-verosimilitud sumada | 34,70% | 33,55% |
| RACE Middle / High (2.811 items) | exactitud | 33,79% / 27,60% | 32,88% / 28,33% |
| OpenBookQA (454 items) | exactitud normalizada por caracter | 27,75% | 26,21% |
| QuaRTz Closed / Reading (1.568 items) | exactitud normalizada por caracter | 52,30% / 52,55% | 50,77% / 51,40% |
| SciQ (993 items) | exactitud normalizada por caracter | 57,40% | 51,96% |

Resultados locales en el leaderboard BETU SLM (contexto nativo de 1.024 tokens):

| Tarea / indice BETU | Resultado local |
|---|---:|
| HellaSwag (10.042 items) | 29,37% |
| ARC-Easy (2.376 items) | 44,82% |
| PIQA (1.838 items) | 60,55% |
| ArithMark-3 (1.000 items) | 63,10% |
| Tiny Theory of Mind (2.000 items) | 35,55% |
| BananaMind Base Bench 1.1 (350 items) | 47,71% |
| Calidad | 24,01 |
| Indice global | 27,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40 MB en FP32 (9,97M parametros x 4 bytes), unos 20 MB en FP16/BF16 y cerca de 10 MB en cuantizacion de 8 bits. El modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Una GTX 1050, una iGPU moderna o incluso una CPU reciente pueden ejecutar la inferencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de la ultima decada, asi como en dispositivos de borde.
- Opciones de despliegue: transformers (libreria nativa, requiere custom_code), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la informacion disponible). vLLM y TGI no estan documentados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera una latencia de milisegundos por token en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

El autor referencia los dos primeros puestos del ranking Open SLM <10M a fecha de 2026-12-06, entre ellos `min-spark-1.7`, descrito como modelo de cuatro pasadas. No se dispone de los datos numericos completos de esos modelos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | MIT | Hugging Face | Arquitectura PyraLMNext, checkpoint unico |
| PyraLM-10M (version previa) | ~10M | no disponible | MIT | Hugging Face | Predecesor directo, resultados inferiores en la mayoria de tareas |
| min-spark-1.7 | no disponible | no disponible | no disponible | Leaderboard Open SLM | Modelo de cuatro pasadas segun la model card |
| Segundo clasificado Open SLM <10M | no disponible | no disponible | no disponible | Leaderboard Open SLM | Datos no disponibles en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse unicamente en ingles y con un corpus no documentado, puede reproducir sesgos culturales y linguisticos del dataset de entrenamiento, que no se describe.
- Riesgo de alucinacion: elevado en terminos relativos, dado el reducido numero de parametros y la ausencia de fases de alineacion documentadas (RLHF/DPO no confirmados).
- Limitaciones de contexto: ventana de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera muy bajo.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias sobre el rendimiento en produccion.
- Caveat de produccion: los resultados de benchmarks son locales y no verificados de forma independiente; la model card indica explicitamente que la verificacion en leaderboards esta pendiente.
- Arquitectura personalizada: requiere `trust_remote_code` y la implementacion `PyraLMNextForCausalLM`, lo que limita la compatibilidad con herramientas estandar de despliegue.
- Tokenizador no estandar: vocabulario de 5.120 tokens con bos_token nulo, lo que puede complicar la integracion con pipelines que asumen convenciones habituales.
- El modelo no esta pensado para tareas de codigo, matematicas avanzadas, tool calling ni agentes; no se documentan dichas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- Leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Leaderboard BETU SLM: https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset PIQA: https://huggingface.co/datasets/ybisk/piqa
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
