# jacobi/quartz-4b

## Resumen

Quartz 4B (`quartz-4b-v8`) es un modelo multimodal any-to-any desarrollado por jacobi, construido como un ajuste fino del `google/gemma-4-E4B-it`. Su propuesta diferencial es un diseno de doble cabeza ("dual-head") que sirve dos modos de operacion sobre un unico almacen KV compartido: un "System 1" de decisiones calibradas en un solo paso (clasificacion, abstenccion, puntuacion, seleccion multiple, cajas delimitadoras, intervalos temporales y de texto, con intervalos creibles al 95%) y un "System 2" de chat generativo compatible con la API de OpenAI, con razonamiento, salidas estructuradas y decodificacion especulativa sin perdida.

El modelo mantiene intacto el comportamiento de chat del Gemma 4 base (el autor reporta un "drift" de `0.000000`) y anade capacidades de vision grounding, audio y video, junto con una ventana de contexto de 1M de tokens. Esta pensado para ejecutarse sobre el motor de inferencia Quartz, escrito en Rust puro, con soporte para CUDA (incluido `NVFP4` en arquitecturas Blackwell), Metal en Apple Silicon y CPU x86_64 con AVX-512 y AVX2.

Su relevancia actual reside en la combinacion de decisiones calibradas de baja latencia (sin generacion de tokens) con un chat generativo completo en un unico modelo de 4B, lo que permite enrutar consultas entre ambos modos y escalar a razonamiento completo solo cuando es necesario. Se distribuye en cuantizaciones `nvfp4`, `int8` y `q4_0`, con pesos autocontenidos que embeben el tokenizador de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal dual-head (System 1 de decisiones + System 2 generativo) sobre `google/gemma-4-E4B-it`; soporte de decodificacion especulativa MTP / EAGLE-3 / Prompt-Lookup N-Gram |
| Parametros totales | 4B (modelo base `gemma-4-E4B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | `nvfp4` (4.50 bpw), `int8`, `q4_0` |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Gemma |
| Formato de pesos | `.safetensors` con tokenizador embebido (`__quartz.tokenizer_json`) + shard `lm_head` perezoso `.lm_head.qshard`; LoRA en `.lora.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y anade una segunda cabeza de decision ("System 1") que comparte el almacen KV con la cabeza generativa ("System 2"). La cabeza System 1 produce decisiones evidenciales calibradas de tipo Dirichlet/Beta en una sola pasada, con intervalos creibles al 95%, y utiliza un `lm_head` cargado de forma perezosa mediante `mmap` sobre un shard `.qshard`, lo que elimina fallos de `lm_head` en el trafico de System 1. La cabeza System 2 ofrece chat compatible con OpenAI, salidas estructuradas con `json_schema` estricto, cascada de razonamiento nativa con etiquetas think y decodificacion especulativa sin perdida.

El ajuste incorpora tres sidecars LoRA de "zero-drift" (sin degradar el comportamiento base): un especialista en vision grounding entrenado con SFT de 3 vias y `Visual-RFT` (`Dr.GRPO + DAPO`), un sidecar de razonamiento con RLVR on-policy (`STaR`) y un sidecar de matematicas con RLVR `ReTool`/DAPO. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. El motor de inferencia Quartz esta escrito en Rust puro y soporta CUDA, Metal y CPU AVX-512/AVX2.

## Capacidades

- Generacion de texto y chat multi-turno compatible con la API de OpenAI (`/v1/chat/completions`).
- Decisiones calibradas en un solo paso (`/v1/decide`, `/v1/decisions`): `choice`, `noul` (abstenccion), `score`, `multi_choice`, `box`, `time_span` y `text_span`, con intervalos creibles al 95%.
- Vision grounding: localizacion de cajas delimitadoras de vocabulario abierto en imagenes, documentos e interfaces de usuario.
- Procesamiento de audio: clasificacion y localizacion temporal exacta (`time_span`).
- Procesamiento de video multifotograma: clasificacion, QA de video y grounding temporal.
- Razonamiento nativo con cascada de etiquetas think y escalado a System 2 mediante `/v1/escalate`.
- Salidas estructuradas estrictas mediante `json_schema`.
- Decodificacion especulativa sin perdida (MTP, EAGLE-3, Prompt-Lookup N-Gram).
- Capacidades multilingues (ingles y multilingue).
- Contexto largo de hasta 1M de tokens con recuperacion de tipo NIAH disperso.

## Casos de uso

- Enrutamiento y triaje de consultas: usar System 1 (`/v1/decide`) para clasificar o puntuar entradas en milisegundos (p50 de 108 ms en modo puro S1) y escalar a System 2 solo las que lo requieran, reduciendo coste y latencia.
- Grounding visual en documentos e interfaces: localizar campos, botones o regiones en capturas de pantalla y facturas con la cabeza `box`, adecuada por su rendimiento en `doc/doc` (68.0% Acc@0.5) y `ui/ui` (78.0%).
- Moderacion y abstenccion calibrada: emplear la decision `noul` y las probabilidades calibradas (88.5 de calibracion en JevBench) para decidir cuando el modelo debe abstenerse en lugar de responder.
- Analisis de audio a gran escala: clasificar y localizar eventos en clips con `time_span`, con un factor de 62.5x mas rapido que tiempo real (RTF 0.016), apto para pipelines de transcripcion y monitorizacion.
- Analisis de video multifotograma: QA de video y deteccion de conflictos audio-video a 38-40 FPS, util para inspeccion automatizada de contenido.
- Asistentes con contexto largo: procesar documentos extensos o historiales de conversacion de hasta 1M de tokens con recuperacion de passkeys y decisiones exactas.
- Generacion de codigo y texto estructurado: usar System 2 con `json_schema` estricto para integrar el modelo en pipelines que requieran salidas parseables.

## Benchmarks y rendimiento

Resultados reportados por el autor (RTX 5090, CUDA en Rust puro, sin contaminacion en JevBench):

| Benchmark | Metrica | quartz-4b-v8 (int8 / nvfp4) | Referencia |
|---|---|---:|---|
| ImageJevBench Box (300 imgs, @560) | BoxIntel / Acc@0.5 / Acc@0.75 / p50 | 68.79 / 78.7% / 57.3% @ 363.8 ms | E4B-it base: 58.24 / 66.0% @ 2.010 ms |
| JevBench Text (MoE local) | Overall / Hard / Cal (ECE) | 86.1-86.6% / 72.1-73.0% / 88.5 (0.0577) | Mejor calibracion entre pares de 4B |
| JevBench Text (S1 puro, 0 tokens gen.) | Overall / Cal / Throughput C=8 | 73.2% / 83.3 / 73.8 dec/s (108 ms p50) | 1.53x h2o-lightning-4b (48.2 dec/s) |
| Audio (500 clips) | Cls Acc / tAcc@0.5 / p50 | 92.2% / 100.0% (0.901 tIoU) @ 95-97 ms | 62.5x mas rapido que tiempo real |
| Video multifotograma (265 clips) | Cls Acc / tAcc@0.5 / FPS | 98.0% / 96.3-97.6% @ 38.4-40.0 FPS | 100% en conflicto AV |
| Long Context Sparse NIAH (4K-1M) | Block Recall & S1 Acc / Passkey | 100% (56/56) @ 71-115 ms / 723 ms | - |

Desglose de ImageJevBench Box: `coco/single` 96.3%, `coco/ref` 80.0%, `ui/ui` 78.0%, `doc/doc` 68.0%, `coco/small` 60.0%. Desglose de JevBench: `judge_hard` 94.1%, `long_policy` 73.7%, `ambiguous` 85.7%, `temporal_numeric` 46.7%.

## Requisitos de hardware

- VRAM estimada: `nvfp4` ~7.0 GiB, `int8` ~9.0 GiB, `q4_0` ~7.0 GiB (tamanos de archivo reportados).
- GPU recomendadas: RTX 50-series / Blackwell para `nvfp4`; CUDA `sm_80+` para `q4_0`; Apple Silicon (Metal) y CPU x86_64 (AVX-512/AVX2) para `q4_0`.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~9 GiB de VRAM para `int8` y ~7 GiB para `nvfp4`/`q4_0`.
- Despliegue: motor Quartz en Rust puro (`quartz serve`), con endpoints compatibles con OpenAI; soporta CUDA, Metal y CPU.
- Rendimiento reportado: 261 tok/s en chat (`nvfp4`), 592.5 tok/s con `B=8`, 73.8 dec/s en System 1 con `C=8`, 401 tok/s en CUDA y 73 tok/s en CPU (`q4_0`), 40 FPS en video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quartz-4b-v8 | 4B | 1M | BoxIntel 68.79; JevBench 86.6%; audio RTF 0.016 | Gemma | Hugging Face |
| google/gemma-4-E4B-it | 4B | no disponible | BoxIntel 58.24; base de chat preservada | Gemma | Hugging Face |
| h2o-lightning-4b | 4B | no disponible | 48.2 dec/s en System 1 (C=8) | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es Gemma, con las restricciones de uso comercial que esta impone; conviene revisar sus terminos antes de desplegar en produccion.
- El modelo depende del motor Quartz (Rust) para aprovechar sus capacidades diferenciales; fuera de ese entorno puede no ofrecer el mismo rendimiento ni los endpoints de System 1.
- El rendimiento en `temporal_numeric` es bajo (46.7%), lo que sugiere dificultades con razonamiento temporal numerico.
- En `coco/small` el Acc@0.5 es del 60.0%, con menor precision en objetos pequenos.
- Los benchmarks son reportados por el autor y no han sido verificados de forma independiente; el numero de descargas y likes es 0, lo que indica escasa validacion por la comunidad.
- Riesgo de alucinacion inherente a los modelos generativos, mitigado parcialmente por la abstenccion calibrada de System 1.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento en la informacion disponible.
- El contexto de 1M de tokens puede implicar un coste de memoria y latencia elevado en funcion del hardware.

## Enlaces

- Hugging Face: https://huggingface.co/jacobi/quartz-4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Motor de inferencia Quartz: https://github.com/jpetrucciani/quartz
