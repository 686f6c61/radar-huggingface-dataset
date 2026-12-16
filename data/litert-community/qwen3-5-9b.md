# litert-community/Qwen3.5-9B

## Resumen

Qwen3.5-9B (LiteRT-LM) es la conversion al formato `.litertlm` del modelo Qwen/Qwen3.5-9B de Alibaba, publicada por la comunidad litert-community para el runtime LiteRT-LM de Google AI Edge. El objetivo es ejecutar un modelo de 9.000 millones de parametros en dispositivos locales (moviles, portatiles, Mac con GPU) sin depender de infraestructura cloud, con ficheros precompilados para backend GPU y CPU.

El modelo base es un transformer hibrido de Qwen3.5: 32 capas, de las cuales 24 usan GatedDeltaNet (atencion lineal con estado recurrente de tamano constante) y 8 usan atencion completa con KV cache. El checkpoint original es multimodal (vision + lenguaje), pero estos ficheros contienen unicamente el decodificador de texto (8.953.803.264 de los 9.653.104.368 parametros del release), por lo que no hay soporte de imagen ni video.

La relevancia actual reside en que Qwen3.5-9B es un modelo denso de 9B con contexto nativo de 262.144 tokens en el original (recortado a 4.096 en estas conversiones) y modo de razonamiento opcional. LiteRT-LM permite desplegarlo en hardware consumer con cuantizacion mixta INT4 (6,02 GB) o INT8 (9,17 GB), con velocidades medidas de 46,1 tok/s en un Mac Studio M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas GatedDeltaNet (atencion lineal) + 8 capas de atencion completa |
| Parametros totales | 8.953.803.264 (decodificador de texto); 9.653.104.368 en el release completo con vision |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en estos ficheros (262.144 nativo en el modelo original) |
| Tipos de cuantizacion | Mixed INT4 (bloque 32 en FC, int8 en embedding y lm_head), INT8 dinamico |
| Idiomas soportados | 201 idiomas y dialectos segun Qwen (no verificado en estos ficheros) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del repositorio | 76,2 GB |
| Dimension oculta | 4096 |
| Dimension intermedia | 12288 (FFN denso en todas las capas) |
| Cabezas de atencion | 16 cabezas, 4 KV heads de 256 |
| Atencion lineal | 16 key heads y 32 value heads de 128 |
| Vocabulario | 248.320 tokens, embeddings no atados |
| Runtime | LiteRT-LM 0.18.0 a 0.20.0 (segun fichero) |

## Arquitectura y entrenamiento

La arquitectura es el hibrido de Qwen3.5: de las 32 capas, 24 son GatedDeltaNet (atencion lineal con estado recurrente de tamano constante: convolucion y estado recurrente fijos) y 8 son de atencion completa (una de cada cuatro). Solo las 8 capas de atencion completa mantienen KV cache creciente, lo que reduce drasticamente el consumo de memoria frente a un transformer clasico de 9B con contexto largo. El FFN es denso en todas las capas (intermediate size 12288) y el vocabulario es de 248.320 tokens con embeddings no atados.

El modelo base se entreno con "early-fusion vision-language training" y reinforcement learning a escala, segun la documentacion de Qwen. No se dispone de datos publicos sobre el numero exacto de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada. El checkpoint es multimodal en origen, pero las conversiones LiteRT-LM solo incluyen el decodificador de texto: el vision tower y la cabeza de multi-token-prediction no estan presentes.

La conversion se realizo con litert-torch (commit 115a1360 con el parche hibrido de Qwen3.5) y se probo con litert-lm 0.18.0 en un Mac Studio M4 Max. Los ficheros `_v0190` y `_v0200` incorporan "GPU composites" y nodos `odml.short_conv_step` en formato channels-last para acelerar el prefill y la decodificacion en GPU.

## Capacidades

- Generacion de texto en modo conversacional y completado.
- Razonamiento con modo "thinking" opcional: por defecto desactivado en estos ficheros (la plantilla escribe un bloque think vacio); se activa con `ThinkingConfig(enable_thinking=True)` o `--thinking true` en CLI.
- Razonamiento multi-paso y cadenas de pensamiento cuando el modo thinking esta activo.
- Capacidades multilingues: 201 idiomas y dialectos declarados por Qwen (no verificados en esta conversion).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen3.5-9B).
- No soporta vision ni video: el vision tower no esta incluido en estos ficheros.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede gestionar conversaciones multi-turno con 4.096 tokens de contexto en moviles o portatiles sin conexion, gracias a los ficheros INT4 de 6,02 GB que caben en GPUs consumer.
- Generacion de codigo asistida en IDE local: con 9B parametros densos y modo thinking opcional, puede completar funciones y explicar codigo en un portatil con GPU, sin enviar codigo a la nube.
- Razonamiento matematico y analisis de problemas: el modo thinking permite cadenas de razonamiento con presupuesto configurable, util para tutoria o resolucion de ejercicios en local.
- Procesamiento de documentos en edge: con 4.096 tokens de contexto, adecuado para resumenes de articulos, extraccion de datos de formularios o clasificacion de texto en dispositivos con recursos limitados.
- Chat multilingue en dispositivos: los 201 idiomas declarados permiten atender usuarios en multiples lenguas desde una app movil con inferencia local.
- Prototipado de agentes locales: aunque no se documenta tool calling nativo, el modelo puede usarse como nucleo de generacion en pipelines de agentes que gestionen las herramientas externamente.
- Evaluacion de modelos en hardware consumer: util para investigadores que quieran medir rendimiento de arquitecturas hibridas (GatedDeltaNet + atencion completa) en GPUs de consumo.

## Benchmarks y rendimiento

Datos reportados por Qwen para el modelo base (no ejecutados en esta conversion):

| Benchmark | Qwen3.5-9B |
|---|---|
| MMLU-Pro | 82,5 |
| IFEval | 91,5 |

Rendimiento medido en la conversion LiteRT-LM:

| Dispositivo / runtime | Fichero | Metrica |
|---|---|---|
| Mac Studio M4 Max, GPU, litert-lm 0.18.0 | Mixed INT4 | 46,1 tok/s decodificacion |
| Mac Studio M4 Max, GPU, litert-lm 0.19.2 | `mixed_int4_gpu_composite_v0190` vs `mixed_int4` | +28,7 % prefill, +24,4 % decodificacion |
| Galaxy S26, GPU, litert-lm anterior | Mixed INT4 | El motor GPU no compilaba para una version anterior del fichero |
| Mac CPU, litert-lm 0.17.1 | Ambos ficheros | Respondio "Paris" en una ejecucion simple |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,02 GB para Mixed INT4; 9,17 GB para INT8 (tamano de fichero, mas overhead de runtime y KV cache de 4.096 tokens en las 8 capas de atencion completa).
- GPU recomendadas: Mac Studio M4 Max (medido), GPUs consumer con al menos 8 GB de VRAM para INT4 y 12 GB para INT8; el motor GPU de LiteRT-LM requiere versiones especificas (0.19.x o 0.20.0 segun fichero).
- Cabe en GPU consumer: si, con Mixed INT4 en GPUs de 8 GB o mas (RTX 3060 8GB, RTX 4060, etc., sujeto a soporte del runtime LiteRT-LM).
- Opciones de despliegue: LiteRT-LM (runtime nativo), con backend GPU o CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Latencia y throughput: 46,1 tok/s en Mac Studio M4 Max con Mixed INT4 (litert-lm 0.18.0); mejora del 24,4 % en decodificacion con los ficheros `_v0190` en litert-lm 0.19.2. No hay datos de latencia de prefill absoluta.
- En moviles: probado en Galaxy S26, con problemas de compilacion del motor GPU en versiones anteriores del fichero Mixed INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (LiteRT-LM) | 8,95B texto (9,65B release) | 4.096 (262.144 nativo) | Apache 2.0 | `.litertlm` | Solo texto, optimizado para edge |
| Qwen/Qwen3.5-9B (original) | 9,65B | 262.144 | Apache 2.0 | safetensors | Multimodal (vision + texto) |
| Qwen3.5-4B (LiteRT-LM) | ~4B | 4.096 | Apache 2.0 | `.litertlm` | Misma ruta de conversion, menor tamano |
| Qwen3.5-2B (LiteRT-LM) | ~2B | 4.096 | Apache 2.0 | `.litertlm` | Misma ruta de conversion, aun menor |

No se dispone de datos de benchmarks comparativos con otros modelos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el vision tower y la cabeza de multi-token-prediction no estan incluidos; no hay soporte de imagen ni video.
- Contexto recortado: 4.096 tokens frente a los 262.144 del modelo original, lo que limita tareas que requieran contexto largo.
- Modo thinking desactivado por defecto en estos ficheros (a diferencia del modelo original de Qwen, que piensa por defecto); hay que activarlo explicitamente.
- Compatibilidad de runtime estricta: los ficheros `_v0190` declaran `min_runtime_version` 0.19.0 y en la GPU de 0.18.1 devuelven `!!!…`; los ficheros `_v0200` requieren LiteRT-LM 0.20.0.
- En Galaxy S26 el motor GPU no compilo para una version anterior del fichero Mixed INT4.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje de 9B.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia Apache 2.0, compatible.
- El repositorio ocupa 76,2 GB por contener multiples variantes de ficheros; hay que seleccionar el fichero adecuado al runtime y backend.
- La plantilla de chat es la de los ficheros Qwen3.5-4B, no la del 9B original; puede haber diferencias de comportamiento en el formato de respuesta.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Conversion Qwen3.5-4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Conversion Qwen3.5-2B: https://huggingface.co/litert-community/Qwen3.5-2B
- Conversion Qwen3.5-0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
