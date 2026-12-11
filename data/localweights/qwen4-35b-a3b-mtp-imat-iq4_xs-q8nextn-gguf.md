# localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF

## Resumen

Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF es una cuantizacion GGUF de precision mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario localweights. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos optimizada para servir el modelo Qwen4-35B-A3B (una arquitectura MoE de 35B parametros con aproximadamente 3B activos) en una unica GPU de 24 GB con contexto largo y decodificacion especulativa MTP. El autor aplica su propio pipeline denominado localweights-quant, que combina GPTQ sobre la rejilla exacta de bloques GGML con un paso de refinamiento de escalas denominado QEP.

La relevancia de esta ficha reside en que el autor reporta cifras de precision y rendimiento medibles (perplejidad WikiText-2, GPQA Diamond, AIME 2025 y velocidad de decodificacion MTP) que superan, segun sus propias mediciones, a la cuantizacion de referencia Unsloth UD-IQ4_XS. El objetivo declarado es el servicio especulativo de contexto largo en una sola RTX 3090 Ti, con una longitud maxima de peticion de 131.072 tokens y una capacidad total de cache KV en FP8 de 190.909 tokens.

El repositorio ocupa 68,7 GB e incluye dos shards GGUF principales (descarga por defecto de 31,51 GB) mas tablas opcionales de mayor precision en el directorio engram. La licencia es Apache 2.0, heredada del modelo base. No se dispone de informacion sobre los idiomas soportados ni de la model card del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion hibrida y MTP (multi-token prediction); detalles completos del modelo base no disponibles |
| Parametros totales | 99.759.009 (dato de safetensors del repo; el nombre comercial indica 35B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | A3B segun el nombre del modelo (aproximadamente 3B activos); cifra exacta no disponible |
| Longitud de contexto | 131.072 tokens de longitud maxima de peticion unica; capacidad de cache KV FP8 de 190.909 tokens |
| Tipos de cuantizacion | IQ4_XS (mayoria de expertos), IQ3_S (expertos de capas 4-13), Q4_K/Q5_K (ffn_down_exps), Q5_K (attn_qkv_gate, token_embd, expertos MTP), Q6_K (output.weight, hc_*_up), Q8_0 (capas siempre activas, ssm_beta_alpha, MTP), BF16 (indexer, ple_*); PLE shard 2 en IQ4_NL con opciones Q5_0 y Q8_0 |
| Idiomas soportados | no disponible (la calibracion uso 11 lenguajes de codigo, prosa, tool-calling y matematicas, pero no se detalla el conjunto final) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards principales; tablas PLE opcionales en engram/) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE con aproximadamente 3B parametros activos por token, segun el sufijo A3B del nombre. La model card del cuantizador menciona componentes propios de una arquitectura hibrida: capas SSM (ssm_out, ssm_beta_alpha), atencion con compuerta (attn_qkv_gate), cabezas de intercalado GDN, y un bloque MTP adicional (blk.40.*) con 256 expertos. Tambien aparecen tensores per_layer_token_embd (PLE) de gran tamano (160.003.584 x 128) y un indexer con proyecciones q/k, lo que sugiere mecanismos de atencion dispersa o indexada. No se dispone de la model card del modelo base ni de los detalles de su dataset de entrenamiento (numero de tokens, composicion, RLHF/DPO).

El proceso de cuantizacion del autor es el elemento central de esta publicacion. Se describe un pipeline causal de cuatro brazos (arm_rtn, arm_swiglu, arm_gptq, arm_gptq_qep) evaluado sobre logits BF16 emparejados en dominios de prosa, codigo y heldout. El paso GPTQ redujo la divergencia KL frente a BF16 (-0,01083 en prosa, -0,00760 en codigo, -0,01076 en heldout), y el paso QEP aporto la mayor mejora de perplejidad (-0,1368 en prosa, -0,0114 en codigo, -0,1561 en heldout). La calibracion uso 1,95M tokens multidisciplinares y una matriz de importancia imatrix_v3 de 1,02M tokens. El injerto limpio del bloque MTP blk.40 combina los expertos ffn del brazo arm_gptq (256/256 en Q5_K) con las capas L00-L39 y output.weight del brazo arm_gptq_qep, lo que eleva la aceptacion MTP en vLLM del 75,92% al 81,71% con sidecar FP8 y al 83,69% con GGUF directo Q5_0.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con resultados medidos en GPQA Diamond (88,38%) y AIME 2025 (100,0%).
- Razonamiento matematico de competicion: AIME 2025 resuelto con 30/30 aciertos en modo adaptativo 32k-128k.
- Modo de razonamiento con etiquetas think, segun la calibracion mencionada de matematicas con etiquetas think.
- Tool calling: la calibracion incluye datos de Hermes tool-calling, lo que indica soporte entrenado para function calling.
- Decodificacion especulativa MTP integrada (bloque blk.40 con 256 expertos), con tasas de aceptacion medidas del 81,71%-83,69%.
- Contexto largo: hasta 131.072 tokens por peticion y 190.909 tokens de cache KV total en FP8.
- Capacidades multilingues: la calibracion cubre 11 lenguajes de codigo, aunque no se detalla el conjunto final de idiomas soportados.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible, aunque el soporte de tool calling y contexto largo son indicios.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de razonamiento cientifico en una sola GPU de 24 GB: con GPQA Diamond al 88,38% y contexto adaptativo de hasta 128k, el modelo puede responder preguntas de nivel doctorado en fisica, quimica y biologia en una RTX 3090 Ti sin infraestructura multi-GPU.
- Resolucion de problemas matematicos de competicion: AIME 2025 al 100% con ventana adaptativa 32k-128k lo hace adecuado para tutoria o generacion de soluciones paso a paso en entornos educativos, aunque requiere validacion humana por el riesgo de alucinacion.
- Asistente de codigo con contexto de repositorio completo: la ventana de 131.072 tokens permite cargar archivos multiples y documentacion extensa; la calibracion incluye codigo en 11 lenguajes, lo que respalda la generacion y revision de codigo en pipelines de CI/CD con tool calling.
- Agente con llamadas a herramientas en produccion: el soporte de Hermes tool-calling en la calibracion y la decodificacion MTP a ~195 tok/s en single-stream permiten integrar el modelo en flujos de agentes que necesitan latencia baja y multiples turnos.
- Servicio de chat multi-turno con contexto largo: la cache KV FP8 de 190.909 tokens y la ventana de 131k permiten mantener conversaciones extensas o documentos de referencia largos en memoria en una sola GPU consumer.
- Despliegue en estaciones de trabajo con RTX 3090 Ti para prototipado e investigacion: el shard principal de 18,617 GiB mas el shard PLE de 10,729 GiB caben en 24 GB de VRAM con la carga directa de PLE desde GGUF, sin necesidad de sidecar FP8 en disco.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio documenta un estudio de ablacion causal con cuatro brazos y metricas reproducibles (PPL, KLD, GPQA, AIME), util para investigadores que estudien el impacto de GPTQ e imatrix en modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia comparada |
|---|---|---|
| WikiText-2 PPL (580 x 512), PLE Q8_0 | 7,3983 ± 0,05162 | Q8_0 local 7,5171; UD-Q6_K 7,5058; Unsloth UD-IQ4_XS ~7,60 |
| WikiText-2 PPL, PLE Q5_0 | 7,3912 ± 0,05153 | Igual que arriba |
| WikiText-2 PPL, PLE IQ4_NL | 7,4010 ± 0,05163 | Igual que arriba |
| GPQA Diamond (198 preguntas, vLLM + PLE FP8, adaptativo 32k-128k) | 88,38% (175/198) | BF16 publicado 86,9%; Unsloth UD-IQ4_XS 86,36% |
| GPQA Diamond (limite uniforme 32k) | 84,85% (168/198) | No disponible |
| AIME 2025 (30 preguntas, adaptativo 32k-128k) | 100,0% (30/30) | No disponible |
| AIME 2025 (limite 32k) | 93,33% (28/30) | No disponible |
| Velocidad MTP, single-stream (Q5_0 GGUF directo) | 195,21 tok/s, 83,69% aceptacion MTP | 195,20 tok/s, 81,71% (sidecar FP8) |
| Velocidad MTP, single-stream (IQ4_NL GGUF directo) | 195,83 tok/s, 83,29% aceptacion MTP | 183,38 tok/s, 75,92% (iteracion previa) |
| Velocidad MTP, concurrencia 4x | 348,56 tok/s | No disponible |

Los datos proceden de la model card del cuantizador; no se dispone de verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard principal ocupa 18,617 GiB y el shard PLE IQ4_NL 10,729 GiB; el total por defecto es de 29,35 GiB, pero el PLE puede descargarse a CPU o a disco, permitiendo que el shard principal y la cache KV FP8 de 190.909 tokens quepan en una GPU de 24 GB.
- GPU recomendadas: RTX 3090 Ti (24 GB) es la plataforma de referencia medida por el autor; se espera compatibilidad con RTX 4090 (24 GB), A100 40/80 GB y H100 para mayor margen de contexto y concurrencia.
- Cabe en GPU consumer: si, en RTX 3090 Ti y RTX 4090 con la configuracion de PLE descargado a CPU o disco.
- Opciones de despliegue: llama.cpp (con -ot per_layer_token_embd=CPU para el PLE) y vllm-gguf-plugin (rama feat/ple-gguf-direct, carga directa de GGUF sin sidecar FP8). No se mencionan Ollama ni TGI en la informacion disponible.
- Sidecar FP8 opcional de 20,48 GB en disco para el PLE en float8_e4m3fn (rel_rms_error = 0,0264).
- Latencia y throughput medidos: 195,21-195,83 tok/s single-stream con aceptacion MTP del 83,29-83,69%; 348,56 tok/s con concurrencia 4x en RTX 3090 Ti.
- Tablas PLE opcionales: Q5_0 (14,08 GB, total 34,07 GB) y Q8_0 (21,77 GB, total 41,76 GB) en engram/, que los auto-descargadores no obtienen por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | WikiText-2 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| localweights IQ4_XS (esta ficha) | ~35B MoE / ~3B activos | 131.072 | 88,38% | 7,3983 | Apache 2.0 | GGUF, 1443 descargas |
| Unsloth UD-IQ4_XS | ~35B MoE / ~3B activos | no disponible | 86,36% | ~7,60 | Apache 2.0 (heredada) | GGUF |
| Q8_0 local (referencia del autor) | ~35B MoE / ~3B activos | no disponible | no disponible | 7,5171 | Apache 2.0 (heredada) | GGUF |
| UD-Q6_K local (referencia del autor) | ~35B MoE / ~3B activos | no disponible | no disponible | 7,5058 | Apache 2.0 (heredada) | GGUF |

Las comparaciones se limitan a las cuantizaciones del mismo modelo base citadas en la model card; no se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks y velocidades proceden del autor de la cuantizacion; no hay verificacion independiente y las condiciones de medicion (vLLM, PLE FP8, contexto adaptativo) pueden no ser reproducibles en otros entornos.
- El dato de parametros totales de safetensors (99.759.009) no concuerda con el nombre comercial (35B); la discrepancia no se aclara en la informacion disponible y conviene tratarla con cautela.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en razonamiento matematico y cientifico de nivel avanzado; los resultados en AIME y GPQA no garantizan correccion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base puede heredar sesgos de su dataset de entrenamiento.
- Idiomas soportados no documentados; la calibracion cubre 11 lenguajes de codigo, pero no se detalla el rendimiento por idioma.
- Dependencia de kernels y plugins especificos: el despliegue optimo requiere vllm-gguf-plugin en la rama feat/ple-gguf-direct o llama.cpp con offload del PLE a CPU; otras herramientas pueden no cargar el modelo correctamente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales no reflejados en esta ficha; conviene verificar la licencia del modelo base.
- El repositorio incluye tablas PLE opcionales que los auto-descargadores no obtienen por defecto; un despliegue que no las solicite usara IQ4_NL, con la precision correspondiente.
- La model card menciona etiquetas think para el modo de razonamiento; el formato exacto de invocacion no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Directorio de tablas PLE opcionales: https://huggingface.co/localweights/Qwen4-35B-A3B-MTP-IMAT-IQ4_XS-Q8nextn-GGUF/tree/main/engram
- Dataset AIME 2025 citado: https://huggingface.co/datasets/MathArena/aime_2025
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo o demos adicionales.
