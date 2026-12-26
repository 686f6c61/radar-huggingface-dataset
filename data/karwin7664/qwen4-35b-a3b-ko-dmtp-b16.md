# karwin7664/Qwen4-35B-A3B-KO-DMTP-B16

## Resumen

Qwen4-35B-A3B-KO-DMTP-B16 es un drafter de decodificacion especulativa (speculative decoding) destilado por karwin7664 para el modelo base Qwen/Qwen4-35B-A3B (familia qwen4exp, probabilidad de mezcla de expertos de 35B con ~3B activos). No es un modelo generalista autonomo, sino un componente auxiliar disenado para acelerar la inferencia del modelo objetivo sin perdida de calidad. Implementa una variante propia de Diffusion-MTP (DMTP) en flujo paralelo con block_size = 16, condicionada por la propuesta T1 nativa del MTP del modelo objetivo.

El modelo se distribuye como un checkpoint safetensors de ~807 MB (0.8 GB en el Hub) con 84 tensores en BF16: 5 capas, dimension oculta H = 2048, intermedio 6144, 16 cabezas de atencion y 2 cabezas KV, consumiendo estados ocultos de las capas [19, 23, 27, 31, 35] del modelo objetivo. Incluye un prefijador `mtp_prefix_conditioner` y vocabularios bundleados para coreano (64K) e ingles (128K).

Su relevancia radica en que mejora el rendimiento frente al drafter DMTP-v4 (B = 8) y a DFlash2 en escenarios de decodificacion estocastica (T = 0.7), con incrementos reportados de +16-35% de throughput en prosa y codigo sobre 2x A100-SXM4-80GB, alcanzando 370,8 tok/s en prosa inglesa y 698,3 tok/s en codigo ingles. Es un componente experimental ligado al entorno CUDAXceed/AmpereXceed (v0.3.0+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado de 5 capas con DMTP (Diffusion-MTP), condicionado por T1 del MTP nativo |
| Parametros totales | 403.551.488 (metadatos del Hub; el drafter mide 807 MB en BF16) |
| Parametros activos | No disponible (el drafter es denso; el modelo objetivo Qwen4-35B-A3B es MoE) |
| Longitud de contexto | No disponible explicitamente; hereda del modelo objetivo (block_size = 16 para generacion especulativa) |
| Tipos de cuantizacion | BF16 (84 tensores); el objetivo Qwen4-35B-A3B-KO-FITQ se distribuye a 4,2 bpw en GGUF |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye vocabularios `qwen4_enko_vocab128k_ids.txt` y `qwen4_ko_vocab64k_ids.txt` y cabeza MTP `@embedded`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa paralela de tipo DMTP. Se construye con 5 capas transformer con 16 cabezas de atencion y 2 cabezas KV (atencion GQA), dimension oculta H = 2048 e intermedio 6144, que consumen los estados ocultos de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B. Incluye un modulo `mtp_prefix_conditioner` que incorpora la propuesta T1 y el estado oculto post-norm (`h_MTP`) del MTP nativo del modelo base para condicionar la generacion paralela de los tokens T2 a T15.

El bloque de decodificacion especulativa es de 16 posiciones, codificadas como `A`, `T1` y 14 posiciones MASK, lo que hace que, por cada paso del modelo objetivo, el drafter proponga 15 continuaciones y verifique contra una unica pasada del modelo base. Fue destilado sobre Qwen4-35B-A3B y sobre la iteracion previa `Qwen4-35B-A3B-KO-DMTP-v4` (B = 8). No se han publicado detalles sobre el dataset de destilacion, numero de tokens, composicion ni si hubo RLHF o DPO. El entrenamiento y la inferencia estan acoplados al ecosistema CUDAXceed/AmpereXceed (v0.3.0+), con soporte explicito en Linux y Windows para GPUs NVIDIA Ampere (A100, CMP 170HX, RTX 30) y forks para Volta, Turing, Ada y Blackwell.

## Capacidades

- Generacion especulativa de continuaciones paralelas (15 tokens propuestos por paso) para el modelo objetivo Qwen4-35B-A3B.
- Decodificacion sin perdida (lossless) con verificacion en el modelo objetivo: la calidad final la determina Qwen4-35B-A3B.
- Optimizacion de muestreo estocastico a temperatura T = 0.7, con mejor aceptacion en prosa que DFlash2 standalone.
- Soporte bilingue coreano-ingles mediante vocabularios bundleados (128K en/ko y 64K ko).
- Integracion con el hub CUDAXceed y forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).
- Reaprovecha la cabeza MTP nativa del modelo objetivo mediante el mecanismo `@embedded`.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso por si solo: esas capacidades provienen del modelo base objetivo.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: el drafter se sirve junto al modelo objetivo mediante `vx serve` y `VX_DFLASH2_MODEL=./models/qwen4-dmtp-b16`, reduciendo el coste por token gracias a la propuesta de 15 tokens por paso.
- Despliegue de chat bilingue coreano-ingles de baja latencia en GPUs Ampere: al bundlear los vocabularios 128K/64K y la cabeza MTP, el drafter funciona sin cambios de infraestructura sobre 2x A100-SXM4-80GB con 370,8 tok/s en prosa.
- Generacion de codigo asistida en pipelines de desarrollo: con 698,3 tok/s en codigo ingles a T = 0.7, el sistema es adecuado para tareas interactivas en IDE y completado de codigo siempre que el modelo objetivo Qwen4-35B-A3B proporcione la base de codigo.
- Evaluacion de decodificacion especulativa: el drafter sirve como referencia para comparar B = 8 (DMTP-v4) frente a B = 16 en terminos de E[tau] (longitud media de aceptacion) y throughput.
- Prototipado de sistemas de generacion sobre GPUs Volta/Turing/Ada/Blackwell: los forks de CUDAXceed permiten usar el mismo drafter en hardware no-Ampere (V100, T4, RTX 40, B200) si se compila el fork correspondiente.
- Benchmarking interno de aceptacion: util para medir tasas de aceptacion en idiomas ko/en y decidir el block_size optimo segun la carga de trabajo (prosa frente a codigo).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes, obtenidos sobre 2x A100-SXM4-80GB:

| Metrica | Valor | Notas |
|---|---|---|
| Throughput en prosa inglesa (T = 0.7) | 370,8 tok/s | +16-35% sobre DFlash2 standalone |
| Throughput en codigo ingles (T = 0.7) | 698,3 tok/s | +16-35% sobre DFlash2 standalone |
| Longitud media de aceptacion E[tau] en prosa | 4,02 | Con block_size = 16 |
| Mejora relativa frente a DFlash2 | +16% a +35% | En muestreo estocastico T = 0.7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) del drafter, lo cual es coherente con su funcion: la calidad la determina el modelo objetivo verificado Qwen4-35B-A3B. Tampoco hay datos sobre BLEU/ROUGE ni comparativas con drafters de otras familias.

## Requisitos de hardware

- VRAM del drafter: ~0,9 GB en BF16 (807 MB de pesos + overhead de contexto). El grueso de la VRAM corresponde al modelo objetivo Qwen4-35B-A3B; con la variante FITQ 4,2 bpw el conjunto de pesos puede situarse en torno a 18 GB, aunque el coste total (KV cache, activaciones) depende de la longitud de contexto y del modo de ejecucion.
- GPU recomendadas: 2x A100-SXM4-80GB para las cifras publicadas de 698,3 tok/s en codigo y 370,8 tok/s en prosa. El drafter en si cabe en cualquier GPU Ampere (A100, CMP 170HX, RTX 30).
- GPU de consumo: si cabe en RTX 3090/4090, pero el modelo objetivo de 35B requiere cuantizacion agresiva (4,2 bpw) o descarga de capas a RAM/SSD para caber en VRAM.
- Forks por arquitectura: VoltaXceed (V100/Titan V, sm_70), TuringXceed (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), AmpereXceed (sm_80/86), AdaXceed (RTX 40, L40S, RTX 6000 Ada, sm_89), BlackwellXceed (B200, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/120a/121a).
- Motores de despliegue: CUDAXceed v0.3.0+ y sus forks; comandos `vx pull` y `vx serve` con `VX_DFLASH2_MODEL` y `--lang-guard auto`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se dispone de las cifras de la model card (ver seccion de benchmarks). Existe un enlace a Discussions & Benchmarks en el repositorio CUDAXceed, aunque no se publican tablas adicionales en la model card.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-B16 (este) | Drafter especulativo | 403,6M (drafter) | No disponible | Apache 2.0 | 370,8 tok/s prosa; 698,3 tok/s codigo; E[tau] = 4,02 (2x A100) |
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter especulativo | No disponible | No disponible | Apache 2.0 | B = 8, predecesor; el B = 16 lo sustituye |
| DFlash2 standalone | Drafter especulativo | No disponible | No disponible | No disponible | Referencia de la comparacion; el DMTP-B16 es +16-35% mas rapido a T = 0.7 |
| Qwen4-35B-A3B | Modelo objetivo MoE | 35B totales / ~3B activos | No disponible | Apache 2.0 (segun base_model) | Es el modelo base, no un drafter |

## Limitaciones y advertencias

- El modelo no es un LM autonomo: requiere Qwen4-35B-A3B como modelo objetivo para la verificacion final. No debe usarse como generador independiente.
- Dependencia fuerte del ecosistema CUDAXceed/AmpereXceed v0.3.0+: no hay pipelines publicados para vLLM, llama.cpp, Ollama ni TGI.
- Idiomas limitados a coreano e ingles; el "language guard" debe habilitarse (`--lang-guard auto`) para evitar deriva en otros idiomas.
- No hay informacion publicada sobre sesgos del drafter, datos de entrenamiento o regimen de evaluacion. Al heredar la distribucion del modelo objetivo, los sesgos de Qwen4-35B-A3B se trasladan.
- Riesgo de rechazo de propuestas en muestreo estocastico: aunque la decodificacion es sin perdida en calidad, la tasa de aceptacion cae con temperaturas altas; la mejora de +16-35% solo esta medida a T = 0.7.
- El block_size = 16 impone un limite de 15 tokens propuestos por paso; workloads altamente deterministicas (T = 0) no se benefician de las mismas cifras que las publicadas para T = 0.7.
- Compatibilidad de GPU limitada por el fork: sin recompilacion no funciona en arquitecturas fuera de sm_70..sm_121a; los drivers de datos de la model card indican sm_61..sm_121a solo para el hub CUDAXceed, no para el fork AmpereXceed concreto.
- Repositorio con baja adopcion (130 descargas, 0 likes a la fecha de creacion), lo que reduce la confianza en la reproducibilidad de las cifras frente a otros drafter con mayor comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-B16
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- AmpereXceed (fork Ampere, v0.3.0+): https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (fork Turing): https://github.com/wjsghk7664/TuringXceed
- AdaXceed (fork Ada): https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed (fork Blackwell): https://github.com/wjsghk7664/BlackwellXceed
- Cuenta X del autor: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Predecesor DMTP-v4: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
