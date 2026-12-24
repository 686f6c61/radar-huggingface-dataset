# mlboydaisuke/Oc-e-Non-v1-LiteRT

## Resumen

Oc-e-Non-v1-LiteRT es una conversión a formato LiteRT-LM del modelo p-e-w/Oc-e-Non-v1, un derivado de Qwen3-4B-Instruct-2507 afinado para responder con la mitad de palabras (estilo "terse"). La conversión la publica mlboydaisuke y está pensada para ejecución en dispositivo (Android, macOS) mediante el runtime LiteRT-LM de Google, no para servidores con vLLM/TGI.

El modelo base tiene 4.000 millones de parámetros en arquitectura Qwen3 (transformer denso) sin modo de razonamiento ("thinking mode"). Se distribuye en dos ficheros `.litertlm`: uno con cuantización mixta INT4 en bloques de 32 para capas lineales (3,05 GB, más rápido en GPU) y otro en INT8 por canal (4,06 GB, más fiel al original). Ambos fijan la ventana de contexto en 4.096 tokens.

Su relevancia práctica es acotada pero concreta: demuestra la tubería `litert-torch` + `ai-edge-quantizer` desde un checkpoint bf16 de Hugging Face hasta un artefacto ejecutable en móvil con decodificación de ~18 tok/s en GPU de Galaxy S26 y ~222 tok/s de prefill. La licencia Apache 2.0 cubre tanto el original como el derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507), sin modo de razonamiento |
| Parametros totales | 4B (heredados de Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (prompt + respuesta + turnos previos), fijada en ambos ficheros |
| Tipos de cuantizacion | Mixed INT4 (bloques de 32) + int8 en tabla de tokens y capa de salida con activaciones fp16; INT8 por canal con activaciones fp32 |
| Idiomas soportados | ingls (`en`) declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), dos ficheros: `oc_e_non_v1_mixed_int4b32_fp16act_ekv4096.litertlm` (3,05 GB) y `oc_e_non_v1_int8_ekv4096.litertlm` (4,06 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507 (transformer denso de 4B parámetros), reafinado por p-e-w con la herramienta Heretic para acortar la longitud media de respuesta a aproximadamente la mitad. La model card de p-e-w reporta ese efecto, pero no se informan en la información disponible los datos exactos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO o similares). El modelo base no incorpora modo de razonamiento, por lo que no genera trazas de pensamiento.

La conversión a LiteRT-LM usa `litert-torch 0.10.0` (exportación `export_hf` con composites GPU) y `ai-edge-quantizer 0.10.1` para las cuantizaciones INT8 por canal e INT4 en bloques de 32. La metadata se toma de la configuración Qwen3 de LiteRT-LM 0.19.1 con tres ajustes: sampler del checkpoint (top-k 20, top-p 0.8, temperatura 0.7), `<|endoftext|>` como segundo token de parada y eliminación del canal de pensamiento. El tokenizador es el `tokenizer.json` del checkpoint sin modificaciones.

## Capacidades

- Generación de texto en inglés con respuestas deliberadamente breves.
- Razonamiento básico y matemáticas elementales (ej. GSM8K, primer centenar de problemas).
- Generación de código corto (la model card menciona una función Python que calcula `fib(n)` en la evaluación).
- Ventana de 4.096 tokens suficiente para diálogos multi-turno cortos y prompts moderados.
- No dispone de modo de razonamiento ("thinking mode").
- No se reporta soporte de tool calling ni function calling.
- No se reporta soporte de agentes ni de visión/audio.
- Se ejecuta en dispositivo mediante el runtime LiteRT-LM (Android y macOS).

## Casos de uso

- Asistentes en móvil sin conectividad: el fichero Mixed INT4 de 3,05 GB cabe en memoria de dispositivos de gama alta y decodifica a 18 tok/s en GPU de Galaxy S26, apto para respuestas curadas fuera de la nube.
- Sistemas de preguntas y respuestas cortas en inglés: el estilo "terse" reduce tokens generados y latencia percibida, útil en interfaces de atención rápida.
- Extracción de campos y resúmenes breves en pipelines on-device: la ventana de 4.096 tokens cubre documentos de una o dos páginas.
- Prototipado de modelos cuantizados con LiteRT-LM: sirve como ejemplo reproducible (`REPRODUCE.md`) para verificar la tubería `litert-torch` + `ai-edge-quantizer`.
- Aplicaciones de educación/formación con verificación de respuestas: útil cuando priman respuestas directas y breves por delante de explicaciones extensas.
- Asistente de código muy acotado (autocompletado y utilidades): la evaluación en GSM8K y el ejemplo de `fib(n)` muestran cierta capacidad algorítmica, suficiente para snippets cortos.

## Benchmarks y rendimiento

Evaluación comparativa frente al modelo original en Transformers (float32, CPU de Mac) y LiteRT-LM 0.19.2 sobre Apple M4 Max:

| Fichero | Backend | 12 preguntas: mismo veredicto | Recuerdo a 3 turnos | GSM8K (primeros 100) |
|---|---|---:|---|---:|
| Original (Transformers) | — | — | pasa | 85 |
| Mixed INT4 | GPU | 11 / 12 | pasa | 80 y 88 |
| Mixed INT4 | CPU | 11 / 12 | pasa | — |
| INT8 | GPU | 12 / 12 | pasa | 87 |
| INT8 | CPU | 12 / 12 | pasa | — |

En móvil (`litert_lm_advanced_main`, LiteRT-LM 0.19.0), primeras 8 de las 12 preguntas: 8/8 en Pixel 11 Pro (GPU y CPU) para ambos ficheros y 8/8 en Galaxy S26 con Mixed INT4 GPU.

Rendimiento en Galaxy S26 (SM-S942Q, Android 16), 1.024 tokens de prefill y 256 de decode:

| Fichero | Backend | Prefill (tok/s) | Decode (tok/s) | Time to first token | Pico VmHWM |
|---|---|---:|---:|---:|---:|
| Mixed INT4 | GPU | 222,1 | 18,1 | 4,7 s | 1,73 GB |
| INT8 | GPU | 119,5 | 12,8 | 8,7 s | 1,14 GB |
| Mixed INT4 | CPU | 36,1 | 9,1 | 28,5 s | 6,23 GB |
| INT8 | CPU | 79,5 | 7,4 | 13,1 s | 7,16 GB |

A `--max_num_tokens=4096` (contexto completo), dos ejecuciones adicionales de Mixed INT4 en GPU decodificaron 17,91 y 18,26 tok/s. Mediciones completas en `MEASUREMENTS.md` del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: 3,05 GB para Mixed INT4 y 4,06 GB para INT8 en disco; pico medido en Galaxy S26 de 1,73 GB (Mixed INT4 GPU), 1,14 GB (INT8 GPU), 6,23 GB (Mixed INT4 CPU) y 7,16 GB (INT8 CPU) — `VmHWM` no incluye la memoria asignada por el driver GPU.
- GPUs/dispositivos validados: Galaxy S26 (Android 16), Pixel 11 Pro, Apple M4 Max (macOS). No se han probado terminales con 8 GB de memoria.
- Consumer GPU de escritorio (RTX 4090, etc.): no reportado en la información disponible; el runtime objetivo es LiteRT-LM, no vLLM/TGI.
- Despliegue: `litert-lm` (PyPI 0.21.0 requiere Python 3.11+; probado en LiteRT-LM 0.19.0 Android y 0.19.2 Mac), comando `litert-lm run --from-huggingface-repo ... --backend gpu`.
- Latencia/throughput: ver tabla anterior (prefill 36,1–222,1 tok/s, decode 7,4–18,1 tok/s según fichero y backend en Galaxy S26).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Oc-e-Non-v1-LiteRT (este repo) | 4B | 4.096 | Q&A breve en inglés on-device | Apache 2.0 | Hugging Face, formato `.litertlm` |
| p-e-w/Oc-e-Non-v1 (original) | 4B | no disponible en esta ficha | Q&A breve en inglés | Apache 2.0 | Hugging Face, checkpoint bf16 |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Instrucción general | Apache 2.0 | Hugging Face, safetensors |
| Otros 4B para móvil en INT4 | 4B | varía | Instrucción general | varía | no disponible (no se listan en el material) |

La diferencia-clave entre los tres primeros es el runtime/estilo: este repo está empaquetado para LiteRT-LM y hereda el estilo "terse" del derivado de p-e-w; los otros dos son checkpoints de Transformers orientados a servidor. No se mencionan otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Idioma único declarado: inglés; el comportamento en otros idiomas no está documentado.
- Contexto fijo de 4.096 tokens en ambos ficheros: prompts largos pueden truncarse o degradar el rendimiento.
- El fichero Mixed INT4 falló en la pregunta 10 de las 12 evaluadas (reportó `fib(10)=10` en vez de 55 pese a escribir la función correcta). Uso del INT8 si prima fidelidad al original.
- El sampler GPU por defecto de LiteRT-LM en Mac (`sampler_handles_input`) produce respuestas greedy no deterministas entre ejecuciones sobre prompts largos; se documentan dos ejecuciones con 80 y 88 en GSM8K y coincidencia total en solo 39 de 100 respuestas.
- Descargas incompletas: el CLI de litert-lm puede reutilizar ficheros truncados en caché sin verificar tamaño; síntoma: bus error (código 138) o log `too large for file size`. Borrar el fichero y reintentar.
- No validado en dispositivos de 8 GB de memoria.
- No dispone de modo de razonamiento, tool calling, visión ni audio documentados.
- Licencia Apache 2.0 permitida para uso comercial, pero conviene revisar la heredada de Qwen3-4B-Instruct-2507 (enlazada en el repo) por si hay condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Oc-e-Non-v1-LiteRT
- Modelo base: https://huggingface.co/p-e-w/Oc-e-Non-v1
- Modelo raíz: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic (herramienta de refinado): https://heretic-project.org
- Receta de conversión reproducible: https://github.com/john-rocky/hf-to-litertlm/blob/main/REPRODUCE.md#oc-e-non-v1--a-qwen3-4b-instruct-2507-derivative-as-int8-and-mixed-int4-files-from-one-export-with-the-released-litert-torch-0100-gpu-composites-for-litert-lm-019-2026-11-15
- Mediciones detalladas: `MEASUREMENTS.md` en el repositorio del modelo en Hugging Face
