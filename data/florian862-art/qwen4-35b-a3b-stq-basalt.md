# florian862-art/Qwen4-35B-A3B-STQ-Basalt

## Resumen
Qwen4-35B-A3B-STQ-Basalt es una cuantizacion de terceros del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario florian862-art bajo licencia Apache 2.0. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para generacion de texto e imagen-texto. Esta version STQ (Structured Trellis Quantization) aplica una tecnica de compresion con codificacion trellis sobre tiles de pesos rotados con Hadamard, asignacion de bitrate mixto por experto y compensacion de error de activacion, con el objetivo de reducir el peso del modelo manteniendo la calidad cerca de BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en GPUs de consumo de 8, 12 y 16 GB de VRAM, algo inviable con los pesos originales en BF16 (que ocupan aproximadamente 70 GB). El autor reporta que la version de 3.000 bpw alcanza el 91,22% del Top-1 de BF16 y mantiene entre el 97,8% y el 100% de los expertos residentes en VRAM en una RTX 5070 Ti de 16 GB, con velocidades de decodificacion de 333,8 a 789,2 tok/s segun el tipo de tarea. La libreria necesaria es Basalt v0.7.3 o superior, con soporte nativo para el formato STQ-Trellis.

El modelo esta pensado para desarrolladores que quieren desplegar un MoE multimodal en hardware de consumo, con contexto largo (hasta 262.144 tokens segun los comandos de benchmark) y soporte para tool calling y razonamiento multi-paso, aunque la informacion proporcionada no detalla todas las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con cuantizacion STQ (Structured Trellis Quantization) |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (segun comando de benchmark `--max-context 262144`) |
| Tipos de cuantizacion | STQ `PAIR1` v8 en tres variantes: 3.000 bpw, 2.750 bpw y una tercera no especificada en el extracto |
| Idiomas soportados | Ingles, aleman, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de la libreria Basalt) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token. La cuantizacion STQ aplicada por florian862-art parte de los pesos oficiales en BF16 puro y utiliza un pipeline de cuantizacion calibrado con Hessian, con asignacion de bitrate mixto por experto (los expertos de mayor impacto reciben mayor precision) y compensacion de error de activacion de extremo a extremo. Segun el autor, no hay perdida por recuantizacion intermedia a GGUF. La codificacion trellis estructurada opera sobre tiles de pesos rotados con Hadamard, lo que permite acercarse al limite teorico de compresion de Shannon. El autor afirma que los kernels de decodificacion CUDA y AVX2 estan optimizados a mano e integrados en Basalt (PRs #1793, #1887, #2215, #2422).

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones como decodificacion especulativa o atencion lineal; el autor menciona `DFlash 2` como parte de la configuracion de benchmark, pero no se explica en que consiste.

## Capacidades
- Generacion de texto e imagen-texto (pipeline `image-text-to-text`), lo que implica capacidades multimodales de entrada de imagen y texto.
- Razonamiento y generacion de codigo, segun los benchmarks de codificacion ejecutable mencionados (suite de 76 tareas de deep-coding).
- Soporte multilingue: ingles, aleman, chino y otros idiomas no especificados.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- No se menciona explicitamente soporte de tool calling o function calling en la informacion proporcionada; no disponible.
- No se menciona explicitamente soporte de agentes o razonamiento multi-paso; no disponible.
- No se menciona modo thinking, audio ni otras capacidades especiales; no disponible.

## Casos de uso
- Despliegue local en GPU de consumo: el pack de 8 GB o 12 GB permite ejecutar un MoE de 35B en tarjetas como RTX 3060, RTX 4060 Ti o RTX 5070, manteniendo la mayor parte de los expertos en VRAM gracias a la compresion STQ y a los kernels de decodificacion optimizados.
- Generacion de codigo en produccion: la suite de deep-coding de 76 tareas y el rendimiento reportado en decodificacion `struct` (740,6 a 789,2 tok/s) lo hacen adecuado para autocompletado y generacion de codigo en entornos con una sola GPU de 16 GB.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, se puede usar para resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas sin truncar el contenido.
- Atencion al cliente automatizada: el soporte multilingue (ingles, aleman, chino) y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso en una GPU de 12 o 16 GB.
- Analisis de imagenes y texto: el pipeline `image-text-to-text` habilita tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de datos de capturas y documentos escaneados.
- Investigacion y experimentacion con MoE cuantizados: util para estudiar el impacto de la cuantizacion STQ frente a GGUF IQ/Q_K en terminos de KLD, Top-1 y velocidad de decodificacion, con puntos de comparacion publicados (NVFP4, BF16).
- Inferencia en estaciones de trabajo con 32 GB de RAM: los tres packs caben en 32 GB de RAM del sistema con `--ple-io direct`, lo que permite ejecutar el modelo en equipos sin GPU de gran capacidad, aunque con menor throughput.

## Benchmarks y rendimiento
Los datos disponibles proceden del autor y se midieron en una RTX 5070 Ti de 16 GB con Linux, Basalt v0.7.2+, KV cache int8 de 256K y `DFlash 2`.

| Metrica | STQ 3.000 bpw (16 GB) | STQ 2.750 bpw (12 GB) | NVFP4 oficial (~4,5 bpw) | BF16 |
|---|---|---|---|---|
| KLD mediana vs BF16 | 0,1330 (0,0009) | 0,1707 (no se detalla mediana) | no disponible | 0 (referencia) |
| Top-1 vs BF16 | 91,22% | no disponible | 93,71% | 100% |
| Suite deep-coding (76 tareas) | 62/76, 0 bucles | no disponible | 62/76, 0 bucles | no disponible |
| Expertos en VRAM (16 GB) | 97,8% | 100% en 16 GB | 65% (35% en RAM) | no aplica |
| Prefill pp16384 | 10.656 tok/s | no disponible | no disponible | no disponible |
| Decode conv | 333,8 tok/s | no disponible | 335,4 tok/s | no disponible |
| Decode struct | 740,6 tok/s | no disponible | 725,6 tok/s | no disponible |
| Decode prose | 262,8 tok/s | no disponible | no disponible | no disponible |

El autor reporta que los packs STQ son entre un 2,1% y un 8,8% mas rapidos que NVFP4 en la misma GPU de 16 GB. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 8 GB, 12 GB y 16 GB segun el pack elegido (tres variantes de cuantizacion).
- RAM del sistema: 32 GB recomendados; los tres packs caben con `--ple-io direct` segun el autor.
- GPU recomendadas: RTX 5070 Ti 16 GB (medida por el autor), RTX 4090, RTX 4080, RTX 3090, A100, H100. Cabe en GPUs de consumo de 8, 12 y 16 GB.
- Opciones de despliegue: unicamente la libreria Basalt v0.7.3 o superior (formato `.basalt`). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: 333,8 a 388,5 tok/s en tareas conversacionales, 740,6 a 789,2 tok/s en tareas estructuradas y 262,8 tok/s en prosa, medidos en una RTX 5070 Ti de 16 GB.
- Prefill: 10.656 tok/s para pp16384 en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-STQ-Basalt (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | `.basalt` (STQ) | Requiere Basalt v0.7.3+; 3 packs para 8/12/16 GB |
| Qwen4-35B-A3B (BF16 oficial) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere ~70 GB de VRAM |
| Qwen4-35B-A3B NVFP4 oficial | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | ~4,5 bpw; 93,71% Top-1 vs BF16; 35% de expertos en RAM en 16 GB |
| Qwen4-35B-A3B-STQ 2.750 bpw | 35B totales / 3B activos | 262.144 | Apache 2.0 | `.basalt` | 100% de expertos en 16 GB; KLD 0,1707 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion STQ introduce perdida de calidad respecto a BF16: el pack de 3.000 bpw alcanza el 91,22% de Top-1 y un KLD de 0,1330, lo que puede afectar a tareas de alta precision.
- El pack de 2.750 bpw tiene un KLD de 0,1707, superior al de 3.000 bpw; se desconoce su Top-1 y su rendimiento en la suite de codificacion.
- Requiere Basalt v0.7.3 o superior; versiones anteriores (<= v0.7.2) no pueden cargar estos ficheros. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- El formato `.basalt` es propietario de la libreria Basalt, lo que limita la portabilidad a otros ecosistemas.
- El modelo base puede presentar sesgos conocidos de los modelos Qwen y riesgo de alucinacion; no se detallan en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion ni sobre el rendimiento en produccion.
- Los benchmarks publicados proceden del autor y se midieron en una unica GPU (RTX 5070 Ti 16 GB); el rendimiento en otras GPU puede variar.
- No se especifican limitaciones de idioma mas alla de los idiomas declarados (ingles, aleman, chino, multilingue); el rendimiento en castellano no esta documentado.
- El repositorio ocupa 132 GB, lo que requiere espacio de almacenamiento considerable aunque se descargue un solo pack.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR #1887 (soporte STQ-Trellis): https://github.com/jesdga95/basalt/pull/1887
- PR #1793 (integracion del motor STQ): https://github.com/jesdga95/basalt/pull/1793
- PR #2215 (multi-GPU peer mode): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 y gestion de VRAM): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Licencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
