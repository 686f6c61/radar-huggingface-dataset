# Aitherium/AitherBits-4B-v3-Omni

## Resumen

AitherBits-4B-v3-Omni es un checkpoint multimodal nativo de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B y publicado por Aitherium el 17 de diciembre de 2026. Su propuesta es empaquetar texto, vision y audio en un bundle de 2.040.740.192 bytes (1,91 GiB) mediante cuantizacion ternaria PTQ2_A32 con rotacion Hadamard-128, un encoder Whisper Base Q8_0, un projector de audio de 26,0 MiB, un projector de vision Q8_0 de 349,9 MiB y una LoRA Omni de 58,2 MiB.

El problema que aborda es el despliegue de un modelo omni completo en GPUs de portatil o telefonos con 4-6 GB de VRAM, donde los checkpoints multimodales habituales de 4B rara vez caben con projector de vision y encoder de audio incluidos. La model card reporta 1,85 GiB de pesos residentes y 41,25-84,38 tok/s de decodificacion en una RTX 5070 Laptop de 12 GiB.

La relevancia inmediata es que exige un runtime propio (awzeal-core v1.6.0): el tipo GGUF 145 y los ficheros `.audioproj.gguf` no los decodifica llama.cpp estandar, lo que condiciona por completo la evaluacion y la portabilidad del checkpoint. Esta ficha se apoya solo en los metadatos del Hub y en la model card del autor; no hay resultados de benchmarks independientes publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-4B con tensores qwen35 DeltaNet; base cuantizada con rotacion Hadamard-128 y tipo GGUF 145 (PTQ2_A32); modulos acoplados de audio y vision (Whisper Base + projectors + LoRA) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; las pruebas del autor se realizaron con 8.192 tokens y KV en fp16 |
| Tipos de cuantizacion | PTQ2_A32 ternario (pesos base), Q8_0 (projector de vision y encoder Whisper Base), LoRA en formato GGUF (scale=1.0) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `orrl-1.0` (etiqueta del Hub: `license: other`) |
| Formato de pesos | GGUF en seis ficheros (base, projector de audio `.audioproj.gguf`, LoRA Omni, LoRA GUI, projector de vision, encoder Whisper) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del modelo base Qwen/Qwen3.5-4B a precision ternaria PTQ2_A32, con una rotacion Hadamard de bloque 128 aplicada antes de la cuantizacion para reducir el error de redondeo. Sobre esa base se acoplan cinco componentes adicionales: un encoder Whisper Base en Q8_0 (83.019.616 bytes) que alimenta un projector de audio `.audioproj.gguf` de 27.298.784 bytes, un projector de vision `Ternary-Bonsai-2-4B-mmproj-Q8_0.gguf` de 366.894.624 bytes, y dos LoRA de 60.976.320 bytes cada una (una Omni Audio+Vision y otra GUI-AudioVision de la version v1.6.0, con 200 tensores DeltaNet de qwen35 y escala 1.0). El bundle suma 2.040.740.192 bytes (1,91 GiB) con 0 bytes de Per-Layer Embedding.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Lo que si describe son las mediciones en hardware real: TTFT de 180,7 ms sin cache, 84,38 tok/s de decodificacion en `batch=1` con decodificacion greedy (pico de 93,62 tok/s), media de 47,01 tok/s de decode y 469,97 tok/s de prefill en una traza de 13 horas con 212 peticiones y 392.429 tokens, y 41,25 tok/s con 1.189,5 tok/s de prefill tras aplicar la LoRA GUI de la version v1.6.0. Tambien declara 10/10 salidas JSON validas y 10/10 conformes a esquema en pruebas de grounding de interfaz sobre 10 fotogramas, con 6/10 en cajas correctas y latencias de 760-1.455 ms.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles sobre la base Qwen3.5-4B cuantizada.
- Entrada de audio nativa a 16 kHz mediante el encoder Whisper Base acoplado (pipeline `audio-text-to-text`).
- Salida de voz: la model card reporta respuestas WAV verbatim sobre el endpoint `/chat` y ficheros `tts_0000` (884 ms) y `tts_0001` (616 ms).
- Entrada de imagen con activacion verificada (`vision_ready: true`) mediante el projector Q8_0.
- Grounding de interfaz grafica: deteccion de elementos y devolucion de JSON conforme a esquema en menos de 1,5 s con la LoRA Skydive GUI v1.6.0.
- Adaptadores LoRA intercambiables para Audio+Vision y para GUI+Audio+Vision.
- Capacidad conversacional declarada en las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito ni capacidades agenticas multi-paso.

## Casos de uso

- Automatizacion de interfaz en movil o escritorio: la LoRA GUI v1.6.0 devuelve JSON conforme a esquema con 10/10 aciertos en validacion sobre 10 fotogramas y latencias de 760-1.455 ms, suficiente para bucles de accion de un solo paso en pantallas de telefono.
- Asistente de voz local en dispositivo: el bundle de 1,91 GiB cabe en un portatil de 4-6 GB de VRAM y procesa audio de entrada y salida sin salir del equipo, lo que permite dictado, resumen de notas de voz y conversacion hablada con coste 0 USD por peticion.
- Transcripcion y analisis de audio con contexto: Whisper Base en Q8_0 (79,2 MiB) transcribe, y el modelo de 4B resume o responde preguntas sobre el contenido con una ventana medida de 8.192 tokens.
- Descripcion y pregunta-respuesta sobre imagenes con audio combinado: el projector de vision y el de audio pueden usarse en la misma peticion, util para asistencia visual en escenarios donde el usuario dicta lo que ve.
- Despliegue en flotas de telefonos: la model card menciona pooling de telefonos y PC en un endpoint local (aitherium.com/pool); el tamano de 1,91 GiB y el requisito de 4-6 GB de VRAM lo hacen viable en hardware heterogeneo no reciente.
- Evaluacion de cuantizacion ternaria en investigacion: el checkpoint sirve como caso de estudio de PTQ2_A32 con rotacion Hadamard-128, comparable con checkpoints PTQ1_0 del mismo autor para medir perdida de calidad frente a compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Los unicos datos verificables son mediciones de runtime y de grounding declaradas por el autor en una NVIDIA GeForce RTX 5070 Laptop GPU de 12 GiB con `awzeal-d`, KV en fp16 y contexto de 8.192:

| Metrica | Valor reportado |
|---|---|
| Decodificacion `batch=1` greedy | 84,38 tok/s (pico 93,62 tok/s) |
| TTFT sin cache | 180,7 ms |
| Media en produccion (212 peticiones, 392.429 tokens) | 47,01 tok/s decode; 469,97 tok/s prefill |
| Decodificacion con LoRA GUI v1.6.0 | 41,25 tok/s (prefill 1.189,5 tok/s) |
| Grounding GUI (10 fotogramas) | 10/10 JSON valido; 10/10 esquema valido; 6/10 punto en bbox |
| VRAM de pesos residentes | 1,85 GiB (base 1,399 GiB + vision 345,4 MiB + audio 116,3 MiB) |

Estos numeros provienen de la model card del propio autor y no han sido replicados de forma independiente.

## Requisitos de hardware

- VRAM de inferencia: 1,85 GiB de pesos residentes segun el autor; el fichero base solo ocupa 1,40 GiB. Con KV en fp16 a 8.192 tokens y overhead del runtime, se necesita prever entre 4 y 6 GB de VRAM totales.
- GPU recomendadas por el autor: RTX 5070 Laptop de 12 GiB (con 6.321 MiB libres en la prueba con LoRA GUI).
- Hardware objetivo: telefonos y GPUs de portatil con 4-6 GB de VRAM; el modelo esta marcado como `on-device` y `phone-ai`.
- Runtime obligatorio: awzeal-core v1.6.0 (`awzeal-d`). La model card indica explicitamente que llama.cpp estandar no decodifica el tipo GGUF 145 ni los ficheros `.audioproj.gguf`, por lo que vLLM, Ollama y TGI no son opciones sin trabajo adicional de portado.
- Opciones alternativas del mismo autor para entornos mas limitados: la variante PTQ1_0 (CPU, WebCPU/WebGPU y 31,2 KB de WASM) y la variante de orquestacion de 1M de contexto.
- Latencia y throughput observados: TTFT de 180,7 ms, 47-84 tok/s en decodificacion segun configuracion y carga, y 760-1.455 ms para el grounder de interfaz.

## Comparativa con modelos similares

No hay datos de benchmarks del modelo que permitan una comparacion de calidad, por lo que la tabla se limita a dimensiones verificables de tamano, contexto y licencia. Las cifras de los modelos alternativos corresponden a sus fichas publicas y no se han medido de forma equivalente a las del autor.

| Modelo | Parametros | Contexto | Licencia | Runtime de inferencia | Notas |
|---|---|---|---|---|---|
| AitherBits-4B-v3-Omni | 4,21B | No disponible (pruebas a 8.192) | orrl-1.0 | awzeal-core v1.6.0 | 1,91 GiB con texto, audio y vision |
| AitherBits-4B-v2-PTQ1_0 | Base 4B | No disponible | orrl-1.0 (misma familia) | CPU, WebGPU, WASM | Variante PTQ1_0 orientada a navegador, 31,2 KB de WASM |
| AitherCore-14B-Hadamard-PTQ2_A32 | 14B | No disponible | No disponible | awzeal-core | Variante densa de mayor tamano de la misma familia |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B (MoE) | Hasta 1M segun la model card citada | No disponible | awzeal-core | Orientado a agentes y contexto largo; requiere GPU de 12-32 GB |
| Qwen/Qwen3.5-4B | 4B | No disponible | Licencia del modelo base | llama.cpp, vLLM y otros con soporte nativo | Modelo base sin adaptaciones de audio, vision ni cuantizacion ternaria |

## Limitaciones y advertencias

- Dependencia fuerte del runtime: sin awzeal-core v1.6.0 el checkpoint no es utilizable; llama.cpp estandar no lee el tipo GGUF 145 ni los ficheros `.audioproj.gguf`, y no se documenta soporte en vLLM, TGI ni Ollama.
- Solo ingles: la etiqueta `language` del Hub y la model card declaran exclusivamente `en`, sin cobertura multilingue.
- Contexto no documentado: aunque los metadatos de la familia Qwen3.5 son conocidos, la model card no fija la ventana de contexto del checkpoint y las mediciones se hicieron a 8.192 tokens.
- Riesgo de alucinacion no evaluado: no hay benchmarks de calidad ni de fidelidad; en un modelo de 4B cuantizado a ternario el riesgo de degradacion respecto al base Qwen3.5-4B no esta cuantificado.
- Cuantizacion con perdida: PTQ2_A32 es una cuantizacion post-entrenamiento agresiva; la model card no aporta comparacion numerica frente a fp16 o Q8_0.
- Precision limitada en grounding: 6/10 de puntos dentro de la bbox implica que los formatos JSON y esquema pueden ser validos aunque la coordenada sea incorrecta.
- Licencia restrictiva y poco habitual: `orrl-1.0` con `license: other`; no se documentan los terminos de uso comercial en la informacion disponible, por lo que debe revisarse el fichero LICENSE antes de cualquier despliegue en produccion.
- Metricas no independientes: todos los datos de rendimiento y grounding proceden del propio autor en un unico equipo.
- Idiomas y tipos de audio: se declara entrada de audio a 16 kHz; no se especifican formatos, duraciones maximas ni limites de tamano de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del runtime: https://github.com/Aitherium/awzeal-core
- Release awzeal-core v1.6.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.6.0
- Registro de mediciones ("Omni Receipts"): https://omni.a30.run/
- Pool de dispositivos locales: https://aitherium.com/pool
- Variante PTQ1_0 para CPU y navegador: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Variante MoE de orquestacion: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Variante MoE v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante densa 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Fichero de licencia: LICENSE en el repositorio del modelo
