# Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX

## Resumen

Qwen4-35B-A3B-QAT-5.2bit-MLX es un checkpoint cuantizado de forma consciente de la cuantizacion (QAT, quantization-aware training) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Bill09219. Se trata de una mezcla de expertos (MoE) con 35.017B parametros en el backbone, 3B activos por token, mas una tabla de embeddings N-gram por capa de 20.501B parametros, un codificador de vision de 0.447B y una cabeza MTP de 0.859B, lo que suma 56.823B parametros logicos. El checkpoint esta disenado especificamente para Apple Silicon mediante el runtime Splash sobre MLX, con un tamano en disco de 37.01 GB y un consumo residente de aproximadamente 22.52 GiB gracias al streaming de la tabla PLE desde SSD NVMe.

El objetivo del checkpoint es resolver dos compromisos habituales de la cuantizacion post-entrenamiento (PTQ) en Macs de 48 GB: la compresion agresiva de capas de expertos a 3 bits, que degrada la extraccion JSON multi-salto y el razonamiento de largo alcance, y la deriva de escalas al convertir FP16 a BF16 en tiempo de carga, que introduce un RMSE relativo medio de aproximadamente 0.59% (pico de 0.72%). Este checkpoint elimina ambas: no contiene tensores de 3 bits ni de F16, y aplica 6 bits con escalas BF16 nativas a los 310 modulos densos, GDN, QSA y de expertos compartidos, ademas de las 10 capas de expertos MoE mas sensibles, y 8 bits al lm_head.

La relevancia actual radica en que permite ejecutar un modelo multimodal de 56.8B parametros logicos con contexto de hasta 1.048.576 tokens en un Mac de 48 GB de memoria unificada, manteniendo paridad bit a bit entre el entrenamiento QAT y la inferencia. El checkpoint reporta 108/108 (100% PASS) en DeepSWE v1.1 sobre httpx en 14 minutos y 40 segundos en un Apple M5 Pro de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion GDN/QSA, tabla N-gram Per-Layer Embedding, codificador de vision y cabeza MTP |
| Parametros totales | 56.823B logicos (35.017B backbone + 20.501B N-gram PLE + 0.447B vision + 0.859B MTP) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 569.329 tokens en RAM pura con KV BF16; 1.048.576 (1M) con spill a SSD NVMe en Splash |
| Tipos de cuantizacion | Affine 4-bit g64, N-gram affine 4-bit g32, affine 6-bit g64 (KL-QAT), affine 8-bit g64 (QAT), BF16 sin cuantizar; 5.210 bpw efectivos |
| Idiomas soportados | no disponible (el checkpoint menciona tokens multilingues en el entrenamiento, sin listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.017B parametros en el backbone y 3B activos por token, complementado por una tabla de embeddings N-gram por capa (Per-Layer Embedding) de 20.501B parametros, un codificador de vision de 0.447B, una cabeza MTP (multi-token prediction) de 0.859B y modulos de atencion GDN y QSA. El checkpoint cuantizado distribuye los pesos en cinco formatos: 24.964B parametros en affine 4-bit g64 (30 capas de expertos MoE no sensibles y proyecciones MTP), 20.480B en N-gram affine 4-bit g32 (tabla PLE, transmitida desde SSD), 9.462B en affine 6-bit g64 con KL-QAT (los 310 modulos densos, GDN, QSA y expertos compartidos de las capas 0-39, mas las 10 capas de expertos MoE mas sensibles: 0-7, 10 y 12), 1.422B en affine 8-bit g64 (lm_head y proyecciones sensibles de embedding y router) y 0.470B en BF16 sin cuantizar (codificador de vision, proyector multimodal, LayerNorms y puertas GDN/QSA).

El entrenamiento QAT se realizo sobre 2 GPUs NVIDIA RTX PRO 6000 Blackwell de 96 GB cada una, destilando por Forward KL pura contra el profesor BF16 completo, con CE_weight = 0.0 para evitar deriva de capacidades. Se aplico un STE (straight-through estimator) con redondeo exacto de escalas a BF16 dentro del forward pass, garantizando paridad bit a bit entre la evaluacion en entrenamiento y la inferencia en Apple Silicon. La optimizacion consto de 140 pasos zero-shock sobre 655.360 tokens empaquetados de codigo, razonamiento y contenido multilingue, con tasas de aprendizaje de 2.5e-6 para escalas y 1.2e-5 para LoRA de rango 32 en los modulos Tier 1, 2.5e-6 en los expertos Tier 2 y 5e-7 en el lm_head. El codificador de vision y la tabla PLE de 20.5B permanecieron congelados al 100%.

## Capacidades

- Generacion de texto y razonamiento multi-paso con contexto de hasta 1M tokens.
- Generacion y edicion de codigo con soporte para tareas agenticas de largo horizonte (validado en DeepSWE v1.1).
- Capacidades multimodales de imagen a texto mediante el codificador de vision BF16 y el proyector multimodal.
- Extraccion estructurada de JSON multi-salto, preservada al evitar la compresion a 3 bits de las capas de expertos.
- Razonamiento de largo alcance y recuperacion factual gracias a la tabla N-gram PLE de 20.5B parametros.
- Decodificacion especulativa mediante el draft recomendado RadixArk/Qwen4-35B-A3B-Dflash2 (BF16 DFlash2, 0.79 GB).
- Capacidades multilingues presentes en el entrenamiento (tokens multilingues), sin desglose de idiomas disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Desarrollo de codigo agentico en local: el checkpoint supera las 108 tareas de DeepSWE v1.1 sobre httpx en 14 minutos y 40 segundos en un M5 Pro de 48 GB, lo que lo hace adecuado para flujos de refactorizacion y correccion de bugs de varios pasos en un portatil Apple Silicon.
- Analisis de repositorios completos: con hasta 569.329 tokens de contexto en RAM pura y 1M con spill a SSD, permite cargar arboles de codigo extensos y razonar sobre ellos sin truncar.
- Extraccion estructurada de datos: la preservacion de los expertos sensibles a 6 bits mantiene la precision en extraccion JSON multi-salto, util para pipelines de conversion de documentos a esquemas.
- Procesamiento multimodal de documentos: el codificador de vision BF16 sin cuantizar permite tareas de imagen a texto, como transcripcion de capturas o descripcion de diagramas tecnicos.
- Asistencia conversacional de contexto largo: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens y a la cache KV BF16 sin perdida.
- Inferencia en estaciones de trabajo Apple con memoria unificada limitada: el streaming de la tabla PLE desde NVMe libera aproximadamente 12 GB de memoria, permitiendo ejecutar un modelo de 56.8B parametros logicos en 48 GB.
- Prototipado de agentes con decodificacion especulativa: el uso del draft DFlash2 de 0.79 GB acelera la generacion en flujos agenticos iterativos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| DeepSWE v1.1 (httpx) | 108/108 (100% PASS) | Apple M5 Pro 48 GB, 14m 40s, con Splash |
| Validation Top-64 Forward KL | valor truncado en la informacion ("0") | 140 pasos zero-shock, 655.360 tokens |
| Deriva de escalas en carga | 0.000% (0 tensores F16) | Verificado en cabeceras de safetensors |
| RMSE de reconstruccion del checkpoint PTQ de referencia | 0.59% medio / 0.72% pico | Comparativa frente a PTQ estandar |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El dato de Forward KL aparece truncado en la model card.

## Requisitos de hardware

- Memoria unificada: minimo 48 GB en Apple Silicon; consumo residente de aproximadamente 22.52 GiB con streaming PLE en Splash (21.22 GiB backbone + 0.83 GiB vision + 0.48 GiB MTP + 0.21 GiB cache PLE).
- Almacenamiento: 37.01 GB en disco para los 10 shards safetensors, mas espacio para el draft especulativo de 0.79 GB.
- GPU validadas: Apple M5 Pro de 48 GB (unica configuracion reportada). No hay datos de rendimiento en A100, H100 ni RTX 4090, ya que el checkpoint es especifico para MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 48 GB o mas de memoria unificada; no aplica a GPUs NVIDIA consumer por el formato MLX.
- Opciones de despliegue: runtime Splash (github.com/incoai/splash) y oMLX sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: DeepSWE v1.1 completo en 14m 40s en M5 Pro 48 GB; no se proporcionan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-5.2bit-MLX (este) | 56.823B logicos / 3B activos | 569.329 en RAM, 1M con spill | 4/6/8-bit mixto, 5.210 bpw, sin 3-bit ni F16 | apache-2.0 | Apple Silicon (MLX/Splash) |
| Qwen/Qwen4-35B-A3B (base) | 35.017B backbone / 3B activos | no disponible | BF16 completo | apache-2.0 | Multiplataforma |
| Checkpoint PTQ estandar para 48 GB Mac (referencia citada) | mismo base | no disponible | incluye capas de expertos a 3 bits y escalas F16 | no disponible | Apple Silicon |

La model card no identifica por nombre otros checkpoints PTQ comparables; la comparativa con PTQ estandar se basa en las cifras de RMSE y compresion a 3 bits mencionadas en el documento. No se dispone de datos de benchmarks cruzados entre estos modelos.

## Limitaciones y advertencias

- El checkpoint esta disenado exclusivamente para Apple Silicon con MLX y Splash; no es utilizable directamente en GPUs NVIDIA ni en runtimes como vLLM o llama.cpp.
- Requiere al menos 48 GB de memoria unificada; por debajo de ese umbral el contexto maximo y el streaming PLE pueden no funcionar.
- El contexto de 1M tokens depende del spill a SSD NVMe, lo que introduce latencia adicional frente a los 569.329 tokens en RAM pura.
- El dato de validacion Forward KL esta truncado en la model card, lo que impide verificar la calidad de la destilacion con la cifra completa.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- No hay listado de idiomas soportados; el entrenamiento incluyo tokens multilingues pero sin desglose.
- El checkpoint tiene 0 descargas y 0 likes en Hugging Face, por lo que no cuenta con validacion de la comunidad.
- La licencia apache-2.0 permite uso comercial, pero se heredan las limitaciones y condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El soporte de tool calling y function calling no esta documentado en la informacion proporcionada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Bill09219/Qwen4-35B-A3B-QAT-5.2bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft especulativo recomendado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Splash: https://github.com/incoai/splash
