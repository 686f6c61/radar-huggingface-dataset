# litert-community/SmolLM3-3B

## Resumen

SmolLM3-3B en formato LiteRT-LM es la conversion del modelo base HuggingFaceTB/SmolLM3-3B, un decoder de 3.000 millones de parametros desarrollado por Hugging Face, al runtime on-device de Google (LiteRT-LM, el motor que sucede a TensorFlow Lite). El objetivo es ejecutar un modelo de razonamiento pequeno directamente en dispositivos de borde: telefonos Android, iPhone, Raspberry Pi, PCs con Windows y Macs con Apple Silicon, sin depender de una GPU de servidor ni de la nube.

El modelo base emplea atencion con GQA, un esquema de atencion NoPE (sin positional encoding en determinadas capas) y entrenamiento con contexto largo, e incluye soporte multilingue. La version publicada por litert-community se distribuye en tres variantes `.litertlm`: una int8 de 3,13 GB para GPU de Mac/Android o CPU, y dos int4 blockwise de unos 2,00 GB pensadas para iPhone y GPU de Windows respectivamente. La relevancia actual radica en que LiteRT-LM permite delegar todas las operaciones al acelerador del dispositivo (1500+ ops delegadas en Galaxy S26 y Mac Studio M4 Max) con decodificacion entre 24 y 132 tokens por segundo, lo que habilita inferencia local de un modelo de 3B con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con GQA y atencion NoPE (modelo base SmolLM3-3B) |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens de KV cache en la variante int4; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | int8 (SmolLM3-3B.litertlm) e int4 blockwise block-32 + OCTAV optimal-clipping simetrico con embeddings INT8 |
| Idiomas soportados | no disponible (la model card cita "multilingual support" sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La ficha corresponde a una version convertida y cuantizada del modelo base SmolLM3-3B de Hugging Face. El modelo base es un decoder de 3.000 millones de parametros con Grouped Query Attention (GQA) y un esquema de atencion NoPE, entrenado con soporte multilingue y contexto largo, pensado como un razonador pequeno de codigo abierto. Los detalles de composicion del dataset, numero de tokens de entrenamiento y si se aplico RLHF o DPO no estan disponibles en la informacion proporcionada.

La conversion a LiteRT-LM utiliza `litert-torch` (antes `ai-edge-torch`) y produce grafos optimizados para el runtime: la version int4 emplea cuantizacion blockwise de bloque 32 con clipping optimo OCTAV, pesos simetricos y embeddings en INT8; el computo es entero. La revision del 6 de octubre de 2026 reescribio el grafo GPU de las variantes int8 e int4 (sin cambiar los pesos): sustituyo dos operaciones DYNAMIC_UPDATE_SLICE por capa y BATCH_MATMUL por un composite `odml.cache_update` por capa mas composites `odml.runtime_bmm` para los productos de atencion, y anadio un tensor de firma `param_tensor` (INT32[1,1,1,7]) que rellena el runtime. La mascara de atencion permanece en FLOAT32 y se suma a los logits por broadcast. Tambien se anadio una firma de prefill de 16 tokens que comparte los buffers de pesos con la firma existente (solo crece la estructura del grafo).

## Capacidades

- Generacion de texto en espanol e idiomas adicionales segun el soporte multilingue del modelo base.
- Razonamiento de proposito general con un modelo de 3B, orientado a tareas que caben en contexto de 4096 tokens.
- Ejecucion 100 % local en dispositivos de borde: Android, iPhone, Windows, macOS y Raspberry Pi.
- Inferencia con delegacion completa al acelerador (GPU o CPU) mediante LiteRT-LM.
- Demostracion web en navegador con WebGPU usando `SmolLM3-3B.litertlm`.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de chat local en Android: usar `SmolLM3-3B.litertlm` (int8) o la variante int4 con la GPU del telefono, con 24,4 tok/s de decodificacion y 382 tok/s de prefill en Galaxy S26, sin enviar datos a la nube.
- Chat en iPhone con prompts cortos: usar `SmolLM3-3B_q4_block32_ekv4096.litertlm` (2,00 GB) para conversaciones de hasta 2.048 tokens, donde la cuantizacion int4 blockwise reduce la huella en memoria.
- Escritorio Windows con GPU: usar `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm` (2,01 GB) en escenarios con prompts largos; en pruebas con una RTX 5080 Laptop copio correctamente un numero de 48 digitos en 9 de 9 prompts de 2.300 a 3.600 tokens, frente a 0 de 9 con la variante sin el arreglo.
- Prototipado en Mac con Apple Silicon: la variante int8 alcanza 131,8 tok/s de decodificacion, 1.481 tok/s de prefill y 185 ms de TTFT en Mac Studio M4 Max, adecuada para iteracion rapida de prompts y evaluacion de calidad.
- Inferencia en Raspberry Pi o CPU de escritorio: la variante int8 corre en CPU con delegacion de operaciones (medido en Galaxy S26 CPU: 9,7 tok/s decode, 166 tok/s prefill, TTFT 6,29 s).
- Demostracion en navegador: la demo web de LiteRT-LM carga `SmolLM3-3B.litertlm` por WebGPU para pruebas sin instalacion.
- Evaluacion comparativa de runtimes on-device: los datos publicados en edge-compat permiten comparar LiteRT-LM frente a otros runtimes con el mismo modelo y medir ops delegadas, TTFT y throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia en dispositivo:

| Dispositivo | Variante | Runtime / backend | Decode (tok/s) | Prefill (tok/s) | TTFT | Ops delegadas |
|---|---|---|---:|---:|---:|---|
| Galaxy S26 | int8 (`SmolLM3-3B.litertlm`) | LiteRT-LM prebuilt-adac974b, GPU | 24,4 | 382 | 2,72 s | 1509/1509 |
| Galaxy S26 | int8 | LiteRT-LM prebuilt-adac974b, CPU | 9,7 | 166 | 6,29 s | no disponible |
| Mac Studio M4 Max | int8 | LiteRT-LM 0.17.1, GPU | 131,8 | 1.481 | 185 ms | 1509/1509 |
| Galaxy S26 | int4 (`q4_block32`) | LiteRT-LM prebuilt, GPU | 16,0 | 452 | 2,33 s | 1512/1512 |
| Mac Studio M4 Max | int4 (`q4_block32`) | LiteRT-LM 0.17.1, GPU | 106,0 | 1.641 | 168 ms | 1512/1512 |
| Pixel 8a | int8 | LiteRT-LM 0.16.0, GPU | no disponible | no disponible | no disponible | 1476/1476 |

Adicionalmente, en la prueba de reproduccion de un numero de 48 digitos con 9 prompts de 2.300 a 3.600 tokens (Windows PC, GeForce RTX 5080 Laptop, LiteRT-LM 0.21.0, 23-12-2026), la variante `long_prompt_fix` acerto 9 de 9 y la variante sin arreglo 0 de 9.

## Requisitos de hardware

- VRAM/tamano en disco: 3,13 GB para la variante int8 y 2,00-2,01 GB para las variantes int4 (tamano de archivo; la memoria en ejecucion incluye el KV cache de 4096 tokens).
- iPhone: usar la variante int4 `SmolLM3-3B_q4_block32_ekv4096.litertlm` (2,00 GB), pensada para chats de hasta 2.048 tokens.
- GPU de Windows: usar `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm` (2,01 GB) si los prompts pueden superar los 2.048 tokens.
- GPU de Mac o Android, o CPU de equipo, Raspberry Pi o Android: usar `SmolLM3-3B.litertlm` (int8, 3,13 GB).
- Rendimiento medido: 24,4 tok/s (decode) en Galaxy S26 GPU, 131,8 tok/s en Mac Studio M4 Max GPU con int8; 16,0 y 106,0 tok/s respectivamente con int4.
- Despliegue: runtime LiteRT-LM (repositorio google-ai-edge/litert-lm); en Android mediante `com.google.ai.edge.litert:litert`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Cabe en GPU de consumo en el sentido de que el dispositivo ejecuta el modelo con 2-3 GB de almacenamiento; la delegacion completa se midio en Pixel 8a, Galaxy S26, Mac Studio M4 Max y una RTX 5080 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| litert-community/SmolLM3-3B | 3B | 4096 (KV cache en int4) | Apache-2.0 | Hugging Face, formato `.litertlm` | Conversion on-device de SmolLM3-3B, medidas publicadas en edge-compat |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | Apache-2.0 | Hugging Face, pesos originales | Modelo base sin cuantizar; requiere runtime estandar |
| Alternativas de 3B on-device | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Problema conocido en `SmolLM3-3B_q4_block32_ekv4096.litertlm`: con la GPU y ajustes por defecto puede copiar mal numeros largos o entrar en repeticion cuando el prompt supera unos 2.048 tokens sin lanzar error; para prompts largos usar `SmolLM3-3B_q4_block32_ekv4096_long_prompt_fix.litertlm`.
- El arreglo de prompts largos no se probo en telefono ni se midio velocidad; el archivo `SmolLM3-3B.litertlm` (int8) no se probo para este problema.
- La cuantizacion int4 puede degradar la calidad respecto al modelo base en tareas sensibles a precision numerica, aunque no se publican evaluaciones de calidad.
- Riesgo de alucinacion propio de un modelo de 3B; no hay datos publicados de tasas de alucinacion ni de sesgos.
- Idioma: la model card solo cita soporte multilingue sin detallar que idiomas estan cubiertos ni su calidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, pero debe conservarse el aviso de licencia y atribucion.
- El contexto practico de la variante int4 queda limitado a 4096 tokens de KV cache y, en el caso iPhone, a conversaciones de hasta 2.048 tokens.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no asumirlas en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/SmolLM3-3B
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web en navegador: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/SmolLM3-3B
- Registro de medidas edge-compat (smollm3-3b): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b/CARD.md
- Registro de medidas edge-compat (smollm3-3b-int8): https://github.com/john-rocky/edge-compat/blob/main/cards/smollm3-3b-int8/CARD.md
- Medicion de litert-torch en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
