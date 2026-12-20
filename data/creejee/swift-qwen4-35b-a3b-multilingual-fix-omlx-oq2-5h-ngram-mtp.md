# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp es una cuantización de 2 bits (variante oQ2.5h) publicada por CreeJee sobre la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El repositorio combina cuatro linajes: la base cuantizada de Jundot con tabla N-gram PLE en BF16, el ajuste de razonamiento conciso de ukisai/Swift-Qwen4-35B-A3B y dos LoRA de corrección (anti-fuga CJK de Baguvics y corrección multilingüe de LPFchan).

El rasgo técnico más distintivo es el formato oMLX `oqh-trellis` v2, que solo se ejecuta en el motor MLX integrado de oMLX (versión 0.8.6rc2 o superior) sobre Apple Silicon, con decodificación especulativa MTP y offload de la tabla N-gram a SSD. De los 56,1 GB en disco, 41,0 GB corresponden a esa tabla PLE en BF16 que no ocupa RAM residente cuando el offload está activado; los pesos residentes son unos 15,1 GB, lo que permite ejecutarlo en Mac con 24 GB o más de memoria unificada.

Su relevancia es acotada pero concreta: demuestra que un MoE de 35B puede caber en memoria de un portátil Apple ejecutando cuantización Trellis de 2 bits y manteniendo precisión BF16 para tokens raros, multilingüismo y código mediante la tabla N-gram externa. No está pensado para servidores CUDA, GPUs de datacenter ni despliegues estándar con llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atención/GDN híbrida, cabeza MTP y codificador de visión |
| Parametros totales | 35B (según nomenclatura del modelo; recuento no verificado por el autor del repositorio) |
| Parametros activos | 3B (según nomenclatura `A3B`; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2.5h (Trellis `t6` de 2 bits), `lm_head` en 8-bit affine (gs=64), tabla PLE N-gram en BF16 sin cuantizar |
| Idiomas soportados | No disponible (el nombre indica corrección multilingüe; el tag `korean` sugiere foco en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards), formato oMLX `oqh-trellis` v2 |
| Libreria | mlx (requiere oMLX 0.8.6rc2+ con motor MLX in-process) |
| Pipeline | image-text-to-text (visión) |
| Tamano en disco | 56,1 GB (15,1 GB residentes + 41,0 GB tabla PLE con offload SSD) |
| Modelos base | Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp, ukisai/Swift-Qwen4-35B-A3B, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos basada en Qwen4, con enrutamiento `switch_mlp` y una cabeza de predicción multi-token (MTP) que actúa como mecanismo de decodificación especulativa. Incluye un codificador de visión y una tabla N-gram PLE (probablemente "Position-Local Embeddings" o similar, según la nomenclatura del autor) almacenada en BF16 para preservar la precisión de tokens raros, multilingües y de código. La atención y las capas GDN se mantienen en cuantización Trellis `t6` (2 bits) cuando tienen 128 filas o más, y en 8-bit affine para los módulos `in_proj_a/b`.

El proceso de construcción es un injerto de un solo paso en FP32/FP64: se parte de la base cuantizada de Jundot (matriz de importancia con 1024 muestras y 99,96 % de cobertura de expertos) y se aplican los deltas de razonamiento conciso de Swift BF16 más los LoRA de Baguvics (r=16, escala 1,0) y LPFchan v3.2 (r=37, escala 0,80). Las verificaciones publicadas indican coseno mínimo de 0,999844 en módulos Trellis, 0,999921 en módulos 8-bit y 0,99879 en filas activas de `lm_head`; los expertos enrutados, la cabeza MTP, el codificador de visión y los 8 shards de la tabla PLE son byte a byte idénticos a la base de Jundot. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conciso (herencia del ajuste Swift).
- Generación de código y matemáticas (según la familia Qwen4; no se aportan benchmarks en la información disponible).
- Procesamiento de imagen y texto (`image-text-to-text`, con codificador de visión).
- Multilingüismo con corrección explícita de fugas CJK y foco declarado en coreano.
- Decodificación especulativa mediante cabeza MTP (`mtp_enabled: true`).
- Ejecución con offload de la tabla N-gram a SSD para reducir la RAM residente.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en portátil Apple: con 15,1 GB de pesos residentes y 24 GB de memoria unificada, el modelo puede ejecutarse íntegramente en un MacBook Pro M-series para tareas de razonamiento y visión sin depender de la nube.
- Chat multilingüe con foco en coreano: los LoRA de corrección anti-fuga CJK y multilingüe están diseñados para evitar contaminación de caracteres entre idiomas en respuestas largas.
- Generación de código en local para desarrolladores con hardware Apple: el formato MLX y la cabeza MTP permiten inferencia interactiva sin GPU dedicada.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite describir capturas, diagramas o tablas escaneadas en un flujo de trabajo de escritorio.
- Evaluación de técnicas de cuantización extrema: útil como referencia para investigadores que estudian cuantización Trellis de 2 bits y su impacto en precisión frente a BF16.
- Prototipado de asistentes con decodificación especulativa: la cabeza MTP integrada sirve para medir ganancias de throughput en Apple Silicon frente a decodificación autoregresiva estándar.
- Aplicaciones con presupuesto de memoria ajustado: el offload SSD de la tabla N-gram permite servir un MoE de 35B en máquinas con 24 GB, algo inviable con cuantizaciones convencionales de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye verificaciones de fidelidad de pesos (cosenos de similitud y comprobaciones SHA-256 de shards) y una referencia a un fichero `verification/omlx_oq3h_live_eval.json` de un repositorio hermano, sin resultados numéricos de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM/RAM residente estimada: ~15,1 GB de pesos en memoria más overhead del runtime MLX; la tabla PLE de 41,0 GB se lee desde SSD con `qwen4_ple_ssd_offload: true`.
- Memoria unificada recomendada: 24 GB o más en Apple Silicon (Mac M-series).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 24 GB o más). No compatible con GPUs NVIDIA ni AMD en este formato.
- No cabe en GPUs de consumo convencionales con 8-16 GB VRAM; el formato oMLX no está soportado por llama.cpp, Ollama, vLLM ni TGI.
- Despliegue: exclusivamente oMLX 0.8.6rc2+ (recomendado 0.8.7+) con motor MLX in-process, `trust_remote_code: true`, `mtp_enabled: true` y `qwen4_ple_ssd_offload: true`. Incompatible con Splash y con `mlx-lm` estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp | 35B totales / 3B activos (no verificado) | No disponible | Sin benchmarks publicados | Apache 2.0 | Solo Apple Silicon vía oMLX |
| Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp | 35B totales / 3B activos | No disponible | Base sin ajuste Swift ni LoRA de corrección | No disponible | oMLX |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Ajuste de razonamiento conciso, sin cuantización oQh | No disponible | MLX/Splash |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp | 35B totales / 3B activos | No disponible | Mismo linaje con cuantización 3 bits (~18,2 GB residentes) | Apache 2.0 | oMLX, Mac 32 GB+ |

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.6rc2+ con motor MLX in-process; no funciona en llama.cpp, vLLM, TGI, Ollama ni Splash.
- Requiere `trust_remote_code: true`, lo que implica ejecutar código del repositorio; revisar antes de desplegar en producción.
- Los parámetros totales y activos (35B/3B) provienen de la nomenclatura del modelo; el autor del repositorio no ha verificado el recuento.
- La cuantización de 2 bits (Trellis `t6`) puede degradar tareas sensibles a precisión numérica aunque la tabla PLE se mantenga en BF16; no hay benchmarks que lo cuantifiquen.
- El offload SSD de la tabla N-gram introduce dependencia del almacenamiento local y latencia adicional en lecturas; sin él, la RAM necesaria se dispara a ~56 GB.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; los LoRA de corrección se centran en fugas CJK, no en factualidad.
- Idiomas soportados no documentados explícitamente; el tag `korean` sugiere foco en coreano, pero no hay lista oficial.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (Jundot, ukisai, Baguvics, LPFchan) debe verificarse individualmente para confirmar compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2.5h-ngram-mtp
- Modelo base Jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ2.5h-ngram-mtp
- Modelo base ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante oQ2h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ2h-ngram-mtp
- Variante oQ3h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Variante oQ4h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ4h-ngram-mtp
- Variante oQ6h: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-oMLX-oQ6h-ngram-mtp
