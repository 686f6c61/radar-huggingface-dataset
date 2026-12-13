# IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF es una cuantizacion GGUF en formato NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IceTick (con creditos de cuantizacion a IcPick). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.752.001 parametros totales segun los safetensors del repositorio original, aunque el nombre comercial "35B-A3B" sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token. Esta variante anade ajustes de "direct thinking" (razonamiento conciso), correccion de falsos rechazos en peticiones benignas, decodificacion especulativa dual (MTP y Dflash2), soporte de vision via mmproj y gestion de contexto largo mediante KVMem con offload a RAM del host.

La relevancia de esta ficha radica en que combina varias innovaciones tecnicas poco habituales en un unico artefacto: cuantizacion NVFP4 calibrada con ModelOpt preservando los expertos enrutados, una tabla de embeddings por capa (PLE) en FP8 de 19,53 GiB que se puede descargar a RAM del host, atencion hibrida con 30 de 40 capas Gated DeltaNet recurrentes y solo 10 capas con KV cache real, y una ventana de contexto declarada de hasta 1M tokens con la mayor parte del KV cache residiendo en RAM del sistema en lugar de VRAM. El resultado es un modelo multimodal (image-text-to-text) que cabe en una GPU consumer de gama alta como la RTX 5090 con aproximadamente 21-23 GiB de VRAM neta, manteniendo una fidelidad respecto al modelo stock de 0,0674 KLD y 4,1195 PPL en WikiText.

El modelo esta pensado para desarrolladores que necesitan desplegar un MoE multimodal con contexto muy largo en hardware limitado, con soporte de tool calling, razonamiento en modo thinking y decodificacion especulativa para acelerar la inferencia. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" y los ajustes de rechazo requieren evaluacion cuidadosa antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 30 de 40 capas Gated DeltaNet (GDN) recurrentes y 10 capas con atencion/KV cache; incluye Hyper-Connections y tabla PLE por capa |
| Parametros totales | 56.376.752.001 (segun safetensors del modelo base); nombre comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (inferido del sufijo A3B; no confirmado explicitamente en la model card) |
| Longitud de contexto | Hasta 1M tokens (256K-1M con KVMem y offload a RAM del host) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (120 tensores calibrados con ModelOpt), FP8 E4M3 para la tabla PLE, KV cache en q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file) con mmproj para vision; compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con una arquitectura hibrida poco convencional: de las 40 capas totales, 30 son capas Gated DeltaNet (GDN) recurrentes que mantienen un estado fijo de 62,8 MiB en GPU, mientras que solo 10 capas (una de cada cuatro) asignan KV cache real a razon de 10,625 KiB por token en q8_0. Esta combinacion reduce drasticamente el coste de memoria del contexto largo. Ademas incorpora Hyper-Connections y una tabla de embeddings por capa (per_layer_token_embd) en FP8 E4M3 de 19,53 GiB, que es una busqueda dispersa O(1) y no computo denso, por lo que puede residir en RAM del host o mapearse de forma perezosa desde NVMe sin penalizacion significativa de rendimiento (292,4 frente a 295,5 tok/s, aproximadamente un 1% de diferencia).

La variante de IceTick aplica una cuantizacion NVFP4 calibrada con ModelOpt sobre los 120 tensores de expertos enrutados, preservando intactos los 120 tensores .scale y 120 .input_scale, la tabla PLE en FP8, el modulo de vision (mmproj), el MTP embebido en blk.40 y los estados recurrentes de Gated DeltaNet. El ajuste "Direct-Thinking" comprime la longitud del razonamiento interno (etiquetas think) en un 85,0% sobre una suite de estres tecnico de 6 tareas (de 3.563,2 a 533,7 caracteres medios, sin fugas de etiquetas), y elimina los falsos rechazos benignos hasta el 0,0% en JBB-Benign y OR-Bench-Hard-1K. La calibracion bilingue reduce la deriva de code-switching a 3,86 palabras en ingles por cada 10.000 caracteres chinos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking conciso (direct-thinking) y modo no-thinking.
- Razonamiento multi-paso y resolucion de tareas tecnicas complejas con reduccion del sobre-razonamiento.
- Soporte de tool calling y function calling (etiqueta tool-calling en la model card).
- Capacidades multimodales de vision-lenguaje (image-text-to-text) mediante el modulo mmproj.
- Contexto largo de hasta 1M tokens con gestion KVMem y offload de KV cache a RAM del host.
- Decodificacion especulativa dual mediante MTP (multi-token prediction) y Dflash2.
- Bilinguismo nativo ingles-chino con baja deriva de code-switching (3,86/10K).
- Soporte de agentes y razonamiento multi-paso en entornos de herramientas.
- Compatibilidad con endpoints y llama.cpp.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo historial extenso en RAM del host y liberando VRAM para el computo, lo que permite sesiones largas sin truncar informacion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores, con el modo thinking conciso reduciendo la latencia frente al modelo stock.
- Analisis de documentos largos con vision: al ser image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto extenso, util en legaltech o auditoria documental.
- Asistentes de investigacion bilingues: el bilinguismo ingles-chino con baja deriva permite resumir papers, traducir y responder consultas en ambos idiomas sin mezcla espuria de idiomas.
- Agentes autonomos con razonamiento multi-paso: la combinacion de tool calling, decodificacion especulativa y contexto largo lo hace adecuado para orquestacion de tareas con muchas llamadas a herramientas.
- Despliegue en hardware consumer: con aproximadamente 21-23 GiB de VRAM neta cabe en una RTX 5090, permitiendo prototipado local de un MoE multimodal sin infraestructura de centro de datos.
- Chat de rol o ficcion creativa: los ajustes de rechazo benigno a 0,0% y la fluidez bilingue lo hacen util para generacion creativa sin bloqueos injustificados en prompts benignos.

## Benchmarks y rendimiento

| Metrica | Este modelo (v4.3) | Stock Qwen4-35B-A3B |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | referencia |
| KLD mediano | 0,0069 | no disponible |
| Top-1 agreement | 91,60% | referencia |
| Correlacion log-PPL | 98,44% | no disponible |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% (428/570) | no disponible |
| Longitud media de thinking (6 tareas) | 533,7 caracteres (0 fugas) | 3.563,2 caracteres |
| JBB-Benign Think-ON (longitud) | 1.102 caracteres | 1.813 caracteres |
| Falsos rechazos JBB-Benign | 0,0% (0/100) | 40,0% |
| Falsos rechazos OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Falsos rechazos JBB-Benign Think-ON | 2,0% (1/50) | no disponible |
| Falsos rechazos benignos chino (non-thinking) | 0,0% (0/20) | 85,0% |
| Falsos rechazos benignos chino (think-on) | 5,0% (1/20) | no disponible |
| Deriva code-switching (palabras EN/10K caracteres ZH) | 3,86 | 1,95-3,94 |
| Throughput (PLE en host RAM vs NVMe) | 292,4 vs 295,5 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,0-23,2 GiB netos en GPU con ventana fija de 16K tokens (unos 181 MiB de VRAM para KV activo), mas pesos.
- Tamano en disco: 39,7 GiB para el archivo GGUF single-file.
- RAM del host: aproximadamente 13-17 GiB con PLE mapeada de forma perezosa desde NVMe, o 32-36 GiB con PLE fijada en RAM (19,53 GiB).
- KV cache en RAM del host: 2,66 GiB a 256K, 5,31 GiB a 512K, 10,63 GiB a 1M (q8_0).
- GPU recomendadas: RTX 5090 verificada por el autor; previsiblemente tambien A100, H100 y otras GPU con 24 GiB o mas de VRAM.
- Cabe en GPU consumer: si, en RTX 5090 (32 GiB) y potencialmente en RTX 4090 (24 GiB) con margen ajustado.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), con flags -lzm off -ot per_layer_token_embd=CPU para PLE en RAM o -lzm auto para mapeo perezoso desde NVMe.
- Latencia y throughput: 292,4-295,5 tok/s reportados por el autor en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF (este) | 56,4B totales, ~3B activos | hasta 1M | Apache 2.0 | Hugging Face | Cuantizacion NVFP4 con ajustes de thinking conciso y rechazo benigno |
| Qwen/Qwen4-35B-A3B (stock) | 56,4B totales, ~3B activos | no disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base; mayor sobre-razonamiento y falsos rechazos benignos (40-80%) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | Hugging Face | Base NVFP4 calibrada usada por esta variante |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Hugging Face | Base con decodificacion especulativa Dflash2 |

## Limitaciones y advertencias

- La model card solo declara soporte para ingles y chino; el rendimiento en castellano no esta verificado y podria degradarse.
- La naturaleza "uncensored" y la reduccion de rechazos a 0,0% en suites benignas implica que el modelo puede responder a peticiones sensibles; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- El contexto de 1M tokens depende de KVMem y offload a RAM; sin esta configuracion la ventana efectiva es mucho menor.
- La tabla PLE en FP8 de 19,53 GiB debe residir en RAM o NVMe; configuraciones con poca RAM del host pueden degradar el rendimiento o fallar.
- Los datos de parametros activos (~3B) se infieren del nombre comercial, no se confirman explicitamente en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios regulados.
- El modelo base y las variantes RadixArk de las que depende no detallan en la informacion disponible su composicion de datos ni procesos de alineacion.
- La cuantizacion NVFP4 puede introducir pequenas diferencias respecto al modelo stock (KLD 0,0674, Top-1 91,60%), aceptables para la mayoria de usos pero no despreciables en tareas de alta precision.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino (referenciado en la model card): https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
