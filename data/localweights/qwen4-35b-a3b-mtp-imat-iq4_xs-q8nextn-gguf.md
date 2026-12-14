# localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF

## Resumen

Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF es una cuantización GGUF de 4 bits del modelo Qwen4-35B-A3B, publicada por el usuario localweights. El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros (con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B) desarrollado por Alibaba Qwen. Esta versión cuantizada emplea la técnica IQ4_XS con calibración mediante imatrix sobre 1,95 millones de tokens, y aplica optimización GPTQ + QEP directamente sobre las rejillas de cuantización GGUF.

La relevancia de esta ficha radica en que el autor afirma haber conseguido ejecutar el modelo completo con contexto de 131.072 tokens en una única GPU de 24 GB, algo que las cuantizaciones estándar de 4 bits no lograban con holgura. Para ello, la tabla de embeddings n-gram por capa (PLE, de unos 41 GB en BF16) se comprime y se descarga a CPU/RAM, mientras la red principal permanece en la GPU. Además, se preserva la cabeza de decodificación especulativa MTP (Multi-Token Prediction) con 256 de 256 expertos, lo que permite decodificación especulativa sin sidecar adicional.

El resultado, segun la model card, es una perplejidad en WikiText-2 de 7,3912 (variante Q5_0 del shard PLE) o 7,4010 (IQ4_NL), inferior a la de Q8_0 (7,5171) y a la de Unsloth UD-Q6_K_XL (7,5058). En razonamiento, el autor reporta 88,38 % en GPQA Diamond y 100 % en AIME 2025, con velocidades de 195 tok/s en single-stream y 349 tok/s en batch de 4 sobre una RTX 3090 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabeza de decodificacion especulativa MTP (Multi-Token Prediction) y tabla de embeddings n-gram por capa (PLE) |
| Parametros totales | 35B (modelo base); 99.759.009 parametros de pesos reportados en metadatos del Hub |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_XS para la red principal; shard PLE en IQ4_NL (por defecto), Q5_0 o Q8_0; cache KV en q8_0 o FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: red principal en GPU + tabla PLE descargable a CPU) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incluye dos componentes distintivos: una cabeza MTP (Multi-Token Prediction) que actua como draft head para decodificacion especulativa, y una tabla PLE (per-layer n-gram embedding) de unos 41 GB en BF16 que se consulta por capa. Esta combinacion hace que la cuantizacion sea compleja, ya que una compresion agresiva degrada el razonamiento y provoca fallos en los tokens borrador del MTP.

La cuantizacion de localweights se calibro sobre 1,95 millones de tokens de codigo, prosa, tool calling y razonamiento matematico, y aplico optimizacion GPTQ + QEP con compensacion de error directamente sobre las rejillas GGUF de la red principal. La cabeza MTP se mantuvo con 256 de 256 expertos para preservar la tasa de aceptacion del borrador (83,3-83,7 % segun el autor). La tabla PLE se comprimio y se separo en un segundo shard que se descarga a CPU/RAM, reduciendo el peso en GPU a 19,99 GB.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con rendimiento reportado en GPQA Diamond y AIME 2025.
- Razonamiento matematico (AIME 2025 con 30/30 resueltos en la variante reportada).
- Generacion de codigo (el calibrado incluye codigo y la model card reporta KLD de 0,03470 en codigo para la variante Q8_0 del shard PLE).
- Tool calling / function calling (incluido en el conjunto de calibracion).
- Decodificacion especulativa nativa mediante la cabeza MTP, sin sidecar adicional.
- Soporte de contexto largo de hasta 131.072 tokens con cache KV en q8_0 o FP8.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de 24 GB: el modelo cabe en una RTX 3090 Ti o RTX 4090 con contexto completo de 131.072 tokens, lo que permite desplegar un MoE de 35B en hardware de consumo. Se usaria con llama-server o vLLM segun la model card.
- Servicio de razonamiento matematico y cientifico: con 100 % en AIME 2025 y 88,38 % en GPQA Diamond, es adecuado para asistentes de resolucion de problemas tecnicos donde se requiere precision en dominios STEM.
- Generacion de codigo en pipelines: el calibrado incluye codigo y tool calling, por lo que puede integrarse en flujos de autocompletado o generacion de parches con contexto largo de repositorio.
- Agentes con tool calling: la ventana de 131k tokens y el soporte de function calling permiten mantener historiales largos de herramientas y resultados intermedios en un solo contexto.
- Analisis de documentos extensos: la ventana completa de 131k tokens con cache KV FP8 (2,5 GB, 190.909 tokens) permite procesar contratos, informes o bases de codigo sin truncar.
- Serving con decodificacion especulativa: la cabeza MTP con 83 % de aceptacion de borrador permite throughput de 349 tok/s en batch de 4, util para endpoints con concurrencia moderada.
- Prototipado e investigacion: al ser Apache 2.0 y caber en una sola GPU, sirve para experimentar con arquitecturas MoE + MTP + PLE sin infraestructura de datacenter.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Modelo | Shard GPU 1 | Tamano total | Cabe en 24 GB (128k) | WikiText-2 PPL | GPQA Diamond | AIME 2025 (32k → 128k) | Velocidad (RTX 3090 Ti) |
|---|---:|---:|:---:|---:|---:|---:|---:|
| Full Weights (BF16) | ~113 GB | ~113 GB | No | ~7,52 (ref) | 86,9 % (publicado) | ~96,3 % (ref) | — |
| Q8_0 | ~36 GB | ~57 GB | No | 7,5171 | — | — | — |
| Unsloth UD-Q6_K_XL | ~28 GB | ~49 GB | No | 7,5058 | — | — | — |
| Unsloth UD-IQ4_XS | 20,52 GB | 32,04 GB | Ajustado (1,8 GB KV) | ~7,60 (ref) | 86,36 % (171/198) | 86,7 % → 100,0 % | 203 tok/s (AIME 4x) |
| LocalWeights IQ4_XS (este modelo) | 19,99 GB | 31,51 GB (IQ4_NL) / 34,07 GB (Q5_0) | Si (2,5 GB KV, 190k tok) | 7,3912 (Q5_0) / 7,4010 (IQ4_NL) | 88,38 % (175/198) | 93,3 % → 100,0 % | 195 tok/s (1x) / 349 tok/s (4x) |

## Requisitos de hardware

- VRAM: 19,99 GB para el shard principal en GPU (IQ4_XS); con cache KV FP8 de 2,5 GB para 190.909 tokens se ajusta en 24 GB.
- RAM del host: 16-24 GB para el shard PLE IQ4_NL (11,52 GB) con cache caliente; 24-32 GB para Q5_0 (14,08 GB); 32-48 GB para Q8_0 (21,77 GB).
- GPU recomendadas: RTX 3090 Ti (verificado por el autor), RTX 4090; en datacenter, A100 o H100 con margen amplio.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (3090 Ti, 4090) con el shard PLE descargado a CPU.
- Despliegue: llama.cpp (llama-server) con `-ot per_layer_token_embd=CPU` y `-ngl 999`; vLLM mediante `vllm-gguf-plugin` con `--kv-cache-dtype fp8` y `--engram-config '{"disk_offload": true}'`.
- Latencia y throughput: 195 tok/s single-stream y 349 tok/s en batch de 4 en RTX 3090 Ti, con 83,3-83,7 % de aceptacion del borrador MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LocalWeights IQ4_XS (este modelo) | 35B (3B activos) | 131.072 | 88,38 % | 100,0 % | Apache 2.0 | GGUF en HF |
| Unsloth UD-IQ4_XS (Qwen4-35B-A3B) | 35B (3B activos) | 131.072 | 86,36 % | 100,0 % | Apache 2.0 | GGUF en HF |
| Unsloth UD-Q6_K_XL (Qwen4-35B-A3B) | 35B (3B activos) | 131.072 | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B BF16 (base) | 35B (3B activos) | 131.072 | 86,9 % (publicado) | ~96,3 % (ref) | Apache 2.0 | Pesos completos en HF |

## Limitaciones y advertencias

- Los benchmarks y cifras de rendimiento proceden de la model card del autor y no han sido verificados de forma independiente; deben tratarse como datos declarados.
- La comparacion de GPQA Diamond con BF16 (88,38 % frente a 86,9 %) supera la referencia publicada, lo que puede indicar varianza en el conjunto de evaluacion o diferencias de prompt; conviene replicar la evaluacion antes de tomar decisiones de produccion.
- La perplejidad inferior a Q8_0 reportada por el autor es un resultado atipico para una cuantizacion de 4 bits; puede deberse a la calibracion imatrix y al tratamiento separado del shard PLE, pero requiere validacion externa.
- El modelo requiere descargar la tabla PLE a CPU/RAM; sin suficiente RAM del host, el rendimiento cae por fallos de cache.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir tambien su propia licencia y terminos.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue sin evaluacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La cuantizacion de 4 bits puede degradar tareas fuera del conjunto de calibracion (codigo, prosa, tool calling, matematicas); conviene evaluar en el dominio concreto de uso.

## Enlaces

- Hugging Face: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Carpeta engram (shards PLE alternativos): https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF/tree/main/engram
- vllm-gguf-plugin: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
