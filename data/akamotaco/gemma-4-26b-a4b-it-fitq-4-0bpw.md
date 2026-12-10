# akamotaco/gemma-4-26B-A4B-it-FITQ-4.0bpw

## Resumen

Gemma 4 26B-A4B-it FITQ 4.0 bpw es una cuantizacion del modelo multimodal `google/gemma-4-26B-A4B-it`, publicada por el usuario akamotaco bajo licencia Apache 2.0. Se trata de un checkpoint derivado que reduce el peso en disco del modelo original en BF16 a un unico contenedor de 14,383 GB (12,833 GiB de pesos de texto en GPU), aproximadamente la mitad del footprint de una cuantizacion Q8_0, manteniendo una precision cercana al original segun la evaluacion incluida en la model card.

El modelo base es un transformer MoE multimodal de 30 capas con 128 expertos enrutados y 8 activos por token, con una ventana de contexto nativa de 256K tokens. Acepta entradas de imagen y texto (pipeline `image-text-to-text`) y esta orientado a conversacion. La cuantizacion emplea el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization) con asignacion de precision mixta guiada por sensibilidad y calibracion multidominio.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un MoE multimodal de ~26B parametros con contexto de 262K en hardware de consumo de gama alta (AMD Strix Halo con 96 GB de memoria unificada), con velocidades de decodificacion de 43-46 tok/s en modo autorregresivo y hasta 111 tok/s con decodificacion especulativa MTP. Es, por tanto, una opcion practica para despliegues en un solo nodo sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (30 capas, 128 expertos enrutados, 8 activos por token) |
| Parametros totales | 26B (segun nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | 4B (A4B, segun nombre del modelo base) |
| Longitud de contexto | 256K nativa (medido a 262K en el benchmark de runtime) |
| Tipos de cuantizacion | FITQ 1.0 a 4.0 bpw; mezcla de trellis `t3`-`t6`, `plain8`, `int8row` (vision tower y embeddings) y `exact` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor unico `model.fitq` (formato FITQ 1.0); requiere libreria `fitq` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 30 capas y 128 expertos enrutados, de los cuales 8 se activan por token, lo que da lugar a una relacion de parametros totales (~26B) frente a activos (~4B). Incorpora una torre de vision para el procesamiento de imagenes, coherente con su pipeline `image-text-to-text`, y una ventana de contexto nativa de 256K tokens. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO en el modelo original.

La cuantizacion se realizo con el conversor oficial `fitq` sobre el checkpoint BF16, con los parametros `--bpw 4.0 --quality max --vision int8`, en una NVIDIA RTX PRO 6000 Blackwell de 96 GB. El proceso emplea calibracion de cobertura en seis dominios (chat, code, math, multilingual, structured, tools) con 832 filas de 2.048 tokens, redondeo Hessiano bilateral en proyecciones densas, redondeo unilateral en expertos enrutados y LDLQ sobre el Hessian de la cabeza de salida. La asignacion de precision es mixta: atencion y proyecciones MLP densas usan `plain8` (114 tensores) mas trellis de alta anchura (`t4`-`t6`); los expertos enrutados usan anchuras trellis mixtas guiadas por Hessian (`t3`-`t6`); embeddings y torre de vision usan `int8row` (192 tensores). El contenedor incluye 12.625 tensores verificados con `fitq verify` y SHA-256 publicado. No se construyo con `--tp-safe`, por lo que la compatibilidad nativa es TP=1 (un solo GPU o memoria unificada).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 256K tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision cuantizada a int8.
- Razonamiento y matematicas: el dominio `math` obtiene el mejor Top-1 (94,34%) en la evaluacion A8.
- Generacion de codigo: dominio `code` con Top-1 del 83,69% en A8.
- Soporte de tool calling y function calling: dominio `tools` con Top-1 del 90,52% en A8.
- Salidas estructuradas (JSON, formatos): dominio `structured` con Top-1 del 81,43% en A8.
- Capacidades multilingues: dominio `multilingual` evaluado con Top-1 del 65,39% en A8, aunque no se detalla la lista de idiomas.
- Decodificacion especulativa MTP opcional mediante drafter Q8_0, con precision del 55-68%.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncamiento.
- Generacion de codigo en produccion: soporta tool calling y obtiene Top-1 del 83,69% en el dominio code, por lo que puede integrarse en pipelines de CI/CD para revision, autocompletado y generacion de tests.
- Asistente multimodal de documentacion: al aceptar imagen y texto, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales para extraer informacion o responder preguntas.
- Razonamiento matematico y analisis cuantitativo: el dominio math alcanza Top-1 del 94,34%, adecuado para resolucion de problemas, verificacion de calculos y tutorizacion.
- Agentes con uso de herramientas: el alto rendimiento en tools (Top-1 90,52%) y structured (81,43%) lo hace apto para orquestacion de APIs, extraccion de parametros y flujos multi-paso.
- Despliegue en estacion de trabajo unica: con 23,53 GiB de VRAM dedicada a 262K de contexto en un AMD Ryzen AI Max+ 395, permite ejecutar un MoE multimodal de 26B en hardware de consumo de gama alta sin GPU de datacenter.
- Procesamiento por lotes de documentos largos: la ventana de 256K y el prefill de 3.113-3.239 tok/s permiten ingerir documentos extensos y generar resumenes o extracciones en una sola pasada.
- Traduccion y localizacion asistida: el dominio multilingual, aunque con menor fidelidad que math o tools, permite tareas de traduccion con contexto amplio.

## Benchmarks y rendimiento

Evaluacion de calidad `fitq eval` contra el BF16 original en un conjunto held-out de 6 dominios (48 documentos, 1.702 de longitud de secuencia, 33.087 tokens puntuados; subconjunto A16: 24 documentos, 15.707 tokens).

| Modo | KL forward (media) | Ratio vs suelo BF16 | Top-1 | Top-5 | HC flips (p>=0.90) | Delta PPL vs original |
|---|---:|---:|---:|---:|---:|---:|
| Suelo BF16 teacher (bs=1 vs 16) | 0,4596 | 1,00x | 85,07% | no disponible | no disponible | -2,32% |
| FITQ 4.0 bpw A8 (FP32, 48 docs) | 0,6643 | 1,44x | 78,43% | 92,76% | 3,67% | +0,51% |
| FITQ 4.0 bpw A16 (FP32, 24 docs) | 0,6205 | 1,35x | 79,56% | 93,84% | 3,74% | +1,58% |

Desglose por dominio (A8, FP32, 48 docs):

| Dominio | Docs | Tokens | KL media | KL macro | Top-1 | HC flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 1,1059 | 1,0986 | 68,34% | 7,06% | +1,89% |
| code | 8 | 5.513 | 0,4823 | 0,4638 | 83,69% | 3,80% | +6,71% |
| math | 8 | 6.415 | 0,1195 | 0,1799 | 94,34% | 0,68% | +0,57% |
| multilingual | 8 | 6.093 | 1,0413 | 1,2223 | 65,39% | 8,29% | +1,79% |
| structured | 8 | 3.910 | 0,4161 | 0,2117 | 81,43% | 1,79% | -11,89% |
| tools | 8 | 2.225 | 0,3171 | 0,1510 | 90,52% | 1,26% | -0,27% |

Benchmark de runtime en AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395, 96 GB VRAM carve-out), Windows 11, contexto 262K, proyector de vision BF16:

| Configuracion | Tiempo de carga | VRAM dedicada (262K) | Prefill (2,5K / 10,5K) | Decode (corto / 2,5K / 10,5K) |
|---|---:|---:|---:|---:|
| FITQ 4.0 bpw (AR) | 10,9 s | 23,53 GiB | 3.239 / 3.113 tok/s | 46,1 / 44,5 / 43,7 tok/s |
| FITQ 4.0 bpw (+ MTP) | 11,2 s | 24,01 GiB | 3.148 / 3.072 tok/s | 111,0 / 86,1 / 76,4 tok/s (55-68% acc) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 23,53 GiB dedicados a contexto 262K en el benchmark publicado (AMD Strix Halo). Los pesos de texto ocupan 12,833 GiB; el resto corresponde a cache KV y buffers de contexto largo.
- GPU recomendadas: la cuantizacion se genero en una NVIDIA RTX PRO 6000 Blackwell (96 GB). Para inferencia, el benchmark oficial usa AMD Ryzen AI Max+ 395 con 96 GB de memoria unificada.
- Compatibilidad consumer GPU: no confirmada en GPUs de consumo con VRAM discreta; con 23,53 GiB a 262K de contexto, una RTX 4090 (24 GB) queda al limite y no hay datos publicados. Reduciendo la ventana de contexto, el footprint baja proporcionalmente, pero no se aportan medidas.
- Opciones de despliegue: el formato `model.fitq` requiere la libreria `fitq` y el runtime `gufo` con la extension `gemma4-fitq-ext`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de 3.239 tok/s (2,5K contexto) y 3.113 tok/s (10,5K); decode de 46,1 tok/s en contexto corto y 43,7 tok/s a 10,5K en modo autorregresivo. Con MTP: 111,0 tok/s en corto y 76,4 tok/s a 10,5K, con precision del 55-68%. Tiempo de carga de 10,9-11,2 s.
- Nota de paralelismo: `Native TP compat: TP=1`; el contenedor esta pensado para un solo GPU o sistemas de memoria unificada, no para tensor parallelism multi-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it FITQ 4.0 bpw (este) | 26B totales / 4B activos | 256K | FITQ 4.0 bpw, 14,383 GB | Apache 2.0 | Hugging Face, runtime `fitq`/`gufo` |
| google/gemma-4-26B-A4B-it (BF16 original) | 26B totales / 4B activos | 256K | BF16 | Apache 2.0 | Hugging Face, ecosistema estandar |
| Cuantizacion Q8_0 del mismo base (referencia de la model card) | 26B totales / 4B activos | 256K | Q8_0, ~25 GiB | Apache 2.0 | no disponible como artefacto concreto en esta informacion |

La model card solo aporta comparacion directa contra el original BF16 y contra una cuantizacion Q8_0 de referencia (~25 GiB). No se proporcionan datos de otros modelos de la misma categoria (por ejemplo, otros MoE multimodales de ~26B) para una comparativa de rendimiento entre familias; por tanto, esa comparacion cruzada se considera no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un derivado del modelo base, hereda los sesgos de `google/gemma-4-26B-A4B-it`, que no se detallan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. La evaluacion mide divergencia KL y coincidencia Top-1 respecto al original, no veracidad factual.
- Perdida de fidelidad por dominio: el dominio `chat` presenta Top-1 del 68,34% y HC flips del 7,06%, y `multilingual` Top-1 del 65,39% con HC flips del 8,29%; son los dominios mas afectados por la cuantizacion.
- Delta de perplejidad: `code` muestra +6,71% de PPL frente al original, lo que puede afectar a tareas de generacion de codigo sensible a la perplexidad.
- Limitaciones de contexto: aunque el contexto nativo es de 256K, el benchmark se realizo a 262K con 23,53 GiB de VRAM; ventanas menores reduciran el consumo, pero no se aportan medidas intermedias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado conviene verificar los terminos del modelo base `google/gemma-4-26B-A4B-it` antes de un despliegue productivo.
- Compatibilidad de despliegue: el formato FITQ 1.0 es propietario y requiere la libreria `fitq` y el runtime `gufo`; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Paralelismo: `TP=1` nativo; no apto para tensor parallelism multi-GPU sin reconversion.
- Idiomas: la lista de idiomas soportados no esta disponible, lo que impide garantizar cobertura linguistica en produccion.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta, y creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akamotaco/gemma-4-26B-A4B-it-FITQ-4.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
