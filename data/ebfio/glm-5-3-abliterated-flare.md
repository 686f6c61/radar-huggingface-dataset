# ebfio/GLM-5.3-Abliterated-FLARE

## Resumen

GLM-5.3-Abliterated-FLARE es un runtime core preparado para inferencia de un modelo de lenguaje de 753B parámetros derivado de GLM-5.3, en su variante "abliterated" (con las direcciones de rechazo suprimidas del modelo base) y cuantizado a ModelOpt NVFP4. Lo publica el usuario ebfio en Hugging Face bajo licencia MIT, y su propósito no es ser un modelo entrenable o convertible, sino un paquete listo para ejecutar el modelo completo en una única GPU NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB de HBM3e) junto a la memoria Grace LPDDR5X (496 GiB) conectada por NVLink-C2C.

El modelo subyacente usa la arquitectura `GlmMoeDsaForCausalLM`: 78 capas, 256 expertos enrutados, atención MLA pura con un indexador DSA compartido y una ventana de contexto nativa de 202.752 tokens. El runtime incorpora decodificación especulativa por difusión de bloques DFlash2 (k = 7) y compresión de KV en CPU sin pérdidas mediante Selene ZKV1 (212 campos), lo que permite mantener una caché KV activa de 543.424 tokens en HBM (27,8 GiB) y hasta 120 GiB de caché de prefijos en DRAM local de Grace.

Su relevancia actual es de nicho: es un artefacto experimental de muy alta gama orientado a hardware específico (GB300 con `aarch64`), con 0 descargas y 0 likes en el momento de la consulta, y con un formato propietario que no cargan las herramientas estándar (Transformers, vLLM, SGLang, llama.cpp). Para pesos NVFP4 convencionales, el autor remite al repositorio `ebfio/GLM-5.3-Abliterated-NVFP4`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`GlmMoeDsaForCausalLM`), 78 capas, 256 expertos enrutados, MLA pura + indexador DSA compartido |
| Parametros totales | 753B |
| Parametros activos | no disponible |
| Longitud de contexto | 202.752 tokens nativos; caché KV activa en HBM de 543.424 tokens |
| Tipos de cuantizacion | ModelOpt NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete runtime Flare propietario (pesos preparados + kernels CUDA compilados + grafos de ejecución capturados); no compatible con safetensors estándar, GGUF, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 78 capas y 256 expertos enrutados por capa, que combina atención multi-cabeza latente (MLA) pura con un indexador DSA compartido. El runtime Flare añade una capa de ejecución con reparto de expertos entre HBM y Grace LPDDR5X: la configuración v2.1 `128/0/128` fija 96 expertos anclados, 32 móviles y 1 de reserva (129 slots en HBM) respaldados por 160 filas dispersas preformateadas en Grace, con una política TinyLFU sin límite (`max_score_multiplier = 0`) y TMA 1D directo. Esto libera 14,17 GiB de HBM respecto a la configuración anterior `138/0/118` (233,60 → 219,43 GiB de asignación fija en GPU) y duplica la caché KV activa en HBM de 258.944 a 543.424 tokens.

Sobre la ejecución se aplican dos innovaciones principales: decodificación especulativa DFlash2 por difusión de bloques con `k = 7` y un presupuesto de verificación limitado a 3 borradores por ronda (`--mtp-max-verification-token-budget 4`), que reduce un 25,7% los fallos de MoE por C2C hacia Grace y un 19,1% la latencia por paso en GPU; y compresión sin pérdidas de la caché KV en CPU mediante Selene ZKV1 (212 campos, ratio 1,26–1,33×, 0 errores CRC, 0 bytes de VRAM adicional) sobre 120 GiB de DRAM local (34.155 slots), con persistencia opcional en DRAM/NVMe entre reinicios. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el detalle del proceso de "abliteration" tampoco se documenta.

## Capacidades

- Generación de texto en modo `text-generation` como tarea principal declarada.
- Razonamiento y generación de código de forma implícita por el modelo base GLM-5.3, aunque no se documentan evaluaciones específicas.
- Decodificación especulativa DFlash2 con presupuesto de verificación configurable.
- Caché de prefijos en DRAM de Grace (120 GiB, 34.155 slots) con compresión ZKV1 sin pérdidas y persistencia opcional entre reinicios.
- Ejecución de un modelo de 753B en una única GPU GB300 con TP1, sin tarjeta RTX PRO 6000 acompañante.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación de inferencia de muy largo contexto: el runtime permite mantener 543.424 tokens de caché KV activa en HBM, más de 2,6 contextos completos de 202K simultáneamente, lo que sirve para estudiar atención sobre documentos extensos en una sola GPU.
- Evaluación de decodificación especulativa: el ajuste del presupuesto de verificación de DFlash2 permite medir el compromiso entre tasa de aceptación de borradores y latencia por paso en un entorno controlado.
- Experimentación con reparto de expertos HBM/Grace: la configuración `128/0/128` con TinyLFU sin límite sirve para caracterizar políticas de caché de expertos en arquitecturas con memoria heterogénea.
- Estudio de compresión de KV en CPU: Selene ZKV1 permite analizar ratios de compresión sin pérdidas (1,26–1,33×) y persistencia de prefijos entre reinicios (20.497/20.497 tokens restaurados en 2,22 s).
- Investigación sobre modelos "abliterated": permite comparar el comportamiento del modelo con las direcciones de rechazo suprimidas frente al modelo base, en entornos de laboratorio.
- Benchmarking de hardware Blackwell Ultra: el paquete sirve para medir rendimiento de decodificación (56,32 ± 2,94 tok/s en codificación corta, 65,11 ± 3,50 tok/s a ~16K de contexto) sobre GB300 con `aarch64`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia del runtime:

| Metrica | Valor |
|---|---|
| Decode C=1 `128/0/128` (b=4, n=3, 512 tok) | 56,32 ± 2,94 tok/s |
| Decode `k=7` (n=3, 256 tok) | 53,64 ± 5,73 tok/s |
| Contexto ~16K (b=4, n=2) | 65,11 ± 3,50 tok/s |
| Decode full-arm antes del ajuste | 54,48 → 58,21 tok/s (+6,85%) |
| Latencia por ronda GPU | 56,47 → 45,70 ms (-19,1%) |
| Fallos MoE por C2C | 614.774 → 456.868 (-25,7%) |
| Arranque en frío | 35 s (19,7 s de carga en NVMe RAID-0) |

## Requisitos de hardware

- GPU objetivo: una NVIDIA GB300 Blackwell Ultra (SM103) con 250,7 GiB de HBM3e, más CPU Grace con 496 GiB de LPDDR5X (`aarch64`) conectada por NVLink-C2C.
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en A100/H100: el modelo tiene 753B parámetros y el paquete ocupa ~451 GiB en 84 ficheros (máximo 6,37 GB por fichero).
- Reparto de memoria: 219,43 GiB de asignación fija en GPU, 27,8 GiB de caché KV activa en HBM, 120 GiB de DRAM local de Grace para caché de prefijos.
- Consumo: hasta 1.600 W en el módulo GB110 sin tarjeta RTX acompañante; 1.250–1.400 W con tarjeta RTX instalada y limitada mediante `opensloshd`.
- Despliegue: exclusivamente mediante el binario `flare` incluido en `bin/linux-aarch64/` (compilado desde `be4092d7 + PR #710 + zero_kv_pages + tagged_json_resilience`). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Throughput y latencia: según la tabla de benchmarks anterior; el arranque en frío es de 35 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Abliterated-FLARE (este) | 753B (MoE, 256 expertos) | 202.752 nativos; 543.424 KV en HBM | Runtime Flare propietario, solo GB300 `aarch64` | MIT | 0 descargas, 0 likes |
| ebfio/GLM-5.3-Abliterated-NVFP4 | 753B (mismo modelo base) | no disponible | Safetensors ModelOpt NVFP4 estándar | MIT | Repositorio del autor |
| GLM-5.3 original | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~750B con contexto de 200K) en la información proporcionada.

## Limitaciones y advertencias

- El formato es propietario: Transformers, vLLM, SGLang y llama.cpp no pueden cargar estos ficheros; solo funciona con el binario `flare` incluido y sobre hardware GB300 `aarch64`.
- Requiere hardware muy específico (GB300 Blackwell Ultra + Grace) y un paquete de ~451 GiB; no es desplegable en infraestructura convencional.
- El modelo es "abliterated": se han suprimido las direcciones de rechazo, lo que previsiblemente reduce las salvaguardas del modelo base; no se documenta el alcance de este efecto ni sus riesgos.
- No hay datos sobre sesgos, idiomas soportados, riesgo de alucinación ni evaluaciones de calidad; los únicos datos publicados son de rendimiento de inferencia.
- La licencia MIT se declara en el repositorio, pero el modelo base GLM-5.3 y el proceso de abliteration no documentan sus términos en la información disponible; conviene verificar la licencia del modelo original antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es el desarrollador original de GLM-5.3; se trata de un artefacto experimental sin validación comunitaria.
- Los pesos preparados incluyen kernels CUDA compilados y grafos de ejecución capturados específicos de SM103; no son portables a otras arquitecturas.

## Enlaces

- Hugging Face: https://huggingface.co/ebfio/GLM-5.3-Abliterated-FLARE
- Rama `gb300` del runtime: https://huggingface.co/ebfio/GLM-5.3-Abliterated-FLARE/tree/gb300
- Modelo base NVFP4: https://huggingface.co/ebfio/GLM-5.3-Abliterated-NVFP4
- Motor Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Herramienta `opensloshd`: https://github.com/ebfio/opensloshd
