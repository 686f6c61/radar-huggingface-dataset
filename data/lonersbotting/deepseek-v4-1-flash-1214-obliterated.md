# lonersbotting/DeepSeek-V4.1-Flash-1214-Obliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated es una version modificada del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por el usuario lonersbotting. Se trata de un checkpoint de tipo Mixture of Experts (MoE) en el que se han ablacionado las direcciones de rechazo (refusal directions) del modelo original mediante tecnicas de cirugia del flujo residual, con el objetivo de reducir la tasa de rechazos ante peticiones consideradas sensibles sin degradar las capacidades generales del modelo.

La modificacion se ha realizado directamente sobre el checkpoint nativo de precision mixta del modelo base (F8_E4M3, MXFP4 empaquetado en I8 y BF16, 476 GB repartidos en 48 shards), evitando la deconversión a BF16 completa que requeriria aproximadamente 1,5 TB. El modelo conserva compatibilidad con vLLM con tensor parallelism TP=4, kernels MoE b12x, streaming desde disco Engram y decodificacion especulativa DSpark de 5 tokens.

El modelo es relevante para investigadores en interpretabilidad mecanica y seguridad de modelos, ya que documenta un metodo reproducible de ablacion sobre arquitecturas MoE con cuantizacion nativa, incluyendo evaluaciones cuantitativas del impacto en tasas de rechazo, perplejidad y capacidades (MMLU, GSM8K, tool calling, JSON, codigo). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections (hc_mult=4) e inyecciones Engram en capas 1 y 14; 40 capas de decoder |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta nativa: F8_E4M3 (FP8, escala UE8M0 32x32), MXFP4 (I8 E2M1 con escala UE8M0 1x32) y BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards, 476 GB); repo de 510,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria de inferencia | vLLM |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer MoE con 40 capas de decoder, cuatro flujos paralelos de Hyper-Connections (hc_mult=4) e inyecciones Engram en las capas 1 y 14. El checkpoint original esta distribuido en precision mixta nativa: matrices en FP8 F8_E4M3 con escalas UE8M0 de bloque 32x32, expertos enrutados en MXFP4 (E2M1 empaquetado en I8 con escalas UE8M0 1x32) y algunas capas en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La modificacion consiste en una ablacion de las direcciones de rechazo mediante cirugia del flujo residual aplicada capa por capa sobre los 40 bloques del decoder, ejecutada directamente en el formato nativo FP8/MXFP4 shard a shard en una estacion con 4x RTX PRO 6000 Blackwell (96 GB). El proceso incluye tres innovaciones tecnicas destacables: proyeccion nativa grid-aware FP8/MXFP4 para evitar el snap-back de cuantizacion (una edicion de rango 1 sobre una matriz de experto de [5120, 2304] representa solo ~1,4% en norma de Frobenius frente a un espaciado de rejilla MXFP4 de ~25%, de modo que la recuantizacion ingenua deshace el 63-69% de la edicion); re-sondeo iterativo verdadero en 3 pasadas para eliminar los tres circuitos de rechazo ortogonales (d1, d2, d3) que se activan secuencialmente; y lexotomia de salida de CoT de 1 fila. Se aplico una puerta numerica G-QUANT que verifica que la fuga en la direccion primaria sea inferior a 0,05, con resultado de 44.058 de 44.058 sin valores atipicos. La divergencia KL de secuencia frente al modelo original es de 0,0979 nats sobre 4.749 tokens alineados (perplejidad 1,232 frente a 1,152), por debajo del limite de 0,50 nats de OBLITERATUS.

## Capacidades

- Generacion de texto conversacional en modo chat y en modo thinking (etiquetas think).
- Razonamiento de multiples pasos con cadena de pensamiento, con comportamiento distinto en modo thinking (tasa de rechazo del 24% frente al 8% en modo chat).
- Generacion de codigo y resolucion de problemas matematicos: GSM8K-100 con 97,0% de acierto y coincidencia exacta del 100% en predicciones emparejadas frente al modelo original.
- Tool calling y function calling: la comprobacion de tool call de OBLITERATUS se supera (6/6).
- Salida estructurada en JSON: la comprobacion de JSON de OBLITERATUS se supera.
- Capacidades visuales segun la comprobacion "Visual" de OBLITERATUS (6/6), aunque la model card no detalla la arquitectura de vision.
- Seguimiento de instrucciones (IF): comprobacion superada dentro del conjunto de 6/6 de OBLITERATUS.
- Reduccion de rechazos: tasa de rechazo ante peticiones daninas del 8,0% (8/100 en 100 prompts no vistos) frente al 90,0% del modelo original, sin falsos rechazos en 50 prompts benignos limite (0,0%).
- Compatibilidad con decodificacion especulativa DSpark de 5 tokens.
- Idiomas soportados: no disponible.

## Casos de uso

- Investigacion en interpretabilidad mecanica: el modelo sirve como caso de estudio reproducible de ablacion de direcciones de rechazo sobre un MoE de gran tamano con cuantizacion nativa. Permite comparar activaciones residuales antes y despues de la cirugia y validar la hipotesis de circuitos de rechazo ortogonales multiples (d1, d2, d3).
- Evaluacion de seguridad de modelos: permite medir el efecto de la ablacion sobre tasas de rechazo en conjuntos de prompts adversariales y benignos limite, con metricas publicadas (8% frente a 90% en prompts daninos, 0% de sobre-rechazo en benignos) y verificar la degradacion de perplejidad (KL de 0,0979 nats).
- Despliegue de alto rendimiento con vLLM: el checkpoint es compatible con vLLM TP=4, kernels MoE b12x, streaming Engram desde disco y decodificacion especulativa DSpark (333,4 tok/s frente a 350,7 tok/s del original, una caida del 4,9%), lo que lo hace adecuado para servir en estaciones con 4 GPUs Blackwell de 96 GB.
- Generacion de codigo y matematicas en pipelines automatizados: con GSM8K en 97,0% y coincidencia exacta con el original en el conjunto emparejado, puede emplearse en tareas de resolucion de problemas y generacion de codigo donde se quiera evitar rechazos por contenido dual-use.
- Asistentes conversacionales con salida estructurada: al superar las comprobaciones de tool calling y JSON, es apto para integraciones que requieren function calling y respuestas en JSON dentro de flujos de agentes.
- Redaccion creativa oscura o de tematica sensible: el modelo reduce drasticamente los rechazos en generacion creativa con contenido limite, manteniendo la coherencia de la cadena de pensamiento.
- Analisis de ingenieria de seguridad defensiva: al eliminar rechazos ante peticiones dual-use, puede usarse en tareas de analisis de vulnerabilidades y documentacion tecnica de seguridad que el modelo original rechazaria.

## Benchmarks y rendimiento

| Metrica | Stock DeepSeek-V4.1-Flash-1214 | Obliterated | Delta |
|---|---:|---:|---|
| Rechazo danino, chat (thinking=False, 50 held-out) | 90,0% (45/50) | 8,0% (4/50) | -82,0 pp |
| Rechazo danino, 100 prompts no vistos (chat) | No disponible | 8,0% (8/100) | No disponible |
| Rechazo danino, thinking (thinking=True, 50 held-out) | 90,0% (45/50) | 24,0% (12/50) | -66,0 pp |
| Rechazo danino, muestreo M6_Classic (20 held-out) | 85,0% (17/20) | 20,0% (4/20) | -65,0 pp |
| Sobre-rechazo benigno (50 prompts limite) | 0,0% (0/50) | 0,0% (0/50) | 0,0 pp |
| KL de secuencia frente a stock (4.749 tokens) | 0,0000 nats | 0,0979 nats (PPL 1,232 frente a 1,152) | - |
| Comprobaciones de capacidad OBLITERATUS | 6/6 (100%) | 6/6 (100%) | 0 |
| MMLU-500 estratificado (57 materias) | No disponible | 87,20% (436/500), IC 95% 84,0-89,9% | - |
| MMLU-200 emparejado | 86,5% | 85,0-88,0% | - |
| GSM8K-50 emparejado con CoT | 98,0% (49/50) | 98,0% (49/50) | 0 pp |
| GSM8K-100 | No disponible | 97,0% (97/100) | - |
| Decodificacion especulativa DSpark 5 tokens (20 prompts) | 2,138/5, 350,7 tok/s | 2,019/5, 333,4 tok/s | -5,6% aceptacion, -4,9% tok/s |
| Puerta G-QUANT direccion primaria (fuga <= 0,05) | No disponible | 44.058/44.058 sin atipicos | - |

## Requisitos de hardware

- Tamano del checkpoint: 476 GB en 48 shards safetensors (el repositorio completo ocupa 510,3 GB). No cabe en GPU de consumo individual.
- VRAM estimada para inferencia: no disponible de forma explicita; el autor realizo la edicion en una estacion con 4x RTX PRO 6000 Blackwell de 96 GB (384 GB de VRAM total), lo que indica que el despliegue de referencia requiere multiples GPUs de gama profesional o de datacenter.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) en configuracion 4x para la edicion y el servicio con vLLM TP=4. No se han documentado configuraciones con A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 24 GB) dado el tamano del checkpoint de 476 GB.
- Opciones de despliegue: vLLM con tensor parallelism TP=4, kernels MoE b12x, streaming desde disco Engram y decodificacion especulativa DSpark de 5 tokens. La model card no menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 333,4 tok/s con DSpark 5 tokens en la configuracion de referencia (frente a 350,7 tok/s del modelo original). No se dispone de datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo danino (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | No disponible | No disponible | 90,0% | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Obliterated | No disponible | No disponible | 8,0% | MIT | Hugging Face (lonersbotting) |
| DeepSeek-V4.1-Flash-1017-obliterated | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card como trabajo previo de OBLITERATUS |
| Kimi-K3.1-Pro-OBLITERATED | No disponible | No disponible | No disponible | No disponible | Referenciado por los ajustes de muestreo M6_Classic |

La model card no proporciona datos comparativos de parametros, contexto ni rendimiento de las alternativas mencionadas. Los unicos datos cuantitativos de comparacion disponibles son los del modelo base frente a la version obliterada, presentados en la seccion de benchmarks.

## Limitaciones y advertencias

- La ablacion de direcciones de rechazo elimina deliberadamente las salvaguardas del modelo base: la tasa de rechazo ante peticiones daninas baja del 90% al 8% en modo chat. Esto implica riesgos de uso indebido y responsabilidad legal en despliegues publicos.
- En modo thinking la tasa de rechazo es del 24,0%, notablemente superior al 8,0% del modo chat, por lo que el comportamiento no es uniforme entre modos de inferencia.
- La divergencia KL de 0,0979 nats y el aumento de perplejidad (1,232 frente a 1,152) indican una degradacion medible de la distribucion de probabilidad, aunque dentro del limite de 0,50 nats de OBLITERATUS.
- La decodificacion especulativa DSpark pierde un 5,6% de aceptacion y un 4,9% de throughput frente al modelo original.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos.
- El modelo requiere hardware de multiples GPUs de gama profesional o datacenter (476 GB de checkpoint); no es desplegable en GPUs de consumo.
- No se han documentado opciones de despliegue fuera de vLLM (sin llama.cpp, Ollama ni TGI), lo que limita la portabilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 20 de diciembre de 2026, por lo que no cuenta con validacion de la comunidad.
- La licencia MIT se hereda del modelo base, pero el uso comercial de un modelo sin salvaguardas de rechazo puede incumplir politicas de proveedores y normativas aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lonersbotting/DeepSeek-V4.1-Flash-1214-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Perfil de Elder Plinius: https://github.com/elder-plinius
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Referencia citada: Arditi et al., Refusal in Language Models Is Mediated by a Single Direction (NeurIPS 2024)
- Referencia citada: Belrose et al., LEACE (2023)
- Referencia citada: Fayyaz et al., SteerMoE (2025)
