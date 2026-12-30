# Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-0.8B-Pascal-sm61-GGUF es una reedición cuantizada en GGUF del modelo Qwen/Qwen3.5-0.8B (0,8 mil millones de parámetros, 772.845.888 pesos reales según los metadatos del Hub), publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". No es un modelo nuevo ni ha sido entrenado: el autor declara explícitamente que no hay ajuste de pesos (`do_lora = False`) y que el trabajo consiste en calibración con `llama-imatrix`, cuantización K-quant y auditoría de formato para GPUs NVIDIA Pascal.

El propósito es cubrir un hueco concreto: los GGUF comunitarios habituales se optimizan para Tensor Cores Ampere/Hopper y CPUs AVX2/AVX-512, lo que deja sin soporte práctico a tarjetas Pascal (sm_61, GP108 a GP102) como GT 1030, GTX 1050 Ti, GTX 1060, P2200, GTX 1070/1080 y Tesla P40. Esta reedición restringe los tensores a formatos lineales de ancho de bits par (Q4_K, Q6_K, Q8_0) y F32 para normas y routers, eliminando BF16, F16, IQ*, Q3_K, Q5_K y MXFP4.

Es relevante ahora porque permite ejecutar un modelo conversacional de 0,8B con contexto de hasta 32.768 tokens (modo think opcional) en hardware de gama baja sin Tensor Cores, con un repositorio de 2,3 GB y ficheros individuales de 0,57 a 0,78 GiB. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no documenta la del modelo base; la model card menciona normas y "SSM" entre los tensores en F32, sin detallar el bloque) |
| Parametros totales | 772.845.888 (0,8B nominales) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (modo think, segun la tabla de la model card; el modo por defecto es non-thinking) |
| Tipos de cuantizacion | Q4_K_M, Q6_K (citado en etiquetas), Q8_0; formatos lineales de ancho par exclusivamente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors no incluido en el repo) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B: la model card de esta reedicion no describe capas, atencion ni composicion de datos de entrenamiento. Lo unico que se deduce de la documentacion es que el grafo de tensores incluye normas y routers mantenidos en F32, y que la model card agrupa "norms/routers/SSM" entre los tensores que no se cuantizan, lo que sugiere la presencia de componentes tipo SSM. No hay datos sobre tokens de entrenamiento, mezcla del dataset ni sobre si el modelo base uso RLHF o DPO.

Lo que si esta documentado es el proceso de esta reedicion, etiquetado por el autor como "Tier-3: FP64 I-Matrix + QDoRA -> Pascal Requant" para dos de los tres ficheros. El pipeline consiste en calibracion `llama-imatrix` sobre un corpus de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`: 40% Python/C++17/CUDA sm_61, 25% `<tool_call>`/JSON, 20% matematicas y razonamiento, 15% prosa), seguido de cuantizacion a Q4_K/Q6_K/Q8_0 con normas y routers en F32, y una auditoria final con `pascal_gguf_audit.py` y SHA256SUMS que reporta cero tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4. Segun la tabla de procedencia por fichero, el Q4_K_M y el Q8_0 llevan I-Matrix en FP64 y ajuste QDoRA con merge en FP64 (aunque el texto principal afirma que no se aplico LoRA/RL a los pesos base), mientras que `qwen35_0_8b-pascal_q8_0.gguf` es solo una recuantizacion directa Tier-1.

## Capacidades

- Generacion de texto conversacional en un solo hilo o multi-turno; la etiqueta del Hub indica `conversational`.
- Modo razonamiento opcional: la model card indica que por defecto es non-thinking y que dispone de un presupuesto de 32.768 tokens cuando se activa el modo think (etiquetas think).
- Soporte implícito de tool calling y salida estructurada JSON: el corpus de calibracion reserva un 25% a `<tool_call>`/JSON para preservar la precision de esas capas, aunque no se documenta un parser asociado.
- Generacion de codigo y matematicas razonables dentro de un modelo de 0,8B: el 40% del corpus de calibracion es codigo Python/C++17/CUDA y un 20% matematicas y razonamiento.
- Capacidades multilingues: no disponible.
- Vision, audio o multimodalidad: no disponible (no se declaran).
- Ejecucion en GPU Pascal sm_61 con instrucciones DP4A y en CPUs AVX1 sin AVX2/FMA/BMI2, segun el autor.

## Casos de uso

- Autocompletado y chat local en equipos sin Tensor Cores: en una GT 1030, GTX 1050 Ti o P2000 se puede desplegar el Q4_K_M de 0,57 GiB con llama.cpp y mantener una ventana de 32.768 tokens en modo think, algo imposible con GGUF optimizados para Ampere.
- Asistente de codigo en estaciones de trabajo antiguas: el corpus de calibracion prioriza Python y C++17, de modo que el Q4_K_M conserva mejor los pesos de alta energia de esas capas; se usaria como autocompletado de baja latencia en editores sobre un portatil con GTX 1060.
- Generacion de llamadas a herramientas en pipelines de automatizacion: el 25% del entrenamiento de la calibracion es `<tool_call>`/JSON, lo que lo hace util para emitir JSON de invocacion de funciones en scripts de integracion de servicios.
- Prototipado de agentes multi-paso: con 32.768 tokens de contexto y modo think se pueden mantener cadenas de varios pasos con historial largo en un solo proceso, aunque la profundidad de razonamiento queda limitada por el tamano de 0,8B.
- Normalizacion y reescritura de texto en lote en CPU AVX1: la build Tier-1 `qwen35_0_8b-pascal_q8_0.gguf` (0,78 GiB) permite procesar lotes en servidores Ivy Bridge sin AVX2 mediante llama.cpp.
- Entorno de evaluacion y ensenanza: como reproducible con auditoria SHA256 y un fichero de 0,57 GiB, sirve para laboratorios de cuantizacion y para ensenar el efecto de la calibracion imatrix frente a una cuantizacion directa.
- Relleno de contexto o "sidecar" de modelos mayores: el autor ubica el modelo en Tier 0 (`2 GB`, GP108 GT 1030 / P400 / Sidecar), pensado para acompanar a un modelo principal en maquinas de pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,57 GiB en Q4_K_M, 0,78 GiB en Q8_0 (tamano de fichero); hay que anadir varias decenas o centenares de MB de caché KV segun la longitud de contexto, dato que no se proporciona.
- GPU objetivo segun el autor: NVIDIA Pascal sm_61, GP108 a GP102; tier "Starter HomeLab" de 2-6 GB (GT 1030, GTX 1050 Ti, GTX 1060, P2200) y tier 0 de 2 GB (GP108 GT 1030 / P400) en modo sidecar.
- SI cabe en GPU de consumo: tarjetas Pascal de 2 GB o mas; tambien en CPUs con AVX1+F16C (Ivy Bridge) sin AVX2/FMA/BMI2.
- Opciones de despliegue: llama.cpp con soporte de formato GGUF v3 y cuantizaciones K-quant; no se menciona compatibilidad verificada con vLLM, TGI ni Ollama.
- Requisitos de software: driver 580 LTS (o nvdriver P2P) y CUDA 12.6-12.9 (< 13.0).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Pascal-sm61-GGUF (esta ficha) | 772.845.888 | 32.768 | GGUF v3, solo Q4_K/Q6_K/Q8_0 con F32 en normas | Apache 2.0 | Compatibilidad con Pascal sm_61 y CPU AVX1, calibracion imatrix sobre codigo |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible en la informacion | pesos nativos del Hub | Apache 2.0 | Modelo base original, sin optimizacion especifica para Pascal |
| GGUF comunitarios genericos del modelo base | 0,8B | no disponible en la informacion | GGUF con mezcla de IQ*, Q3_K, Q5_K, BF16/F16 | Apache 2.0 | Ajustados a Ampere/Hopper y CPU AVX2/AVX-512 |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano de 0,8B: el razonamiento complejo, las matematicas avanzadas y la generacion de codigo largo son limitados; la calibracion por imatrix preserva pesos, no mejora capacidades.
- La tarjeta del modelo habla de "modo think" con 32.768 tokens, pero no aporta evaluaciones que respalden la calidad del razonamiento.
- No se declaran idiomas soportados: el comportamiento fuera del ingles (propio del autor de la reedicion y de Qwen) no esta verificado; la calibracion solo indeniza prosa y codigo.
- Riesgo de alucinacion esperable en un modelo de 0,8B sin verificacion factual documentada; no hay datos de control de alucinaciones.
- Inconsistencia en la documentacion: el texto afirma "Zero Gradient Training" y que no se aplico LoRA ni RL, mientras que la tabla de procedencia indica QDoRA con merge en FP64 en dos de los tres ficheros; conviene tratarlo como problema de trazabilidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero incluye la clausula de patentes y las obligaciones de atencion de avisos del modelo base.
- Compatibilidad limitada a formatos de cuantizacion definidos: no hay versión con contexto extendido documentada ni pruebas de servidor (vLLM, TGI).
- El autor recomienda Q8_0 por debajo de 2B; no se indica si Q4_K_M degrada de forma medible.
- El repo incluye enlaces a donaciones y a colecciones del autor; no son parte tecnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Guia de arquitectura sm_61 y auditoria: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub y GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Coleccion Tier Collection: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Coleccion completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Apoyo al autor: https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00 y https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
