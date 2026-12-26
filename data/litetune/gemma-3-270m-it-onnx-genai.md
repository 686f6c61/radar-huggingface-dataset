# litetune/gemma-3-270m-it-onnx-genai

## Resumen

`litetune/gemma-3-270m-it-onnx-genai` es una conversion a ONNX Runtime GenAI del modelo instructivo `google/gemma-3-270m-it` de Google, publicada por el proyecto litetune (version 0.13.1). El repositorio no contiene un modelo nuevo: contiene los mismos pesos del checkpoint publicado, transformados y cuantizados en tres carpetas listas para ejecutarse con `onnxruntime-genai` en CPU (int8) y en WebGPU (fp16 e int8), pensadas para inferencia en dispositivo.

La relevancia de esta publicacion es de ingenieria de despliegue: ofrece artefactos ONNX verificados con controles de vivacidad y comparacion frente al modelo en float32 sobre una tarea de clasificacion de emociones, con intervalos de confianza por McNemar. El tamano del repositorio es de 1,7 GB en total, aunque cada carpeta individual ocupa entre 530 y 603 MB, lo que permite ejecutar un modelo de 270 millones de parametros en navegador o en hardware de consumo sin GPU dedicada.

El modelo base es un transformer de 270M de parametros con fines generales de generacion de texto, ajustado para instrucciones. La ficha se centra en los artefactos ONNX y en sus implicaciones practicas, dado que la model card original no detalla arquitectura, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (segun el modelo base `google/gemma-3-270m-it`; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 270 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (carpetas `cpu-int8` y `webgpu-int8`) y fp16 (`webgpu-fp16`) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (con restricciones de la seccion 3.2 y Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX en carpetas para ONNX Runtime GenAI (`cpu-int8/`, `webgpu-fp16/`, `webgpu-int8/`) |

Tabla de artefactos publicados:

| Carpeta | Execution provider | Tamano | Coste de conversion (exact-match float menos archivo, IC 95%) |
|---|---|---|---|
| `cpu-int8/` | CPU | 591.226.336 bytes | +0.0000 +/- 0.0073, no resuelto, 1000 filas |
| `webgpu-fp16/` | WebGPU | 603.409.917 bytes | -0.0030 +/- 0.0044, no resuelto, 1000 filas |
| `webgpu-int8/` | WebGPU | 530.405.312 bytes | +0.0010 +/- 0.0052, no resuelto, 1000 filas |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base `google/gemma-3-270m-it`, un transformer decoder-only de 270 millones de parametros en version instructiva. La informacion proporcionada no incluye detalles sobre numero de capas, dimensiones, mecanismos de atencion, datos de entrenamiento, volumen de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El trabajo de litetune consiste en la conversion del checkpoint `google/gemma-3-270m-it` (referencia `ac82b4e8`) a carpetas de ONNX Runtime GenAI mediante la herramienta `litetune 0.13.1`. La validacion compara cada carpeta con el modelo original en transformers en float32, en filas reservadas de una tarea de emociones: cada frase acompanada de una instruccion para responder con una de seis palabras de emocion, evaluada por coincidencia exacta de texto. Antes de medir, `litetune verify` comprueba que el archivo responde (sin salidas vacias, degeneradas ni de tokens especiales) y que el runtime y la referencia renderizan los mismos tokens de prompt. El coste de conversion se calcula como la puntuacion exact-match del modelo float menos la del archivo, con intervalo de confianza al 95% por filas emparejadas segun McNemar; no se establecio umbral de perdida permitida. Las tres carpetas publicadas tienen diferencias no resueltas frente al modelo float. No se incluyen carpetas `cuda-*` porque no pudieron medirse en el entorno de pruebas (un Mac con Apple Silicon; las carpetas `webgpu-*` se midieron en su GPU).

## Capacidades

- Generacion de texto en modo instructivo, heredada de `gemma-3-270m-it`.
- Ejecucion en dispositivo mediante ONNX Runtime GenAI con providers CPU y WebGPU.
- Plantilla de chat y soporte de llamadas a herramientas (tool calls), segun la documentacion de litetune referenciada en la model card.
- Empaquetado compatible con `flutter_edge_ai_onnx` (lectura de carpetas `cpu-*`), pensado para apps Flutter en dispositivo.
- Clasificacion o respuesta a instrucciones cerradas verificada en la tarea de emociones de seis clases empleada por litetune (sin perdida resuelta frente a float32 en las tres carpetas).
- Capacidades adicionales del modelo base (multilingues, matematicas, codigo, ventana de contexto) no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en dispositivo sin GPU dedicada: la carpeta `cpu-int8` (591 MB) se carga con `onnxruntime_genai` directamente en CPU, adecuada para portatiles, Raspberry Pi de gama alta o servidores sin acelerador donde no se necesita baja latencia.
- Apps Flutter con IA local: las carpetas `cpu-*` son legibles por el paquete `flutter_edge_ai_onnx`, lo que permite integrar un asistente de texto en una aplicacion movil o de escritorio sin llamadas a la nube.
- Ejecucion en navegador o webview mediante WebGPU: las carpetas `webgpu-int8` (530 MB) y `webgpu-fp16` (603 MB) se ejecutan en el GPU del sistema Apple Silicon o en navegadores con soporte WebGPU, habilitando demos y widgets de texto generativo del lado cliente.
- Clasificacion de texto con instrucciones cerradas: el propio proceso de verificacion demuestra que el modelo responde de forma fiable tareas de etiquetado con seis clases (emociones), aprovechable para moderacion ligera, encuestas o etiquetado de formularios en local.
- Prototipado de pipelines de tool calling: la model card referencia documentacion de plantilla de chat y tool calls; util para validar integraciones de agentes simples en un entorno local antes de pasar a modelos mayores.
- Evaluacion de cuantizacion para despliegue: las metricas de coste de conversion (no resueltas frente a float32) sirven como referencia para equipos que decidan entre fp16 e int8 en WebGPU o entre CPU y WebGPU, con el compromiso de tamano (603 MB fp16 frente a 530 MB int8).
- Base para fine-tuning local en hardware modesto: con 270M de parametros y artefactos de ~530-600 MB, el modelo permite ajustes sobre datos propios con requisitos de memoria reducidos, usando el flujo documentado en litetune.dev.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion reportada es interna de litetune en una tarea de emociones (exact-match, 1000 filas) frente al modelo float32:

| Carpeta | Exact-match del archivo respecto a float32 (coste de conversion) | IC 95% | Estado |
|---|---|---|---|
| `cpu-int8/` | +0.0000 | +/- 0.0073 | No resuelto |
| `webgpu-fp16/` | -0.0030 | +/- 0.0044 | No resuelto |
| `webgpu-int8/` | +0.0010 | +/- 0.0052 | No resuelto |

No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible para inferencia completa, pero los tamanos de archivo acotan el uso: 530 MB (`webgpu-int8`), 591 MB (`cpu-int8`) y 603 MB (`webgpu-fp16`), mas overhead de runtime y KV cache.
- GPU recomendadas: no se especifican modelos concretos. Las carpetas `webgpu-*` se midieron en la GPU de un Mac con Apple Silicon.
- Cabe en GPU de consumo: no hay lista oficial, pero un modelo de 270M en int8/fp16 de ~530-600 MB cabe en practicamente cualquier GPU moderna, incluida una RTX 3060 de 8 GB o una iGPU con memoria unificada.
- Carpetas CUDA: no incluidas en el repositorio porque no pudieron medirse en el entorno de pruebas; el autor indica que son posibles pero no se publican aqui.
- Opciones de despliegue: ONNX Runtime GenAI (API `onnxruntime_genai.Model("cpu-int8")`), con execution providers CPU y WebGPU; tambien `flutter_edge_ai_onnx` en Flutter para carpetas `cpu-*`.
- Latencia y throughput: no disponibles. El coste de conversion se midio en un Apple Silicon Mac, pero no se reportan cifras de latencia.

## Comparativa con modelos similares

No se dispone de benchmarks comparativos en la informacion proporcionada. A continuacion se comparan los artefactos publicados con el propio modelo base y con el checkpoint cuantizado del base, en terminos de formato y disponibilidad:

| Modelo o artefacto | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `litetune/gemma-3-270m-it-onnx-genai` (este) | 270M | no disponible | ONNX GenAI (cpu-int8, webgpu-fp16, webgpu-int8) | Gemma | Repo publico, 18 descargas, 0 likes |
| `google/gemma-3-270m-it` | 270M | no disponible | Safetensors (transformers) | Gemma | Repo publico de Google |
| `google/gemma-3-270m-it` cuantizado (tag `base_model:quantized`) | 270M | no disponible | no disponible | Gemma | No disponible en la informacion proporcionada |
| Otros modelos de 270M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta arquitectura detallada, contexto, idiomas ni benchmarks; cualquier afirmacion sobre esas dimensiones debe verificarse en el repo base `google/gemma-3-270m-it`.
- La validacion de conversion es estrecha: una sola tarea (emociones, seis clases, exact-match, 1000 filas). Los intervalos de confianza no resuelven diferencias frente a float32, lo que significa que no se demuestra degradacion ni mejora; no cubre codigo, matematicas, multilingueismo ni generacion libre.
- Las carpetas `webgpu-*` se midieron en un solo entorno (Apple Silicon). El comportamiento en GPUs de otras marcas no esta reportado.
- No hay carpetas `cuda-*` publicadas; un despliegue en GPU NVIDIA requerira convertir o usar otro provider.
- Riesgo de alucinacion: inherente a un modelo de 270M de parametros y a la informacion no verificada del base.
- Licencia Gemma Terms of Use: uso comercial permitido con restricciones de la seccion 3.2 y cumplimiento de la Gemma Prohibited Use Policy; la distribucion y modificaciones sujetas a las condiciones de la licencia. Los archivos son modificados (convertidos y cuantizados) respecto del original y el repositorio incluye `LICENSE` y `NOTICE`.
- Proyecto de bajo uso (18 descargas, 0 likes, actualizacion el mismo dia de publicacion): sin comunidad de soporte; el repositorio se genero en minutos y no hay evidencia de despliegue en produccion.
- Fecha de publicacion: 2026-12-26; version de litetune 0.13.1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/gemma-3-270m-it-onnx-genai
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Litertune: https://litetune.dev
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Documentacion de verify: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Documentacion de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited_use_policy
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
