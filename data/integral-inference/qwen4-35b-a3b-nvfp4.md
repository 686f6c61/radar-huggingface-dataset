# Integral-Inference/Qwen4-35B-A3B-NVFP4

## Resumen

Integral-Inference/Qwen4-35B-A3B-NVFP4 es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B de Qwen, publicada por Integral-Inference bajo licencia Apache-2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura híbrida que combina atencion lineal y SSM (Mamba), orientado a tareas multimodales de imagen-texto a texto. El checkpoint cuantizado ocupa 46,06 GB y permite ejecutar el modelo en una unica GPU Blackwell con 24 GB de memoria, manteniendo una tasa de coincidencia del 88,2% en el siguiente token respecto a la version BF16.

La propuesta principal es reducir el coste de despliegue sin sacrificar calidad de forma significativa. Solo las 30.720 matrices de expertos enrutados se cuantizan a 4 bits (NVFP4 con grupos de 16), mientras que 1.256 tensores permanecen identicos en BF16, incluyendo atencion, routers, expertos compartidos, embeddings, cabeza de salida y torre de vision. El resultado es un modelo que ocupa 23,8 GB en GPU (frente a 66,9 GB en BF16) y que alcanza 3.307 tokens por segundo en MATH-500 con 8 streams en una GB300, frente a 2.641 del BF16.

La relevancia actual reside en que demuestra que la cuantizacion NVFP4 con calibracion Hessiana local permite servir modelos MoE multimodales de casi 40.000 millones de parametros en hardware de consumo profesional Blackwell, con perplexity practicamente identica (7,975 frente a 7,969 en BF16) y con decodificacion especulativa DFlash2 integrada en la misma descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal, SSM (Mamba) y torre de vision; cuantizacion NVFP4 en expertos enrutados |
| Parametros totales | 39.858.509.680 (39,9 mil millones) |
| Parametros activos | no disponible (modelo MoE con 35B nominales y 3B activos segun el nombre; el dato exacto de parametros activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de lanzamiento (`--context-length 65536`) |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala FP8 E4M3 por grupo de 16 y escala FP32 por matriz) en expertos enrutados; resto de tensores en BF16; variante W4A16 con entradas de expertos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards `model-0000*-of-00003.safetensors` + `model-fp8-mtp-ple.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina capas de atencion lineal, capas SSM tipo Mamba y atencion estandar, ademas de una torre de vision para entrada de imagenes. El checkpoint cuantizado conserva intactos en BF16 los componentes criticos para la precision: atencion, routers, expertos compartidos, embeddings, cabeza de salida y torre de vision (1.256 tensores byte-identicos al BF16). Solo las 30.720 matrices de expertos enrutados se cuantizan a NVFP4. La tabla n-gram y la capa MTP se copian byte a byte desde el checkpoint FP8 de Qwen.

La calibracion se realizo con NVIDIA Model Optimizer (commit `56e8d564`), metodo `local_hessian` con barrido de escalas FP8, capa por capa, calibrando cada capa sobre la salida cuantizada de la capa anterior. Se usaron 512 documentos de hasta 4.096 tokens provenientes de Nemotron post-training v1 (codigo, matematicas, STEM, chat, tool calling), conjuntos agenticos, SWE, programacion competitiva, ciencia y multilingue de Nemotron, y cnn_dailymail, renderizados con la plantilla de chat del modelo. Se compararon dos calibraciones (MSE y Hessiana local); la Hessiana gano por 0,3-0,4 puntos y es la publicada. El error mediano de peso por matriz de experto es del 8,5%.

La validacion se hizo sobre 528.235 posiciones de texto retenido no visto en calibracion, con SGLang 1.0.1.dev554 en una estacion NVIDIA GB300. La innovacion tecnica destacable es la integracion de decodificacion especulativa DFlash2 (drafter separado, block size 8, verificacion por bloques) y la posibilidad de activar W4A16 con `SGLANG_FLASHINFER_CUTEDSL_NVFP4_W4A16=1` para mejorar la fidelidad a BF16.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking (sampling recomendado: temperature 1.0, top_p 0.95, top_k 20).
- Razonamiento matematico: MATH-500 con 89/100 en W4A16 y 88/100 en W4A4 (BF16: 87/100).
- Generacion de codigo: HumanEval con 149/164 en ambas variantes cuantizadas (BF16: 152/164).
- Razonamiento aritmetico: GSM8K con 31/32 en W4A16 y 30/32 en W4A4 (BF16: 32/32).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de vision intacta en BF16.
- Tool calling y function calling: parser `qwen4` integrado en SGLang (`--tool-call-parser qwen4`).
- Soporte de agentes y razonamiento multi-paso mediante parser de razonamiento `qwen4` (`--reasoning-parser qwen4`).
- Capacidades multilingues: los datos de calibracion incluyen conjuntos multilingues de Nemotron, aunque no se detalla la lista de idiomas soportados.
- Decodificacion especulativa DFlash2 con drafter externo, aceptando 5,30-5,35 tokens por paso en MATH-500.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para historiales largos y documentos adjuntos, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: HumanEval de 149/164 y soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, desplegado en una sola GPU Blackwell de 24 GB.
- Razonamiento matematico y STEM asistido: MATH-500 de 89/100 en W4A16 lo hace adecuado para tutoria automatica, resolucion de problemas paso a paso y verificacion de calculos en entornos educativos.
- Analisis de documentos con imagenes: la torre de vision intacta en BF16 permite extraer informacion de capturas, graficos y formularios combinados con texto largo en un unico prompt de hasta 65.536 tokens.
- Agentes autonomos multi-paso: el parser de razonamiento `qwen4` y el soporte de tool calling permiten construir agentes que planifican, invocan herramientas y verifican resultados, con decodificacion especulativa para reducir latencia.
- Servicio de inferencia de alto throughput: con 3.307 tokens/s en MATH-500 con 8 streams en una GB300, es viable para APIs internas con multiples usuarios concurrentes sobre una sola GPU.
- Procesamiento por lotes de codigo y matematicas: el checkpoint de 46 GB cabe en disco local y arranca en unos 9 minutos de compilacion inicial, adecuado para jobs batch nocturnos.
- Despliegue en estaciones de trabajo Blackwell: al caber en 23,8 GB de VRAM, permite prototipado y evaluacion local sin depender de clusters multi-GPU.

## Benchmarks y rendimiento

Benchmarks greedy con drafter activo y limite de 4.096 tokens:

| Modelo | GSM8K (32) | MATH-500 (100) | HumanEval (164) |
|---|---|---|---|
| W4A4 | 30 | 88 | 149 |
| W4A16 | 31 | 89 | 149 |
| BF16 | 32 | 87 | 152 |

Coincidencia con BF16 en 528.235 posiciones retenidas, servido con SGLang:

| Checkpoint | VRAM en GPU | Mismo siguiente token | Donde BF16 es seguro | Perplexity (BF16 7,969) |
|---|---|---|---|---|
| NVFP4 por defecto (W4A4) | 23,8 GB | 88,2% | 99,0% | 7,869 |
| NVFP4 con `A16=1` (W4A16) | 24,6 GB | 89,7% | 99,2% | 7,975 |
| FP8 de Qwen | 36,9 GB | 91,0% | 99,3% | 7,928 |
| BF16 | 66,9 GB | referencia | referencia | 7,969 |

Velocidad en una GB300 con drafter, tokens por segundo:

| Variante | GSM8K, 1 stream | MATH-500, 8 streams | HumanEval, 8 streams | Aceptados por paso, MATH-500 |
|---|---|---|---|---|
| W4A4 | 885 | 3.272 | 3.162 | 5,30 |
| W4A16 | 773 | 3.307 | 3.009 | 5,35 |
| BF16 | 804 | 2.641 | 2.446 | 5,30 |

Comparacion de calibraciones (evaluadas desde los ficheros del checkpoint con entradas BF16):

| Calibracion | KL respecto a BF16 | Mismo siguiente token | Perplexity (BF16 7,936) |
|---|---|---|---|
| MSE | 0,1741 | 90,06% | 7,745 |
| Hessiana local por capas (publicada) | 0,1725 | 90,36% | 7,842 |

## Requisitos de hardware

- VRAM estimada: 23,8 GB en GPU para W4A4 y 24,6 GB para W4A16, segun el autor.
- GPU recomendadas: NVIDIA Blackwell con al menos 24 GB libres (validado en GB300). No se ha validado en otras familias.
- Cabe en GPU de consumo Blackwell de 24 GB; no se indica compatibilidad con Ada, Ampere ni arquitecturas anteriores.
- Almacenamiento: 46,06 GB de disco para el repositorio completo.
- Tiempo de primer arranque: aproximadamente 9 minutos de compilacion inicial; anadir unos 8 minutos mas si no se pasa `--disable-flashinfer-autotune`.
- Despliegue: SGLang 1.0.1.dev554 o superior con soporte Qwen4 y DFlash2; se requiere un drafter DFlash2 separado (`--speculative-draft-model-path`).
- Throughput: 3.307 tokens/s en MATH-500 con 8 streams (W4A16) y 885 tokens/s en GSM8K con 1 stream (W4A4) en GB300.
- Ajustes recomendados: `--max-total-tokens 500000` para acotar el pool de KV, `--speculative-draft-attention-backend trtllm_mha` (un 11% mas rapido a un stream) y `--tp-size 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | Coincidencia con BF16 | Perplexity | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (W4A4) | 39,9B | 65.536 | 23,8 GB | 88,2% | 7,869 | Apache-2.0 |
| Qwen4-35B-A3B-NVFP4 (W4A16) | 39,9B | 65.536 | 24,6 GB | 89,7% | 7,975 | Apache-2.0 |
| Qwen4-35B-A3B-FP8 | 39,9B | no disponible | 36,9 GB | 91,0% | 7,928 | Apache-2.0 |
| Qwen4-35B-A3B BF16 | 39,9B | no disponible | 66,9 GB | referencia | 7,969 | Apache-2.0 |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se dispone de datos de benchmarks de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia del 10,3-11,8% en el siguiente token respecto a BF16; en tareas sensibles a la precision exacta (codigo, matematicas) la diferencia es medible (HumanEval 149 frente a 152, GSM8K 30-31 frente a 32).
- Requiere hardware Blackwell especifico y una version concreta de SGLang (1.0.1.dev554); no se garantiza funcionamiento en otras GPUs ni en frameworks alternativos como vLLM, llama.cpp u Ollama.
- La decodificacion especulativa depende de un drafter DFlash2 externo que no forma parte de este repositorio; sin el, el rendimiento y la latencia cambian.
- El modo thinking requiere parametros de sampling especificos (temperature 1.0, top_p 0.95, top_k 20); desviarse puede degradar la calidad.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles; la calibracion incluye datos multilingues pero no se especifica cobertura.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben verificarse.
- El pool de KV se dimensiona por defecto al total de la tarjeta; es necesario acotar `--max-total-tokens` para evitar consumo excesivo de memoria.
- Los benchmarks se han ejecutado con conjuntos pequenos (32, 100 y 164 ejemplos), por lo que la varianza estadistica es alta.

## Enlaces

- Hugging Face: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- SGLang: https://github.com/sgl-project/sglang
- NVIDIA Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer
- NVIDIA Nemotron post-training v1: no disponible enlace directo en la informacion proporcionada
- Drafter DFlash2 para Qwen4-35B-A3B: no disponible enlace directo en la informacion proporcionada
