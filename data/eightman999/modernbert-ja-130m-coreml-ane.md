# eightman999/modernbert-ja-130m-coreml-ane

## Resumen

ModernBERT-ja-130m-coreml-ane es una conversion a Core ML del modelo encoder `sbintuitions/modernbert-ja-130m`, optimizada especificamente para ejecutarse en la Apple Neural Engine (ANE) de los chips Apple Silicon. El autor de la conversion es eightman999 y el modelo base lo desarrolla SB Intuitions. No se trata de un modelo generativo, sino de un encoder bidireccional de tipo ModernBERT que produce representaciones contextuales (`last_hidden_state`) para tareas de comprension del lenguaje, y que en este repositorio se ha reescrito para maximizar el rendimiento en hardware Apple.

La relevancia de esta ficha reside en que demuestra una via practica para desplegar un encoder japones de 130M de parametros en el ANE con latencias de milisegundos de un solo digito y un consumo energetico muy bajo, algo interesante para clasificacion, extraccion de caracteristicas y sistemas de decision en local. La conversion emplea `mlprogram` en fp16 con objetivo `macOS26` y una disposicion de tensores 4D `(B, C, 1, S)` que mantiene las teselas de atencion en la SRAM del chip.

El modelo base es un ModernBERT con 130 millones de parametros, contexto de hasta 1024 tokens en esta conversion (buckets fijos de 128, 256, 512 y 1024) e idiomas japones e ingles. La licencia es MIT, lo que facilita su uso comercial, y el repositorio ocupa 1,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) convertido a Core ML `mlprogram` |
| Parametros totales | 130M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | buckets fijos de 128, 256, 512 y 1024 tokens |
| Tipos de cuantizacion | fp16 (pesos y activaciones en la conversion Core ML) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | `.mlpackage` / `.mlmodelc` (Core ML); modelo base en safetensors |
| Dimension oculta de salida | 512 |
| Objetivo de despliegue | `macOS26`, compute units `CPU_AND_NE` |

## Arquitectura y entrenamiento

El modelo base `sbintuitions/modernbert-ja-130m` es un encoder ModernBERT de 130M de parametros. ModernBERT introduce mejoras sobre el transformer clasico: atencion con ventana deslizante local en la mayoria de capas y atencion global en algunas, RoPE en lugar de embeddings posicionales absolutos, y normalizacion previa. El modelo esta entrenado para comprension bidireccional del lenguaje, no para generacion autoregresiva. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste con RLHF o DPO.

La conversion a Core ML aplica varias optimizaciones para el ANE: disposicion 4D channels-first `(B, C, 1, S)` con proyecciones `Conv2d(1x1)` y LayerNorm channels-first; atencion local por bloques (`block_size=128`, `window=128`) y atencion con cabeceras divididas en las capas globales para que las teselas de atencion permanezcan en la SRAM del chip; RoPE precalculado en forma de tensores estaticos `cos`/`sin`; mascaras de ventana local estaticas; y el factor `1/sqrt(head_dim)` plegado dentro de los pesos `Wq`. La salida es `last_hidden_state` de forma `[1, S, 512]` en fp16.

## Capacidades

- Extraccion de caracteristicas y representaciones contextuales para texto en japones e ingles (salida `last_hidden_state`).
- Clasificacion de secuencias y etiquetado de tokens mediante cabeceras posteriores sobre las representaciones.
- Busqueda semantica y similitud entre frases usando los embeddings resultantes.
- Inferencia local en Apple Silicon con aceleracion por ANE.
- Procesamiento por lotes con longitudes fijas (128, 256, 512, 1024) gracias a los buckets estaticos.
- No incluye generacion de texto, tool calling, capacidades de agente ni modo de razonamiento, al ser un encoder.

## Casos de uso

- Clasificacion de texto en local: se puede anadir una capa lineal sobre `last_hidden_state` para clasificar tickets, correos o comentarios en japones con latencia de pocos milisegundos, aprovechando el ANE y sin enviar datos a la nube.
- Moderacion de contenido japones: el encoder permite etiquetar fragmentos de texto (spam, toxicidad, categorias) en pipelines de servidor macOS o en dispositivos Apple, con throughput de hasta 170 req/s a 128 tokens.
- Busqueda semantica embebida: generar embeddings de documentos y consultas para un indice vectorial local, usando la similitud coseno sobre la salida de 512 dimensiones.
- Extraccion de entidades y etiquetado de tokens: con una cabecera de token classification se pueden extraer nombres, fechas o terminos tecnicos de texto japones en aplicaciones de escritorio.
- Sistemas de decision ligeros: el autor menciona modelos de decision `jevlite-*` construidos sobre encoders como este; sirve como componente de clasificacion en agentes locales que deciden si continuar o detener una accion.
- Filtrado y enrutado previo en pipelines LLM: usar el encoder como clasificador rapido para enrutar consultas o descartar entradas antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Prototipado en macOS: validar rapidamente tareas de NLP japones en un Mac con chip M-series sin depender de GPU dedicada ni de servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M2 Max 32 GB, macOS 26.6.2, compute units `CPU_AND_NE`:

| seq_len | latencia mediana | throughput | carga de `.mlmodelc` en cache | similitud coseno vs PyTorch FP32 | error absoluto medio |
|---:|---:|---:|---:|---:|---:|
| 128 | 5,88 ms | 170,0 req/s | 0,056 s | 0,999950 | 0,0236 |
| 256 | 8,05 ms | 124,3 req/s | 0,059 s | 0,994968 | 0,0400 |
| 512 | 19,42 ms | 51,5 req/s | 0,068 s | 0,999969 | 0,0182 |
| 1024 | 49,37 ms | 20,3 req/s | 0,079 s | 0,999973 | 0,0176 |

No se han publicado resultados de benchmarks de tareas downstream (MMLU, clasificacion, NER) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: chips Apple Silicon con Neural Engine (M-series), macOS 26.
- VRAM: no aplica; el modelo usa memoria unificada. El repositorio ocupa 1,1 GB, pero el `.mlmodelc` en fp16 para una sola longitud de bucket es sustancialmente menor.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en CPU y ANE (`CPU_AND_NE`).
- Cabe en cualquier Mac con Apple Silicon; no esta pensado para CUDA ni para GPUs NVIDIA.
- Despliegue: Core ML (`coremltools`, `MLModel` con `ComputeUnit.CPU_AND_NE`); no es compatible directamente con vLLM, llama.cpp, Ollama o TGI al ser un encoder Core ML.
- Latencia y throughput: segun la tabla anterior, de 5,88 ms a 128 tokens hasta 49,37 ms a 1024 tokens en M2 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia |
|---|---|---|---|---|
| modernbert-ja-130m-coreml-ane | 130M | 1024 (buckets) | Core ML / ANE | MIT |
| sbintuitions/modernbert-ja-130m (base) | 130M | no disponible | safetensors / PyTorch | MIT |
| jevlite-modernbert-base-coreml (mismo autor) | no disponible | no disponible | Core ML / ANE | no disponible |

No se dispone de datos de rendimiento comparativo con otros encoders japoneses en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto ni responde instrucciones por si mismo.
- Longitudes de secuencia fijas (128, 256, 512, 1024); entradas de otra longitud requieren padding o truncamiento al bucket correspondiente.
- Solo soporta japones e ingles; el rendimiento en otros idiomas no esta garantizado.
- La conversion esta ligada a `macOS26` y al ANE; no es portable a otras plataformas sin reconversion.
- La similitud coseno frente a PyTorch FP32 es alta pero no perfecta (minimo 0,994968 a 256 tokens), por lo que puede haber pequenas divergencias numericas.
- Riesgo de sesgos y alucinacion heredado del modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base upstream.
- El autor advierte explicitamente que este repositorio no es un modelo JevLite; los modelos de decision viven en repositorios `jevlite-*`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eightman999/modernbert-ja-130m-coreml-ane
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Repositorios JevLite del mismo autor (mencionados en la model card): `jevlite-personal-ja-coreml`, `jevlite-swechat-ja`, `jevlite-swechat-en`, `jevlite-modernbert-base-coreml`
