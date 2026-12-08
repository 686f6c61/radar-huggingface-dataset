# dymoo/Qwen4-35B-A3B-GGUF

## Resumen

`dymoo/Qwen4-35B-A3B-GGUF` es una coleccion de cuantizaciones GGUF del modelo base `Qwen/Qwen4-35B-A3B`, publicadas por el usuario dymoo bajo licencia Apache-2.0. No se trata de un modelo nuevo, sino de una redistribucion optimizada de los pesos del modelo Qwen4, con recetas de cuantizacion calibradas empiricamente mediante un estudio de sensibilidad por capas y por modulo. El modelo base emplea una arquitectura hibrida de 40 capas que combina Gated DeltaNet, Qwen Sparse Attention, Hyper-Connections de 4 flujos, un modulo PLE Engram en la capa 1 y una capa MoE de 256 expertos, con 35.896.231.808 parametros totales.

La relevancia de esta publicacion radica en que ofrece variantes GGUF de 18,3 a 23,6 GB con divergencia KL medida frente a la linea base BF16 en dos contextos (512 y 4096 tokens), lo que permite elegir el compromiso tamano/calidad con datos empiricos en lugar de estimaciones teoricas. El autor compara sus recetas con las cuantizaciones Unsloth Dynamic v3.1 y documenta el coste en GPU-horas de todo el proceso (16,70 h en total).

El repositorio ocupa 233 GB e incluye un sidecar PLE Engram obligatorio para la inferencia, ademas de pesos MTP para decodificacion especulativa. La ficha siguiente describe el modelo base y las caracteristicas de las cuantizaciones publicadas; los datos no presentes en la informacion disponible se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + Qwen Sparse Attention + Hyper-Connections de 4 flujos + PLE Engram (capa 1) + MoE de 256 expertos + MTP nativo en `blk.40` |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | evaluado a 512 y 4096 tokens; maximo nativo no disponible |
| Tipos de cuantizacion | SG-IQ3_S (4,0688 BPW), SG-IQ4_XS (4,5656 BPW), SG-MXFP4 (4,6759 BPW), SG-Q4_K (5,2614 BPW); sidecar PLE Engram en IQ4_NL o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con sidecar PLE Engram GGUF y pesos MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido de 40 capas que integra cuatro mecanismos diferenciados: capas Gated DeltaNet (un modelo de estado recurrente con convolucion `ssm_conv1d`), capas de Qwen Sparse Attention con indexadores QSA, conexiones residuales de tipo Hyper-Connections en 4 flujos y una capa MoE con 256 expertos enrutados y expertos compartidos. Ademas incorpora un modulo PLE Engram en la capa 1, que se distribuye como sidecar separado en las cuantizaciones, y una cabeza MTP (multi-token prediction) nativa en la capa `blk.40` que habilita decodificacion especulativa.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base. Lo que si documenta el autor de las cuantizaciones es el proceso de calibracion: un estudio empirico de sensibilidad por capas y por modulo que identifica un pico de sensibilidad en las capas L20-L29 (2,53x mayor delta KLD a contexto 4096 que las capas L00-L09), una asimetria SwiGLU donde `ffn_down_exps` es mas sensible que `ffn_gate_exps` y este mas que `ffn_up_exps`, y una sensibilidad 4,1x mayor por byte de las Hyper-Connections frente a `lm_head`. A partir de estos hallazgos se fijan normas, routers MoE y convoluciones GDN en F32, claves/valores PLE e indexadores QSA en BF16, y Hyper-Connections, `output.weight` y `ssm_alpha/beta` en Q8_0.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, segun la etiqueta `conversational` del repositorio.
- Procesamiento de contexto largo, con evaluacion especifica a 4096 tokens y soporte de decodificacion especulativa mediante la cabeza MTP.
- Capacidades de codigo y matematicas: no confirmadas en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Despliegue en hardware de gama media: la variante `SG-IQ3_S` ocupa 18,3 GB y permite ejecutar un modelo MoE de 35,9B parametros en una GPU de 24 GB, con una divergencia KL de 0,07393 a contexto 4096 y un Top-1 del 88,83 % frente al BF16.
- Servicio de chat con contexto medio: la variante `SG-Q4_K` (23,6 GB, KLD 0,03791 a 4096, Top-1 92,21 %) es la opcion de mayor fidelidad de la coleccion y encaja en una RTX 4090 de 24 GB o en una A100 de 40 GB para conversaciones de hasta 4K tokens.
- Evaluacion de calidad de cuantizaciones: el repositorio incluye las curvas BPW vs KLD y las lineas base Unsloth medidas de forma identica, lo que lo convierte en material de referencia para investigadores que comparan recetas de cuantizacion.
- Inferencia con `llama.cpp` en CPU+GPU: el uso documentado con `-ot per_layer_token_embd=CPU` permite descargar el sidecar PLE Engram a CPU y liberar VRAM, util para estaciones de trabajo con GPU limitada.
- Decodificacion especulativa en produccion: los pesos MTP de `blk.40` emparejados permiten acelerar la generacion en motores compatibles, reduciendo la latencia por token en servicios de completado.
- Investigacion sobre arquitecturas hibridas: al conservar la estructura Gated DeltaNet, QSA y Hyper-Connections con precisiones diferenciadas, las cuantizaciones sirven para estudiar el impacto de la cuantizacion en cada tipo de capa.
- Reproducibilidad de estudios de sensibilidad: el ledger de GPU-horas (2,10 h en A100-40GB y 14,60 h en L4 24GB) y el repositorio asociado `dymoo/Qwen4-35B-A3B-Sensitivity` permiten replicar el proceso de calibracion.

## Benchmarks y rendimiento

Resultados de las cuantizaciones publicadas, medidos con `llama-perplexity --kl-divergence` sobre `wikitext-2-raw-v1` frente a caches de logits BF16 identicas (base PPL 6,1296 a ctx 512 y 5,9476 a ctx 4096):

| Variante | Tamano | BPW | KLD c512 | KLD c4096 | PPL c4096 | Top-1 c4096 |
|---|---:|---:|---:|---:|---:|---:|
| SG-IQ3_S | 18,272 GB | 4,0688 | 0,09725 | 0,07393 | 6,0289 | 88,83 % |
| SG-IQ4_XS | 20,503 GB | 4,5656 | 0,06233 | 0,04758 | 5,9504 | 91,58 % |
| SG-MXFP4 | 20,998 GB | 4,6759 | 0,09037 | 0,07147 | 6,0058 | 89,22 % |
| SG-Q4_K | 23,627 GB | 5,2614 | 0,04672 | 0,03791 | 5,9892 | 92,21 % |

Lineas base Unsloth Dynamic v3.1 medidas con el mismo procedimiento:

| Referencia | Tamano | BPW | KLD c512 | KLD c4096 | Top-1 c4096 |
|---|---:|---:|---:|---:|---:|
| UD-IQ3_S | 18,289 GB | 4,073 | 0,07449 | 0,05717 | 89,91 % |
| UD-IQ4_XS | 20,516 GB | 4,569 | 0,06331 | 0,04755 | 91,36 % |
| UD-Q4_K_M | 23,664 GB | 5,270 | 0,04416 | 0,03475 | 92,56 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18,3 GB (SG-IQ3_S) y 23,6 GB (SG-Q4_K) solo para los pesos del modelo, mas el sidecar PLE Engram y el contexto KV.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (usada para la conversion inicial y el shootout a ctx 512) y NVIDIA L4 24GB (usada para la calibracion dual-context y el build final).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con las variantes IQ3_S, IQ4_XS, MXFP4 y Q4_K, siempre que se gestione el contexto y el sidecar; en GPUs de 16 GB no hay margen para estas variantes.
- Opciones de despliegue: llama.cpp (procedimiento documentado con `--ple <engram.gguf_file> -ot per_layer_token_embd=CPU`); otros motores no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El ledger indica 16,70 GPU-horas totales de computo para construir y auditar las cuantizaciones, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD c4096 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B SG-IQ4_XS (este repo) | 35,9B | evaluado a 4096 | 0,04758 | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B UD-IQ4_XS (Unsloth) | 35,9B | evaluado a 4096 | 0,04755 | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B SG-Q4_K (este repo) | 35,9B | evaluado a 4096 | 0,03791 | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B UD-Q4_K_M (Unsloth) | 35,9B | evaluado a 4096 | 0,03475 | Apache-2.0 | GGUF en HF |

La comparativa directa con otros modelos de la misma categoria (por ejemplo, alternativas MoE de tamano similar de otras familias) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas son de perplejidad y divergencia KL sobre wikitext-2; no hay evaluaciones de tareas downstream que confirmen el rendimiento en codigo, matematicas o razonamiento.
- La variante SG-IQ3_S presenta peor KLD que la referencia Unsloth UD-IQ3_S equivalente (0,07393 frente a 0,05717 a ctx 4096), por lo que no domina a la competencia en ese punto de la curva.
- La variante SG-Q4_K tambien queda por detras de UD-Q4_K_M en KLD a ambos contextos (0,03791 frente a 0,03475 a 4096).
- La inferencia requiere descargar y pasar el sidecar PLE Engram; omitirlo o usar uno incompatible invalida los resultados medidos.
- El contexto maximo nativo del modelo base no esta documentado en la informacion disponible; las pruebas se limitan a 4096 tokens.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento en produccion.
- La licencia Apache-2.0 aplica a las cuantizaciones y al modelo base, pero el uso comercial debe verificar igualmente los terminos del modelo Qwen4 original.
- El repositorio ocupa 233 GB, lo que exige espacio en disco considerable aunque solo se descargue una variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dymoo/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Estudio de sensibilidad: https://huggingface.co/dymoo/Qwen4-35B-A3B-Sensitivity
- Coleccion del suite: https://huggingface.co/collections/dymoo/qwen4-35b-a3b-open-speculative-and-quantization-suite-6b1320b154a19681daddba0f
