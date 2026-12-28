# Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-W8A8-INT8 es una cuantizacion W8A8 INT8 con rotacion ortogonal de Hadamard completa (`H_2048` / `H_512`) del modelo base `ukisai/Swift-Qwen4-35B-A3B`, publicada por el usuario Beling86 el 13 de diciembre de 2026. Se trata de un modelo de solo texto de arquitectura MoE con 35B de parametros totales y 3B activos, disenado para servir en una unica GPU Ampere SM80 de 64 GiB (NVIDIA CMP 170HX) junto con decodificacion especulativa DFlash2.

La aportacion tecnica principal es la aplicacion de una rotacion Hadamard normalizada de Sylvester (`H_2048` en las entradas de `gate_proj`/`up_proj` y `H_512` en las entradas de `down_proj`) sobre las 34 capas MoE cuantizadas, lo que permite eliminar el error de cuantizacion dinamica de activaciones A8 por token. El resultado es un checkpoint que, segun el autor, iguala el suelo de calidad de W8A16 con un consumo de backbone en GPU de 39,396 GiB y una tabla PLE en BF16 de 38,148 GiB descargada a disco/CPU.

El modelo es relevante ahora porque demuestra que es posible reducir un MoE de 35B a precision INT8 para inferencia en GPUs de 64 GiB con una perdida de divergencia KL inferior al ruido introducido por cambiar el tamano de batch en BF16 puro, lo que abre la puerta a desplegar modelos de esta familia en hardware de gama profesional antigua sin renunciar a calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion Swift-distilled, atencion lineal (GatedDeltaNet), 4-stream mHC y 256 expertos |
| Parametros totales | 35B (35 mil millones, segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (34 capas MoE), W8A16 g128 (`lm_head`), BF16 (6 capas calientes [0..5], atencion, atencion lineal, densas, normas, routers y `embed_tokens`), PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4_moe` del checkpoint `ukisai/Swift-Qwen4-35B-A3B`: un transformer MoE con 40 capas (34 cuantizadas a W8A8 y 6 primeras capas [0,1,2,3,4,5] mantenidas en BF16), atencion con destilacion Swift, atencion lineal GatedDeltaNet, 4-stream mHC (multi-head context) y enrutado sobre 256 expertos. La cabeza `lm_head` se cuantiza a W8A16 con grupo de 128. Las componentes de vision y MTP se han eliminado para dejar espacio a la decodificacion especulativa DFlash2. El vocabulario es de 248.320 tokens.

La innovacion tecnica es la rotacion ortogonal completa de Hadamard: se aplica `H_2048` a las entradas de `gate_proj` y `up_proj` y `H_512` a las entradas de `down_proj` en las 34 capas MoE cuantizadas, marcada con `moe_hadamard_full: true` en `config.json`. Segun el autor, esto elimina el 100 % del error de cuantizacion dinamica A8 por token, sin sobreajuste de calibracion y sin VRAM adicional. No se detallan en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). El proceso de cuantizacion es de tipo RTN (round-to-nearest) en su version previa v1 y con rotacion Hadamard en esta v2.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y generacion de codigo (capacidades inferidas del pipeline text-generation y del tipo de modelo; no se detallan en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible (el modelo base no documenta etiquetas think en la informacion disponible).
- Vision y audio: no disponibles (la vision se ha eliminado explicitamente del checkpoint para dejar paso a DFlash2).
- Inferencia con decodificacion especulativa DFlash2 (segun el diseno del autor).

## Casos de uso

- Inferencia en GPU Ampere SM80 de 64 GiB: el modelo ocupa 39,396 GiB de backbone en GPU y descarga la tabla PLE (38,148 GiB) a disco/CPU, por lo que un unico NVIDIA CMP 170HX puede servir un MoE de 35B en produccion.
- Servicio de generacion de texto con vLLM: se puede desplegar con la imagen `vllm/vllm-openai:qwen4` aplicando los dos ficheros de parche incluidos en `vllm_patches/`, con CUDA graphs seguros y verificados en SM80.
- Evaluacion comparativa de cuantizacion: el checkpoint sirve como referencia reproducible para medir perdida KL frente a BF16 (KL medio 0,025102, Top-1 95,13 % sobre 24.528 posiciones del vocabulario completo).
- Investigacion sobre rotaciones de Hadamard en MoE: el codigo de los parches y la configuracion permiten reproducir el metodo `H_2048`/`H_512` en otros modelos de la misma familia.
- Despliegue con decodificacion especulativa: al tener la MTP eliminada, el modelo esta pensado para combinarse con DFlash2 como borrador, reduciendo latencia por token en GPUs con recursos limitados.
- Prototipado en entornos con presupuesto de VRAM estricto: permite trabajar con un MoE de 35B activando solo 3B de parametros por token, lo que reduce el coste de computo frente a un denso equivalente.

## Benchmarks y rendimiento

Evaluacion de divergencia KL sobre vocabulario completo (248.320 tokens), 24.528 posiciones, en FP32 frente al profesor BF16 Swift (PPL del profesor: 8,670):

| Metodo | W8A8 / BF16 | Backbone GPU | KL medio | Delta KL vs v1 | KL mediana | p99 | Top-1 | PPL |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `D0_BF16_ZERO_QUANT` (referencia) | 0 / 40 | ~66 GiB | 0,000000 | -100,0 % | 0,000000 | 0,00000 | 100,00 % | 8,670 |
| `BF16 BS=8 vs BS=4` (sin cuantizacion) | 0 / 40 | ~66 GiB | 0,032990 | -2,8 % | 0,006126 | 0,39381 | 93,97 % | 8,672 |
| `v1` (`RTN W8A8`, BF16 en [0,6,7,22]) | 36 / 4 | 38,37 GiB | 0,033937 | 0,0 % | 0,006888 | 0,41975 | 94,15 % | 8,660 |
| `v2-HFull` (esta version, BF16 en [0..5] + `H_2048`/`H_512`) | 34 / 6 | 39,86 GiB | 0,025102 | -26,0 % | 0,004708 | 0,30126 | 95,13 % | 8,659 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Backbone en GPU: 39,396 GiB segun el autor (la tabla de benchmarks indica 39,86 GiB en v2-HFull).
- Tabla PLE en BF16: 38,148 GiB, 128 shards, descargada a disco/CPU mediante `--engram-config '{"disk_offload":true}'`.
- GPU objetivo: NVIDIA CMP 170HX de 64 GiB (Ampere, SM80). No requiere GPU de centro de datos.
- GPU recomendadas: CMP 170HX (64 GiB, SM80) como objetivo del diseno. Otras GPUs de 64 GiB o mas podrian ser compatibles, pero no se confirma en la informacion disponible.
- Cabe en GPU consumer: no disponible (las GPUs consumer tipicas de 24-48 GiB no cubririan los 39,4 GiB de backbone mas el offload; no se documenta en la fuente).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y los dos parches de `vllm_patches/` (`compressed_tensors_moe_w8a8_int8.py` y `triton_moe.py`). Compatibilidad con llama.cpp, Ollama o TGI no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8 | 35B / 3B | no disponible | W8A8 INT8 + Hadamard | apache-2.0 | Hugging Face, vLLM |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 | no disponible | Hugging Face (modelo base) |
| Beling86 `v1` (RTN W8A8, [0,6,7,22] BF16) | 35B / 3B | no disponible | W8A8 INT8 sin Hadamard | apache-2.0 | Referenciado en la model card |
| Qwen original de la familia Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint no contempla vision ni MTP (eliminadas para dejar espacio a DFlash2); cualquier tarea multimodal requiere el modelo base u otro checkpoint.
- La tabla PLE (38,148 GiB) debe descargarse a disco/CPU con `--engram-config '{"disk_offload":true}'`; sin esa configuracion no cabe en una GPU de 64 GiB.
- El modelo depende de dos parches de vLLM (`compressed_tensors_moe_w8a8_int8.py` y `triton_moe.py`); si se despliega con una version de vLLM distinta a la esperada, los pesos en base Hadamard pueden producir resultados incorrectos.
- Riesgo de sensibilidad al tamano de batch: el propio autor documenta que en BF16 puro el cambio de batch 4 a 8 produce KL 0,032990 y Top-1 93,97 % por la sensibilidad del enrutado de 256 expertos y las 40 capas GatedDeltaNet + mHC.
- Solo se han verificado resultados en FP32 frente a BF16; no hay benchmarks estandar publicados, por lo que el rendimiento en tareas concretas (codigo, matematicas, razonamiento) no esta validado.
- El recuento de parametros (35B totales / 3B activos) procede del identificador y no esta verificado.
- Licencia Apache 2.0: uso comercial permitido, con atribucion y avisos de licencia. Las condiciones del modelo base `ukisai/Swift-Qwen4-35B-A3B` no se detallan.
- Modelo con solo 70 descargas y 0 likes en Hugging Face: comunidad y validacion por terceros muy limitada.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada (dependen del modelo base).
- No se documentan idiomas soportados; el uso multilingue no esta garantizado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Parches vLLM incluidos en el repo: `vllm_patches/compressed_tensors_moe_w8a8_int8.py`, `vllm_patches/triton_moe.py`
- Paper, blog, repositorio o demo adicionales: no disponibles
