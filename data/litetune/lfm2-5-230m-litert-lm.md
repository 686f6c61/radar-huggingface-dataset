# litetune/lfm2.5-230m-litert-lm

## Resumen

LFM2.5-230M for LiteRT-LM es una conversión cuantizada para ejecución en dispositivo del modelo `LiquidAI/LFM2.5-230M`, publicado por el usuario `litetune`. Se trata de un modelo de generación de texto de 230 millones de parámetros, afinado para instrucciones, perteneciente a la familia LFM2.5 de Liquid AI, disenada para despliegue on-device. El repositorio ofrece cuatro paquetes `.litertlm` (fp32, fp16, int8 e int4) que comparten recipiente y pueden ejecutarse tanto en CPU como en GPU dentro del runtime LiteRT-LM 0.21.0.

El modelo original soporta una ventana de contexto de 32.768 tokens y una arquitectura híbrida propia de LFM2.5. La conversión realizada por litetune preserva el comportamiento del modelo original en el test de clasificación de emociones (dataset `dair-ai/emotion`), salvo en la variante int4, cuyo rendimiento en esa prueba aumenta de forma clara. El tamaño de los paquetes oscila entre 169 MB (int4) y 1,19 GB (fp32), lo que facilita integrarlo en apps móviles, web o escritorio.

Su relevancia actual radica en que permite ejecutar un modelo instructivo de 230M con 32K de contexto directamente en hardware de consumo o en entornos embebidos mediante LiteRT-LM, un runtime optimizado para Apple Silicon, Android, iOS y web, sin depender de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | híbrida LFM2.5 (familia original de Liquid AI); detalles completos no disponibles en la información proporcionada |
| Parámetros totales | 230M (según nombre e ID del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | fp32, fp16 (`weight_only_wf16_afp32`), int8 (`dynamic_wi8_afp32`), int4 (`dynamic_wi4b32_afp32` con GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia `other`, nombre `lfm1.0`) |
| Formato de pesos | `.litertlm` (LiteRT-LM 0.21.0) |

## Arquitectura y entrenamiento

No se proporcionan detalles detallados del entrenamiento en la información disponible. Se sabe que el modelo original es `LiquidAI/LFM2.5-230M`, un modelo de 230M de parámetros de la familia LFM2.5 de Liquid AI, de tipo híbrido y textosolo, afinado para instrucciones. No se indican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de este repositorio es de conversión y cuantización: litetune 0.13.2 transforma el modelo original (revisión `40cb2ad3`) en cuatro paquetes `.litertlm` verificados con LiteRT-LM 0.21.0. Antes de medir, `litetune verify` comprueba que cada fichero responde (sin respuestas vacías, repetidas ni con tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt. La cuantización int4 emplea GPTQ además de la receta `dynamic_wi4b32_afp32`.

## Capacidades

- Generación de texto en modo instrucción (el bundle incluye su propia plantilla de chat).
- Conversación multi-turno usando la API `create_conversation` de LiteRT-LM.
- Clasificación y tareas de razonamiento ligero como se observa en el test de emociones.
- Ejecución on-device tanto en CPU como en GPU mediante LiteRT-LM.
- Integración en apps de Android, iOS, web y Flutter (documentado por litetune).
- Soporte de tool calling, agentes y reasoning multi-paso no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio) no indicadas.
- Idiomas soportados no disponibles.

## Casos de uso

- Clasificación de texto en apps móviles: el modelo puede etiquetar sentencias cortas (por ejemplo, emociones) on-device con los paquetes int8 o int4, sin enviar datos a la nube; el test del autor muestra 39,3 % (int8 CPU) y 49 % (int4 CPU) en clasificación de emociones con instrucción directa.
- Asistente local en escritorio o Apple Silicon: ejecutar el modelo en modo chat con respuesta a instrucciones mediante GPU en Apple M5 Pro usando LiteRT-LM.
- Privacidad en aplicaciones sensibles: al ejecutarse íntegramente en el dispositivo, permite procesar texto del usuario sin salida de datos.
- Aplicaciones web o móviles con requisitos de tamaño estrictos: el paquete int4 (169 MB) o int8 (305 MB) cabe en binarios y almacenamientos limitados, permitiendo autocompletado, resúmenes o reformulación de textos.
- Prototipado rápido de prompts: `litert-lm run --from-huggingface-repo` permite probar prompts en una línea para validar ideas antes de integrar el modelo.
- Filtrado o preprocesado local en pipelines: generar etiquetas o transformaciones previas a pasos más costosos, aprovechando la ventana de 32K tokens para procesar documentos largos.
- Evaluación comparativa de cuantizaciones: útil como modelo de referencia de 230M para medir calidad y latencia entre fp32/fp16/int8/int4 en distintos backends.

## Benchmarks y rendimiento

El autor publica una única evaluación: clasificación en `dair-ai/emotion` (1.000 frases, respuesta exacta entre seis emociones: sadness, joy, love, anger, fear, surprise) comparando cada cuantización con el modelo original en float32 en Transformers.

| Modelo | Precisión CPU | Δ vs original CPU | Precisión GPU | Δ vs original GPU |
|---|---|---|---|---|
| Original (Transformers fp32) | 38,8 % | — | 38,8 % | — |
| `fp32/` | 38,8 % | sin diferencia clara | 38,8 % | sin diferencia clara |
| `fp16/` | 38,8 % | sin diferencia clara | 38,8 % | sin diferencia clara |
| `int8/` | 39,3 % | sin diferencia clara (+0,5 pts) | 39,0 % | sin diferencia clara (+0,2 pts) |
| `int4/` | 49,0 % | +10,2 pts, claramente superior | 50,8 % | +12,0 pts, claramente superior |

Detalle de la verificación (`original − fichero`, intervalo del 95 % con Tango, 1.000 filas):

| Carpeta | Receta | Bytes | Bytes (aprox.) | Original − fichero, CPU, 95 % | ¿Claro? | Original − fichero, GPU, 95 % | ¿Claro? |
|---|---|---|---|---|---|---|---|
| `fp32/` | ninguna (float32) | 1.189.417.040 | 1,19 GB | +0,0000 [−0,0038; +0,0038] | no | +0,0000 [−0,0038; +0,0038] | no |
| `fp16/` | `weight_only_wf16_afp32` | 596.021.344 | 596 MB | +0,0000 [−0,0038; +0,0038] | no | +0,0000 [−0,0038; +0,0038] | no |
| `int8/` | `dynamic_wi8_afp32` | 304.730.032 | 305 MB | −0,0050 [−0,0164; +0,0059] | no | −0,0020 [−0,0079; +0,0029] | no |
| `int4/` | `dynamic_wi4b32_afp32`, GPTQ | 169.447.552 | 169 MB | −0,1020 [−0,1276; −0,0775] | sí | −0,1200 [−0,1472; −0,0939] | sí |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: por tamaño del fichero, fp32 ~1,19 GB, fp16 ~596 MB, int8 ~305 MB e int4 ~169 MB (sin contar overhead del runtime).
- GPU recomendadas: probado con éxito en Apple M5 Pro (CPU y GPU) con LiteRT-LM 0.21.0. Otras GPU no documentadas en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño los paquetes caben en cualquier GPU moderna; el autor solo documenta Apple M5 Pro, no confirma modelos como RTX 4090 ni iGPU Android.
- Opciones de despliegue: LiteRT-LM 0.21.0 (Python API `litert_lm.Engine` con backends CPU/GPU y CLI `litert-lm run`), más guía de integración en Android, iOS, web y Flutter publicada por litetune. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Ejecución on-device |
|---|---|---|---|---|---|
| litetune/lfm2.5-230m-litert-lm | 230M | 32.768 | `.litertlm` (fp32/fp16/int8/int4) | LFM Open License v1.0 | Sí (LiteRT-LM, CPU/GPU) |
| LiquidAI/LFM2.5-230M (original) | 230M | 32.768 | safetensors (Transformers) | LFM Open License v1.0 | No optimizado para on-device (requiere runtime distinto) |
| Otras alternativas de 230M–300M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es de 230M de parámetros; en la prueba de clasificación de emociones alcanza solo ~38,8 % de precisión en el original, por lo que no es fiable como clasificador sin ajuste fino.
- No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que su calidad en razonamiento, código o matemáticas no está verificada.
- La cuantización int4 mejora de forma inesperada en la prueba publicada, pero eso mide "si la conversión cambia las respuestas" y no valida capacidades generales; conviene evaluar en la tarea real antes de producción.
- Idiomas soportados: no disponible; no se garantiza comportamiento multilingüe.
- Licencia: LFM Open License v1.0; consultar el fichero `LICENSE` del repositorio para restricciones de uso comercial antes de desplegar en producción.
- Compatibilidad verificada únicamente con LiteRT-LM 0.21.0 y no se documentan otros backends; cambios de versión del runtime pueden requerir reconversión.
- Riesgo de alucinación no medido en la información disponible.
- Este repositorio es una conversión tercera parte (usuario `litetune`); no está mantenido oficialmente por Liquid AI.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/lfm2.5-230m-litert-lm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Herramienta litetune: https://litetune.dev
- Ficha de LFM2.5-230M en litetune: https://litetune.dev/models/lfm2-5-230m
- Repositorio GitHub litetune: https://github.com/DenisovAV/litetune
- Documentación de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guía de integración en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Dataset de evaluación: https://huggingface.co/datasets/dair-ai/emotion
