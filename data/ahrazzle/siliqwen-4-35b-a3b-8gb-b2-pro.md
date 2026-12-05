# ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro

## Resumen

SiliQwen-4-35B-A3B-8GB-B2-Pro es una derivación cuantizada del modelo Qwen/Qwen4-35B-A3B, desarrollada por ahrazzle (Moissanite Labs / Foundation-0). Su objetivo es comprimir un modelo híbrido MoE de 56,8 mil millones de parámetros totales (35,4B en el MoE más 20,48B en embeddings por capa) hasta un archivo de 14,67 GiB que pueda ejecutarse íntegramente en una GPU de consumo con 8 GiB de VRAM, manteniendo una perplejidad de 10,700 en WikiText-2 frente a los 10,339 del modelo BF16 original.

El modelo emplea una receta de cuantización por retículos ("lattice quantization") estratificada denominada B2-Pro, que combina equilibrado PostTrain-KN, transformaciones GL(128)^16, retículos D4 y E8 con cabeceras H64, y MXFP8 para routers e indexadores. El resultado es una tasa efectiva de 2,2696 bits por peso, con una compresión de 7,22x respecto al BF16.

La relevancia actual radica en que demuestra que es posible ejecutar un modelo MoE de gran tamaño en hardware de consumo extremadamente limitado mediante cuantización agresiva pero calibrada, con recuperación de calidad mediante un sidecar LoRA de solo 10,66 MiB. El modelo se publica en estado de pre-auditoría y vista previa en vivo, con métricas medidas en silicio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDN/QSA con MoE de 256 expertos y PLE (Per-Layer Embeddings) en capa 1; 40 capas |
| Parametros totales | 56,8B (35,4B MoE + 20,48B embeddings PLE + proyecciones densas) |
| Parametros activos | 35,4B (MoE con 256 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Lattice quantization estratificada: D4_SHIFT256+H64 a 2,125 bpw, E8+H64 a 4,125 bpw, MXFP8 a 8,25 bpw; tasa efectiva 2,2696 bpw |
| Idiomas soportados | en, zh, ar, multilingual |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | .slqw v4 (archivo binario propietario) + sidecar LoRA en safetensors (BF16) |
| Tamano del repo | 15,8 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (rev 849378c8db0d4537b7c6731738147378729d8920) |
| Cobertura de cuantizacion | 1.102/1.102 tensores de texto, error de ida y vuelta 0,0 |
| Huella del archivo | 14,6689 GiB (6,8724 GiB GPU + 7,7962 GiB CPU-mmap) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de 40 capas que combina mecanismos GDN (Gated Delta Network) y QSA (Query-Sparse Attention) con una capa MoE de 256 expertos enrutados. Incluye además una capa de Per-Layer Embeddings (PLE) en la capa 1 con 160.003.584 filas repartidas en 128 shards, que aporta 20,48B parámetros adicionales.

La cuantización aplicada por el autor es el núcleo técnico de esta ficha. Se realizó un escaneo FP64 en streaming de todas las filas de los shards PLE, confirmando un muro de alto rango (mean_eff_rank = 92,79/128, min_eta_half = 0,6252) donde una SVD de rango 64 colapsa a 3,321 dB SQNR. Se aplicó un plegado de blanqueamiento GL(128)^16 exacto (262.144 grados de libertad, invariancia forward con delta máximo de 2,72e-15) y cuantización esférica D4+(1/2)^4 de 256 puntos a 2,125 bpw, comprimiendo los PLE de 38,15 GiB a 5,07 GiB con solo +0,00564 NLL. Antes de la cuantización se aplicaron 5.518.080 grados de libertad diagonales de equilibrado PostTrain-KN. La recuperación de calidad se logró con un sidecar LoRA de rango 16 en BF16 (10,66 MiB) entrenado con destilación KL sobre tokens de validación disjuntos, que recuperó la perplejidad de 15,521 a 10,700.

## Capacidades

- Generación de texto conversacional y completado de texto.
- Razonamiento multi-paso y cadenas de pensamiento (heredado del modelo base).
- Capacidades multilingües en inglés, chino, árabe y otros idiomas.
- Soporte de tool calling y function calling (heredado del modelo base Qwen4).
- Ejecución en GPU de consumo de 8 GiB con gestión híbrida GPU/CPU de pesos.
- Determinismo verificado: 3 ejecuciones greedy con SHA-256 idéntico en tokens y logits.
- Capacidades de visión, audio o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles gaming: el modelo cabe en una RTX 3080 Laptop de 8 GiB con 7,16 GiB de VRAM pico, permitiendo ejecutar un MoE de 56,8B en hardware de consumo sin conexión a la nube.
- Prototipado de agentes conversacionales: el soporte multilingüe (en, zh, ar) y la herencia de tool calling del modelo base permiten construir asistentes multi-turno en entornos con recursos limitados.
- Investigación en cuantización: el formato .slqw v4 y la receta B2-Pro sirven como referencia reproducible para estudiar el impacto de la cuantización por retículos en modelos MoE de gran escala.
- Despliegue en estaciones de trabajo con una sola GPU: con 31 GiB de RAM de host y una GPU de 8 GiB, se puede servir el modelo para tareas de generación de texto en producción ligera.
- Evaluación comparativa de calidad bajo compresión: la perplejidad medida (10,700 vs. 10,339 BF16) permite estudiar el trade-off entre compresión y calidad en modelos MoE.
- Educación y demostraciones: al ser un archivo único de 14,67 GiB con licencia Apache-2.0, es adecuado para talleres y demostraciones sobre cuantización extrema en GPUs de consumo.
- Generación de texto multilingüe en árabe y chino: el modelo conserva los idiomas del base, útil para aplicaciones de traducción o atención al cliente en estos idiomas con hardware modesto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (held-out) | 10,700 |
| Perplejidad WikiText-2 BF16 teacher | 10,339 |
| Delta NLL vs. BF16 | +0,0344 (+3,50% PPL) |
| Perplejidad zero-shot (sin LoRA) | 15,521 |
| top64_KL | 0,3617 |
| SQNR PLE (D4_SHIFT256) | 9,92–10,01 dB |
| SQNR denso (E8+H64) | 10,012 dB vs. 9,315 dB (D4_4D4+H64) |
| VRAM pico asignada | 7,1561 GiB (RTX 3080 Laptop 8 GiB) |
| VRAM tras carga | 6,8828 GiB |
| VRAM reservada pico | 7,1875 GiB |
| VRAM tras teardown | 0 B |
| Determinismo greedy | 3x SHA-256 idéntico |
| Tasa de acierto calibración MoE | 98,13% (184/256 expertos por capa) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,16 GiB pico asignada (6,87 GiB tras carga) en el envelope de 8 GiB.
- RAM de host necesaria: 31 GiB (para tensores CPU-mmap de 7,7962 GiB más overhead del sistema).
- GPU verificada: NVIDIA GeForce RTX 3080 Laptop GPU de 8 GiB (7,7087 GiB de VRAM usable por CUDA).
- GPU recomendadas: cualquier GPU con al menos 8 GiB de VRAM y soporte CUDA; se requiere compilación custom-cuda (librería custom-cuda, no compatible con vLLM, llama.cpp u Ollama estándar).
- Cabe en GPU de consumo: sí, en RTX 3080 Laptop 8 GiB; previsiblemente también en RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8 GiB y similares, aunque solo se ha verificado en la RTX 3080 Laptop.
- Opciones de despliegue: exclusivamente mediante el runtime custom-cuda del autor (formato .slqw v4); no hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | VRAM minima | Formato |
|---|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B-8GB-B2-Pro | 56,8B (35,4B activos) | no disponible | 2,2696 bpw efectivos | Apache-2.0 | 8 GiB | .slqw v4 custom |
| Qwen/Qwen4-35B-A3B (base) | 56,8B (35,4B activos) | no disponible | BF16 (16 bpw) | Apache-2.0 | ~105,84 GiB | safetensors |
| Alternativas de cuantizacion estandar (GGUF/AWQ) | no disponible | no disponible | 4-8 bpw tipico | variable | variable | GGUF/safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Estado pre-auditoría: el modelo se publica como PRE-AUDIT / LIVE-PREVIEW, pendiente de reproducción independiente y auditoría ciega concurrente.
- Formato propietario: requiere el runtime custom-cuda del autor; no es compatible con ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI.
- Pérdida de calidad: +3,50% de perplejidad respecto al BF16, con delta NLL de +0,0344; aceptable para muchos usos pero no idéntico al original.
- Dependencia de calibración: el 98,13% de acierto en la selección de expertos calientes implica que un 1,87% de las activaciones puede caer en expertos fríos almacenados en CPU, con posible impacto en latencia.
- Requisito de RAM: 31 GiB de RAM de host son necesarios, lo que limita el despliegue en portátiles con menos memoria.
- Riesgo de alucinación: heredado del modelo base; no se han publicado evaluaciones específicas de factualidad para esta derivación.
- Sesgos: no se han documentado sesgos específicos para esta cuantización; se heredan los del modelo base Qwen4.
- Licencia Apache-2.0 permite uso comercial, pero el formato .slqw y el runtime custom-cuda son responsabilidad del autor; verificar términos del repositorio GitHub.
- Idiomas: solo se declaran en, zh, ar y multilingual; el rendimiento en otros idiomas no está verificado.
- Longitud de contexto: no disponible; no se puede confirmar la ventana de contexto efectiva tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Colección Flagship: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Dataset PLE & TokenPage: https://huggingface.co/datasets/ahrazzle/qwen4-linguistic-tokenpage-ple
- GitHub: https://github.com/Moissanite-Labs/siliqwen
- Licencia Apache-2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
