# litetune/qwen3-0.6b-litert-lm

## Resumen
`litetune/qwen3-0.6b-litert-lm` es la conversion del modelo base `Qwen/Qwen3-0.6B` a ficheros `.litertlm` para ejecucion en dispositivo con LiteRT-LM 0.21.0. Lo publica litetune (version 0.13.1 de la herramienta de conversion), sobre el checkpoint `c1899de2` de Qwen. El objetivo no es entrenar un modelo nuevo, sino empaquetar un modelo de 0,6B parametros con cuantizacion int8 dinamica de pesos y activaciones en fp32 para que corra en CPU, GPU o NPU de telefonos y otros dispositivos edge.

Es relevante ahora porque cubre la brecha entre checkpoints de investigacion en safetensors y despliegue real en produccion movil: el repositorio ofrece un fichero int8 verificado contra el modelo original en transformers (float32) y cuatro variantes compiladas para NPU de Qualcomm Snapdragon (SM8550, SM8650, SM8750 y SM8850) via QAIRT 2.53.0. El paquete incluye la plantilla de chat y no requiere infraestructura de servidor.

El repo ocupa 3,9 GB y cada `model.litertlm` ronda los 771-782 MB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-0.6B) |
| Parametros totales | 0,6B (segun nombre del modelo y base_model Qwen/Qwen3-0.6B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible para el modelo base; en los ficheros NPU el KV cache compilado es de 1024 posiciones y el prefill de 128 tokens |
| Tipos de cuantizacion | int8 dinamico de pesos con activaciones fp32 (`dynamic_wi8_afp32`) para CPU/GPU; variantes NPU compiladas con QAIRT 2.53.0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); ficheros int8 de ~771 MB y NPU de ~780 MB |

## Arquitectura y entrenamiento
Este repositorio no entrena un modelo: convierte y cuantiza `Qwen/Qwen3-0.6B` (checkpoint en la revision `c1899de2`) con litetune 0.13.1 a bundles `.litertlm` para LiteRT-LM 0.21.0. La arquitectura subyacente es la del Qwen3-0.6B original; la informacion proporcionada no detalla capas, atencion ni dimensiones.

El proceso de conversion incluye una receta de cuantizacion `dynamic_wi8_afp32` (pesos int8, activaciones fp32) para el path CPU/GPU y compilaciones especificas para NPU de Qualcomm via QAIRT 2.53.0, con `litert-lm-builder 0.22.0.dev20261221` y `ai-edge-litert 2.6.0.dev20261221` (builds nightly). La validacion (`litetune verify`) compara las respuestas del fichero convertido con el modelo original en transformers en float32 sobre filas retenidas de una tarea de emociones a seis clases, con la plantilla de chat sin modo thinking; comprueba primero respuestas no vacias ni degeneradas y luego la coincidencia exacta del texto. Los ficheros NPU no se han ejecutado en dispositivo: el backend CPU/GPU de LiteRT-LM no puede ejecutar el grafo compilado.

## Capacidades
- Generacion de texto conversacional con plantilla de chat incluida en el bundle y aplicada por el runtime.
- Instrucciones en una tarea de clasificacion de emociones verificada (seis clases) sobre el fichero int8.
- Soporte de conversaciones multi-turno mediante `create_conversation()` en la API Python de `litert_lm`.
- Ejecucion en dispositivo en Android, iOS, web y Flutter a traves de LiteRT-LM.
- Despliegue con backend CPU y GPU; las variantes NPU apuntan a aceleracion en Snapdragon.
- Fine-tuning sobre datos propios mediante litetune (documentado en litetune.dev).
- Tool calling, agentes, matematicas, codigo, vision o audio: no consta en la informacion proporcionada.

## Casos de uso
- Clasificacion ligera de emociones o sentimiento en movil: el bundle verificado responde a instrucciones del tipo "responde con una de seis palabras de emocion", lo que permite integrarlo en apps offline de bienestar o analisis de feedback sin enviar texto a la nube.
- Asistente conversacional offline en apps Android e iOS: la API `Engine`/`create_conversation` de `litert_lm` permite mantener hilos con contexto de hasta 1024 posiciones en las variantes NPU, adecuado para respuestas breves y locales.
- Autocompletado o sugerencias de texto en editores moviles: el fichero int8 de ~771 MB cabe en memoria de un telefono de gama media-alta y no exige red.
- Prototipado rapido de chat en Flutter o web con LiteRT-LM: el bundle lleva la plantilla de chat y se carga en una linea (`litert-lm run ./int8/model.litertlm`), lo que acelera demos sin backend.
- Evaluacion academica de cuantizacion en dispositivo: la comparacion verificada contra transformers float32 en filas retenidas sirve como linea base para medir perdida de calidad al desplegar.
- Inferencia privada en entornos sin conectividad: casos de salud, educacion o campo con requisitos de no salida de datos, al ejecutarse localmente en NPU o CPU.
- Benchmark de NPUs Snapdragon: las cuatro carpetas compiladas para SM8550/8650/8750/8850 permiten comparar rendimiento entre generaciones de SoC con QAIRT 2.53.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (solo consta que `litetune verify` paso en los ficheros CPU/GPU sobre una tarea de emociones con coincidencia exacta, sin cifras).

## Requisitos de hardware
- VRAM/RAM: cada fichero `.litertlm` pesa entre ~771 MB (int8) y ~782 MB (NPU), por lo que el espacio de pesos ronda los 0,77-0,78 GB; los requisitos de memoria de trabajo dependen del prefill (128 tokens) y del KV cache (1024 posiciones) en el caso NPU.
- GPUs: no aplica en sentido estricto, al tratarse de LiteRT-LM en dispositivo; no se indican modelos de GPU de datacenter.
- Cabe en hardware consumer movil: si, en telefonos con Snapdragon SM8550, SM8650, SM8750 o SM8850 para las variantes NPU; la variante int8 puede ir en CPU/GPU del dispositivo.
- Opciones de despliegue: LiteRT-LM 0.21.0 (`pip install litert-lm==0.21.0`, `litert-lm run ./int8/model.litertlm`), API Python `litert_lm.Engine` con backend CPU o GPU, y runtime LiteRT-LM en Android, iOS, web y Flutter.
- Latencia y throughput: no disponibles; las variantes NPU no se han ejecutado en dispositivo.
- Advertencia de ventana: prompts de mas de 891 tokens renderizados quedan fuera de la calibracion de los ficheros NPU segun su `convert.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Estado |
|---|---|---|---|---|---|
| litetune/qwen3-0.6b-litert-lm | 0,6B | 1024 posiciones de KV en ficheros NPU; base no disponible | Apache 2.0 | `.litertlm` (LiteRT-LM) | Verificado en CPU/GPU, NPU no probado en dispositivos |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | Apache 2.0 | safetensors, transformers | Modelo original |
| Otras conversiones de Qwen3-0.6B a GGUF | 0,6B | no disponible | Apache 2.0 (base) | GGUF, llama.cpp/Ollama | no disponible en la informacion proporcionada |
| Otros modelos Gemma de litetune para LiteRT-LM | no disponible | no disponible | no disponible | `.litertlm` | Mencionados en MEASUREMENTS.md |

## Limitaciones y advertencias
- Las cuatro variantes NPU no se han ejecutado en dispositivo: el backend CPU/GPU de LiteRT-LM no ejecuta el grafo compilado y `litetune verify` no pudo medir su calidad en runtime.
- Los ficheros NPU se compilan con builds nightly (`litert-lm-builder 0.22.0.dev20261221`, `ai-edge-litert 2.6.0.dev20261221`) y QAIRT 2.53.0: versiones no estables que pueden cambiar.
- Ventana de contexto limitada en NPU: prefill de 128 tokens y KV cache de 1024 posiciones; no se deben servir prompts de mas de 891 tokens renderizados.
- La verificacion cubre una unica tarea (clasificacion de emociones en seis clases) con coincidencia exacta y modo thinking desactivado; no mide razonamiento, codigo, matematicas ni multilingue.
- Licencia Apache 2.0 con aviso de que los ficheros son modificaciones (convertidos y cuantizados) del checkpoint original; conservar el aviso de licencia en redistribuciones.
- No se detallan idiomas soportados ni sesgos; el rendimiento real en produccion debe medirse en el dispositivo destino.
- Riesgo de alucinacion y degradacion por cuantizacion int8 no cuantificado con cifras en la informacion dada.

## Enlaces
- Hugging Face: https://huggingface.co/litetune/qwen3-0.6b-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Documentacion de verify: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Mediciones (MEASUREMENTS.md): https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#a-fourth-family-and-the-first-that-is-not-gemma
- Uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- LiteRT-LM API overview: https://developers.google.com/edge/litert-lm/api_overview
- Sitio de litetune: https://litetune.dev
