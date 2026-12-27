# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp es una distribucion cuantizada en formato MLX de un modelo Qwen4 de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario CreeJee. El checkpoint combina mediante un merge de tipo single-pass en FP32 varios derivados: la base ukisai/Swift-Qwen4-35B-A3B, la variante Heretic v3 de OS-Software (que ortogonaliza 44 tensores de proyeccion en las capas 18 a 39 para reducir los rechazos integrados), el langleak-fix de Baguvics y el Multilingual-Fix v3.2 de LPFchan (rank 37, scale 0.80 sobre lm_head).

La relevancia de esta ficha radica en que es una de las pocas variantes de Qwen4-35B-A3B optimizada especificamente para Apple Silicon mediante el runtime oMLX/Splash, con cuantizacion de 5 bits en los expertos enrutados (group_size=64, affine, coseno de similitud 0.9989-0.9990), PLE de 5 bits sin perdida, vision en BF16 y MTP de 8 bits con 1207 tensores. El checkpoint completo ocupa unos 39,1 GiB en disco y unos 24,7 GiB residentes con offload SSD del PLE, lo que permite ejecutarlo en Macs de 48-64 GB de memoria unificada.

El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), decodificacion especulativa mediante DFlash2, y dispone de modo thinking y modo agente con parametros de muestreo diferenciados. La licencia es Apache 2.0, aunque el autor advierte explicitamente de que se trata de un derivado "uncensored" destinado a investigacion y evaluacion de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) Qwen4, con vision en BF16 y MTP (Multi-Token Prediction) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit en expertos enrutados (group_size=64, affine); 5-bit PLE (group_size=32); 8-bit en trunk, lm_head, QSA, GDN y MTP; BF16 en vision; 8-bit shared_expert (group_size=128) |
| Idiomas soportados | no disponible (el nombre del checkpoint indica correccion multilingue, con mencion explicita a coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~39,1 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de Qwen4 con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token a una fraccion del de un modelo denso equivalente. La variante incorpora un modulo de vision en BF16 y un cabezal MTP (Multi-Token Prediction) con 1207 tensores en 8 bits, que permite decodificacion especulativa junto con el draft model RadixArk/Qwen4-35B-A3B-Dflash2.

El proceso de construccion descrito en la model card es un merge single-pass desde BF16 puro en FP32: se parte del esqueleto mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp, se fusionan los 44 tensores de proyeccion BF16 de Heretic v3 (capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados) con Baguvics v1.0 en FP32, y se aplica despues la cuantizacion de 8 bits (group_size=64) en una sola pasada, parcheando 132 arrays de tensores. El coseno de similitud minimo posterior a la cuantizacion es 0.999932 y la media 0.999956; el minimo T1 previo a la escritura es 0.993984. No se realiza doble cuantizacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las fases previas.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo conversational.
- Razonamiento con modo thinking explicito: el autor recomienda temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05 y presence_penalty=0.7 para thinking/agent mode, y temperature=0.70, top_p=0.80, top_k=20, repetition_penalty=1.05 y presence_penalty=1.5 para non-thinking mode.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con vision en BF16.
- Decodificacion especulativa mediante DFlash2 y MTP de 1207 tensores, que acelera la generacion en Apple Silicon.
- Correccion multilingue aplicada via LoRA de LPFchan (rank 37, scale 0.80 sobre lm_head), con mencion especifica a coreano en los tags.
- Reduccion de rechazos integrados mediante ortogonalizacion de 44 tensores de proyeccion (Heretic v3), orientada a investigacion de alineamiento y escritura creativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: el autor menciona "Agent Mode" con parametros de muestreo propios, pero no detalla el protocolo.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion de alineamiento y evaluacion de rechazos: el checkpoint permite estudiar como la ortogonalizacion de 44 tensores de proyeccion en capas 18-39 modifica la tasa de rechazo sin alterar los 40 expertos enrutados, un escenario controlado para experimentos de safety alignment.
- Escritura creativa sin filtros integrados: para generacion de ficcion, guiones o narrativa donde los rechazos por defecto del modelo base interrumpen el flujo, con la advertencia de que el usuario asume la responsabilidad de las salidas.
- Inferencia local en Apple Silicon: con 24,7 GiB residentes y offload SSD del PLE, cabe en Macs de 48-64 GB y permite ejecutar un MoE de 35B en un portatil o Mac Studio sin GPU dedicada, usando el runtime oMLX/Splash con kv-format int8.
- Procesamiento multimodal imagen-texto: el pipeline image-text-to-text con vision en BF16 permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en local.
- Generacion asistida por decodificacion especulativa: combinando el modelo con el draft RadixArk/Qwen4-35B-A3B-Dflash2 y el cabezal MTP de 1207 tensores se reduce la latencia por token en tareas de generacion larga, como resumenes o traduccion de documentos extensos.
- Prototipado multilingue con foco en coreano: el merge Multilingual-Fix v3.2 sobre lm_head (rank 37, scale 0.80) esta pensado para mejorar el rendimiento en idiomas distintos del ingles, util en pipelines de traduccion o atencion al cliente en coreano.
- Evaluacion comparativa de cuantizaciones: el autor publica una matriz de 40 repositorios (oQ3e, oQ5e, oQ6e, oQ8e, GGUF GSQ-RCO, Unsloth UD, Strata, Basalt) que permite medir el impacto de la cuantizacion de 3 a 8 bits sobre la calidad, usando este checkpoint de 5 bits como punto medio de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~39,1 GiB de checkpoint en disco; ~24,7 GiB residentes con offload SSD del PLE activado (qwen4_ple_ssd_offload: true).
- Hardware objetivo: Apple Silicon con 48-64 GB de memoria unificada como rango recomendado; el autor menciona 36-48 GB como zona optima y 16-32 GB con offload SSD del PLE.
- GPU NVIDIA: no disponible para este checkpoint concreto, ya que esta empaquetado en formato MLX; el autor publica variantes Basalt para sm_120 CUDA (NVFP4, MXFP8, GSQ-RCO) y GGUF para llama.cpp.
- Cabe en GPU consumer: no aplica directamente por el formato MLX; las variantes GGUF del autor (Unsloth UD, GSQ-RCO) cubren rangos de 8-16 GB y 20-48 GB de VRAM.
- Opciones de despliegue: oMLX/Splash (comando `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp --kv-format int8`), con trust_remote_code: true y DFlash2 como draft model; variantes GGUF para llama.cpp; variantes Strata y Basalt para otros motores.
- Latencia y throughput: no disponible en la informacion proporcionada, aunque se menciona la decodificacion especulativa DFlash2 + MTP como mecanismo de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 5-bit | Merge Heretic v3 + Multilingual-Fix, vision BF16, MTP 1207, offload PLE SSD |
| mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp | 35B / 3B activos | no disponible | Apache 2.0 | MLX safetensors 5-bit | Esqueleto base sin el merge Heretic ni Multilingual-Fix |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos | no disponible | Apache 2.0 | BF16 | Modelo base original en BF16 |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B activos | no disponible | Apache 2.0 | BF16 | Variante Heretic v3 sin el merge multilingue ni cuantizacion MLX |

El resto de variantes del autor (oQ3e, oQ6e, oQ8e, GGUF GSQ-RCO, Unsloth UD, Strata, Basalt) comparten la misma base Qwen4-35B-A3B y se diferencian por el nivel de cuantizacion y el motor de inferencia; no se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- El checkpoint es un derivado "uncensored" (Heretic v3) en el que los rechazos de seguridad integrados estan sustancialmente reducidos o eliminados; el autor lo declara estrictamente para investigacion, evaluacion de alineamiento, escritura creativa y experimentacion local controlada.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para este merge; al tratarse de un MoE de 3B activos con cuantizacion de 5 bits, la precision en tareas de conocimiento puede degradarse respecto al BF16 original.
- La cuantizacion de 5 bits en expertos enrutados (coseno 0.9989-0.9990) y de 8 bits en trunk y lm_head introduce una perdida no nula frente al BF16; el autor reporta coseno minimo posterior de 0.999932 en los 132 arrays parcheados, pero no hay medicion de impacto en benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el uso en produccion sin evaluacion previa de seguridad, dado el caracter uncensored del derivado.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la informacion disponible; el soporte multilingue se anuncia via tags y el merge Multilingual-Fix, con mencion explicita a coreano, pero no se detalla la lista completa de idiomas.
- Dependencia de runtime: el checkpoint requiere oMLX/Splash con trust_remote_code activado y, en Macs de 16-32 GB, el offload SSD del PLE; no es portable a vLLM o TGI sin conversion de formato.
- El cabezal MTP y la decodificacion especulativa DFlash2 dependen de un draft model externo (RadixArk/Qwen4-35B-A3B-Dflash2), lo que anade una dependencia adicional al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ5e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante oQ3e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Verificacion estatica: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ5e-mtp/blob/main/verification/mlx_heretic_oQ5e_mtp_static_verify.json
