# florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt

## Resumen

Hy4-flash Hybrid Q4_K/Q3_K Basalt es una cuantización híbrida del modelo multimodal MoE Hy4-flash de Tencent, publicada por el usuario florian862-art para su uso con el motor de inferencia Basalt. Empaqueta el checkpoint oficial BF16 (148 shards) en una mezcla de capas cuantizadas en Q4_K y Q3_K, con el objetivo de reducir el consumo de memoria hasta unos 78,2 GiB totales (71,0 GiB en RAM más ~7,2 GiB en GPU) frente a los 85,4 GiB del pack oficial NVFP4, manteniendo compatibilidad directa con GPUs RTX 30/40/50 sin requerir hardware Blackwell.

El modelo base es un transformer MoE multimodal con pipeline image-text-to-text, orientado a tareas de visión y lenguaje en inglés y chino. Esta variante está pensada para estaciones de trabajo con 64-96 GB de RAM, ofreciendo una alternativa más ligera que los packs de mayor precisión (Q5_K/Q6_K) a cambio de un incremento moderado en la divergencia KL (+0,028 respecto al NVFP4 oficial).

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo y semi-profesional, con una tasa de aciertos de caché de expertos del 80,5-85,3% en 2×16 GB de VRAM y velocidades medidas de 123,9 tok/s en modo estructurado y 72,4 tok/s en conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hybrid, 25 capas Q4_K + 16 capas Q3_K) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q3_K, Q8_0, BF16, F8_E4M3_RAW (Engram en F8_E4M3_RAW) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | Basalt (stock compatible) |
| Tamano en disco | 139,7 GiB |
| RAM cargada | 71,0 GiB (+ ~7,2 GiB GPU) |
| RAM recomendada | 96 GB (funciona en 64 GB con spill a NVMe o 2 GPUs con peer-exclusive) |
| Libreria | basalt |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Hy4-flash de Tencent emplea una arquitectura MoE multimodal con capacidades de procesamiento de imagen y texto. La variante aquí descrita es una cuantización híbrida por capas: 25 capas en Q4_K y 16 capas en Q3_K, generada directamente desde el checkpoint oficial BF16 de Tencent (148 shards) mediante redondeo determinista sin calibración ni pesos de terceros. Incluye además una componente Engram de 59,0 GiB en formato F8_E4M3_RAW sin pérdida, que se mantiene mapeada en memoria (mmap) sobre SSD NVMe sin consumir RAM.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La cuantización híbrida busca un equilibrio entre precisión y huella de memoria: frente al pack NVFP4 oficial, sacrifica +0,028 de KLD medio (0,23735 vs. 0,209) a cambio de 7,2 GiB menos de RAM, compatibilidad con GPUs RTX 30/40/50 y mayor velocidad de decodificación. El pack es 100% compatible con Basalt stock, sin parches de motor, y soporta modos multi-GPU con `--gpu-mode split` y `--peer-exclusive`.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imágenes combinado con texto en inglés y chino.
- Arquitectura MoE con enrutamiento dinámico de expertos, lo que permite alta densidad de slots de expertos en VRAM (305 slots en el pack, 185+ en el benchmark citado).
- Soporte de decodificación especulativa (`--spec 8`) y KV cache en FP8 (`--kv fp8`).
- Compatibilidad con el motor Basalt, incluyendo modo multi-GPU split y peer-exclusive.
- Capacidades de tool calling, agentes o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en estaciones de trabajo con 64-96 GB de RAM: el pack permite cargar el modelo completo en memoria residente (0% de lecturas de fichero en benchmark con 96 GB), adecuado para prototipado y evaluación de modelos MoE multimodales sin hardware de datacenter.
- Despliegue en GPUs de consumo RTX 30/40/50: al no requerir NVFP4 ni hardware Blackwell, puede ejecutarse en 2× RTX 5070 Ti 16 GB con modo split, logrando 123,9 tok/s en modo estructurado y 72,4 tok/s en conversacional.
- Evaluación comparativa de cuantizaciones: sirve como referencia de compromiso precisión/memoria frente a los packs Q5_K/Q6_K y el NVFP4 oficial, con métricas KLD y Top-1 publicadas (85,08% Top-1, KLD medio 0,23735).
- Procesamiento de documentos con imágenes en inglés y chino: el pipeline image-text-to-text permite extracción y descripción de contenido visual combinado con texto en ambos idiomas.
- Investigación en enrutamiento MoE: la alta densidad de slots de expertos (305 slots, 80,5-85,3% de cache hit rate en 2×16 GB) facilita experimentos sobre routing y balanceo de carga.
- Pipelines de generación aumentada con recuperación multimodal: el modelo puede integrarse en flujos que combinen texto e imagen, con KV cache FP8 para reducir huella de memoria en contextos largos.
- Benchmarking de motores de inferencia: el pack está documentado en el repositorio de Basalt (precision report y model card upstream), lo que lo hace útil para validar optimizaciones de kernel y split multi-GPU.

## Benchmarks y rendimiento

Métricas medidas con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` (25.500 filas, base PPL 18,4162):

| Pack | Tamano disco | RAM cargada | KLD medio ↓ | p99 KLD ↓ | Top-1 ↑ |
|---|---|---|---|---|---|
| 25L-Q6_K / 16L-NVFP4 | 169,6 GiB | 100,0 GiB | 0,13973 | 2,4752 | 89,29% |
| 25L-Q5_K / 16L-Q4_K-Q5_K | 159,7 GiB | 91,0 GiB | 0,14435 | 2,4083 | 88,86% |
| Hy4-flash-NVFP4 oficial | 147,8 GiB | 77,8 GiB | 0,209 | ~3,21 | 86,14% |
| 25L-Q4_K / 16L-Q3_K (este pack) | 139,7 GiB | 71,0 GiB | 0,23735 | 3,7949 | 85,08% |

Velocidades medidas en 2× RTX 5070 Ti 16 GB + Intel Core Ultra 7 270K Plus + 192 GB DDR5 (`--gpu 1,0 --gpu-mode split --kv fp8 --spec 8`):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 19,5 s (78,2 GiB residentes, 0,0% lecturas de fichero) |
| VRAM slots | 185+ (305 slots totales en el pack) |
| Cache hit rate | 80,5-85,3% en 2×16 GB |
| Throughput struct | 123,9 tok/s |
| Throughput conv | 72,4 tok/s |
| Prefill pp16384 | 1.842 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: 96 GB recomendados (0% de spill a SSD); funciona en 64 GB con spill a NVMe en 1 GPU o con 2 GPUs en modo `--peer-exclusive`.
- VRAM: ~7,2 GiB adicionales sobre la RAM cargada; el benchmark usó 2× RTX 5070 Ti 16 GB.
- GPUs compatibles: RTX 30/40/50 series (Ampere, Ada, Blackwell); no requiere NVFP4 ni hardware Blackwell.
- Almacenamiento: 139,7 GiB en disco; el Engram F8_E4M3_RAW de 59,0 GiB se mantiene mmap'd en SSD NVMe (0 GiB de RAM).
- Motores de despliegue: Basalt (stock compatible, sin parches); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 19,5 s de carga; 123,9 tok/s struct, 72,4 tok/s conv, 1.842 tok/s pp16384 en la configuración citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio | Top-1 | RAM cargada | Licencia |
|---|---|---|---|---|---|---|
| Hy4-flash Hybrid Q4_K/Q3_K (este) | no disponible | no disponible | 0,23735 | 85,08% | 71,0 GiB | tencent-hy-license |
| Hy4-flash Hybrid Q5_K/Q4_K-Q5_K | no disponible | no disponible | 0,14435 | 88,86% | 91,0 GiB | tencent-hy-license |
| Hy4-flash Hybrid Q6_K/NVFP4 | no disponible | no disponible | 0,13973 | 89,29% | 100,0 GiB | tencent-hy-license |
| Hy4-flash-NVFP4 oficial | no disponible | no disponible | 0,209 | 86,14% | 77,8 GiB | tencent-hy-license |

## Limitaciones y advertencias

- Licencia Tencent Hy License v1.0: es necesario revisar las restricciones de uso comercial antes de desplegar en producción.
- Solo soporta inglés y chino; no hay soporte multilingüe adicional documentado.
- El pack sacrifica precisión frente al NVFP4 oficial (+0,028 KLD medio) y frente a los packs Q5_K/Q6_K; para aplicaciones sensibles a la precisión se recomienda usar esos packs con 128-192 GB de RAM.
- En configuraciones de 64 GB de RAM puede producirse spill a SSD NVMe, lo que degrada la latencia.
- No se dispone de datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base en la información proporcionada.
- La longitud de contexto máxima no está documentada en la información disponible.
- El pack requiere el motor Basalt; no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md#community-hybrid-packs
- Precision report: https://github.com/jesdga95/basalt/blob/main/docs/precision/hy4-flash.md#hybrid-k-quant-packs
- Perfil del autor: https://huggingface.co/florian862-art
- Pack Q5_K/Q4_K-Q5_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Pack oficial NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- PR #938 (multi-GPU split): https://github.com/jesdga95/basalt/pull/938
- PR #1225 (fix spill 64 GB): https://github.com/jesdga95/basalt/pull/1225
- PR #1239 (Q5_K down-projection y docs): https://github.com/jesdga95/basalt/pull/1239
- PR #955 (AVX2): https://github.com/jesdga95/basalt/pull/955
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Ko-fi del autor: https://ko-fi.com/florian862art
