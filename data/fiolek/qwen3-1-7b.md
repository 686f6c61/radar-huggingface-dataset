# fiolek/Qwen3-1.7B

## Resumen

`fiolek/Qwen3-1.7B` es un repositorio de Hugging Face que redistribuye variantes LiteRT-LM del modelo base `Qwen/Qwen3-1.7B` de Alibaba Qwen, optimizadas para generacion de texto en dispositivo (on-device). El modelo original es un transformer denso de 1.700 millones de parametros con 4.096 tokens de contexto por defecto y licencia Apache 2.0, disenado para tareas de razonamiento, codigo y conversacion multilingue.

La particularidad de este repositorio es el formato de pesos: ficheros `.litertlm` exportados mediante LiteRT Torch (`litert-torch`) y cuantizados con AI Edge Quantizer, con recetas de cuantizacion mixta (INT8 dinamico con activaciones FP32, o INT4 por bloques de 32 con activaciones FP32). Esto permite ejecutar el modelo en moviles Android (Pixel 8a, Galaxy S26) mediante LiteRT-LM 0.18.0 o superior, con rendimientos medidos de hasta 38,8 tokens/s en decodificacion y 2.064 tokens/s en prefill sobre GPU OpenCL.

Es relevante ahora porque demuestra la viabilidad de llevar un LLM de 1,7B con modo de razonamiento y tool calling a hardware de consumo movil, sin depender de la nube, usando un runtime especifico de Google AI Edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens por defecto en metadatos; exportado con cache de 32.768 tokens |
| Tipos de cuantizacion | dynamic_wi8_afp32 (INT8 por canal, activaciones FP32); dynamic_wi4b32_afp32 (INT4 por bloques de 32, activaciones FP32) |
| Idiomas soportados | ingles (segun metadatos del repo); el modelo base Qwen3 soporta multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

Artefactos disponibles:

| Fichero | Receta de cuantizacion | Contexto | Tamano |
|---|---|---:|---:|
| `Qwen3_1.7B.litertlm` | dynamic_wi8_afp32, GPU composite ops | 4096 | 1674 MiB |
| `Qwen3-1.7B_dynamic_wi4b32_afp32.litertlm` | dynamic_wi4b32_afp32 | 4096 | 932 MB |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3-1.7B` es un transformer denso de la familia Qwen3, con 1.700 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de arquitectura especificas mas alla de las propias de Qwen3 (RMSNorm, QK-norm, RoPE, SwiGLU).

La conversion a LiteRT-LM se realizo con LiteRT Torch (`export_hf`, commit `0a81bf6f3`) aplicando `--apply_gpu_composites=True`, lo que convierte RMSNorm, QK-norm y RoPE, atencion, SwiGLU y la actualizacion de la KV-cache en operaciones compuestas para la ruta GPU de LiteRT-LM, ademas de fusionar las proyecciones QKV y Gate/Up. La cuantizacion se hizo con AI Edge Quantizer. El fichero INT8 se exporto con longitudes de prefill 128 y 1024 y una cache de 32.768 tokens (`--cache_length=32768`), aunque el contexto por defecto en metadatos es de 4.096 tokens. Incluye la configuracion oficial `qwen3` de LiteRT-LM: el modo de razonamiento esta activado salvo que `enable_thinking` sea falso, el razonamiento se emite por el canal de pensamiento y las llamadas a herramientas se parsean en el runtime.

## Capacidades

- Generacion de texto en ingles (idioma declarado en metadatos).
- Razonamiento con modo de pensamiento activable o desactivable mediante `enable_thinking`.
- Soporte de tool calling / function calling gestionado por el runtime LiteRT-LM.
- Capacidades multilingues heredadas del modelo base Qwen3 (no verificadas en este repo).
- Ejecucion en dispositivo (movil Android) con ruta GPU (OpenCL) y CPU.
- No se documentan capacidades de vision ni audio en este repositorio.

## Casos de uso

- Asistente conversacional en movil sin conexion: el modelo puede ejecutarse localmente en un Pixel 8a o Galaxy S26 con LiteRT-LM, gestionando conversaciones multi-turno con hasta 4.096 tokens de contexto por defecto, lo que evita enviar datos del usuario a la nube.
- Razonamiento y resolucion de problemas en el borde: con `enable_thinking` activado, el modelo emite su cadena de razonamiento por el canal de pensamiento, util para tareas de matematicas o logica en aplicaciones sin conectividad.
- Integracion en aplicaciones Android mediante Edge Gallery: el fichero `.litertlm` (932 MB en INT4 o 1.674 MiB en INT8) se importa desde Hugging Face o por ADB, permitiendo prototipar rapidamente asistentes locales.
- Tool calling en agentes ligeros: el runtime LiteRT-LM parsea las llamadas a herramientas, lo que permite construir agentes de un solo paso en movil que consulten APIs locales o del sistema.
- Generacion de codigo asistida en el editor movil: con 1,7B de parametros y tool calling, puede integrarse en editores o asistentes de codigo en Android para autocompletado y explicaciones.
- Clasificacion y resumen de texto en dispositivo: para procesar notas, mensajes o documentos cortos localmente, con cuantizacion INT4 que reduce el peso a 932 MB y permite decodificacion a 38,8 tokens/s en GPU.

## Benchmarks y rendimiento

Rendimiento medido en el repo (Galaxy S26, LiteRT-LM 0.19.0, GPU OpenCL, 2026-10-29):

| Fichero | Prefill (tok/s) | Decode (tok/s) | Contexto |
|---|---:|---:|---:|
| `Qwen3-1.7B_dynamic_wi8_afp32_gpu_composites.litertlm` | 2.064 | 29,7 | 1.024 tok prefill |
| `Qwen3_1.7B.litertlm` (anterior, rev. `d6678881`) | 516 | 15,4 | 1.024 tok prefill |
| `Qwen3-1.7B_dynamic_wi4b32_afp32.litertlm` | 1.187 | 38,8 | 1.024 tok prefill |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM en movil: con prompt de 1.355 tokens, 256 tokens de decodificacion y KV-cache de 2.048 tokens, el pico de RSS (VmHWM) de `litert_lm_advanced_main` fue de 3.254-3.267 MiB con el fichero nuevo en Pixel 8a y 3.408-3.460 MiB en Galaxy S26; con el fichero anterior fueron 2.776-3.080 MiB y 2.853-3.109 MiB respectivamente.
- GPU recomendadas: GPU OpenCL en Android (Galaxy S26, Pixel 8a). En Mac, la revision `d6678881` fallo por shaders WebGPU que no compilaban en LiteRT-LM 0.18.1.
- No cabe en GPU de consumo de escritorio en formato `.litertlm`; para escritorio habria que usar el modelo base Qwen3-1.7B en GGUF/safetensors con llama.cpp, vLLM o TGI.
- Opciones de despliegue: `litert-lm` CLI (0.18.0+; la ruta GPU de `Qwen3_1.7B.litertlm` requiere 0.19.0+), app Edge Gallery en Android, y Python con `litert-lm` y `huggingface_hub`.
- Latencia y throughput: segun la tabla de benchmarks anterior (hasta 38,8 tok/s en decodificacion INT4 y 2.064 tok/s en prefill INT8 en Galaxy S26).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| fiolek/Qwen3-1.7B (este repo) | 1,7B | 4.096 (exportado con cache 32.768) | Apache 2.0 | `.litertlm` on-device |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en este repo | Apache 2.0 | safetensors |
| Llama 3.2 1B | 1,2B | no disponible | Llama 3.2 Community License | safetensors, GGUF |
| Gemma 3 1B | 1B | no disponible | Gemma Terms of Use | safetensors, GGUF |

La ventaja diferencial de este repositorio frente a los modelos base es el formato `.litertlm` con operaciones compuestas para GPU movil y cuantizacion mixta INT8/INT4, que reduce el tamano a 932 MB-1.674 MiB y permite ejecucion en dispositivo con LiteRT-LM.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion comunitaria.
- Solo se declara ingles como idioma soportado en los metadatos, aunque el modelo base Qwen3 es multilingue; el comportamiento multilingue no esta verificado en esta conversion.
- El contexto por defecto en metadatos es de 4.096 tokens, muy inferior a la cache exportada de 32.768 tokens; hay que configurarlo explicitamente si se necesita mas contexto.
- La ruta GPU de `Qwen3_1.7B.litertlm` exige LiteRT-LM 0.19.0 o superior; en 0.18.1 fallo en Mac por shaders WebGPU que no compilan.
- El consumo de memoria en CPU es elevado: mas de 3 GiB de RSS con prompts de ~1.355 tokens y KV-cache de 2.048 tokens.
- Riesgo de alucinacion propio de un modelo de 1,7B; no se han publicado evaluaciones de calidad.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base Qwen3 tiene su propia licencia Apache 2.0 enlazada en el repo.
- El repositorio `fiolek/Qwen3-1.7B` es una redistribucion; los ficheros originales parecen venir de `litert-community/Qwen3-1.7B`, por lo que conviene verificar la procedencia y las actualizaciones en el repo original.

## Enlaces

- Repositorio: https://huggingface.co/fiolek/Qwen3-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Repositorio LiteRT-LM en Hugging Face (referenciado en la model card): https://huggingface.co/litert-community/Qwen3-1.7B
- Edge Gallery (Google Play): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Edge Gallery (GitHub releases): https://github.com/google-ai-edge/gallery/releases
- Edge Gallery Wiki: https://github.com/google-ai-edge/gallery/wiki
