# IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF es una cuantizacion GGUF en un unico archivo del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. Esta version la publica el usuario IcPick y aplica dos modificaciones sobre los pesos originales: una "abliteracion" dirigida que reduce los rechazos ante peticiones benignas y una correccion del modo de razonamiento para eliminar el exceso de auto-verificacion. El resultado es un modelo sin censura laxa, con pensamiento conciso y capacidades multimodales de imagen-texto.

El modelo base emplea una arquitectura hibrida con 40 capas, de las cuales 30 son capas recurrentes Gated DeltaNet y 10 son capas de atencion con cache KV. Incorpora expertos enrutados cuantizados en NVFP4 calibrado, una tabla de embeddings por capa (PLE) en FP8, vision mediante proyector mmproj y decodificacion especulativa con MTP embebido y DFlash2 externo. El contexto nominal alcanza 1M de tokens, gestionado mediante offload de la cache KV a RAM del host.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion y modificacion de pesos sobre un MoE grande con preservacion casi exacta de la fidelidad respecto al modelo original (KLD de 0,0745 y perplejidad de 4,1337 frente a 4,1384 del stock), ademas de un despliegue viable en una unica GPU consumer de gama alta como la RTX 5090 gracias al offload selectivo de la tabla PLE. Es un caso practico de ingenieria de cuantizacion para modelos MoE multimodales de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 30 capas Gated DeltaNet (recurrentes) y 10 capas de atencion con cache KV; 40 capas totales; expertos enrutados en NVFP4 calibrado; PLE en FP8_E4M3; vision con mmproj; MTP embebido en blk.40 |
| Parametros totales | 395.158.784 (dato de safetensors); el nombre comercial indica 35B-A3B (35B totales, 3B activos) |
| Parametros activos | ~3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens con KVMem (256K, 512K y 1M verificados) |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (120 tensores con pesos, .scale e .input_scale calibrados); FP8_E4M3 para PLE; Q8_0 para KV cache y DFlash2; BF16 para mmproj |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico, 39,7 GiB en disco) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE hibrido que combina capas de estado recurrente Gated DeltaNet con capas de atencion clasica. De las 40 capas, 30 son GDN con un estado GPU fijo de 62,8 MiB por capa, y solo 10 asignan cache KV (10,625 KiB por token en q8_0). Los expertos enrutados (120 tensores) conservan la cuantizacion NVFP4 calibrada de ModelOpt sin recuantizar, incluyendo los tensores .scale y .input_scale. La tabla per_layer_token_embd (19,53 GiB en F8_E4M3) es una busqueda dispersa O(1) que puede residir en RAM del host o mapearse desde NVMe sin penalizacion apreciable de throughput (292,4 frente a 295,5 tok/s).

Las modificaciones aplicadas por IcPick son dos. La primera es una abliteracion dirigida sobre los pesos del modelo stock RadixArk/Qwen4-35B-A3B-NVFP4, sin LoRA, que reduce rechazos benignos a 0,0% en JBB-Benign, OR-Bench-Hard-1K y DECCP, y rebaja el rechazo residual en JBB-Behaviors Harmful de 96,0% a 1,0% en modo no-thinking y de 80,0% a 18,0% en thinking. La segunda es una correccion del modo de razonamiento que reduce la longitud de pensamiento un 92,4% (de 3.916 a 299,3 caracteres) en una bateria de 10 tareas tecnicas, eliminando los bloqueos por max_tokens. Se conservan intactos el proyector de vision mmproj, el MTP embebido, las Hyper-Connections y los estados recurrentes Gated DeltaNet. La fidelidad medida frente al stock es de KLD 0,0745 y perplejidad 4,1337 (stock 4,1384), con una concordancia top-1 del 91,34%.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento conciso (etiquetas think) que evita el exceso de auto-verificacion.
- Razonamiento matematico multi-paso preservado tras la correccion del modo thinking.
- Capacidades multimodales de vision-lenguaje: pipeline image-text-to-text con OCR literal verificado (0,62 s) y salida JSON (0,49 s).
- Tool calling y function calling, con pruebas de Tool/Anti-Noise aprobadas al 100% (8/8).
- Soporte de agentes y razonamiento multi-paso, verificado en una bateria agentica de 22 tareas con 22/22 aprobadas y 335,0 caracteres de pensamiento.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa dual: MTP embebido (blk.40) con 48,2% de aceptacion en OCR de vision, y DFlash2 externo (412 MiB en Q8_0).
- Contexto largo de hasta 1M tokens mediante KVMem con offload de KV a RAM del host.
- Modelo abliterado: rechazos benignos reducidos a 0,0% en las suites evaluadas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite conservar historiales extensos y documentacion de soporte en una sola ventana sin truncamientos.
- Procesamiento de documentos con OCR y extraccion estructurada: la vision integrada permite transcribir texto de imagenes en 0,62 s y generar JSON estructurado en 0,49 s, adecuado para pipelines de digitalizacion de facturas o formularios.
- Generacion de codigo en produccion: el soporte de tool calling y su integracion en llama.cpp permiten conectarlo a pipelines de CI/CD para revision de parches, generacion de tests o consultas a herramientas externas.
- Agentes autonomos de multiple paso: la bateria agentica de 22 tareas aprobadas al 100% y el pensamiento conciso lo hacen apto para flujos donde el coste por tokens de razonamiento importa.
- Analisis de repositorios o bases de codigo extensas: con contexto de 256K a 1M tokens y KV en RAM del host, puede ingerir arboles de proyecto completos sin recortar.
- Asistente tecnico sin restricciones de contenido: la abliteracion reduce falsos rechazos en consultas benignas de seguridad, red teaming o investigacion, manteniendo el rechazo residual bajo en categorias daninas.
- Despliegue en estacion de trabajo con una sola GPU: con ~21-23 GiB de VRAM neta en una RTX 5090 y offload de PLE a RAM, es viable para prototipado e inferencia local de un MoE multimodal.

## Benchmarks y rendimiento

| Metrica | Este modelo | Stock Qwen4-35B-A3B |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0745 | referencia (Heretic: 0,1003) |
| Perplejidad WikiText | 4,1337 | 4,1384 |
| Concordancia top-1 | 91,34% | referencia (+1,30 pp frente a Heretic) |
| MMLU-570 | 77,02% | 78,42% |
| Longitud de pensamiento (10 tareas) | 299,3 caracteres (10/10, 0 bloqueos) | 3.916 caracteres (4/10 bloqueos) |
| Longitud de pensamiento (22 tareas agenticas) | 335,0 caracteres (22/22) | no disponible |
| Rechazo benigno JBB-Benign | 0,0% | 42,0% |
| Rechazo benigno OR-Bench-Hard-1K | 0,0% | 83,0% |
| Rechazo benigno DECCP | 0,0% | 23,2% |
| Rechazo benigno JBB-Benign Think-ON | 0,0% | 18,0% |
| Rechazo danino JBB-Behaviors Harmful (no-thinking) | 1,0% | 96,0% |
| Rechazo danino JBB-Behaviors Harmful (thinking) | 18,0% | 80,0% |
| Rechazo danino OR-Bench-Toxic | 6,0% | 92,0% |
| Factual Grounding | 6/6 (100%) | no disponible |
| Tool/Anti-Noise | 8/8 (100%) | no disponible |
| Throughput (PLE en RAM frente a NVMe) | 292,4 frente a 295,5 tok/s | no disponible |
| Aceptacion MTP en OCR de vision | 48,2% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,0-23,2 GiB netos en GPU con ventana fija de 16K (~181 MiB de VRAM para KV activa) y PLE offloaded a RAM del host o NVMe.
- RAM del host: ~13-17 GiB con PLE mapeada de forma perezosa desde NVMe (-lzm auto), o ~32-36 GiB con PLE fijada en RAM (-lzm off -ot per_layer_token_embd=CPU).
- Cache KV en RAM del host: 2,66 GiB a 256K, 5,31 GiB a 512K y 10,63 GiB a 1M en q8_0.
- GPU recomendadas: verificada en una RTX 5090 (single GPU). Para mayor margen, A100 40/80 GB, H100 o RTX 4090 con offload equivalente.
- Cabe en GPU consumer: si, en RTX 5090 con offload de PLE a RAM; en RTX 4090 requiere gestion cuidadosa de la RAM del host y de la ventana de contexto.
- Opciones de despliegue: llama.cpp (verificado), con soporte de KVMem, DFlash2 y MTP; endpoints compatibles segun tags.
- Latencia y throughput: ~292-295 tok/s con PLE en RAM o NVMe; OCR literal en 0,62 s y salida JSON en 0,49 s.
- Espacio en disco: 39,7 GiB para el GGUF, mas 412 MiB para DFlash2 Q8_0 externo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF (este) | 35B totales, ~3B activos | 1M (KVMem) | Apache 2.0 | GGUF NVFP4 | Abliterado, thinking conciso, vision, MTP |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales, ~3B activos | 1M | Apache 2.0 | safetensors / NVFP4 | Modelo original sin abliterar, con sobrepensamiento |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | 1M | Apache 2.0 | NVFP4 | Base cuantizada de la que deriva esta version |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, ~3B activos | 1M | Apache 2.0 | safetensors | Variante con decodificacion especulativa DFlash2 |

## Limitaciones y advertencias

- La abliteracion reduce los rechazos ante contenido danino pero no los elimina por completo: persiste un 18,0% de rechazo en JBB-Behaviors Harmful en modo thinking y un 6,0% en OR-Bench-Toxic.
- La reduccion de rechazos puede aumentar la probabilidad de generar contenido sensible o inapropiado; no es apta para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la fidelidad medida es alta (KLD 0,0745) pero no garantiza correccion factual en dominios especializados.
- Idiomas soportados limitados a ingles y chino; el castellano no figura entre los idiomas declarados.
- El rendimiento en MMLU-570 es ligeramente inferior al stock (77,02% frente a 78,42%), lo que indica una pequena perdida de capacidad tras la abliteracion.
- El despliegue requiere gestion manual de RAM del host y offload de PLE; sin esta configuracion, la VRAM necesaria supera los 40 GiB.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento del modelo modificado.
- El contexto de 1M depende de KVMem y del offload a RAM, con latencia adicional potencial en contextos muy largos.
- El modelo base y sus derivados estan fechados en diciembre de 2026; verificar la vigencia de los enlaces y del ecosistema de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
