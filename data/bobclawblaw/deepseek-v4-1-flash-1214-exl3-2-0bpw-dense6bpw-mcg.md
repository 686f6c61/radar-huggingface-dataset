# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg es una cuantizacion EXL3 de terceros del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario BobClawblaw. El modelo hereda la arquitectura MoE de DeepSeek-V4.1-Flash-1214 (40 capas, 384 expertos enrutados con top-6, ventana de contexto de 1.048.576 tokens, vision nativa multi-imagen y decodificacion especulativa DSpark), pero reduce el checkpoint de 475,3 GiB (FP8 denso + FP4 en expertos enrutados) a 143,7 GiB mediante cuantizacion EXL3 con codebook `mcg`.

La cuantizacion aplica 2,0 bpw a los expertos MoE enrutados, 6,0 bpw a las proyecciones densas, 8,0 bpw al `lm_head` y deja sin modificar embeddings, normas, routers, torre de vision y tablas Engram externas (estas ultimas con 0 GiB de RAM cableada, transmitidas desde SSD). El objetivo declarado es ejecutar el modelo en Apple Silicon de 192 GB y 256 GB (M2/M3/M5 Ultra, M5 Max 192 GB+) con un footprint total de 157,9 GiB cableados.

Su relevancia radica en que demuestra que un modelo de clase frontier con contexto de 1M puede ejecutarse en hardware de consumo profesional (Mac Studio/Ultra) sin perder demasiada fidelidad: la evaluacion de logits en FP64 sobre 65.472 tokens held-out reporta un aumento de perplejidad del +3,232% global y un Top-1 del 91,12% frente al modelo nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con 40 capas, 384 expertos enrutados top-6, vision tower nativa, MTP DSpark (mtp.0..2) y tablas Engram externas (L1, L14) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3: 2,0 bpw expertos enrutados (`halves=4`, `mcg_4`), 6,0 bpw densas (`halves=12`, `mcg_12`), 8,0 bpw `lm_head` (`halves=16`, `mul1_16`); embeddings, normas, routers, vision tower y DSpark sin modificar |
| Idiomas soportados | no disponible (la calibracion incluye Wikipedia EN/ZH y codigo multi-idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3); tablas Engram empaquetadas en SSD |
| Tamano del repo | 154,3 GB |
| Checkpoint (sin Engram empaquetado) | 143,7 GiB (135,7 GiB pesos cableados; 157,9 GiB total cableado en ejecucion) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Revision de pesos fijada | daf74f3da88c415dbce3e577bb76082f343515dd |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con 40 capas y 384 expertos enrutados con top-6 por token, acompanado de expertos compartidos (`shared_experts.*`), torre de vision nativa, cabezas de prediccion multi-token DSpark (`mtp.0..2`) para decodificacion especulativa y tablas Engram externas en las capas L1 y L14. El checkpoint upstream se distribuye en FP8 denso (escalas UE8M0 32x32) y FP4 en expertos enrutados, con embeddings, normas, routers y torre de vision en BF16.

La cuantizacion EXL3 de esta ficha emplea un cuantizador Viterbi exacto de 65.536 estados (`K=2`) implementado en Metal con 32 KiB de SRAM por threadgroup, que sustituye la busqueda por haz (beam search) por una solucion exacta en todos los expertos enrutados de las 40 capas. Segun la model card, esto supone 11,4x mas velocidad que beam search y +0,326 dB de SNR (-5,0% de error en el proxy Hessiano), alcanzando una SNR de 10,24-10,54 dB en expertos enrutados (+0,44 a +0,65 dB por encima de la curva de Shannon de -3,01 dB/half-bit). La calibracion se realizo con Hessianos completos en cascada sobre 384 x 2048 = 786.432 tokens nativos de DeepSeek-V4.1 (trazas de razonamiento con etiquetas think, tool calling DSML, JSON estructurado, codigo multi-idioma, matematicas STEM, Wikipedia EN/ZH y prosa educativa), evaluados contra un conjunto held-out disjunto de 64 x 1024. Los kernels Metal 4 NAX `mcg_4` (`halves=4`) cubren decode MoE y prefill por chunks con cero sobrecarga ALU.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento nativo (trazas con etiquetas think).
- Generacion de codigo en multiples lenguajes.
- Matematicas y problemas STEM.
- Vision multi-imagen nativa (hasta 64 imagenes configuradas en el harness de cualificacion).
- Tool calling / function calling nativo con el formato DSML del modelo base.
- Razonamiento multi-paso y soporte de agentes (heredado del modelo base).
- Contexto largo de 1.048.576 tokens con pool KV de 8,7 GiB.
- Decodificacion especulativa DSpark integrada (paridad greedy bit-exacta 4/4 declarada).
- Capacidades multilingues (la calibracion incluye EN/ZH y codigo multi-idioma; el conjunto completo de idiomas soportados no esta disponible).

## Casos de uso

- Analisis de repositorios completos: con 1M de contexto, el modelo puede ingerir un codebase entero o una coleccion extensa de documentos y responder preguntas cruzadas sin recuperacion externa, usando el modo de razonamiento para tareas de arquitectura y refactorizacion.
- Asistentes de codigo con tool calling: el soporte nativo de llamadas a herramientas permite integrarlo en pipelines de CI/CD o entornos de desarrollo para generar parches, ejecutar tests y consultar APIs.
- Atencion al cliente automatizada: conversaciones multi-turno con historial muy largo gracias a la ventana de 1M tokens, manteniendo coherencia en hilos extensos sin resumir.
- Analisis de documentos con vision: procesamiento de hasta 64 imagenes por peticion (facturas, capturas, diagramas, paginas escaneadas) combinado con razonamiento textual para extraccion estructurada en JSON.
- Razonamiento matematico y cientifico: resolucion de problemas STEM con trazas de pensamiento verificables, util en entornos educativos o de investigacion donde se requiere auditar el razonamiento.
- Despliegue local en Apple Silicon de alta capacidad: ejecucion en Mac Studio con M5 Ultra de 256 GB para prototipado y evaluacion de modelos frontier sin depender de la nube, con el modelo completo en memoria cableada (157,9 GiB) y ~98 GiB libres.
- Procesamiento por lotes de contexto largo en SSD: las tablas Engram permanecen empaquetadas en SSD (0 GiB de RAM cableada), lo que permite servir cargas de trabajo de documentos extensos en maquinas de 192 GB con ~34 GiB libres.

## Benchmarks y rendimiento

Evaluacion de logits en FP64 sobre 65.472 tokens held-out disjuntos (64 x 1024) con el vocabulario completo de 129.280 tokens, comparando la cuantizacion 2,0 bpw mcg frente al nativo FP8+FP4:

| Split | PPL nativo | PPL 2.0 bpw mcg | Delta PPL | KL FP64 | Rev KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global | 3,248 | 3,353 | +3,232% | 0,0952 | 0,1054 | 91,12% | 99,20% |
| Razonamiento (think) | 2,593 | 2,560 | -1,288% | 0,0560 | 0,0582 | 94,02% | 99,57% |
| Codigo | 1,709 | 1,769 | +3,557% | 0,0663 | 0,0742 | 95,44% | 99,57% |
| Matematicas | 3,645 | 3,841 | +5,385% | 0,1171 | 0,1341 | 89,17% | 98,95% |
| Wiki / Web | 6,892 | 7,266 | +5,424% | 0,1415 | 0,1553 | 85,87% | 98,73% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona un "10-Question Logic Gate" y un "128K Prefill Gate" como pruebas de cualificacion, pero sin resultados numericos en el texto proporcionado.

## Requisitos de hardware

- VRAM/RAM cableada estimada: 157,9 GiB en total (135,7 GiB de pesos, 8,7 GiB de pool KV para 1M, 8,1 GiB de DSpark, 5,4 GiB de kernels NAX), segun medicion en M5 Ultra con `--parallel 8` y `TF_DSV41_POOL_TOKENS=1048576`.
- Hardware objetivo declarado: Apple Silicon de 192 GB y 256 GB (M2/M3/M5 Ultra, M5 Max 192 GB+). En 192 GB quedan ~34 GiB libres; en 256 GB, ~98 GiB libres.
- GPU NVIDIA: no disponible. La cuantizacion y los kernels estan orientados a Metal (Apple Silicon); no se documenta soporte para CUDA.
- Cabe en consumer GPU: no disponible (no hay datos para GPUs de consumo NVIDIA; el checkpoint de 143,7 GiB excede la VRAM de cualquier GPU consumer individual).
- Opciones de despliegue: runtime TensorFold `dsv41_metal` (Metal 4 NAX) con el harness `recipe-harness`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion.
- Almacenamiento: el repo ocupa 154,3 GB, mas ~188 GiB de tablas Engram empaquetadas en SSD (`model-00047/00048-of-00048.safetensors`).
- Latencia y throughput: no disponible en la informacion proporcionada (se referencian paginas de telemetria y recetas, sin cifras en el texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo) | no disponible | 1.048.576 | FP8 denso + FP4 expertos, 475,3 GiB | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw (esta ficha) | no disponible | 1.048.576 | EXL3 2,0/6,0/8,0 bpw, 143,7 GiB | MIT | Hugging Face (BobClawblaw) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al checkpoint nativo del mismo modelo base: la cuantizacion reduce el tamano de 475,3 GiB a 143,7 GiB (sin contar Engram empaquetado) con un coste de +3,232% de perplejidad global y Top-1 del 91,12%. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- La cuantizacion introduce degradacion medible: +5,385% de perplejidad en matematicas y +5,424% en Wiki/Web, con Top-1 del 85,87% en este ultimo split. Las tareas de conocimiento general son las mas afectadas.
- Requiere las tablas Engram actualizadas de la revision `1214` (`model-00047/00048-of-00048.safetensors`), distintas de las de `1017`; hay que empaquetarlas con el packer de TensorFold y configurar `TF_DSV41_ENGRAM_DIR` / `TF_DSV41_ASSETS`.
- Dependencia de un runtime especifico (TensorFold `dsv41_metal` y kernels Metal 4 NAX), lo que limita la portabilidad fuera de Apple Silicon.
- La licencia MIT del repo de cuantizacion no aclara necesariamente los terminos del modelo base; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad ni de sesgos.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha: es una publicacion reciente y poco validada por la comunidad.
- Los datos de rendimiento proceden del propio autor (harness y telemetria enlazados); no hay evaluacion independiente.
- Idiomas soportados no documentados; la calibracion solo cubre EN/ZH y codigo multi-idioma.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta turnkey: https://recipes.c21r.com/recipe/deepseek-v41-flash-1214-exl3-m5-ultra/
- Repo GitHub de la receta: https://github.com/BobClawblaw/deepseek-v41-flash-1214-exl3-m5-ultra
- Telemetria: https://recipes.c21r.com/target/dsv41-1214-exl3-2bpw-mcg-m5/20261215-183701-quick/
- 128K Prefill Gate: https://recipes.c21r.com/target/dsv41-1214-exl3-2bpw-mcg-m5/20261215-182748-prefill/
- 10-Question Logic Gate: https://recipes.c21r.com/logic/dsv41-1214-exl3-2bpw-mcg-m5/
- TensorFold PR #7717: https://github.com/ashhart/TensorFold/pull/7717
- Commit TensorFold a72350817e: https://github.com/BobClawblaw/TensorFold/commit/a72350817e8ae7993e8ea50fa54e1e90f4d55a09
- Commit TensorFold 156561bb45 (cuantizador Viterbi): https://github.com/BobClawblaw/TensorFold/commit/156561bb45
- Commit TensorFold 68e28fe444 (kernels mcg_4): https://github.com/BobClawblaw/TensorFold/commit/68e28fe444
- Harness de cualificacion: https://github.com/BobClawblaw/recipe-harness
