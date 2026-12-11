# dymoo/Qwen4-35B-A3B-ROCmFPx

## Resumen

Qwen4-35B-A3B-ROCmFPx es una familia de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario dymoo bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de una reconstruccion con precision reducida del modelo original de Qwen, orientada a inferencia eficiente en GPUs AMD (ROCm) y, por extension, en cualquier motor compatible con GGML/GGUF. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.896.263.296 parametros totales y 3.000 millones de parametros activos por token (la designacion A3B del nombre asi lo indica), lo que permite un coste de computo por token muy inferior al de un denso de su mismo tamano.

La relevancia de esta publicacion radica en su metodologia de cuantizacion: emplea el formato propietario ROCmFPx (tipos GGML 100/101/102/104/107) con proteccion estructural selectiva por tensor, calibracion por sensibilidad y verificacion bit a bit de las escalas UE4M3. El autor reporta que sus variantes de 4 bits (STRIX y FAST, en torno a 4,68-4,89 bits por peso) superan en divergencia KL a cuantizaciones estandar como MXFP4 e IQ4_XS del ecosistema, manteniendo el tronco del modelo bit-identico tras el injerto de los pesos MTP oficiales de diciembre de 2026.

El repositorio ocupa 162,2 GB e incluye varias tiers de cuantizacion, desde 2 hasta 4 bits, con tamanos de fichero entre 13,98 GB y 21,95 GB. La ficha del modelo base (arquitectura exacta, datos de entrenamiento, idiomas y benchmarks) no se proporciona en la informacion disponible, por lo que muchos campos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion QSA e Hyper-Connections de 4 flujos (inferido de los tensores citados en la model card); detalles completos no disponibles |
| Parametros totales | 35.896.263.296 (35,9 B) |
| Parametros activos | 3 B (por token, segun la designacion A3B) |
| Longitud de contexto | Entrenado/evaluado a 512 y 4096 tokens en los benchmarks del autor; contexto maximo nativo no disponible |
| Tipos de cuantizacion | ROCmFP4 (STRIX y FAST, ~4,68-4,89 bpw), ROCmFP3 (~4,06 bpw), ROCmFP2 (~3,11 bpw); tensor mixto con F32, BF16, Q8_0 y Q6_0_ROCMFPX en capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos base tambien Apache-2.0) |
| Formato de pesos | GGUF (tipos GGML 100/101/102/104/107 de ROCmFPx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35,9 mil millones de parametros totales y 3 mil millones activos por token. La model card del repositorio de cuantizacion revela detalles estructurales del modelo original: atencion QSA con un tensor indexer, Hyper-Connections de 4 flujos (tensores hc_*), modulos SSM (ssm_conv1d, ssm_alpha, ssm_beta), una capa de embeddings por capa (per_layer_token_embd, con tensores ple_key y ple_value en blk.1) y una cabeza MTP (Multi-Token Prediction) en blk.40. Esta combinacion sugiere una arquitectura hibrida que mezcla atencion, componentes de estado recurrente y prediccion multi-token, aunque la ficha oficial del modelo base no esta disponible para confirmar la composicion exacta ni el numero de tokens de entrenamiento.

El proceso de cuantizacion es la innovacion central de esta publicacion. Se construyo con la herramienta upstream HarshaVardhan3002/ROCmFPX (rama qwen4, LLAMA_ROCMFPX_TENSOR_SCALE=1) y aplica una receta de proteccion estructural: ffn_gate_inp, ffn_gate_inp_shexp, ssm_conv1d y todas las normas fijadas en F32; ple_key/ple_value y el indexer QSA en BF16; Hyper-Connections, output y ssm_alpha/beta en Q8_0. Las capas ffn_down_exps de las capas 20 a 29 (pico de sensibilidad en forma de U invertida) se promueven a Q6_0_ROCMFPX. Cada fichero se valida bloque a bloque (integridad de escalas UE4M3 y auditoria de tipos de tensor), se expande a FP16 con 0 ULP y se evalua con llama-perplexity --kl-divergence contra lineas base BF16 identicas. El autor declara 6,85 horas de GPU en total (2 h en A100 40GB para v2, 4,85 h en L4 24GB para v3.1). La version v3.2 injerta los pesos MTP oficiales de diciembre de 2026 en blk.40, manteniendo el tronco blk.0..39 con SHA-256 bit-identico.

## Capacidades

- Generacion de texto conversacional: el tag conversational y endpoints_compatible indican uso en chat e inferencia via API compatible con endpoints.
- Razonamiento multi-paso y contexto largo: los benchmarks a 4096 tokens y la etiqueta long-context sugieren soporte de ventanas extendidas, aunque el maximo nativo no esta documentado.
- Prediccion multi-token (MTP): la cabeza blk.40 injertada en v3.2 habilita decodificacion especulativa o generacion de varios tokens por paso, segun el uso que haga el motor de inferencia.
- Capacidades de codigo, matematicas y tool calling: no confirmadas en la informacion disponible, aunque son habituales en la familia Qwen; no se documentan explicitamente aqui.
- Capacidades multilingues: no disponibles.
- Modo thinking o vision: no disponibles.

## Casos de uso

- Despliegue en GPUs AMD con ROCm: el formato ROCmFPx esta disenado para aprovechar el backend ROCm de llama.cpp, por lo que es adecuado para servidores con GPUs Instinct o Radeon que quieran ejecutar un MoE de 35,9 B en 21-22 GB de VRAM con la variante de 4 bits.
- Inferencia en GPU de consumo con 24 GB: la tier SG-ROCmFP4-FAST (21,0 GB) cabe en una NVIDIA L4 24GB o en una RTX 4090, permitiendo servir un modelo de 35,9 B totales con solo 3 B activos por token y latencia contenida.
- Servicio de chat con contexto medio (4K): las evaluaciones a 4096 tokens y la divergencia KL baja (0,047-0,052) respaldan su uso en conversaciones multi-turno de hasta 4K tokens sin degradacion severa de calidad.
- Sustitucion de cuantizaciones estandar en pipelines existentes: al ser GGUF engine-agnostic y compatible con los tipos GGML de ROCmFPx, se puede integrar en llama.cpp, Ollama o servidores compatibles sin cambiar la logica de aplicacion.
- Investigacion en cuantizacion: el repositorio incluye la receta completa (proteccion por tensor, promocion de capas sensibles, verificacion UE4M3 y KLD dual-context), util para reproducir o comparar metodologias de cuantizacion MoE.
- Decodificacion especulativa con MTP: la cabeza blk.40 permite experimentar con generacion multi-token en motores que soporten MTP, reduciendo el coste por token generado en cargas de generacion larga.
- Prototipado de bajo presupuesto: la variante ROCmFP2 (13,98 GB) permite ejecutar el modelo en GPUs de 16 GB, a costa de una divergencia KL notablemente mayor (0,214 a 512 tokens).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (perplejidad base BF16: c512 = 6,1370; c4096 = 5,9508):

| Fichero | Version | Tamano | BPW | KLD c512 | KLD c4096 | PPL c4096 | Top-1 c4096 |
|---|---|---:|---:|---:|---:|---:|---:|
| SG-ROCmFP4-STRIX | v3.1 | 21,952 GB | 4,8883 | 0,06262 | 0,04720 | 6,0246 | 91,28% |
| SG-ROCmFP4-FAST | v3.1 | 21,006 GB | 4,6778 | 0,06714 | 0,05181 | 5,9762 | 90,42% |
| SG-ROCmFP3 | v2 | 18,25 GB | 4,06 | 0,097 | no disponible | no disponible | no disponible |
| SG-ROCmFP2 | v2 | 13,98 GB | 3,11 | 0,214 | no disponible | no disponible | no disponible |
| SG-MXFP4 (referencia) | - | 20,998 GB | 4,6759 | 0,09037 | 0,07147 | no disponible | no disponible |
| UD-IQ4_XS (referencia) | - | no disponible | no disponible | 0,06331 | 0,04755 | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22 GB para SG-ROCmFP4-STRIX, 21 GB para SG-ROCmFP4-FAST, 18,25 GB para SG-ROCmFP3 y 13,98 GB para SG-ROCmFP2, mas overhead de contexto KV cache.
- GPUs recomendadas: AMD Instinct o Radeon con ROCm para aprovechar el formato nativo; NVIDIA L4 24GB (usada por el autor para la verificacion), A100 40GB (usada para v2), RTX 4090 24GB.
- GPU de consumo: si, las tiers de 4 bits caben en GPUs de 24 GB (RTX 4090, RTX 3090, L4); la tier de 2 bits (13,98 GB) cabe en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (motor de referencia, con soporte de los tipos GGML ROCmFPx), Ollama y cualquier runtime GGUF compatible con endpoints; el tag endpoints_compatible sugiere integracion en servidores de inferencia tipo OpenAI.
- Latencia y throughput: no disponibles. El autor solo reporta horas de GPU para la construccion (6,85 h totales), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | BPW / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B SG-ROCmFP4-STRIX (este) | 35,9 B / 3 B | 4K evaluado | 4,89 bpw / 21,95 GB | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B SG-MXFP4 | 35,9 B / 3 B | 4K evaluado | 4,68 bpw / 21,0 GB | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B UD-IQ4_XS | 35,9 B / 3 B | 4K evaluado | no disponible | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B SG-ROCmFP2 | 35,9 B / 3 B | 512 evaluado | 3,11 bpw / 13,98 GB | Apache-2.0 | GGUF en HF |

Las tres alternativas comparadas son cuantizaciones del mismo modelo base, por lo que la comparacion se centra en la relacion calidad/tamano (KLD frente a BPW). No se dispone de datos de benchmarks de tareas para comparar con modelos de otras familias.

## Limitaciones y advertencias

- No es un modelo original: es una cuantizacion del Qwen4-35B-A3B; cualquier limitacion del modelo base (sesgos, alucinacion, idiomas) se hereda y puede amplificarse por la perdida de precision.
- La cuantizacion introduce degradacion medible: incluso la mejor tier (STRIX) presenta KLD de 0,047-0,063 frente al BF16, y la tier de 2 bits llega a 0,214 a 512 tokens, lo que puede afectar a tareas sensibles a la precision.
- El contexto evaluado es de 4096 tokens; no hay datos de calidad mas alla de esa ventana, por lo que el uso con contextos muy largos no esta validado.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue equilibrado.
- El formato ROCmFPx requiere motores con soporte de los tipos GGML 100/101/102/104/107; en runtimes sin ese soporte los ficheros no cargaran o se degradaran.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia y los terminos del modelo base Qwen/Qwen4-35B-A3B, que el autor declara tambien Apache-2.0.
- El repositorio tiene 0 likes y la validacion la firma un unico autor; los resultados de KLD no han sido replicados de forma independiente en la informacion disponible.
- El injerto MTP de v3.2 cambia el fichero respecto a v3.1; conviene fijar la version (hash SHA-256) en produccion para garantizar reproducibilidad.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/dymoo/Qwen4-35B-A3B-ROCmFPx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Open Speculative & Quantization Suite: https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
- Repositorio de sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- Herramienta de cuantizacion ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
