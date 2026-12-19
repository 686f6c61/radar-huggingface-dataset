# hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090-1M

## Resumen

NemoChonk-Nano-95B-A7B-Siphon-5090-1M es una cuantizacion agresiva del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview (95.000 millones de parametros totales, 7.000 millones activos) publicada por el usuario hxyulin. El objetivo es ejecutar el modelo completo, junto con un drafter MTP de 3 tokens, en una unica GPU consumer de 32 GB (RTX 5090) con un contexto de hasta 1.048.576 tokens, manteniendo una velocidad de 183-240 tok/s. La receta combina cuantizacion vectorial AbsVQ-8D-256 con rotaciones Hadamard (H_256) y LDLQ sobre las 28 capas MoE enrutadas, dejando las proyecciones densas en INT8 simetrico.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion extrema (aproximadamente 2,28 bits por peso de media) que hace viable un modelo de 95B en hardware de consumo, algo impensable con cuantizaciones convencionales de 4 bits. El checkpoint ocupa 27,78 GiB en disco (8 shards) y 26,28 GiB de VRAM en inferencia, con 4,14 GiB libres en una RTX 5090. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral5), 40 bloques, 28 capas MoE enrutadas |
| Parametros totales | 95.000 millones (aproximado, segun nombre del modelo); 28.596.070.879 pesos reales en el repo cuantizado |
| Parametros activos | 7.000 millones (aproximado, segun nombre A7B) |
| Longitud de contexto | 1.048.576 tokens (1M) con KV en UVA; 524.288 (512K) 100% residente en VRAM |
| Tipos de cuantizacion | AbsVQ-8D-256 + H_256 + LDLQ (2,0625 bpw en MoE), INT8 simetrico por fila en densas, BF16 en embeddings, NVFP4 en KV cache |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, 27,78 GiB), libreria siphon |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo mistral5 con 40 bloques, de los cuales 28 son capas MoE enrutadas con dos matrices por capa (W1 y W2, 56 matrices en total). La cuantizacion aplicada por hxyulin usa cuantizacion vectorial AbsVQ de 8 dimensiones con 256 entradas de codigo, precedida de una rotacion Hadamard de 256 puntos (H_256), alcanzando 2,0625 bits por peso en las capas MoE. Sobre W1 se aplica LDLQ con Full-768 cross-chunk Sigma_lat (una mejora de 2,5-3,5 dB de SQNR OOD), y sobre W2 se aplica LDLQ con cuadratura exacta Gauss-Hermite GH^0.5 en 26 bloques. Las proyecciones densas (GDP, DSA, Shared MoE, lm_head) se mantienen en INT8 simetrico por fila (8,00 bpw), los embeddings en BF16 nativo (16,0 bpw) y se incluye un drafter MTP de 3 tokens en ~1,8 bpw.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La innovacion tecnica destacable de esta version es la combinacion de cuantizacion vectorial con rotaciones Hadamard y LDLQ para preservar la calidad a precisiones sub-3-bit, junto con el soporte de KV cache NVFP4 en bloque de 16 y un mecanismo de MTP (multi-token prediction) sin perdida (100% bit-identico) que acelera la decodificacion de 183 a 240 tok/s.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 1M tokens.
- Razonamiento cientifico de nivel doctorado: 21/30 (70,0%) en GPQA-Diamond con n=30.
- Razonamiento multi-paso y cadenas de pensamiento (capacidad heredada del modelo base).
- Decodificacion especulativa mediante drafter MTP de 3 tokens incluido en el checkpoint, con paridad bit-exacta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, bases de codigo o expedientes legales en una sola pasada sin chunking, usando el KV cache NVFP4 en UVA para no agotar la VRAM de una RTX 5090.
- Razonamiento cientifico y tecnico en local: el 70% en GPQA-Diamond permite usar el modelo como asistente de investigacion en estaciones de trabajo con una sola GPU consumer, sin depender de APIs en la nube.
- Generacion de codigo en pipelines de desarrollo: el modelo puede integrarse en flujos de autocompletado o revision de codigo con contexto largo (repositorios completos), aunque la ausencia de datos sobre tool calling limita la automatizacion de agentes.
- Servicio de chat de larga duracion: la ventana de 512K-1M tokens permite mantener conversaciones multi-turno con memoria practicamente ilimitada, adecuado para asistencia tecnica especializada.
- Prototipado e investigacion de cuantizacion: el checkpoint sirve como referencia reproducible de la receta AbsVQ + Hadamard + LDLQ para investigadores que quieran validar tecnicas de compresion extrema en modelos MoE.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en una RTX 5090 local, es apto para datos sensibles que no pueden salir a servicios externos.
- Evaluacion comparativa de cuantizaciones: la lineup de checkpoints del autor (Siphon-5090, Siphon-24G, NVFP4) permite medir el compromiso calidad-VRAM-contexto en un mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA-Diamond (n=30) | 21/30 (70,0%, 87,5% parsed) | A 180,5 tok/s sostenidos, 2,8 min de tiempo total |
| OOD MeanKL (816 tokens) | 0,0950 | Frente a 0,1107 de la v1 y 0,0569 de Siphon-5090 |
| OOD Top-1 | 88,97% | Frente a 86,52% de la v1 y 92,52% de Siphon-5090 |
| Velocidad RTX 5090 (512K, VRAM) | 182,49 tok/s plain / 238,21 tok/s MTP | Carga en 1,75 s |
| Velocidad RTX 5090 (1M, UVA) | 183,18 tok/s plain / 239,63 tok/s MTP | Carga en 1,75 s |
| Velocidad Apple M5 Max (Metal) | 49,15 tok/s plain / 70,00 tok/s MTP | Paridad bit-exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 26,28 GiB en inferencia (incluye los 40 bloques, el drafter MTP de 0,64 GiB y 1,50 GiB de embed_tokens que se fijan automaticamente en RAM del host en GPUs de 36 GB o menos).
- GPU recomendada: RTX 5090 de 32 GB (objetivo principal, con 4,14 GiB libres). En GPUs de 24 GB (4090/3090) se requiere el checkpoint Siphon-24G del mismo autor.
- Cabe en GPU consumer: si, en RTX 5090 (sm_120a verificado en vivo). En Apple M5 Max via Metal alcanza 49-70 tok/s.
- Opciones de despliegue: motor Siphon (Rust, repositorio github.com/hxyulin/siphon-engine) con subcomandos serve y bench. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio de 1,75 s; 182-184 tok/s en modo plano y 238-240 tok/s con MTP de 3 tokens en RTX 5090; 49-70 tok/s en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (OOD MeanKL / GPQA-D) | VRAM en RTX 5090 | Licencia |
|---|---|---|---|---|---|
| Siphon-5090-1M (este) | 95B totales / 7B activos | 512K VRAM / 1M UVA | 0,0950 / 21/30 | 26,28 GiB | Apache 2.0 |
| Siphon-5090 (V3) | 95B / 7B | 512K | 0,0569 / 24/30 | 29,66 GiB | Apache 2.0 |
| Siphon-24G (V3) | 95B / 7B | 24 GB GPUs | 0,1594 / no disponible | 23,10 GiB | Apache 2.0 |
| Siphon-5090 v1 (Dec 18) | 95B / 7B | 128K | 0,1107 / 22/30 | 29,45 GiB | Apache 2.0 |
| NemoChonk-Nano-95B-A7B-NVFP4 | 95B / 7B | no disponible | no disponible | 58,39 GiB | Apache 2.0 |

La comparativa con modelos de otros autores (por ejemplo, otros MoE de 95B cuantizados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a ~2,28 bpw introduce perdida de calidad medible: el MeanKL OOD empeora de 0,0569 (Siphon-5090) a 0,0950 y el GPQA-Diamond baja de 24/30 a 21/30. Para maxima calidad en 32 GB conviene el checkpoint Siphon-5090.
- El contexto de 1M depende de KV cache en UVA (memoria unificada host-dispositivo), lo que implica latencias mayores y dependencia del ancho de banda PCIe; el contexto 100% residente en VRAM se limita a 512K.
- El modelo base es un preview (mistralai/NemoChonk-Nano-95B-A7B-Preview), por lo que puede presentar inestabilidades propias de versiones preliminares.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado fuera del ingles.
- Tool calling y capacidades de agente no documentadas: no es recomendable asumir soporte de function calling en produccion sin validacion previa.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las limitaciones del modelo base deben verificarse en la model card de mistralai.
- El despliegue depende de un motor propio (Siphon, en Rust) con 0 descargas y 0 likes en el Hub; el soporte comunitario y la madurez del ecosistema son limitados.
- No hay datos sobre sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090-1M
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint de maxima calidad: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090
- Checkpoint NVFP4 sin perdida: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-NVFP4
- Motor Siphon: https://github.com/hxyulin/siphon-engine
