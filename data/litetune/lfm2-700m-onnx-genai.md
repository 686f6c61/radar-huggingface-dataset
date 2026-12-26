# litetune/lfm2-700m-onnx-genai

## Resumen

LFM2-700M en formato ONNX Runtime GenAI es una conversion cuantizada del modelo base LiquidAI/LFM2-700M, realizada por litetune 0.13.1. El objetivo es ofrecer una version lista para inferencia en dispositivo (on-device) con el runtime onnxruntime-genai, sin necesidad de transformers ni de PyTorch, lo que reduce el peso y las dependencias en despliegues locales.

El repositorio incluye cinco carpetas diferenciadas por execution provider y tipo de cuantizacion: cpu-int4 (565 MB), cpu-int8 (986 MB), webgpu-fp16 (1,5 GB), webgpu-int4 (502 MB) y webgpu-int8 (917 MB). La carpeta mas pequena ocupa poco mas de 500 MB, lo que permite ejecutar un modelo de 700 millones de parametros en portatiles, navegadores y dispositivos con memoria limitada.

La relevancia actual radica en que la conversion viene acompanada de verificacion automatizada: cada archivo se comprobo contra el modelo float de referencia en una tarea de clasificacion de emociones (seis clases, match exacto), sin diferencias resueltas estadisticamente frente al modelo original. Esto lo hace util para aplicaciones Flutter, edge y entornos WebGPU donde el peso y la portabilidad importan mas que la maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de LiquidAI/LFM2-700M) |
| Parametros totales | 700 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4, int8 (CPU y WebGPU) y fp16 (WebGPU) |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (lfm1.0, licencia "other") |
| Formato de pesos | ONNX (carpetas para ONNX Runtime GenAI) |

## Arquitectura y entrenamiento

Este repositorio no contiene un entrenamiento nuevo: es una conversion del checkpoint LiquidAI/LFM2-700M (commit 86f49fc9) realizada con litetune 0.13.1. El modelo original pertenece a la familia LFM2 de LiquidAI, de 700 millones de parametros. La arquitectura concreta, la composicion del dataset y si hubo RLHF o DPO no estan detalladas en la informacion disponible de esta ficha.

El proceso de conversion genera cinco carpetas, cada una asociada a un execution provider (`cpu-*` y `webgpu-*`) y a una precision (int4, int8, fp16). Para validar cada archivo, litetune ejecuta comprobaciones de liveness (respuestas no vacias ni degeneradas, coincidencia de tokens del prompt entre runtime y referencia) y mide el coste de conversion frente al modelo float32 en una tarea de emociones con sentencias etiquetadas en seis clases. Los costes observados (de -0,009 a -0,001 de perdida de match exacto) tienen intervalos de confianza del 95% que incluyen el cero, es decir, no se resuelven diferencias estadisticamente significativas. No se incluyeron carpetas `cuda-*` porque no pudieron medirse en el entorno de validacion (Mac con Apple Silicon).

## Capacidades

- Generacion de texto autoregresiva mediante onnxruntime-genai, con tokenizer integrado.
- Plantilla de chat y soporte de tool calls segun la documentacion de litetune para uso en apps.
- Ejecucion on-device en CPU y WebGPU, incluyendo navegador.
- Compatibilidad con el paquete de Flutter `flutter_edge_ai_onnx`, que lee las carpetas `cpu-*`.
- Clasificacion de sentencias en seis clases de emociones (capacidad verificada en la validacion del autor).
- Idiomas: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Clasificacion de emociones en texto corto: las carpetas `cpu-int4` y `webgpu-int4` estan validadas precisamente en una tarea de seis emociones, por lo que son adecuadas para analisis de feedback o encuestas con requisitos de baja latencia y sin salida a servidor.
- Asistentes locales en navegador: la carpeta `webgpu-int4` (502 MB) permite cargar el modelo en WebGPU y ejecutar generacion de texto en el cliente, evitando envio de datos a la nube.
- Aplicaciones moviles Flutter: las carpetas `cpu-*` son leidas por `flutter_edge_ai_onnx`, lo que permite integrar un chatbot o autocompletado en apps multiplataforma con inferencia en el dispositivo.
- Resumen y transformacion de texto en portatiles: con `cpu-int8` (986 MB) se puede ejecutar en CPU sin GPU dedicada, util para herramientas de escritorio que resumen documentos o generan borradores sin conexion.
- Prototipado rapido en entornos sin PyTorch: al depender solo de onnxruntime-genai, se puede desplegar en contenedores ligeros o en pipelines de CI que no dispongan de aceleracion GPU.
- Sistemas de agentes ligeros con tool calling: el soporte de plantilla de chat y de tool calls permiten construir asistentes que consulten APIs locales o funciones del propio dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es la tarea interna de litetune (clasificacion de emociones, match exacto), con costes de conversion no resueltos frente al modelo float32:

| Carpeta | Tamaño (bytes) | Coste de conversion vs. float | Resuelto (95% IC) |
|---|---|---|---|
| cpu-int4 | 565.575.280 | -0,0090 ±0,0134 | No |
| cpu-int8 | 986.496.797 | -0,0020 ±0,0048 | No |
| webgpu-fp16 | 1.506.227.770 | -0,0040 ±0,0073 | No |
| webgpu-int4 | 502.584.405 | -0,0090 ±0,0137 | No |
| webgpu-int8 | 917.214.482 | -0,0010 ±0,0065 | No |

No hay mediciones de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: entre 0,5 GB (webgpu-int4, 502 MB) y 1,5 GB (webgpu-fp16) para los pesos; la memoria de trabajo debe sumar la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos; la validacion se realizo en GPU de Apple Silicon (WebGPU) y CPU de Mac.
- Ejecucion en consumer GPU: si, las variantes int4 caben en cualquier GPU con mas de 1 GB de VRAM y en dispositivos integrados.
- Opciones de despliegue: ONNX Runtime GenAI (runtime principal), Flutter mediante `flutter_edge_ai_onnx`; llama.cpp, vLLM, Ollama o TGI no aplican a este formato ONNX.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| litetune/lfm2-700m-onnx-genai | 700M | no disponible | ONNX (GenAI) | LFM Open License v1.0 | no disponible (solo tarea interna de emociones) |
| LiquidAI/LFM2-700M | 700M | no disponible | safetensors (transformers) | LFM Open License v1.0 | no disponible en esta ficha |
| Otros modelos on-device de ~700M en ONNX | no disponible | no disponible | ONNX | variable | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos de la informacion proporcionada; la diferencia principal frente al checkpoint original es el formato de ejecucion y la cuantizacion, no el tamano ni la licencia.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: hereda sesgos y limitaciones de LiquidAI/LFM2-700M, que no estan documentados en esta ficha.
- Riesgo de alucinacion propio de un modelo de 700M sin datos de evaluacion publicos; no hay benchmarks de razonamiento ni de codigo.
- Los idiomas soportados no estan indicados, por lo que el rendimiento fuera del idioma de entrenamiento es desconocido.
- La validacion se limita a una tarea de clasificacion de emociones en texto corto; no garantiza el comportamiento en generacion larga o tool calls.
- No se incluyen carpetas para CUDA; en GPU NVIDIA habria que reconvertir o usar otro runtime.
- La licencia LFM Open License v1.0 es "other" y no es una licencia open source estandar: conviene revisar sus condiciones antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like, y fue creado en diciembre de 2026: es un artefacto reciente sin adopcion verificada por la comunidad.
- El tamano total del repo (4,5 GB) incluye las cinco carpetas; conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/lfm2-700m-onnx-genai
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- Proyecto litetune: https://litetune.dev
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Documentacion de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guia de uso en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Mediciones: https://github.com/DenisovAV/litetune/blob/main/MEASUREMENTS.md#more-liquidai-checkpoints-lfm25-230m-lfm2-700m-and-lfm25-26b
- Paquete Flutter: https://pub.dev/packages/flutter_edge_ai_onnx
