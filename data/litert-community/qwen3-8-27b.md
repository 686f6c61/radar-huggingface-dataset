# litert-community/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo denso de 27.000 millones de parametros desarrollado por Qwen (Alibaba) como parte de la generacion Qwen3.8, construida sobre la base arquitectonica de Qwen3.5. Se presenta como un modelo nativo de vision-lenguaje con control flexible del modo de razonamiento (thinking), orientado a despliegue en entornos con recursos contenidos. La arquitectura es hibrida: combina capas de atencion lineal GatedDeltaNet con capas de atencion completa, lo que reduce drasticamente el coste de cache KV en contextos largos.

El repositorio analizado, `litert-community/Qwen3.8-27B`, es una conversion comunitaria del checkpoint original al formato LiteRT-LM (`.litertlm`) para el runtime LiteRT-LM de Google, orientado a ejecucion on-device y en equipos de escritorio. Contiene unicamente el decodificador de texto (26.900 millones de parametros): no se exportan la entrada de imagen/video ni la cabeza de prediccion multi-token. El archivo recomendado, `Qwen3.8-27B_wi4b32_32k.litertlm`, ocupa 15,17 GB con cuantizacion INT4 por bloques de 32 y ventana de contexto dinamica de 32.768 tokens.

Su relevancia actual radica en que demuestra que un modelo de 27B con arquitectura hibrida de atencion lineal puede ejecutarse en GPU de consumo (Apple Silicon, WebGPU) con velocidades de decodificacion de 33-34 tok/s en Metal, manteniendo capacidades de razonamiento, tool calling y contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 64 capas en 16 grupos de 3 capas GatedDeltaNet (atencion lineal) + 1 capa de atencion completa con compuerta, cada una con FFN densa |
| Parametros totales | 26.900 millones (solo decodificador de texto exportado; el modelo base Qwen3.8-27B es multimodal) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens dinamicos en `Qwen3.8-27B_wi4b32_32k.litertlm`; 4.096 tokens en los archivos anteriores |
| Tipos de cuantizacion | INT4 simetrico blockwise-32 (`dynamic_wi4b32_afp32`) en el archivo recomendado; INT4 blockwise-128 (min-max) con INT8 en lm_head y embedding en los archivos mixed_int4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

Detalles arquitectonicos adicionales: hidden size 5120, tamano de FFN 17.408, 24 cabezas de atencion con 4 cabezas KV de 256 dimensiones (rotary position en 64 de las 256 dimensiones), atencion lineal con 16 cabezas query/key y 48 cabezas value de 128, vocabulario de 248.320 tokens con embeddings no atados.

## Arquitectura y entrenamiento

La arquitectura sigue el diseno hibrido de Qwen3.5 a escala 27B. De las 64 capas, 48 son capas de atencion lineal GatedDeltaNet que mantienen un estado recurrente y de convolucion de tamano constante, mientras que solo las 16 capas de atencion completa conservan una cache KV creciente. Esta proporcion 3:1 permite manejar contextos de 32.768 tokens con un coste de memoria muy inferior al de un transformer denso equivalente. Cada capa incorpora una FFN densa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base Qwen3.8-27B es multimodal (entiende imagenes y videos) y dispone de una cabeza de prediccion multi-token, pero ninguna de estas dos capacidades se incluye en la conversion LiteRT-LM. La cuantizacion emplea pesos INT4 simetricos por bloques de 32 con activaciones FP32 y composites completos de GPU, con embedder y pesos externalizados.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa no confirmada; prefill y decode optimizados para GPU.
- Razonamiento con modo thinking activable y desactivable (el archivo recomendado habilita thinking y tool calling; los archivos mixed_int4 solo soportan thinking desactivado).
- Tool calling y function calling estructurado (`supports_function_calling: true` en los metadatos `qwen3_5`).
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 32K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y video: el modelo base los soporta, pero no estan exportados en esta conversion.
- Recuperacion de aguja en pajar verificada con 2.700 tokens en Apple Silicon.

## Casos de uso

- Asistentes locales en equipos de escritorio: el modelo se ejecuta en GPU de Apple Silicon o via WebGPU con 15,17 GB de pesos, permitiendo un asistente de texto privado sin conexion con contexto de 32K tokens para conversaciones largas y documentos extensos.
- Automatizacion de agentes con tool calling: los metadatos `qwen3_5` habilitan function calling estructurado, adecuado para orquestar llamadas a APIs y herramientas en flujos multi-paso sobre un runtime ligero.
- Procesamiento de documentos largos en el borde: la ventana dinamica de 32.768 tokens y las 48 capas de atencion lineal permiten resumir o consultar contratos, informes o codigo sin el coste de cache KV de un transformer denso.
- Razonamiento con control de coste: el modo thinking desactivable permite alternar entre respuestas rapidas (temperatura 0.7, top_p 0.8, top_k 20, presence_penalty 1.5) y razonamiento profundo (temperatura 1.0, top_p 0.95, top_k 20) segun la tarea.
- Generacion de codigo asistida en IDE local: con tool calling y 32K de contexto, el modelo puede integrarse en extensiones de editor para autocompletado y refactorizacion sin enviar codigo a la nube.
- Evaluacion e investigacion de arquitecturas hibridas: el checkpoint cuantizado sirve para estudiar el comportamiento de GatedDeltaNet frente a atencion completa en tareas de recuperacion de contexto largo, con metricas reproducibles en hardware de consumo.
- Despliegue en dispositivos con restricciones de memoria: la version mixed_int4 (15,38 GB) y el soporte de `--cache disk` en CPU permiten ejecutar el modelo en maquinas sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el proveedor del modelo base (no ejecutados en esta conversion):

| Benchmark | Qwen3.8-27B |
|---|---|
| GPQA Diamond | 89,2 |
| IFBench | 79,5 |

Rendimiento medido en la conversion LiteRT-LM (Apple M5 Max GPU, 1024p/256d):

| Metrica | Metal | WebGPU |
|---|---|---|
| Prefill (1K-32K contexto) | ~940-970 tok/s | ~293 tok/s |
| Decode | ~33-34 tok/s | ~29,7 tok/s |

Correccion de 8 preguntas: 8/8 en Mac M4 Max GPU con LiteRT-LM main `b1dcfbd0` y `litert-lm-nightly 0.20.0.dev20261106`. Tool calling: 3/3 prompts devolvieron llamadas estructuradas en Mac CPU con `litert-lm 0.19.0`.

## Requisitos de hardware

- VRAM/RAM estimada: 15,17 GB para el archivo recomendado `wi4b32_32k`; 15,38 GB para `mixed_int4`; 15,97 GB para la preview con composites GPU.
- GPU recomendadas: Apple Silicon (M4 Max, M5 Max verificados), GPUs compatibles con WebGPU; no se especifican requisitos para NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada; verificado en Mac M4 Max y M5 Max.
- Opciones de despliegue: LiteRT-LM (>= 0.20.0 para el archivo recomendado; 0.18.1-0.19.1 para `mixed_int4`), `litert-lm-nightly`, builds desde `main`; soporte de `--cache disk` en CPU Linux.
- Latencia y throughput: ~940-970 tok/s de prefill y ~33-34 tok/s de decode en Metal; ~293 tok/s de prefill y ~29,7 tok/s de decode en WebGPU, estables de 1K a 32K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (LiteRT-LM, este repo) | 26,9B (solo texto) | 32.768 | Apache 2.0 | `.litertlm`, on-device |
| Qwen/Qwen3.8-27B (original) | 27B (multimodal) | No disponible | Apache 2.0 | Safetensors, HF |
| Qwen3.5-27B (generacion anterior) | 27B | No disponible | Apache 2.0 | HF |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La diferencia principal frente al checkpoint original es la ausencia de vision, video y cabeza de prediccion multi-token, compensada por la cuantizacion INT4 y el runtime LiteRT-LM para ejecucion local.

## Limitaciones y advertencias

- Solo decodificador de texto: no incluye entrada de imagen/video ni la cabeza de prediccion multi-token del modelo base, por lo que no puede usarse para tareas de vision.
- Los archivos `mixed_int4` y la preview GPU tienen contexto limitado a 4.096 tokens y thinking desactivado; solo el archivo `wi4b32_32k` ofrece 32K y thinking.
- El archivo recomendado exige LiteRT-LM >= 0.20.0; versiones anteriores no lo cargan.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; los benchmarks GPQA e IFBench son reportados por el proveedor y no verificados de forma independiente.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue en esta conversion.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; revisar obligaciones de la licencia del modelo base.
- En produccion, la cuantizacion INT4 por bloques puede degradar tareas de precision numerica o razonamiento profundo frente al checkpoint en BF16; validar en el dominio de uso.
- El rendimiento reportado corresponde a Apple Silicon; no hay datos para GPUs NVIDIA, AMD ni para dispositivos moviles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Metadatos `qwen3_5` (v0.19.0): https://github.com/google-ai-edge/LiteRT-LM/blob/v0.19.0/models/qwen3_5/LlmMetadataProto.pbtext
- Commit de litert-torch usado en la preview: https://github.com/google-ai-edge/litert-torch/commit/d600176b2e29bcc900a7e193f054ab3d6c3c747e
