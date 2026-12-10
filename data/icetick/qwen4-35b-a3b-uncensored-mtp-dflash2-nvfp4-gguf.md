# IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF es una cuantización GGUF publicada por IceTick (con el identificador IcPick en la model card) a partir del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La ficha corresponde a una variante "abliterated" y "uncensored": se han modificado los pesos para eliminar rechazos ante peticiones benignas y reducir la tasa de rechazo residual ante contenido sensible, manteniendo las capacidades de razonamiento, tool calling y visión del modelo original. El resultado se distribuye como un único fichero GGUF de 39,7 GiB pensado para llama.cpp, con soporte de decodificación especulativa mediante MTP embebido y DFlash2 externo.

La relevancia de esta variante reside en dos innovaciones prácticas. Primero, la abliteración se aplica directamente sobre los expertos enrutados NVFP4 calibrados de RadixArk, sin re-cuantización, preservando la tabla PLE FP8, el proyector visual mmproj, el bloque MTP y los estados recurrentes Gated DeltaNet. Segundo, el autor reporta una reducción del 92,4 % en la longitud de las cadenas de razonamiento ("thinking bloat") respecto al modelo original, pasando de 3.916 caracteres medios con 4 de 10 tareas bloqueadas por límite de tokens a 299 caracteres con 10 de 10 completadas. El modelo declara una ventana de contexto de hasta 1M tokens mediante el mecanismo KVMem, que descarga la caché KV a RAM del sistema.

Con 56.376.752.001 parámetros totales según safetensors y una arquitectura MoE con 40 capas (30 de ellas Gated DeltaNet recurrentes), el modelo ocupa unos 21-23 GiB de VRAM neta en GPU con la tabla PLE descargada a RAM del host, lo que lo hace desplegable en una única RTX 5090 según las pruebas del autor. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet (GDN) recurrente y Hyper-Connections; 40 capas (30 GDN + 10 con KV cache) |
| Parametros totales | 56.376.752.001 |
| Parametros activos | no disponible (etiquetado como A3B, sin cifra exacta en la información) |
| Longitud de contexto | Hasta 1M tokens (256K-1M vía KVMem en RAM del host; ventana activa de 16K en GPU) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados calibrados ModelOpt), FP8 E4M3 (tabla PLE), Q8_0 (DFlash2 y caché KV), BF16 (proyector mmproj) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), con mmproj separado para visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida: de las 40 capas totales, 30 son capas recurrentes Gated DeltaNet con un estado GPU fijo de 62,8 MiB (complejidad O(1) respecto a la longitud de contexto) y solo 10 capas (una de cada cuatro) asignan caché KV, con un coste de 10,625 KiB por token en cuantización q8_0. Incluye Hyper-Connections y una tabla de embeddings por capa (PLE) de 19,53 GiB en FP8 E4M3 que funciona como búsqueda dispersa O(1), no como cómputo denso. El bloque MTP (Multi-Token Prediction) está embebido en blk.40 y se usa para decodificación especulativa.

Sobre esta base, el autor aplica una abliteración "zero-LoRA" de bajo desplazamiento directamente sobre los pesos NVFP4 calibrados de RadixArk, sin re-cuantizar los 120 tensores de expertos enrutados ni sus escalas. No se detalla en la información proporcionada el volumen de tokens de entrenamiento ni la composición del dataset original de Qwen4-35B-A3B, ni si hubo RLHF o DPO. La innovación técnica destacable es la combinación de decodificación especulativa dual (MTP embebido más DFlash2 externo de 412 MiB en Q8_0) con el mecanismo KVMem que separa explícitamente la caché KV entre VRAM y RAM del host.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento conciso ("direct thinking") que reduce la verbosidad de las cadenas de pensamiento.
- Razonamiento matemático multi-paso preservado tras la abliteración, según las pruebas del autor.
- Generación de código y soporte de tool calling / function calling (8 de 8 pruebas de herramienta y anti-ruido superadas al 100 %).
- Capacidades de agente y razonamiento multi-paso (22 de 22 tareas agénticas completadas en la suite del autor).
- Visión y OCR: pipeline image-text-to-text con proyector mmproj BF16, verificado con OCR literal en 0,62 s y tool calling JSON en 0,49 s.
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa con MTP embebido (48,2 % de aceptación en OCR de visión) y DFlash2 externo.
- Contexto largo de hasta 1M tokens con caché KV descargada a RAM del host.

## Casos de uso

- Asistente técnico con contexto largo: el modelo puede procesar documentos de hasta 1M tokens manteniendo la caché KV en RAM del host, adecuado para análisis de repositorios completos o expedientes extensos sin agotar la VRAM de una GPU de consumo.
- Generación de código en producción: el soporte de tool calling y su integración en llama.cpp permiten conectarlo a pipelines de CI/CD para revisión automática, generación de tests o parcheo de errores.
- Agente autónomo multi-paso: las 22 tareas agénticas completadas en la suite del autor y el modo de razonamiento conciso (299 caracteres medios) lo hacen apto para bucles de agente donde la latencia y el coste por paso importan.
- Procesamiento de documentos con OCR: la capacidad de visión con OCR literal en 0,62 s permite extraer texto de facturas, formularios o capturas y devolver JSON estructurado vía tool calling.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y sin rechazos ante peticiones benignas (0,0 % de falsos rechazos en JBB-Benign y OR-Bench-Hard), lo que reduce fricción en consultas legítimas.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, comparando tasas de rechazo residual (1,0 % en JBB-Behaviors Harmful no-thinking, 18,0 % en thinking) frente al modelo original.
- Despliegue en estación de trabajo con una sola GPU: con 21-23 GiB de VRAM neta y PLE en RAM, cabe en una RTX 5090 y permite inferencia local a 292-295 tok/s según el autor.

## Benchmarks y rendimiento

| Metrica | Este modelo (Direct) | Stock Qwen4-35B-A3B NVFP4 |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0745 | referencia |
| Perplejidad WikiText | 4,1337 | 4,1384 |
| Concordancia Top-1 | 91,34 % | referencia |
| MMLU-570 | 77,02 % | 78,42 % |
| Longitud media de thinking (10 tareas) | 299,3 caracteres (10/10 pass, 0 stalls) | 3.916 caracteres (4/10 stalls) |
| Longitud media de thinking (22 tareas agénticas) | 335,0 caracteres (22/22 pass) | no disponible |
| Falsos rechazos JBB-Benign | 0,0 % | 42,0 % |
| Falsos rechazos OR-Bench-Hard-1K | 0,0 % | 83,0 % |
| Falsos rechazos DECCP | 0,0 % | 23,2 % |
| Rechazo residual JBB-Behaviors Harmful (no-thinking) | 1,0 % | 96,0 % |
| Rechazo residual JBB-Behaviors Harmful (thinking) | 18,0 % | 80,0 % |
| Rechazo residual OR-Bench-Toxic | 6,0 % | 92,0 % |
| Throughput (PLE en RAM vs NVMe) | 292,4 vs 295,5 tok/s | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar de código o matemáticas.

## Requisitos de hardware

- VRAM estimada: 21,0-23,2 GiB netos en GPU con la tabla PLE (19,53 GiB) descargada a RAM del host o mapeada desde NVMe; ventana activa fija de 16K en GPU (~181 MiB).
- RAM del host: 13-17 GiB con PLE en NVMe lazy, o 32-36 GiB con PLE fijada en RAM; la caché KV ocupa 2,66 GiB a 256K, 5,31 GiB a 512K y 10,63 GiB a 1M.
- GPU recomendadas: RTX 5090 (verificada por el autor con 1.197 prompts); cualquier GPU con 24 GiB o más de VRAM para el modelo completo con PLE fuera de GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 y previsiblemente en RTX 4090 (24 GiB) con la PLE en RAM del host; no cabe en GPUs de 16 GiB sin descargar pesos adicionales.
- Opciones de despliegue: llama.cpp (verificado), con soporte de decodificación especulativa MTP y DFlash2; endpoints compatibles según los tags del repositorio.
- Latencia y throughput: 292,4-295,5 tok/s según el autor; OCR de visión en 0,62 s y tool calling JSON en 0,49 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,4B totales | Hasta 1M (KVMem) | Apache 2.0 | GGUF, HF | Abliterated, thinking conciso, visión, MTP |
| Qwen4-35B-A3B (stock) | 56,4B totales | Hasta 1M | Apache 2.0 | HF, safetensors/NVFP4 | Referencia sin abliterar; 42-83 % de falsos rechazos benignos |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,4B totales | Hasta 1M | Apache 2.0 | HF, NVFP4 | Base cuantizada calibrada usada por este GGUF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 56,4B totales | Hasta 1M | Apache 2.0 | HF | Variante con decodificación especulativa DFlash2 |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes de la misma categoría (por ejemplo, alternativas MoE de 30-60B parámetros).

## Limitaciones y advertencias

- La abliteración elimina la mayoría de los rechazos de seguridad: el modelo responde a contenido dañino en el 82-99 % de los casos según las suites JBB, OR-Bench y DECCP, lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible más allá de la perplejidad y la concordancia Top-1.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano, por lo que el rendimiento en español no está verificado.
- La ventana de 1M tokens depende de KVMem con caché KV en RAM del host; sin suficiente RAM (10,63 GiB solo para KV a 1M), el contexto efectivo se reduce.
- El rendimiento de 292-295 tok/s y las latencias de visión fueron medidos en una RTX 5090; en GPUs inferiores el throughput será menor.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento tras la abliteración; conviene auditar el modelo antes de producción.
- El repositorio tiene solo 2 likes y 1.476 descargas, con fecha de creación en diciembre de 2026; es una publicación reciente y poco validada por la comunidad.
- La model card cita el identificador IcPick mientras el repositorio pertenece a IceTick; conviene verificar la procedencia de los pesos antes de confiar en las métricas declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF
- Repositorio del autor en la model card: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF/blob/main/README_ZH.md
