# litert-community/LFM2.5-1.2B-Instruct

## Resumen

LFM2.5-1.2B-Instruct es un modelo de lenguaje de 1.200 millones de parametros desarrollado por Liquid AI y publicado en este repositorio por la comunidad litert-community en formato LiteRT-LM (`.litertlm`), el runtime on-device de Google heredero de TensorFlow Lite. El modelo resuelve el problema de ejecutar inferencia de calidad en dispositivos con recursos limitados (moviles, Raspberry Pi, portatiles sin GPU dedicada) sin depender de la nube, ofreciendo una alternativa de 1,2B parametros que, segun la model card del modelo base, supera a Qwen3-1.7B y Gemma 3 1B en benchmarks de conocimiento y seguimiento de instrucciones con una huella menor.

Su arquitectura es hibrida: combina bloques de convolucion corta con puerta (gated short-convolution) y atencion con consultas agrupadas (grouped-query attention), una aproximacion de Liquid AI que mezcla mecanismos locales y globales. El repositorio distribuye multiples recetas de cuantizacion (int8 e int4) optimizadas para CPU, GPU de movil, GPU de Mac y NPU de moviles concretos (Snapdragon SM8850, Google Tensor G6).

La relevancia actual radica en que LiteRT-LM es el estandar emergente de Google para despliegue on-device en Android y macOS, y estos ficheros precompilados permiten a desarrolladores integrar el modelo en aplicaciones edge sin necesidad de compilar ni convertir pesos. El modelo base se ofrece tambien en Hugging Face por Liquid AI con licencia abierta LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: convolucion corta con puerta + grouped-query attention |
| Parametros totales | 1.2 mil millones (segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (cache KV maxima; fila "Context (KV cache)": 4096 max) |
| Tipos de cuantizacion | int8 dinamico (linears + convs + embedding); int4 blockwise-32 + OCTAV en linears, int8 en embedding, convs en float |
| Idiomas soportados | No disponible (la model card no detalla idiomas; se hereda del modelo base) |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base original en Hugging Face no se detalla en la informacion disponible |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que combina bloques de convolucion corta con compuertas (gated short-convolution) y atencion de consultas agrupadas (GQA). Este diseno, propio de Liquid AI, busca capturar dependencias locales mediante convoluciones —mas eficientes que la atencion para secuencias cortas— y dependencias globales mediante atencion, reduciendo el coste computacional y de memoria frente a un transformer puro de atencion completa. El contexto maximo de cache KV es 4096 tokens.

Los detalles finos de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO, innovaciones como decodificacion especulativa) no estan disponibles en la informacion proporcionada del repositorio litert-community. Este repositorio es una conversion cuantizada del modelo base `LiquidAI/LFM2.5-1.2B-Instruct`, y la model card indica que las cuantizaciones se generan con `litert-torch` (renombrado desde `ai-edge-torch`), la herramienta de conversion de PyTorch a LiteRT. La cuantizacion int4 usa una receta blockwise-32 con OCTAV en capas lineales, int8 en embedding y convoluciones en float; la int8 usa cuantizacion dinamica en lineales, convoluciones y embedding.

## Capacidades

- Generacion de texto y comprension en ingles (idioma dominante del modelo base, segun la model card en ingles).
- Razonamiento y resolucion de problemas matematicos basicos: la model card reporta 81% en GSM8K (n=100) para la variante int8 y 79% para la referencia bf16.
- Seguimiento de instrucciones conversacionales (el modelo base se compara favorablemente con Qwen3-1.7B y Gemma 3 1B).
- Capacidad de chat multi-turno: la plantilla de chat acepta formato de string y formato de partes de contenido (content-parts, 0.18).
- Ejecucion on-device en CPU, GPU (Android OpenCL, macOS WebGPU) y NPU (Snapdragon SM8850 y Google Tensor G6) segun el fichero elegido.
- Soporte para multiples tamanos de cuantizacion que permiten intercambiar huella en disco y calidad de salida.
- No se documentan tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de chat en movil sin conexion: la variante `_int4_gpu` (736 MB) se ejecuta en la GPU de un Pixel 8a (verificado con Android 16 y LiteRT-LM 0.16.1), lo que permite integrar un asistente de texto local en aplicaciones Android sin consumo de red ni coste de API.
- Procesado de lenguaje en Raspberry Pi 5: la variante `_int8` corre en CPU con 7,0 tok/s de decode y 3,56 s de TTFT, suficiente para tareas de resumen, extraccion de entidades o respuestas a comandos de un asistente domotico local.
- Generacion de texto ligera en portatiles Mac: la variante `_int8_v0200` ejecuta en GPU WebGPU con LiteRT-LM 0.20.0, adecuada para prototipos de aplicaciones de escritorio con inferencia local.
- Clasificacion y etiquetado de texto en pipelines embebidos: con 4096 tokens de contexto y cuantizacion int4 (736 MB), el modelo cabe en memoria de dispositivos con 2-4 GB de RAM para tareas de moderacion de contenido o enrutado de consultas.
- Educacion y tutoria sin servidor: el rendimiento de 81% en GSM8K permite usarlo como tutor de matematicas basicas y explicaciones guiadas en aplicaciones educativas offline.
- Privacidad de datos en entornos sensibles: el despliegue on-device evita enviar texto a la nube, util para asistentes en dispositivos medicos, industriales o entornos con requisitos de soberania de datos.
- Prototipado de agentes conversacionales edge: la plantilla de chat con formato content-parts facilita construir pipelines de conversacion multi-turno en aplicaciones Android con AI Edge Gallery.

## Benchmarks y rendimiento

| Modelo / Fichero | GSM8K (n=100) | Notas |
|---|---:|---|
| `LFM2.5-1.2B-Instruct_int8.litertlm` | 81% | Referencia bf16: 79% |
| `LFM2.5-1.2B-Instruct_int4.litertlm` | 72% | Comparacion head-to-head con int4_gpu (n=50) igual |
| `LFM2.5-1.2B-Instruct_int4_gpu.litertlm` | 72% | Igual que `int4` en n=50 |
| `LFM2.5-1.2B-Instruct_int8_v0200.litertlm` | No medido | Uso con LiteRT-LM 0.20.0 |
| `LFM2.5-1.2B-Instruct_int4_v0200.litertlm` | No medido | Uso con LiteRT-LM 0.20.0 |

Mediciones on-device reportadas en la model card (via edge-compat):

| Dispositivo | Configuracion | Decode | Prefill | TTFT |
|---|---|---:|---:|---:|
| Raspberry Pi 5 | int4, CPU 4 hilos, LiteRT-LM 0.16.1 | 9,3 tok/s | 54 tok/s | 4,84 s |
| Raspberry Pi 5 | int8, CPU 4 hilos, LiteRT-LM 0.16.1 | 7,0 tok/s | 75 tok/s | 3,56 s |
| Galaxy S26 | int8, CPU, LiteRT-LM 0.16.0 | 41,0 tok/s | 491 tok/s | 440 ms |
| Galaxy S26 | int4, GPU, LiteRT-LM 0.16.0 | No ejecutado (fallo de creacion del motor) | — | — |

La model card cita que el modelo base supera a Qwen3-1.7B y Gemma 3 1B en benchmarks de conocimiento y seguimiento de instrucciones, pero no se proporcionan numeros concretos de MMLU, HumanEval u otros en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 736 MB (int4) y 1,25 GB (int8) de pesos en disco; la inferencia requiere ademas cache KV para hasta 4096 tokens, por lo que el consumo de memoria total es algo superior.
- GPU recomendadas: para el fichero `_int4_gpu`, GPU Android con OpenCL y macOS con WebGPU; los ficheros `_v0200` requieren GPU con LiteRT-LM 0.20.0 (WebGPU en macOS verificado).
- Cabe en GPU de consumo: si, en moviles (Pixel 8a, Galaxy S26), Mac con GPU Apple y Raspberry Pi 5 (CPU). Para GPU de escritorio NVIDIA no hay soporte documentado en este repositorio.
- Opciones de despliegue: LiteRT-LM (runtime principal, CLI `litert-lm run` y AI Edge Gallery en Android); no aplica vLLM, llama.cpp, Ollama ni TGI porque el formato `.litertlm` es propio de LiteRT.
- Throughput/latencia: ver tabla de benchmarks; en Raspberry Pi 5 con int4 se alcanzan 9,3 tok/s de decode y 4,84 s de TTFT; en Galaxy S26 con int8 en CPU, 41,0 tok/s y 440 ms de TTFT.
- Requisitos de software: LiteRT-LM >= 0.15 para ficheros sin `_v0200`; LiteRT-LM >= 0.16.0 para `_int4_gpu`; LiteRT-LM 0.20.0 y Python >= 3.10 para los ficheros `_v0200`. El CLI PyPI `litert-lm` 0.20.0 usa WebGPU en macOS para `--backend gpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Formato on-device | Licencia |
|---|---:|---:|---|---|---|
| LFM2.5-1.2B-Instruct (este) | 1.200 M | 4096 | 81% GSM8K (int8); supera a Qwen3-1.7B y Gemma 3 1B segun model card | `.litertlm` (LiteRT-LM) | LFM Open License v1.0 |
| Qwen3-1.7B | 1.700 M | No disponible | Inferior segun model card del base | No documentado en esta info | No disponible |
| Gemma 3 1B | 1.000 M | No disponible | Inferior segun model card del base | No documentado en esta info | No disponible |
| LFM2.5-1.2B-Instruct (base Liquid AI) | 1.200 M | 4096 | Referencia bf16: 79% GSM8K | Pesos originales (formato no detallado) | LFM Open License v1.0 |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de 1,2B hereda sesgos potenciales del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM de este tamano; el GSM8K del 81% en int8 frente al 72% en int4 indica que la cuantizacion agresiva degrada la calidad de razonamiento.
- Limitacion de contexto: 4096 tokens de cache KV, insuficiente para documentos extensos o conversaciones muy largas.
- Idiomas: no documentados; la model card esta en ingles y el modelo base no enumera idiomas en la informacion proporcionada, por lo que el rendimiento multilingue (incluido espanol) no esta garantizado.
- Restricciones de licencia: LFM Open License v1.0 es una licencia "other" no estandar; revisar los terminos del fichero LICENSE antes de uso comercial. No se asume permisividad de uso comercial sin leer la licencia.
- Caveats de produccion: los ficheros `_v0200` no fueron probados en telefono con LiteRT-LM 0.20.0 ni en iOS; en LiteRT-LM 0.19.2 (PyPI, Mac M4 Max) los ficheros `_v0200` en GPU produjeron texto corrupto sin error (exit status 0), por lo que se deben usar con LiteRT-LM 0.20.0 exactamente. El `int4` en GPU fallo en Galaxy S26 con LiteRT-LM 0.16.0 ("engine creation failed").
- Descargas incompletas: el CLI puede dejar ficheros incompletos en `~/.litert-lm/cache/...` y reutilizarlos sin verificar tamano, provocando errores (bus error, exit 138 en Mac, o "too large for file size"); verificar SHA-256 y limpiar la cache.
- Formato propietario: `.litertlm` no es portable a ecosistemas como vLLM, llama.cpp u Ollama; la portabilidad esta limitada al runtime LiteRT-LM y a AI Edge Gallery.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Fichero int8 v0200: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct/blob/main/LFM2.5-1.2B-Instruct_int8_v0200.litertlm
- Fichero int4 GPU: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct/blob/main/LFM2.5-1.2B-Instruct_int4_gpu.litertlm
- Fichero int8 CPU: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct/blob/main/LFM2.5-1.2B-Instruct_int8_ekv2048.litertlm
- Registro edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int4/CARD.md
- Registro edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/lfm2.5-1.2b-instruct-int8/CARD.md
