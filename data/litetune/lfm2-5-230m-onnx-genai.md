# litetune/lfm2.5-230m-onnx-genai

## Resumen

LFM2.5-230M es un modelo de lenguaje de tipo texto, ajustado para instrucciones, perteneciente a la familia LFM2.5 de Liquid AI, disenada especificamente para despliegue en dispositivo. Este repositorio concreto, publicado por litetune, contiene el modelo base `LiquidAI/LFM2.5-230M` convertido y cuantizado para ONNX Runtime GenAI 0.20.0, con el objetivo de facilitar su ejecucion en CPU y en GPU mediante WebGPU dentro de aplicaciones locales.

El modelo base cuenta con 230 millones de parametros y una ventana de contexto de 32.768 tokens, una cifra poco habitual en modelos de este tamano y orientada a tareas que requieren contexto largo sin depender de la nube. Su relevancia actual radica en la combinacion de un modelo pequeno con formatos ONNX pre-cuantizados (fp32, fp16, int8 e int4) que reducen el peso hasta 189 MB, permitiendo inferencia en movil, escritorio y navegador.

La ficha se centra en la version ONNX publicada por litetune, que actua como capa de conversion y verificacion sobre el modelo original de Liquid AI. La informacion disponible proviene de la model card del repositorio y no incluye datos sobre el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | híbrida (familia LFM2.5 de Liquid AI); detalles de la arquitectura base no disponibles |
| Parametros totales | 230 millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp32, fp16, int8, int4 (en carpetas separadas segun hardware) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | ONNX (formato de runtime: onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM2.5-230M` pertenece a la familia LFM2.5 de Liquid AI, descrita en la model card como una familia de modelos hibridos disenados para despliegue en dispositivo. La model card no detalla la composicion interna de la arquitectura hibrida, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que esos datos se consideran no disponibles.

La aportacion de este repositorio es la conversion y cuantizacion del modelo base a ONNX Runtime GenAI 0.20.0, realizada con litetune 0.13.3 mediante `litetune convert onnx` y verificada con `litetune verify`. Se generan cinco carpetas segun el hardware de destino: `cpu-fp32`, `cpu-int4`, `webgpu-fp16`, `webgpu-int8` y `webgpu-int4`. Las carpetas `webgpu-fp16` y `webgpu-int8` activan `enableMatmulFp32Accumulation` en `genai_config.json` para que WebGPU acumule los MatMul en float32. Antes de medir, la verificacion comprueba que cada fichero responde (sin respuestas vacias, repetidas ni tokens especiales) y que el runtime y el modelo original tokenizan el prompt de forma identica.

## Capacidades

- Generacion de texto en modalidad solo texto, segun la model card.
- Modelo ajustado para instrucciones (instruction-tuned) dentro de la familia LFM2.5.
- Ventana de contexto de 32.768 tokens, adecuada para entradas largas.
- Ejecucion en dispositivo (CPU y WebGPU) mediante ONNX Runtime GenAI.
- Compatibilidad con el paquete Flutter `flutter_edge_ai_onnx` para las carpetas `cpu-*`.
- Soporte de chat mediante plantilla de conversacion (`apply_chat_template` en el ejemplo de la model card).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Clasificacion de texto en movil: la model card verifica el modelo con la tarea de clasificacion de emociones (`dair-ai/emotion`, seis clases), lo que demuestra que puede usarse para etiquetado de texto corto en dispositivo con carpeta `cpu-int4` (220 MB).
- Asistentes conversacionales locales en aplicaciones Flutter: mediante `flutter_edge_ai_onnx` se puede integrar el modelo en apps Flutter con las carpetas `cpu-*`, sin depender de servicios en la nube.
- Inferencia en navegador con WebGPU: las carpetas `webgpu-*` permiten ejecutar generacion de texto en el navegador usando WebGPU, con la carpeta `webgpu-int4` ocupando 189 MB.
- Aplicaciones de escritorio en CPU: la carpeta `cpu-fp32` (956 MB) ofrece una salida fiel al modelo original (38,8% frente a 38,8% en la prueba de emociones), adecuada cuando la precision prima sobre el tamano.
- Procesamiento de documentos largos en dispositivo: la ventana de 32.768 tokens permite resumir o analizar documentos extensos localmente en CPU o GPU, con `max_length` configurable en `onnxruntime_genai`.
- Prototipado rapido de pipelines ONNX Runtime GenAI: el ejemplo de la model card permite cargar el modelo y generar tokens en streaming en pocas lineas, util para validar integraciones antes de pasar a modelos mayores de la familia LFM2.5.

## Benchmarks y rendimiento

La model card incluye una prueba propia de fidelidad de conversion sobre 1.000 frases de `dair-ai/emotion`, pidiendo una de seis palabras de emocion y contando acierto solo si la respuesta coincide exactamente.

| Modelo | Precision | Cambio frente al original |
|---|---|---|
| Original (`LiquidAI/LFM2.5-230M`, float32) | 38,8% | — |
| `cpu-fp32/` | 38,8% | sin diferencia clara |
| `cpu-int4/` | 47,6% | +8,8 puntos, claramente superior |
| `webgpu-fp16/` | 38,9% | sin diferencia clara (+0,1 puntos) |
| `webgpu-int8/` | 38,4% | sin diferencia clara (-0,4 puntos) |
| `webgpu-int4/` | 48,8% | +10,0 puntos, claramente superior |

Detalle de la verificacion con intervalos de confianza al 95% (original menos fichero):

| Carpeta | Receta | Bytes | sha256 de `model.onnx.data` | Original - fichero, 95% | Claro | Filas |
|---|---|---|---|---|---|---|
| `cpu-fp32/` | fp32 | 956.408.473 | `43dcc36f` | +0,0000 [-0,0038, +0,0038] | no | 1000 |
| `cpu-int4/` | int4 | 219.604.428 | `b160dbb0` | -0,0880 ±0,0235 | si | 1000 |
| `webgpu-fp16/` | fp16 | 480.627.142 | `d8bdd300` | -0,0010 [-0,0064, +0,0038] | no | 1000 |
| `webgpu-int8/` | int8 | 336.665.743 | `1e506c4d` | +0,0040 [-0,0026, +0,0117] | no | 1000 |
| `webgpu-int4/` | int4 | 188.745.638 | `46dc1e6e` | -0,1000 ±0,0246 | si | 1000 |

La model card aclara que esta prueba comprueba si la conversion ha cambiado las respuestas del modelo, no el rendimiento general del modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM segun carpeta: `cpu-int4` 220 MB, `cpu-fp32` 956 MB, `webgpu-int4` 189 MB, `webgpu-int8` 337 MB, `webgpu-fp16` 481 MB (tamano en disco; el consumo en memoria sera similar o algo mayor).
- GPU recomendadas: no se documentan GPU concretas; las carpetas `webgpu-*` se probaron en la GPU de un Apple M5 Pro mediante `onnxruntime-ep-webgpu` 0.6.0.
- Cabe en GPU de consumo: si, en cualquier GPU que exponga WebGPU, dado el tamano de las carpetas (189-481 MB).
- Opciones de despliegue: ONNX Runtime GenAI 0.20.0 (requiere `pip install onnxruntime-genai==0.20.0`), `onnxruntime-ep-webgpu==0.6.0` para WebGPU y `flutter_edge_ai_onnx` para Flutter con carpetas `cpu-*`.
- Latencia y throughput: no disponible; no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Aspecto | litetune/lfm2.5-230m-onnx-genai | LiquidAI/LFM2.5-230M | Otros modelos LFM2.5 (familia) |
|---|---|---|---|
| Parametros | 230M (modelo base) | 230M | no disponible |
| Contexto | 32.768 tokens | 32.768 tokens | no disponible |
| Formato | ONNX Runtime GenAI (fp32/fp16/int8/int4) | pesos Transformers del original | no disponible |
| Licencia | lfm1.0 | lfm1.0 | no disponible |
| Uso previsto | CPU y WebGPU en dispositivo | inferencia en Transformers | no disponible |
| Rendimiento | 38,8% en prueba de emociones (fp32); hasta 48,8% (int4) | 38,8% en la misma prueba | no disponible |

La model card menciona mediciones de litetune para otros checkpoints de Liquid AI (LFM2-700M y LFM2.5-26B), pero no se recogen sus cifras en la informacion disponible.

## Limitaciones y advertencias

- Modelo solo texto: no se documentan capacidades multimodales.
- La prueba de emociones es una verificacion de fidelidad de conversion, no una evaluacion general; el rendimiento practico en otras tareas puede diferir.
- En `cpu-int4` y `webgpu-int4` la precision en la prueba de emociones aumento respecto al original, pero se trata de un efecto especifico de esa tarea y no garantiza mejor calidad general.
- Idiomas soportados no disponibles: no se especifica cobertura multilingue.
- Licencia `lfm1.0` (marcada como "other"): antes de uso comercial hay que revisar sus terminos, no disponibles en la informacion proporcionada.
- Riesgo de alucinacion propio de un modelo de 230M parametros; no se documentan medidas de mitigacion.
- Compatibilidad probada solo en Apple M5 Pro con ONNX Runtime GenAI 0.20.0; no hay pruebas publicadas en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/litetune/lfm2.5-230m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Pagina en litetune.dev: https://litetune.dev/models/lfm2-5-230m
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Documentacion para apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones de litetune: https://litetune.dev/measurements#more-liquidai-checkpoints-lfm25-230m-lfm2-700m-and-lfm25-26b
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
