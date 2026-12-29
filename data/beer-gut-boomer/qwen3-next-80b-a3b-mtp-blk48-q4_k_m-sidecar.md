# Beer-Gut-Boomer/Qwen3-Next-80B-A3B-MTP-blk48-Q4_K_M-Sidecar

## Resumen

`Qwen3-Next-80B-A3B-MTP-blk48-Q4_K_M.gguf` es una cuantización GGUF publicada por Beer-Gut-Boomer (Beer-Gut-Boomer/Qwen3-Next-80B-A3B-MTP-blk48-Q4_K_M-Sidecar) del módulo de predicción multi-token (MTP) de `Qwen/Qwen3-Next-80B-A3B-Instruct`. El artefacto ocupa 1,00 GiB y contiene 20 tensores GGUF v3 correspondientes al bloque `blk.48` del modelo base, no un modelo completo: es un sidecar de decodificación especulativa empaquetado en cuantización Q4_K_M para GPUs Pascal (SM 6.1) con instrucciones dp4a.

La relevancia del repositorio reside en que las cuantizaciones comunitarias estándar del Qwen3-Next-80B-A3B suelen descartar el módulo MTP de 512 expertos almacenado en el último shard safetensors del modelo original, lo que impide emplear decodificación especulativa nativa. Este sidecar permite reincorporar esa cabeza NextN a un despliegue GGUF en entornos con limitaciones de memoria.

El modelo base es un MoE de 48 capas con 512 expertos enrutados por capa (24.576 expertos totales), top-10 activos por token, y una huella de 45,2 GiB en Q4_K_M. La cuantización se ha producido en la categoría Tier-1 (conversión lineal exclusivamente a formatos `Q4_K`/`Q4_1`/`Q6_K`/`Q8_0`, con `F32` para normas, routers y SSM, sin BF16, F16, IQ*, Q3_K, Q5_K ni F64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base) con cabezal NextN Multi-Token Prediction; GGUF v3, 20 tensores |
| Parametros totales | No disponible el detalle del base; el artefacto tiene 1.075.449.280 bytes (1,00 GiB) |
| Parametros activos | Top-10 expertos activos por token en el modelo base; no disponible el número de parámetros activos concretos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (Q4_K, Q4_1, Q6_K, Q8_0, F32 en normas/routers/SSM) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (.gguf) |

## Arquitectura y entrenamiento

El artefacto es un sidecar MTP (Multi-Token Prediction) correspondiente al bloque `blk.48`, construido con un convertidor C++17 nativo de 12 hilos usando AVX y F16C (`build_qwen3_next_80b_mtp_sidecar.cpp`). El modelo base, `Qwen/Qwen3-Next-80B-A3B-Instruct`, es un MoE de 48 capas con 512 expertos enrutados por capa (24.576 expertos en total) y top-10 expertos activos por token; su cuantización Q4_K_M estándar ocupa 45,2 GiB.

La cuantización se produce bajo un pipeline propietario del autor (Pascal Factory) clasificado en Tier-1 "Speculative/MTP Sidecar Requant", que aplica una conversión lineal directa a formatos compatibles con `sm_61` (Pascal) usando dp4a. En los niveles superiores del pipeline del autor (Tier-2 a Tier-4) se contempla calibración FP64 I-Matrix, adaptadores DoRA/QLoRA, merge exacto y REAP con recuperación KL-DoRA. Para este archivo en concreto se indica únicamente Tier-1, sin I-Matrix, sin LoRA/DoRA, sin REAP.

El autor firma el artefacto como Investigador de Sistemas Hobbyista Independiente (Thomas R. Burnsed Jr., @Hypo30285) y asocia el trabajo a un monográfico ("Constructive and Destructive Harmonics in Heterogeneous GPU–CPU Data System Processes...") y al repositorio de referencia `Hypo30285/Harmonic-Phase-Locked-MoE-Inference`. No se han detallado en la model card el dataset de entrenamiento del modelo base ni el proceso de RLHF/DPO; la información aquí disponible se refiere a la conversión del sidecar, no al entrenamiento de Qwen3-Next.

## Capacidades

- Decodificación especulativa multi-token mediante el cabezal NextN del bloque `blk.48` como draft sidecar para Qwen3-Next-80B-A3B.
- Generación de texto al combinar el sidecar con el modelo base; no es un modelo generativo autónomo.
- Compatibilidad con despliegues GGUF v3 que soporten el módulo MTP del modelo base.
- Requiere drivers 580 LTS o superiores (con `nvdriver` P2P) y CUDA 12.6–12.9 (estrictamente < 13.0).
- Orientado a GPUs Pascal (SM 6.1) con instrucciones dp4a.
- No incluye por sí solo capacidad de chat, tool calling, agentes ni multilingüismo: esas capacidades provienen exclusivamente del modelo base subyacente.

## Casos de uso

- Aceleración de inferencia local en Pascal: cargar el sidecar `blk.48` junto a una cuantización Q4_K_M del Qwen3-Next-80B-A3B para activar decodificación especulativa en GPUs SM 6.1 sin perder el módulo MTP que las cuantizaciones estándar descartan.
- Servidores de inferencia en producción con presupuesto VRAM ajustado: al emplear el módulo MTP como draft en decodificación especulativa se buscan menores latencias por token en GPT-GGUF sobre el 80B-A3B sin duplicar el coste de un draft externo.
- Reproducción académica de inferencia MoE out-of-core: el sidecar se publica junto al monográfico del autor sobre ejecución phase-locked de inferencia MoE fuera de core, útil para estudios sobre latencia en GPUs heterogéneas consumer-datacenter.
- Integración en pipelines GGUF propios: usuarios que han recuantizado el 80B-A3B a Q4_K_M pueden añadir el sidecar para recomponer el ensamblaje MTP sin volver a partir del shard safetensors original (model-00041-of-00041).
- Benchmark de cuantizaciones: sirve para medir clean-room quality drift (N=5 smoke + N=200 suite con ±1,4% IC 95%) en los tests declarados por el autor (GSM8K y ARC-Challenge) frente a variantes Q4_K_M sin MTP.
- Experimentación en decodificación especulativa nativa Qwen3-Next (MTP) en entornos con CUDA 12.6–12.9: permite estudiar tasas de aceptación del draft por token y su efecto en throughput.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`). Las cifras corresponden a una suite de drift de calidad con N=5 smoke + N=200 (intervalo de confianza del 95% de ±1,4%).

| Benchmark | Tarea | Metrica | Valor | Notas |
|---|---|---|---|---|
| GSM8K | Mathematical Reasoning | Exact Match | 100 | N=5 smoke + N=200 quality-drift suite, ±1,4% IC 95% |
| ARC-Challenge | Scientific Reasoning | Accuracy | 100 | N=5 smoke + N=200 quality-drift suite, ±1,4% IC 95% |

No se han publicado en la información disponible resultados comparativos con modelos similares (por ejemplo, frente a Qwen3-Next-80B-A3B-Instruct sin MTP o cuantizaciones Q4_K_M estándar).

## Requisitos de hardware

- El sidecar solo ocupa 1,00 GiB en disco, pero la ejecución requiere cargar el modelo base Qwen3-Next-80B-A3B-Instruct cuantizado. El autor indica 45,2 GiB en Q4_K_M, por lo que la VRAM total de inferencia depende del número de capas offloadadas a GPU y de la ventana de contexto elegida.
- GPU objetivo: NVIDIA Pascal SM 6.1 con dp4a (por ejemplo, GTX 1080, GTX 1080 Ti, Titan Xp, P40, P100). Este es el segmento para el que el autor ha preparado la requantización.
- Tambien compatible con GPUs de generaciones posteriores siempre que cumplan la pila CUDA indicada; no se proporcionan cifras específicas de throughput para Ampere, Ada ni Hopper.
- Requisitos de software: Driver 580 LTS o superior (con `nvdriver` P2P) y CUDA 12.6–12.9 (estrictamente inferior a 13.0).
- Runtime: formato GGUF v3, por lo que la derivación natural es `llama.cpp` o `Ollama` con soporte MTP experimental; no se especifica compatibilidad con vLLM ni TGI en la model card.
- No se proporcionan cifras de latencia ni throughput declaradas por el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Next-80B-A3B-MTP-blk48-Q4_K_M (este) | Sidecar MTP GGUF v3 (1,00 GiB) | No disponible | GSM8K 100 EM, ARC-Ch 100 Acc (suite N=5+200, ±1,4% IC 95%, no verificado) | Apache-2.0 | Hugging Face (Beer-Gut-Boomer) |
| Qwen/Qwen3-Next-80B-A3B-Instruct | Modelo base MoE completo | No disponible | No reportado en la información disponible | Apache-2.0 | Hugging Face (Qwen) |
| Cuantizaciones GGUF estándar Q4_K_M del 80B-A3B | Modelo completo en GGUF sin módulo MTP | No disponible | No reportado en la información disponible | Apache-2.0 | Requiere buscar variantes sin sidecar; no disponible en esta ficha |

La comparación con alternativas concretas (por ejemplo, variantes comunitarias Q4_K_M de Qwen3-Next-80B-A3B o drafts externos tipo Eagle) no está documentada en la información disponible. El punto diferencial verificable en esta ficha es la presencia explícita del módulo MTP `blk.48` en formato GGUF para Pascal.

## Limitaciones y advertencias

- El repositorio contiene únicamente el sidecar MTP (20 tensores, 1,00 GiB); no es un modelo desplegable por sí mismo y debe combinarse con una cuantización Q4_K_M del Qwen3-Next-80B-A3B-Instruct.
- Requiere una versión de `llama.cpp`/runtime capaz de consumir el módulo MTP y de emparejarlo con el bloque `blk.48`; los runtimes convencionales pueden ignorarlo silenciosamente.
- Los resultados del model-index están marcados `verified: false` y proceden de una suite propia del autor (N=5 smoke + N=200 con ±1,4% IC 95%); no equivalen a evaluaciones independientes de terceros.
- La arquitectura específica de Pascal (SM 6.1) no soporta BF16 nativo de forma eficiente; el autor sustituye normas, routers y SSM a F32 y el resto a Q4_K/Q4_1/Q6_K/Q8_0. Otros formatos del modelo base (IQ*, Q3_K, Q5_K, F64) no están presentes y su recuantización no es intercambiable.
- La pila de software es estricta: CUDA < 13.0 y driver >= 580 LTS. Entornos con CUDA 13 o superiores pueden quedar fuera de soporte.
- No se documentan en la ficha sesgos conocidos, tasas de alucinación, idiomas soportados ni longitud de contexto; debe consultarse la model card del modelo base para evaluar esos riesgos.
- La licencia Apache-2.0 aplicada al sidecar proviene del modelo base; para uso comercial del conjunto base+sidecar conviene revisar también las condiciones del Qwen3-Next-80B-A3B-Instruct original.
- El autor se identifica como hobbyista independiente; el artefacto no acredita auditoría de reproducibilidad externa del proceso de conversión (aunque se publica el código `build_qwen3_next_80b_mtp_sidecar.cpp`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3-Next-80B-A3B-MTP-blk48-Q4_K_M-Sidecar
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Repositorio de código y monográfico asociados: https://github.com/Hypo30285/Harmonic-Phase-Locked-MoE-Inference
- Guía visual `sm_61` Hub & GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Colección Tier Pascal Factory - Giant MoE REAP y PolyStrata: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-giant-moe-reap-and-polystrata-39b177b-6b32251f70350b9df5679f18
- Suite completa `sm_61` Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Página del pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Perfil del autor en Hugging Face: https://huggingface.co/Beer-Gut-Boomer
- Perfil del autor en GitHub: https://github.com/Hypo30285
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/thomas-burnsed-jr-17aa3730b/
