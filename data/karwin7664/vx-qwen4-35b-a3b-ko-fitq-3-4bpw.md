# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw es una cuantizacion GGUF nativa en formato FITQ-128 (3,4 bits por peso) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 y orientada a ejecucion en GPU NVIDIA Volta (V100/Titan V) mediante el motor VoltaXceed, integrado en el ecosistema CUDAXceed. Resuelve el problema de desplegar un modelo MoE de gran tamano en hardware sin Tensor Cores de tipo BF16/FP8, combinando cuantizacion de baja precision con un shard PLE residente en RAM compartida (11,52 GB en IQ4_NL) y un nucleo en GPU de 17,16 GB.

El modelo base tiene 40 capas con arquitectura MoE de 256 expertos enrutados, 8 activos mas 1 compartido, dimension oculta H=2048 y d.ff=512; los metadatos del Hub indican 56.376.690.560 parametros totales y un tamano de repositorio de 28,7 GB. La adaptacion incluye una LoRA coreana (KO-LoRA, m=0,15) integrada en las proyecciones densas Q8_0 que reduce la fuga de tokens extranjeros no controlada en 87,7 veces, y un drafter MTP oficial (blk.40) para decodificacion especulativa sin GPU adicional.

Es relevante porque demuestra un flujo de cuantizacion sin calibracion (zero-imatrix) aplicable a modelos MoE con decodificacion especulativa integrada, y porque amplia el parque de GPUs utilizables (Volta) para inferencia de modelos de decenas de miles de millones de parametros con licencia Apache 2.0 y soporte multilingue para coreano, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base qwen4exp: 40 capas, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff=512) con capa MTP integrada para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (numero absoluto de parametros activos no disponible) |
| Longitud de contexto | No disponible (el drafter incluye vocabulario draft de 64K preservando Hangul, sin indicar ventana de contexto) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T3 en gate/up, FITQ_T3P5 en down), Q8_0 en proyecciones densas, IQ4_NL en shard PLE, BF16 en routers; 3,4 bpw efectivos |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante FITQ-128 con tablas trellis); verificado por fitq-Volta |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 40 capas, dimension oculta de 2048 y 256 expertos enrutados de los cuales se activan 8 mas un experto compartido por token, con dimension de feed-forward de 512. Esta cuantizacion concreta no reentrena el modelo: parte de los pesos de Qwen/Qwen4-35B-A3B y aplica una receta FITQ-128 sin calibracion (zero-imatrix), con tablas trellis FITQ_T3 para gate y up, FITQ_T3P5 para down, proyecciones densas en Q8_0, routers en BF16 y un shard PLE en IQ4_NL que reside en RAM compartida del sistema (11,52 GB) junto a 17,16 GB en GPU.

Sobre las proyecciones densas Q8_0 se integra una LoRA coreana con multiplicador m=0,15 que, segun el autor, reduce la probabilidad de fuga de tokens extranjeros no controlada de 1,9206 % a 0,0219 % (factor 87,7x). La cuantizacion incrusta la capa MTP oficial blk.40 del modelo base (actualizacion oficial del 7 de diciembre, commit e45bb95) con proyecciones densas Q8_0 y expertos IQ4_NL, junto a un vocabulario draft de 64K que preserva Hangul. Para decodificacion especulativa puede acoplarse opcionalmente un drafter auxiliar externo (Qwen4-35B-A3B-KO-DMTP-v3, 770 MiB) con taps attn_mix en las capas L20/24/28/32/36. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue en coreano, ingles y chino.
- Razonamiento y generacion de codigo como modelo base de tipo generacion de texto (rendimiento especifico no documentado en la informacion disponible).
- Decodificacion especulativa nativa mediante la capa MTP oficial incrustada (blk.40) y, opcionalmente, mediante el drafter auxiliar DMTP-v3.
- Ejecucion en GPU NVIDIA de arquitecturas amplias: sm_61 a sm_121a segun el ecosistema CUDAXceed, con soporte nativo en Volta (sm_70), Ampere, Turing, Hopper, Ada y Blackwell.
- Proteccion frente a deriva de idioma: la LoRA coreana y la opcion `--lang-guard auto` de VoltaXceed evitan fugas CJK no deseadas (0/15 en el banco komix15) manteniendo prompts en chino, japones y respuestas estructuradas JSON/GBNF sin alteracion.
- Compatibilidad con peticiones estructuradas JSON y gramaticas GBNF.
- Etiquetado como `endpoints_compatible` en el Hub, lo que indica compatibilidad con el formato de endpoints de inferencia.
- No se documentan capacidades de vision, audio, tool calling explicito ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano sobre GPU V100: el modelo permite atender conversaciones multi-turno en coreano con un bloque GPU de 17,16 GB mas 11,52 GB en RAM del sistema, reduciendo el coste frente a requerir A100 o H100.
- Traduccion y redaccion entre coreano, ingles y chino: la LoRA coreana dedicada y la verificacion en el banco komix15 lo hacen adecuado para pipelines de traduccion donde la fuga de tokens del alfabeto equivocado degrada la calidad.
- Generacion de JSON estricto para integracion con APIs mediante GBNF: el modelo sirve solicitudes estructuradas sin que el filtro de idioma altere el resultado, util para salida de parsers en servicios backend.
- Generacion de codigo asistida en equipos que ya disponen de GPUs Volta: con VoltaXceed como motor, y el drafter MTP habilitado, se puede montar un endpoint de autocompletado o chat de codigo sobre hardware legacy sin adquirir GPUs Ampere o superiores.
- Servicio backend con decodificacion especulativa: la capa MTP incrustada y el drafter auxiliar DMTP-v3 (770 MiB) permiten aumentar el throughput de generacion a coste de memoria bajo, adecuado para entornos con presupuesto de GPU limitado.
- Despliegue cloud con un clic: el autor publica plantillas de despliegue en Vast.ai y RunPod con compuerta de hardware, lo que facilita pruebas de extremo a extremo sin aprovisionamiento manual.
- Evaluacion y benchmarking de cuantizaciones FITQ-128: el repositorio incluye el verificador del formato FITQ y el cuantizador fitq-Volta, util para investigadores que quieran reproducir o comparar la receta de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta cifras internas de cuantizacion: SQNR de 15,88 / 19,19 dB en routers, probabilidad de fuga de tokens extranjeros de 1,9206 % a 0,0219 % gracias a la LoRA coreana, y 0/15 fugas CJK en el banco komix15 con `--lang-guard auto`. No hay datos de MMLU, HumanEval, GSM8K ni de velocidad (tokens/s) en la informacion proporcionada.

## Requisitos de hardware

- Huella en GPU: 17,16 GB en GPU NVIDIA Volta (V100/Titan V) como destino principal, segun el autor.
- RAM del sistema: 11,52 GB adicionales para el shard PLE en IQ4_NL residente en RAM compartida.
- GPU recomendadas: V100/Titan V (sm_70, objetivo principal de esta cuantizacion); tambien compatibles A100 y RTX 30 (AmpereXceed), T4 y Quadro RTX (TuringXceed), H100/H200/GH200 (HopperXceed), RTX 40/L40S (AdaXceed) y B200/B300/RTX 50 (BlackwellXceed).
- Consumer GPU: cabe en V100 (32/16 GB segun variante) con los 17,16 GB de GPU core; el shard PLE de 11,52 GB en RAM eleva el requisito total a unos 28,7 GB combinados. No hay datos de ejecucion en RTX 4090 o RTX 3090 con esta receta concreta.
- Opciones de despliegue: VoltaXceed o cualquier fork compatible del ecosistema CUDAXceed; los tags incluyen GGUF y `endpoints_compatible`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de capa MTP oficial y drafter auxiliar DMTP-v3 esta pensado para mejorar la busqueda especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destination GPU / motor |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw | 56,38 B totales (MoE) | No disponible | FITQ-128 a 3,4 bpw + Q8_0 + IQ4_NL | Apache 2.0 | Volta (V100) via VoltaXceed; resto via CUDAXceed |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B totales (MoE) | No disponible | BF16 / FP16 originales | Apache 2.0 | GPUs de mayor capacidad; no confirmado en Volta |
| Qwen4-35B-A3B-KO-DMTP-v3 (drafter auxiliar del mismo autor) | No disponible | No disponible | No disponible (770 MiB) | No disponible | Complemento de este modelo |
| Otros GGUF cuantizados de Qwen4-35B-A3B | ~35 B (denominacion) | No disponible | GGUF genericos (Q4/Q5) | Apache 2.0 | Mayoritariamente llama.cpp/Ollama; sin MTP incrustado documentado |

No se han encontrado en la informacion proporcionada cifras comparativas de rendimiento entre estas alternativas. La comparativa dispone solo de datos estructurales.

## Limitaciones y advertencias

- No se publican benchmarks estandar sobre el modelo cuantizado ni sobre el base en el material proporcionado, por lo que no se puede garantizar su calidad en tareas de razonamiento, codigo o matematicas.
- La cuantizacion a 3,4 bpw y la presencia de shard PLE en RAM compartida introducen una degradacion potencial frente al modelo original en BF16; el autor cuantifica SQNR de routers pero no la perdida end-to-end.
- La LoRA coreana esta orientada a reducir fugas de tokens extranjeros en contextos coreanos; su efecto sobre otros idiomas o dominios no esta documentado y podria sesgar hacia el coreano en prompts mixtos.
- Requiere hardware y software especificos: sin VoltaXceed/CUDAXceed (o un fork compatible) el modelo no es directamente consumible en motores GGUF habituales como llama.cpp u Ollama, segun los tags y la documentacion proporcionada.
- Las plantillas de despliegue (Vast.ai, RunPod) y los enlaces de patrocinio de la model card implican dependencia de servicios de terceros y de sus condiciones, que no se detallan.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Qwen/Qwen4-35B-A3B) y los terminos del ecosistema CUDAXceed; no se detallan restricciones adicionales en la informacion disponible.
- El contexto efectivo no se especifica: el drafter MTP cita un vocabulario draft de 64K, pero no una ventana de atencion.
- Autor individual (perfil karwin7664) con 0 likes y 3.522 descargas en el momento de la consulta: soporte de comunidad limitado y sin auditoria externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter auxiliar: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- RunPod (enlace de referencia): https://runpod.io?ref=f5b5tjov
