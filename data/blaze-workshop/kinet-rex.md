# Blaze-Workshop/KineT-rex

## Resumen
KineT-rex es un runtime de inferencia local para Windows, no un modelo de pesos en sentido estricto: un instalador y CLI que ejecuta modelos Mixture-of-Experts de gran tamano (26B-280B) en portatiles Windows con GPU de 2-4 GB de VRAM o incluso solo CPU. Lo desarrolla Blaze-Workshop y se distribuye mediante instaladores ejecutables (edicion CUDA, edicion Legacy CUDA 12 y edicion CPU-only) mas un repositorio de pesos GGUF cuantizados en Hugging Face de 10,4 GB.

El proyecto resuelve el cuello de botella de memoria y VRAM de los modelos MoE mediante cuantizaciones agresivas (NVFP4, IQ4_XS, IQ1_M, IQ2_XXS), planificacion automatica de presupuesto de VRAM para tarjetas de 2-3 GB, fallback a CPU ante errores OOM y tecnicas de gestion de cache de prefijos para modelos hibridos recurrentes. En la version v1.0.2 incorpora correcciones de congelacion de cache en conversaciones multiturno y reconciliacion de deriva de retokenizacion BPE.

Es relevante porque demuestra que modelos MoE de decenas de miles de millones de parametros pueden ejecutarse en hardware consumer muy modesto (GTX 1650 de 4 GB, 16 GB de RAM en doble canal), con velocidades reportadas de 24-27 tokens/s. La licencia es "other" (open-core: el codigo fuente esta parcialmente abierto en GitHub y el binario es de pago/registro segun la distribucion), por lo que su uso comercial exige revisar los terminos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia llama.cpp con soporte MoE; modelos soportados incluyen MoE densos y modelos hibridos recurrentes (referencia a Qwen4-35B-A3B, DeepSeek-V4.1 y Flint 1.1) |
| Parametros totales | No disponible para un modelo unico: el runtime soporta modelos de 26B a 280B (p. ej. 39.8B totales en Flint 1.1, 35B en Qwen4-35B-A3B) |
| Parametros activos | No disponible; los modelos de referencia son MoE (Flint 1.1: 2.5B activos; Qwen4-35B-A3B: 3B activos) |
| Longitud de contexto | Hasta 16K en las pruebas de referencia (ctx=16384 para Flint; se mencionan ventanas de 4K y 16K) |
| Tipos de cuantizacion | NVFP4, IQ4_XS, IQ4_NL, IQ2_XXS, IQ1_M (GGUF cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia personalizada del autor; open-core) |
| Formato de pesos | GGUF (.gguf) y engranajes/sharding adicional para DeepSeek-V4.1-Flash-Engram |

## Arquitectura y entrenamiento
KineT-rex no entrena un modelo propio: actua como runtime de inferencia basado en llama.cpp con backend CUDA nativo y compilacion SASS para arquitecturas Maxwell, Pascal y Volta (sm_50/61/70/75), ademas de un build CUDA 13.5 para RTX 20/30/40/50. El runtime incorpora un planificador de presupuesto de VRAM para tarjetas de 2-3 GB (incluido limite al segmento rapido de 3,5 GB de la GTX 970), fallback automatico a CPU en errores de inicializacion CUDA u OOM, y gestores de cache de prefijos con reconciliacion de deriva de retokenizacion BPE local UTF-8 byte-exacta para modelos recurrentes hibridos.

Los modelos de referencia que acompanan al runtime son Mixture-of-Experts de gran tamano: Flint 1.1 (39.8B totales / 2.5B activos, cuantizado NVFP4), Qwen4-35B-A3B (35B / 3B activos en IQ4_XS) y, en Tier 3 Beta, DeepSeek-V4.1 con variantes IQ1_M e IQ2_XXS para el perfil coder. No se ha publicado informacion sobre el dataset de entrenamiento de los modelos de terceros utilizados, ni si hubo RLHF/DPO; esos datos corresponderian a los desarrolladores originales de cada modelo.

La innovacion tecnica destacable esta en la gestion de memoria del runtime: bloqueo de memoria nativo que limita las asignaciones frente a la RAM fisica disponible (ullAvailPhys) con backoff escalonado de 100/75/50 %, ajuste de limite de retencion de cache SWA bajo 513 tokens (mejora de 14,1s a 0,47s en Flint) y reconciliacion de deriva en la retokenizacion BPE (de 28,77s a 0,34s en Qwen4-35B).

## Capacidades
- Ejecucion local de modelos MoE de 26B a 280B en portatiles Windows con GPU de 2-4 GB de VRAM o solo CPU.
- Planificacion automatica de presupuesto de VRAM con fallback a CPU en OOM y cap para el segmento rapido de 3,5 GB de la GTX 970.
- Cache de prefijos y gestion de cache SWA (sliding window attention) para conversaciones multiturno con conmutacion de contexto estable.
- Modo de razonamiento conmutable (thinking on/off) para DeepSeek-V4.1: al desactivar el razonamiento envia enable_thinking: False de forma segura respecto al prefijo KV.
- Sharding y hardlink automatico de shards via `kinetrex pull` (p. ej. DeepSeek-V4.1-Flash-Engram shard 6).
- Control de RAM con indicador de baja memoria (aviso ambar bajo 200 MiB, alerta critica a <=150 MiB, umbral de stall a 300 MiB) y comando `/ram clean`.
- CLI con comandos como `/rewind` (instantaneas sin lectura) y `/compact` (precalentamiento sin espera).
- Compatibilidad con Windows 10/11 x86_64 (AVX, AVX2, AVX-512).
- Soporte de modelos coder (DeepSeek-V4.1-Coder en Tier 3 Beta).

## Casos de uso
- Desarrollo asistido en portatil Windows de gama media: ejecutar un modelo MoE de 35B en una GTX 1650 de 4 GB con 16 GB de RAM permite generar codigo y razonar con contexto de hasta 16K sin depender de la Nube.
- Prototipado de agentes locales con tool calling sobre MoE cuantizado: util para validar flujos multitud de pasos en entornos sin conectividad o con requisitos de privacidad.
- Investigacion en cuantizacion y memoria: el runtime expone metricas de retencion de calidad (p. ej. 98,7 % en Flint 1.1 en suites de codigo) y permite comparar NVFP4, IQ4_XS, IQ1_M e IQ2_XXS en el mismo hardware.
- Inferencia reproducible en entornos industriales sin GPU dedicada: la edicion CPU-only ejecuta modelos MoE en cualquier PC x86_64 moderno con 16 GB de RAM dual-channel.
- Procesamiento de documentos largos con contexto de 16K: la gestion de cache SWA y la reconciliacion BPE evitan las pausas multiturno de 12-29 s presentes en versiones anteriores.
- Evaluacion de modelos coder (DeepSeek-V4.1-Coder) en equipos limitados: el preset Tier 3 Beta advierte de los 182,7 GB de descarga y de que la cuantizacion IQ1/IQ2 degrada el rendimiento en Go, Rust y PHP.
- Laboratorio de pruebas de infraestructura de LLM en Windows: suites de verificacion internas (422 passed, 11 skipped, 0 failed) y planes de presupuesto de VRAM aplicables a validacion continua de hardware legacy (Maxwell, Pascal, Volta).

## Benchmarks y rendimiento
Datos publicados en la model card (hardware de referencia: AMD Ryzen 5 5600H, 16 GB DDR4 doble canal, NVIDIA GTX 1650 4 GB, PCIe NVMe, Windows 11):

| Modelo | Parametros / Quant | ConPTY 4K / 16K | Bench / CPU Tier 1 | Retencion de calidad |
|---|---|---|---|---|
| Flint 1.1 | 39,8B / 2,5B activos (NVFP4) | 27,0 / 27,0 t/s | 25,52 / 24,78 t/s cold; 13,38 t/s CPU | 98,7 % (suites de codigo) |
| Qwen4-35B-A3B | 35B / 3B activos (IQ4_XS) | 24,7 / 24,6 t/s | 22,82 / 22,67 t/s cold | PPL WikiText-2 8,2430 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: 2-4 GB de GPU NVIDIA (GTX 1650 como minimo para las velocidades publicadas; 2-3 GB con planificador automatico en modo Legacy Beta).
- RAM: 16 GB en doble canal (2x8 GB) como minimo para las velocidades anunciadas; el canal unico reduce el ancho de banda y los tokens/s.
- GPU compatibles: RTX 20/30/40/50 con build CUDA 13.5; Maxwell (GTX 750/750 Ti, GTX 900 serie), Pascal consumer completa (GTX 10-series, GT 1030, MX150-350) y Volta (sm_50/61/70/75) con driver >=528,33 (582,78 WHQL recomendado) en este ultimo caso. Kepler (GTX 760-780) no esta soportado.
- CPU-only: cualquier PC Windows x86_64 moderno con AVX/AVX2/AVX-512 y 16 GB de RAM en doble canal (instalador de 48,77 MiB).
- Rendimiento observado: 27,0 t/s en Flint 1.1, 24,7 t/s en Qwen4-35B-A3B (ConPTY 4K/16K); 13,38 t/s en CPU Tier 1.
- Opciones de despliegue: llama.cpp (base del runtime), instaladores .exe de KineT-rex, GGUF en Hugging Face. No se menciona soporte de vLLM, TGI u Ollama.
- Tamano de proyecto: 10,4 GB en el repositorio de HF; Tier 3 Beta (DeepSeek-V4.1) requiere 182,7 GB de descarga.

## Comparativa con modelos similares

| Aspecto | KineT-rex | llama.cpp (upstream) | Ollama | LM Studio |
|---|---|---|---|---|
| Enfoque | Runtime Windows para MoE de 26-280B con cuantizacion agresiva | Runtime generico multiplataforma | Gestion de modelos locales | Interfaz grafica de modelos locales |
| GPU de 2-4 GB | Si, con planificador de VRAM y fallback CPU | Si, con offload manual | Si, con offload limitado | Si, con offload limitado |
| Soporte Pascal/Maxwell | Si (build Legacy CUDA 12.8.1) | Parcial segun build | Depende del backend | Depende del backend |
| Cache de prefijos para hibridos recurrentes | Si, con reconciliacion BPE | Parcial | No documentado | No documentado |
| Licencia | other (open-core) | MIT | MIT | Propietaria |
| Benchmarks publicados | Si (propios, no MMLU/HumanEval) | No | No | No |

## Limitaciones y advertencias
- La licencia es "other" (open-core): el codigo esta parcialmente abierto en GitHub, pero la distribucion binaria (instaladores .exe) requiere revisar los terminos y condiciones de Blaze-Workshop para uso comercial.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K); los datos publicados son throughput y retencion de calidad internos.
- Las cuantizaciones muy agresivas (IQ1_M, IQ2_XXS) con poda del 50 % de expertos degradan notablemente el rendimiento en lenguajes como Go, Rust y PHP, segun admite el propio autor.
- La edicion Legacy (CUDA 12) esta en fase Beta y las velocidades reales en Maxwell/Pascal estan pendientes de validacion por la comunidad.
- Requiere 16 GB de RAM en doble canal para alcanzar las velocidades anunciadas; en canal unico el throughput cae significativamente.
- El soporte de idiomas no esta declarado en la model card; no se garantiza calidad multilingue.
- Riesgo de alucinacion propio de modelos cuantizados: la cuantizacion NVFP4 conserva el 98,7 % de la calidad en suites de codigo, pero no hay datos sistematicos para todas las tareas.
- Consume 10,4 GB en disco para el repositorio por defecto y hasta 182,7 GB en el preset Tier 3 Beta.
- No hay mencion a soporte para sistemas distintos de Windows (Linux/macOS no aparecen en la documentacion).
- Se recomienda verificar la integridad de los instaladores con SHA-256 y los informes de VirusTotal enlazados antes de ejecutarlos.

## Enlaces
- Hugging Face: https://huggingface.co/Blaze-Workshop/KineT-rex
- Web y benchmarks interactivos: https://kinet-rex.pages.dev/
- Codigo fuente open-core y releases principales: https://github.com/Blaze-Workshop/KineT-rex
- Incidencias, benchmarks y peticiones: https://github.com/Blaze-Workshop/KineT-rex-Docs/issues
- Instagram (demos y actualizaciones): https://www.instagram.com/blaze_workshop/
- Repositorio relacionado Flint 1.1: https://huggingface.co/Blaze-Workshop/Flint-v1.1-NVFP4-GGUF
- Informes VirusTotal:
  - CUDA Edition: https://www.virustotal.com/gui/file/af2d343e90d7c99f0520bc81cb1833be2bce3de9fae77119cea88067b8638966
  - Legacy CUDA 12 Beta: https://www.virustotal.com/gui/file/6d61a742b5e246c4134e308559d69efe7155dc55f89317d1db25425de57eebe6
  - CPU-Only: https://www.virustotal.com/gui/file/2d83d19f01631ba00429a7e6a9a338d84f461e041d88562addeb8b8011c665b2
