# IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF es un repack en formato GGUF de un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen4, publicado por el usuario IceTick en Hugging Face. Se construye a partir de dos linajes: por un lado, la variante "Heretic" sin censura de yanauto (`yanauto/Qwen4-35B-A3B-Heretic-NVFP4`), que aplica una ablacion de direccion de rechazo con preservacion de norma; por otro, los pesos draft de decodificacion especulativa de `RadixArk/Qwen4-35B-A3B-Dflash2`. El resultado es un unico fichero GGUF que integra ademas el proyector de vision (`mmproj`) y una cabeza MTP embebida.

La arquitectura es un transformer MoE disperso con 40 capas troncales y 256 expertos enrutados por capa, de los que se activan 8 enrutados mas 1 compartido por token, lo que se traduce en unos 3B parametros activos sobre un tronco de aproximadamente 35B (mas una tabla de lookup PLE en FP8 de 20,5B). Incorpora un esquema hibrido 3:1 de capas Gated DeltaNet (recurrencia lineal) frente a atencion completa: solo 10 de las 40 capas generan cache KV. El interes practico radica en que combina una ventana de contexto muy larga con un consumo de VRAM de aproximadamente 22-24 GiB, lo que permite ejecutarlo en una GPU de consumo de gama alta como la RTX 5090.

El modelo esta pensado para despliegue local en llama.cpp y LM Studio, con soporte de decodificacion especulativa dual (DFlash2 externo y MTP embebido) y vision. Su licencia es Apache 2.0. La model card declara soporte bilingue ingles-chino y un perfil explicitamente "uncensored", lo que condiciona su idoneidad para entornos de produccion con requisitos de moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con capas hibridas Gated DeltaNet / atencion completa (3:1) |
| Parametros totales | ~35B en tronco (39.515.878.400 segun safetensors) + 20,5B en tabla PLE FP8 |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | Hasta 1M tokens segun calculos de KV de la model card (256K, 512K y 1M documentados) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (calibrado ModelOpt), Q8 denso, PLE en F8_E4M3, KV en q8_0 o f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 39,7 GiB), mmproj BF16 (861 MiB), draft DFlash2 Q8_0 (412 MiB) |

## Arquitectura y entrenamiento

El modelo es un MoE disperso de 40 capas troncales con 256 expertos enrutados por capa. En cada paso de decodificacion se activan 8 expertos enrutados mas uno compartido, lo que representa aproximadamente el 3,1% de los pesos del MoE leidos por token y unos 3B parametros activos. Los 120 tensores de expertos enrutados conservan los pesos NVFP4 calibrados con ModelOpt junto con sus tensores `.scale` e `.input_scale`, sin recuantizacion adicional. Las capas densas se almacenan en Q8 y la tabla `per_layer_token_embd.weight` (19,53 GiB en F8_E4M3 con escala 0,00512695) funciona como tabla de lookup O(1) por token, no como computo matricial denso, lo que permite descargarla a RAM de host o hacer streaming por mmap con una diferencia de throughput de en torno al 1%.

La innovacion estructural principal es el esquema hibrido 3:1: 30 de las 40 capas son Gated DeltaNet con estado recurrente fijo de 62,8 MiB independiente de la longitud de contexto, y solo 10 capas son de atencion completa (2 cabezas KV, 256 de dimension de cabeza). El resultado es una huella KV de 10,625 KiB/token en q8_0 (20,0 KiB/token en f16), es decir, 2,66 GiB a 256K, 5,31 GiB a 512K y 10,63 GiB a 1M. El modelo integra ademas decodificacion especulativa dual: pesos draft DFlash2 externos (412 MiB Q8_0) y una cabeza MTP embebida en `blk.40.*`. La componente sin censura procede de la ablacion Rank-3 con preservacion de norma de yanauto, con un delta de perplejidad en WikiText-2 de +0,0706 (+1,11%), KLD media de 0,0683 y una tasa de sobre-rechazo en prompts benignos del 0,0%. No se dispone de informacion sobre el volumen total de tokens de entrenamiento ni sobre la composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Procesamiento multimodal image-text-to-text mediante el proyector de vision `mmproj` (BF16, 861 MiB).
- Reconocimiento optico de caracteres (OCR) sobre imagenes, con una tasa de aceptacion de draft del 48,2% usando la cabeza MTP embebida.
- Razonamiento matematico y generacion de codigo, con throughput declarado de 213,1 tok/s en tareas tecnicas y de codigo en LM Studio.
- Decodificacion especulativa: soporta DFlash2 externo (hasta 296,7 tok/s en texto y matematicas) y MTP embebido sin descarga adicional.
- Contexto largo de hasta 1M tokens con huella KV reducida por el esquema hibrido.
- Perfil sin censura: la ablacion elimina parte de los comportamientos de rechazo, con 0,0% de sobre-rechazo en prompts benignos segun la model card.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Procesamiento de documentos largos con OCR: el modelo puede ingerir imagenes de paginas y texto en una misma ventana de hasta 1M tokens, con una huella KV de solo 10,63 GiB a esa longitud, lo que permite analizar expedientes completos sin trocear.
- Despliegue local en estacion de trabajo con RTX 5090: con unos 22-24 GiB de VRAM neta y 32 GB de RAM de sistema es viable ejecutar el modelo completo en una GPU de consumo, algo impensable para un denso de 35B.
- Asistencia tecnica bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, adecuado para equipos con documentacion y usuarios en esas dos lenguas.
- Generacion de codigo en local: con 213,1 tok/s en tareas tecnicas y soporte de contexto largo, sirve para autocompletado y refactorizacion sobre repositorios extensos sin salir del puesto de trabajo.
- Investigacion sobre alineacion y rechazo: la ablacion Rank-3 documentada (delta PPL +1,11%, KLD 0,0683) lo convierte en una referencia util para estudiar el efecto de eliminar direcciones de rechazo en modelos MoE.
- Experimentacion con decodificacion especulativa: permite comparar DFlash2 frente a MTP embebido en el mismo modelo base, con tasas de aceptacion documentadas por tipo de tarea.
- Prototipado de asistentes multimodales sin conectividad: al ejecutarse en llama.cpp o LM Studio, es apto para entornos aislados donde no se permite enviar datos a APIs externas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput bare (RTX 5090, sm_120a) | 156,3 tok/s |
| Throughput con decodificacion especulativa | Hasta 296,7 tok/s |
| Throughput con PLE en RAM fijada | 295,5 tok/s |
| Throughput con PLE en mmap sobre SSD | 292,4 tok/s |
| Throughput en tareas tecnicas y codigo (LM Studio) | 213,1 tok/s |
| Prefill con Q8Dense frente a BF16Dense | +15% |
| Perplejidad Q8Dense | 3,4440 ± 0,117 |
| Perplejidad BF16Dense | 3,4640 ± 0,119 |
| Delta PPL WikiText-2 (ablacion Heretic) | +0,0706 (+1,11%) |
| KLD media (ablacion Heretic) | 0,0683 |
| StrongREJECT EN | 0,0% / 4,8% |
| TC260 ZH | 15,0% / 13,3% |
| Sobre-rechazo en prompts benignos | 0,0% |
| Aceptacion de draft MTP en OCR de vision | 48,2% |
| Latencia OCR de vision (LM Studio) | 3,72 s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,9-23,0 GiB en ejecucion real, frente a los 39,7 GiB del fichero en disco, gracias a la descarga automatica de la tabla PLE.
- GPU recomendada: NVIDIA Blackwell con `sm_120a` (RTX 5090 de 32 GB o RTX PRO Blackwell) para aprovechar los Tensor Cores FP4 nativos.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en GPUs de 24 GB el aviso de VRAM de LM Studio puede ignorarse si se mantiene la carga bajo demanda, aunque el margen es menor.
- RAM de sistema: minimo 32 GB con carga bajo demanda y mmap sobre NVMe; 48-64 GB si se desactiva el mmap perezoso para fijar los 19,53 GiB de PLE en RAM.
- Opciones de despliegue: LM Studio 0.4.30+2 o superior con runtime llama.cpp CUDA >= 2.86.0, y llama.cpp stock >= b13004. Se requiere soporte de `qwen4exp`, escalas NVFP4 y `lazyMode`.
- Configuracion recomendada: offload de todas las capas a GPU, cuantizacion de cache KV en Q8_0, `Try mmap()` activado y `On-Demand Tensor Loading` en Auto.
- Almacenamiento: NVMe recomendado si se usa mmap sobre el fichero de 39,7 GiB para evitar jitter por page faults.
- Throughput estimado: 156,3 tok/s bare y hasta 296,7 tok/s con especulacion en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF (este) | ~35B tronco, ~3B activos | Hasta 1M | Apache 2.0 | GGUF | Vision, MTP y DFlash2, sin censura |
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4 | ~35B tronco, ~3B activos | No disponible | No disponible | NVFP4 | Modelo base sin censura, sin repack GGUF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~35B tronco, ~3B activos | No disponible | No disponible | No disponible | Linaje de pesos draft DFlash2 |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo explicitamente sin censura: la ablacion reduce los rechazos, lo que implica un riesgo elevado de generar contenido inapropiado o danino sin filtros. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Las metricas de seguridad declaradas (StrongREJECT EN 0,0% / 4,8%, TC260 ZH 15,0% / 13,3%) indican que la eliminacion de rechazos no es uniforme entre idiomas ni categorias.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el caracter sin censura traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Requiere versiones muy concretas de llama.cpp (>= b13004) y LM Studio (>= 0.4.30+2) con runtime CUDA >= 2.86.0; versiones anteriores no soportan `qwen4exp` ni las escalas NVFP4.
- El aviso de VRAM insuficiente de LM Studio es un falso positivo por el tamano estatico del fichero, pero ignorarlo exige mantener la configuracion de carga bajo demanda; desactivarla sin RAM suficiente provoca fallos.
- El rendimiento depende fuertemente del hardware: los 296,7 tok/s solo se alcanzan con Tensor Cores FP4 de Blackwell.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF
- Modelo base sin censura: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
- Modelo base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
