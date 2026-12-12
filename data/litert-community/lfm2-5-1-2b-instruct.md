# litert-community/LFM2.5-1.2B-Instruct

## Resumen

LFM2.5-1.2B-Instruct es un modelo de lenguaje de 1.200 millones de parametros desarrollado por Liquid AI, disenado especificamente para inferencia en dispositivo (on-device) y entornos edge. La version aqui documentada es la conversion realizada por la comunidad litert-community al formato LiteRT-LM (`.litertlm`), el runtime on-device de Google que sustituye a TensorFlow Lite, lo que permite ejecutar el modelo en telefonos Android, Raspberry Pi y macOS sin necesidad de infraestructura cloud.

El modelo emplea una arquitectura hibrida que combina bloques de convolucion corta con compuertas (gated short-convolution) y atencion con consultas agrupadas (GQA), en lugar de un transformer puro. Esta eleccion reduce el coste computacional y de memoria en inferencia manteniendo calidad de instruccion. Segun la model card del modelo base, supera a Qwen3-1.7B y Gemma 3 1B en benchmarks de conocimiento y seguimiento de instrucciones con una huella menor.

La relevancia actual reside en la combinacion de tres factores: un tamano que cabe en moviles de gama media (736 MB en int4, 1,25 GB en int8), un formato de despliegue estandarizado por Google (LiteRT-LM) y velocidades medidas en hardware real que alcanzan 41 tok/s de decodificacion en un Pixel 8a o un Galaxy S26 en CPU. Es una pieza practica para aplicaciones moviles que requieren privacidad de datos y funcionamiento offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: bloques de convolucion corta con compuertas + atencion con consultas agrupadas (GQA) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (cache KV maximo en LiteRT-LM) |
| Tipos de cuantizacion | int8 dinamica (lineales, convoluciones y embedding); int4 blockwise-32 con OCTAV en lineales, embedding int8 y convoluciones en float |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (categoria "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base original en safetensors |

## Arquitectura y entrenamiento

La arquitectura es hibrida y especifica de la familia LFM de Liquid AI: intercala bloques de convolucion corta con compuertas, que capturan dependencias locales de forma eficiente, con capas de atencion con consultas agrupadas que manejan el contexto global. Este diseno reduce el coste de atencion cuadratico en secuencias largas y disminuye el estado de cache KV, lo que explica que el modelo pueda operar con solo 4096 tokens de contexto en un dispositivo movil con consumo de memoria contenido.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card del repositorio de conversion se centra en el proceso de exportacion a LiteRT-LM: la receta int8 aplica cuantizacion dinamica a lineales, convoluciones y embedding, mientras que la receta int4 usa cuantizacion blockwise de tamano 32 con la tecnica OCTAV en lineales, mantiene el embedding en int8 y deja las convoluciones en float. El archivo incluye la plantilla de chat completa, con soporte de listas de herramientas y declaracion del canal de razonamiento mediante etiquetas think.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en conversaciones multi-turno.
- Razonamiento aritmetico y resolucion de problemas matematicos: 81% en GSM8K (n=100) con la cuantizacion int8, 72% con int4.
- Razonamiento de sentido comun y conocimiento general, con rendimiento declarado superior a Qwen3-1.7B y Gemma 3 1B segun el autor del modelo base.
- Soporte de tool calling y function calling a traves de la plantilla de chat incluida en el archivo.
- Modo de razonamiento explicito mediante etiquetas think declaradas en el template.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Inferencia en CPU y GPU (OpenCL en Android, Metal en iOS, WebGPU en macOS) segun el archivo y la version del runtime.

## Casos de uso

- Asistentes moviles offline: integracion en una app Android mediante LiteRT-LM para responder consultas del usuario sin conexion, con la ventaja de que los datos no salen del dispositivo y la latencia de primer token es de 440 ms en un Galaxy S26 con la variante int8.
- Clasificacion y extraccion de informacion en el borde: procesar notas de voz o mensajes de texto localmente en un telefono o en una Raspberry Pi 5 (9,3 tok/s en int4, 7,0 tok/s en int8) para tareas de etiquetado, resumen o extraccion de entidades en entornos sin red.
- Automatizacion de soporte en kioscos o terminales de punto de venta: conversaciones multi-turno con contexto de hasta 4096 tokens para resolver dudas de producto, con la variante int4 de 736 MB que cabe en hardware de gama baja.
- Prototipado rapido de agentes con herramientas: la plantilla de chat incluye soporte de listas de herramientas, lo que permite construir flujos de function calling en local para pruebas antes de migrar a modelos mayores.
- Educacion y tutoria en dispositivos economicos: generacion de explicaciones paso a paso con modo de razonamiento think en tablets o moviles de gama media, sin coste de API y con funcionamiento en modo avion.
- Procesamiento de documentos sensibles en entornos regulados: resumen o extraccion de campos de formularios medicos o legales en un portatil Mac con backend GPU (WebGPU en litert-lm 0.20.0), manteniendo los datos fuera de servicios externos.
- Evaluacion comparativa de runtimes on-device: el repositorio incluye recetas y mediciones reproducibles para comparar LiteRT-LM frente a otros runtimes en el mismo hardware, util para equipos que eligen stack de despliegue edge.

## Benchmarks y rendimiento

Resultados de GSM8K (n=100) publicados en la model card de la conversion:

| Archivo | Receta | Tamano | GSM8K |
|---|---|---|---|
| `LFM2.5-1.2B-Instruct_int8.litertlm` | int8 dinamica | 1,25 GB | 81% (referencia bf16: 79%) |
| `LFM2.5-1.2B-Instruct_int4.litertlm` | int4 blockwise-32 + OCTAV | 736 MB | 72% |
| `LFM2.5-1.2B-Instruct_int4_gpu.litertlm` | misma receta int4, reexportada para GPU | 736 MB | igual que int4 |
| `LFM2.5-1.2B-Instruct_int8_v0200.litertlm` | int8 para LiteRT-LM 0.20.0 | 1,25 GB | no medido |
| `LFM2.5-1.2B-Instruct_int4_v0200.litertlm` | int4 para LiteRT-LM 0.20.0 | 737 MB | no medido |

Rendimiento medido en dispositivo:

| Dispositivo | Runtime | Backend | Decodificacion | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU (int8) | 41,0 tok/s | 491 tok/s | 440 ms |
| Pixel 8a | LiteRT-LM 0.16.0 | CPU (int8) | 20,4 tok/s | 143 tok/s | 1,48 s |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU (int8) | 7,0 tok/s | 75 tok/s | 3,56 s |
| Raspberry Pi 5 (4 hilos) | LiteRT-LM 0.16.1 | CPU (int4) | 9,3 tok/s | 54 tok/s | 4,84 s |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU (int4) | no ejecuto (engine_create_failed) | — | — |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval) en la informacion disponible. La model card del modelo base afirma superioridad sobre Qwen3-1.7B y Gemma 3 1B en conocimiento y seguimiento de instrucciones, pero sin cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: 736 MB para la variante int4 y 1,25 GB para int8, mas el estado de cache KV para hasta 4096 tokens.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de moviles (Pixel 8a, Galaxy S26), Raspberry Pi 5 y Mac. En GPU usa OpenCL en Android, Metal en iOS y WebGPU en macOS.
- Cabe en GPU de consumo: si, aunque el caso principal es CPU movil; en Mac M4 Max funciona con backend GPU mediante WebGPU en litert-lm 0.20.0.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm`, versiones 0.15 a 0.20.0), Google AI Edge Gallery en Android, y conversion desde PyTorch con `litert-torch`.
- Latencia y throughput: 440 ms de TTFT y 41 tok/s en Galaxy S26 (int8, CPU); 1,48 s y 20,4 tok/s en Pixel 8a; 3,56 s y 7,0 tok/s en Raspberry Pi 5. En iOS es necesario fijar `maxNumTokens` a 1024 para evitar fallos de creacion del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (LiteRT-LM) | 1,2B | 4096 | 81% (int8) / 72% (int4) | LFM Open License v1.0 | Hugging Face, AI Edge Gallery |
| Qwen3-1.7B | 1,7B | no disponible | no disponible | Apache 2.0 (segun modelo base, no verificado aqui) | Hugging Face |
| Gemma 3 1B | 1B | no disponible | no disponible | Gemma Terms of Use | Hugging Face, AI Edge |

La comparacion con Qwen3-1.7B y Gemma 3 1B se apoya en la afirmacion cualitativa de la model card del modelo base (mejor rendimiento en conocimiento y seguimiento de instrucciones con menor huella), pero no se dispone de cifras de benchmarks comparativos en la informacion proporcionada. La ventaja diferencial de esta version es el formato LiteRT-LM listo para produccion en Android, con recetas de cuantizacion validadas y mediciones en dispositivo publicadas.

## Limitaciones y advertencias

- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- Riesgo de alucinacion inherente a un modelo de 1,2B, especialmente en tareas de conocimiento factual especializado.
- La cuantizacion int4 reduce GSM8K del 81% al 72%: perdida de calidad medible que debe evaluarse por caso de uso.
- La licencia LFM Open License v1.0 no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- En iOS es obligatorio fijar `maxNumTokens` a 1024; un valor distinto rompe la creacion del motor.
- Los archivos `_v0200` solo funcionan correctamente en GPU con LiteRT-LM 0.20.0; con 0.19.2 generan texto corrupto sin error ni codigo de salida distinto de cero.
- El CLI de litert-lm puede conservar descargas incompletas en cache sin verificar el tamano; si `run` falla con exit status 138 o el error `too large for file size`, hay que borrar el archivo de cache y reintentar.
- La variante int4 fallo en la GPU del Galaxy S26 con LiteRT-LM 0.16.0 (`engine_create_failed`); conviene validar el backend GPU en el dispositivo objetivo antes de desplegar.
- No hay mediciones publicadas para MMLU, HumanEval ni otros benchmarks de conocimiento y codigo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad edge (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int4/CARD.md
- Ficha de compatibilidad edge (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int8/CARD.md
- Benchmark de runtimes en Apple Silicon y Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
