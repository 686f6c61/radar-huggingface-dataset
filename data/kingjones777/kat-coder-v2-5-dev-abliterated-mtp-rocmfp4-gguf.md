# kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF es una cuantización GGUF del modelo KAT-Coder-V2.5-Dev de Kwaipilot, un modelo MoE de código de 35.505 millones de parámetros totales, en su variante "abliterated" (sin mecanismos de rechazo) y con bloque MTP (Multi-Token Prediction) para decodificación especulativa. El repositorio lo publica kingjones777 y se centra en ofrecer una escalera de cuantizaciones ROCmFP4/ROCmFPX optimizadas para AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, "Strix Halo"), con soporte dual de los backends HIP (ROCm) y Vulkan desde un único binario.

El modelo resuelve el problema de ejecutar un MoE de 35B en hardware AMD de consumo con memoria unificada, manteniendo el bloque de predicción multi-token funcional para acelerar la generación. Su relevancia actual radica en que publica mediciones concretas de velocidad (hasta 1713 tok/s de prefill y 107 tok/s en generación de código) y en que el autor documenta explícitamente que no es suyo el trabajo de abliteración ni el modelo base, sino solo la cuantización y las mediciones.

La licencia es Apache 2.0 y el repositorio ocupa 121,3 GB con cuatro ficheros GGUF de entre 17,88 y 30,89 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con bloque MTP (Multi-Token Prediction) |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | 3B (indicado por el sufijo "35B-A3B") |
| Longitud de contexto | Hasta 131.072 tokens (según el ejemplo de ejecución con `--context 131072`) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (4,65 BPW), Q4_0_ROCMFP4_STRIX_LEAN (4,39 BPW), Q6_0_ROCMFPX_AGENT (7,58 BPW), Q6_0_ROCMFPX_LEAN (6,61 BPW), MTPq8-Q4_0_ROCMFP4_STRIX_LEAN |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Kwaipilot/KAT-Coder-V2.5-Dev, un transformer MoE de 35,5B parámetros totales con 3B activos por token, orientado a generación de código. Sobre él, jakeroxs produjo una versión "abliterated" (eliminación del comportamiento de rechazo) y con bloque MTP para decodificación especulativa. kingjones777 añade la cuantización ROCmFP4/ROCmFPX y un fichero específico (`MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf`) que re-cuantiza los diez tensores `blk.40` del bloque draft a Q8_0 para que el build actual de Super ROC acepte el drafting al cargar.

El proceso de cuantización documentado es `llama-quantize --output-tensor-type q6_K` sobre el checkpoint BF16, sin imatrix. El fichero con MTP en Q8_0 se construyó empalmando los diez pesos `blk.40` desde el fichero no abliterated, tras comprobar que la abliteración no los había modificado; los otros 743 tensores son idénticos byte a byte. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO. La innovación técnica destacable es la decodificación especulativa mediante el bloque MTP integrado, que aporta según el autor un +6,5 % en Vulkan y un +8,9 % en ROCm.

## Capacidades

- Generación de texto y código especializado (modelo orientado a programación, con mediciones específicas en un workload de código).
- Razonamiento multi-paso y modo "think" (el ejemplo de ejecución incluye `--think off`, lo que indica que existe la etiqueta think).
- Tool calling / function calling: el autor reporta 7/7 llamadas correctas en modo `tool_choice required` y 7/7 en modo `auto`.
- Decodificación especulativa con MTP integrado (draft nativo en el propio GGUF).
- Soporte multi-turno y conversacional (pipeline `text-generation`, tag `conversational`).
- Variante "abliterated": sin mecanismos de rechazo, orientada a uso sin censura.
- Ejecución dual HIP (ROCm) y Vulkan desde un único binario.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling y decodificación especulativa MTP, con 107,3 tok/s de media en generación de código sobre Strix Halo. Puede integrarse en pipelines de CI/CD para autocompletado, revisión o generación de tests.
- Asistentes de programación locales en estaciones de trabajo AMD: con 17,88 GiB en el fichero STRIX_LEAN cabe en memoria unificada de 128 GB (Ryzen AI Max+ 395) y ofrece 80,76 tok/s en Vulkan para bucles de chat y agentes.
- Procesamiento de prompts largos y RAG: el backend ROCm prefill a 478 tok/s en el fichero STRIX_LEAN, adecuado para contextos de hasta 131.072 tokens y consultas con documentos extensos.
- Agentes autónomos multi-paso: el soporte de tool calling (7/7 en pruebas del autor) y el modo conversacional permiten construir bucles de agente con llamadas a herramientas.
- Evaluación de cuantizaciones y benchmarking de hardware AMD: el repositorio publica mediciones reproducibles (perplejidad 7,57917 a contexto 4096) y sirve como referencia para comparar ROCmFP4 frente a Q6.
- Aplicaciones sin censura: la variante abliterated permite usos donde se requiere evitar rechazos, aunque con los riesgos asociados que se detallan más abajo.
- Despliegue en GPUs RDNA 3/3.5/4 con menos memoria: el build de preview permite mantener capas en memoria de sistema a menor velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Las mediciones del autor son de rendimiento y calidad de cuantización:

| Medición | Resultado |
|---|---|
| Prompt processing (1566 tokens, Strix Halo, ROCm 7.2.4) | 1713,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 84,7 tok/s |
| Generación de código (6 prompts, media y rango) | 107,3 tok/s (102,4-111,0) |
| Tokens draft aceptados | 927/1367 |
| Tool calls correctas (required / auto) | 7/7 / 7/7 |
| Perplejidad a contexto 4096 | 7,57917 (idéntica antes y después del empalme Q8_0) |
| Perplejidad en llama.cpp (ROCmFPX) | 7,5845 |
| Ganancia MTP | +6,5 % Vulkan, +8,9 % ROCm |
| Prefill STRIX_LEAN en ROCm | 478 tok/s |
| Decode STRIX_LEAN en Vulkan (workload code) | 80,76 tok/s |

## Requisitos de hardware

- VRAM estimada: entre 17,88 GiB (Q4_0_ROCMFP4_STRIX_LEAN) y 30,89 GiB (Q6_0_ROCMFPX_AGENT) según el fichero.
- GPU recomendada principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada, con ROCm 7.2.4.
- GPUs de preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), con build "AMD Preview 1".
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria de sistema a menor velocidad.
- Opciones de despliegue: Super ROC (servidor propio con `superroc serve`), llama-server (llama.cpp) con backends Vulkan o ROCm, y flags `--spec-type draft-mtp`.
- Latencia y throughput: ver tabla de benchmarks (1713,1 tok/s prefill, 84,7 tok/s generación general, 107,3 tok/s en código en Strix Halo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base Kwaipilot/KAT-Coder-V2.5-Dev comparte arquitectura (35B-A3B MoE) pero no es abliterated ni incluye las cuantizaciones ROCmFP4; y jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF es el checkpoint abliterated del que deriva esta cuantización. No hay datos de rendimiento de terceros para comparar.

## Limitaciones y advertencias

- La variante "abliterated" elimina los mecanismos de rechazo del modelo; puede producir contenido que el modelo original rechazaría y requiere controles adicionales en producción.
- Riesgo de alucinación inherente a modelos de generación de código; no se han publicado evaluaciones de fiabilidad.
- Los idiomas soportados no están documentados.
- El fichero `MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf` es necesario para que el drafting MTP funcione en el build actual de Super ROC; los ficheros originales con el bloque draft en 4 bits son rechazados al cargar y sirven sin drafting.
- El ftype 105 (`STRIX`) no se publica deliberadamente porque deja `output.weight` y los tensores `*_shexp` a 4 bits.
- Las mediciones de velocidad son de un solo autor y un solo hardware (Strix Halo); no hay datos publicados para otras GPUs AMD.
- Las banderas MTP recomendadas son para uso de un solo turno; para trabajo multi-turno o agéntico el autor indica que deben eliminarse.
- Licencia Apache 2.0, pero el autor advierte que el modelo base y la abliteración no son su trabajo; conviene revisar las condiciones de los repositorios originales.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Checkpoint abliterated de origen: https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF
- Repositorio Super ROC: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
