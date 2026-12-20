# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v8-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), afinado mediante una técnica propietaria denominada GeoField v8, que combina Paired-GRPO con Self-Correction Sleep Rescue RLVR. Lo desarrolla el usuario LuminaryAnalytics y está pensado para su ejecución nativa en llama.cpp con soporte CUDA, incluyendo visión multimodal (proyección mmproj) y decodificación especulativa por MTP (multi-token prediction). La arquitectura es de tipo Mixture of Experts (MoE) con 55,5B parámetros totales y 3B activos, lo que permite velocidades de decodificación muy altas en hardware de consumo.

El modelo se distribuye en cuantizaciones Q4_K_M y Q2_K con atención y expertos compartidos en precisión Q8_0 sin pérdida, orientadas a ejecutarse en una única GPU RTX 4090 de 24 GB (Q4_K_M con visión y MTP ocupa unos 22,08 GB de VRAM) o en GPUs de 16 GB (Q2_K, 15,70 GB). El autor reporta mejoras sobre el modelo base cuantizado estándar en benchmarks de código (HumanEval, LiveCodeBench-v6, HardAlgo) y matemáticas (GSM8K), así como una extensión de contexto hasta 1M tokens mediante un parche propio de llama.cpp denominado GeoField v7.

La relevancia actual reside en que demuestra que un MoE de 55,5B con 3B activos puede ofrecer rendimiento de nivel frontera en código y agentes en hardware de consumo, con decodificación especulativa MTP que multiplica por 1,7 el throughput y con soporte multimodal de visión integrado en el mismo binario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, con MTP para decodificación especulativa y proyección multimodal de visión |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1.048.576 (1M) tokens con el parche GeoField v7; configuración estándar evaluada en 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M y Q2_K (con atención y expertos compartidos en Q8_0); MTP-Q4_0 para decodificación especulativa |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 55,5B parámetros totales y 3B activos. Sobre esa base, el autor aplica un afinamiento RLVR (Reinforcement Learning with Verifiable Rewards) denominado GeoField v8, que combina Paired-GRPO con una técnica de "Self-Correction Sleep Rescue". No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

La cuantización GGUF se realiza con llama.cpp usando `--tensor-type attn_=q8_0 --tensor-type shexp=q8_0` para mantener en 8 bits sin pérdida los 160 tensores de atención completa y expertos compartidos del afinamiento RLVR, y una importance matrix (`pcuenq/qwen4-imatrix`) para Q2_K. Se incluye además una proyección multimodal `mmproj` para visión, un módulo MTP para decodificación especulativa y un mecanismo de offload de N-gramas PLE a NVMe. El parche GeoField v7 de llama.cpp añade gestión de contexto de 1M tokens y memoria continua de 10,44 KB.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking (las evaluaciones se realizan con `temp=0.0` y modo no-thinking).
- Generación de código: HumanEval, LiveCodeBench-v6 y algoritmos no vistos (HardAlgo).
- Matemáticas: GSM8K.
- Visión multimodal: OCR, conteo y gráficos mediante `--mmproj` (3/3 en las pruebas del autor).
- Tool calling y uso agéntico de herramientas (etiqueta `agents`).
- Decodificación especulativa mediante MTP (multi-token prediction).
- Capacidades multilingües (etiqueta `multilingual`, aunque el detalle de idiomas no está disponible).
- Memoria continua entre rondas mediante el parche GeoField v7 (128 hechos + 16 reversiones, 10,44 KB).
- Contexto largo: RULER-MK16 evaluado hasta 256K tokens y contexto configurado hasta 1M.

## Casos de uso

- Asistente de programación en IDE local: el modelo puede ejecutarse en una RTX 4090 con Q4_K_M y MTP a unos 234 tok/s, ofreciendo autocompletado y generación de código con HumanEval del 94,51%, adecuado para entornos de desarrollo sin conexión a la nube.
- Generación de código en pipelines de CI/CD: con tool calling y agentes, puede integrarse en flujos automatizados de revisión y parcheo de código donde el contexto de 8K o superior es suficiente para diff y ficheros completos.
- Análisis de documentos con visión: la proyección mmproj permite extraer texto de capturas, contar objetos y leer gráficos, útil para digitalización de facturas o informes escaneados en local.
- Atención al cliente con contexto largo: el parche GeoField v7 permite mantener hasta 1M tokens de contexto en 24 GB de VRAM, lo que habilita conversaciones multi-turno con historial extenso y memoria continua entre sesiones.
- Razonamiento matemático asistido: GSM8K del 93% en Q2_K lo hace viable para tutoría o resolución de problemas en entornos educativos con GPU de 16 GB.
- Agentes autónomos de múltiples pasos: el soporte de tool calling y la decodificación MTP a 248 tok/s en Q2_K permiten bucles de razonamiento y acción con latencia baja en hardware de consumo.
- Procesamiento de código en repositorios grandes: con 1M de contexto y RULER-MK16 del 93,8% a 128K, puede analizar repositorios completos o cadenas de commits extensas.

## Benchmarks y rendimiento

Evaluaciones del autor con `llama-server` CUDA, `temp=0.0`, modo no-thinking, en 1× NVIDIA H100 NVL:

| Benchmark | Stock Qwen4-Q4_K_M | GeoField-v8 Q4_K_M | GeoField-v8 Q2_K |
|---|---|---|---|
| HumanEval (164) | 153/164 (93,29%) | 155/164 (94,51%) | 155/164 (94,51%) |
| HardAlgo (24) | 12/24 (50,00%) | 16/24 (66,67%) | 9/24 (37,50%) |
| LiveCodeBench-v6 (80) | 50/80 (62,50%) | 52/80 (65,00%) | 51/80 (63,75%) |
| LiveCodeBench-v6 Hard (12) | 0/12 (0,0%) | 1/12 (8,3%) | 3/12 (25,0%) |
| LiveCodeBench-v6 Medium (25) | 11/25 (44,0%) | 12/25 (48,0%) | 11/25 (44,0%) |
| GSM8K (100) | 90/100 (90,0%) | 90/100 (90,0%) | 93/100 (93,0%) |
| Visión multimodal (3) | Soportado | 3/3 (100,0%) | Soportado vía mmproj |

Rendimiento en RTX 4090 (24 GB), 512 tokens de generación, media de 3 ejecuciones:

| Configuración | VRAM pico | Velocidad media | Velocidad pico | Aceleración vs sin MTP |
|---|---|---|---|---|
| Q4_K_M base | 20,39 GB | 138,10 tok/s | 138,57 tok/s | 1,00× |
| Q4_K_M + visión | 21,20 GB | 138,27 tok/s | 138,78 tok/s | 1,00× |
| Q4_K_M + MTP-Q4_0 | 21,26 GB | 232,40 tok/s | 235,38 tok/s | 1,68× |
| Q4_K_M + visión + MTP-Q4_0 | 22,08 GB | 234,20 tok/s | 236,99 tok/s | 1,70× |
| Q2_K base | 15,70 GB | 141,31 tok/s | 141,52 tok/s | 1,00× |
| Q2_K + MTP-Q4_0 | 16,57 GB | 247,94 tok/s | 248,08 tok/s | 1,75× |

Con el parche GeoField v7 en RTX 4090, Q4_K_M + visión + MTP-Q4_0 alcanza contexto de 1.048.576 tokens en 21,76 GB de VRAM, con RULER-MK16 de 14/16 (87,5%) a 16K, 16/16 (100%) a 32K, 15/16 (93,8%) a 64K y 128K, y 14/16 (87,5%) a 256K, a 227–258 tok/s.

## Requisitos de hardware

- VRAM estimada: 20,39 GB para Q4_K_M base; 22,08 GB con visión y MTP; 15,70 GB para Q2_K base; 16,57 GB con MTP.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para Q4_K_M con visión y MTP; GPUs de 16 GB para Q2_K; NVIDIA H100 NVL (95,8 GB) para evaluación en datacenter.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M y en GPUs de 16 GB con Q2_K.
- Opciones de despliegue: llama.cpp (llama-server con CUDA), con soporte de `--mmproj` para visión y MTP para decodificación especulativa; el parche GeoField v7 amplía el contexto a 1M.
- Latencia y throughput: 138–248 tok/s en RTX 4090 según configuración; 227–258 tok/s con contexto largo mediante GeoField v7.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v8 (Q4_K_M) | 55,5B totales / 3B activos | Hasta 1M (con parche) | HumanEval 94,51%, LiveCodeBench-v6 65,00% | Apache 2.0 | GGUF en Hugging Face |
| Stock Qwen4-35B-A3B (Q4_K_M) | 55,5B / 3B activos | 8K evaluado | HumanEval 93,29%, LiveCodeBench-v6 62,50% | Apache 2.0 | GGUF en ggml-org |
| GeoField-Qwen4-35B-A3B-v8 (Q2_K) | 55,5B / 3B activos | Hasta 1M (con parche) | HumanEval 94,51%, GSM8K 93,0% | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks y métricas proceden del propio autor y no han sido verificados de forma independiente; las cifras de VRAM y velocidad dependen del hardware y de la configuración exacta de llama.cpp.
- El contexto de 1M tokens requiere el parche GeoField v7 de llama.cpp, no disponible en la versión estándar; sin él, el contexto práctico se limita a lo que permita la VRAM.
- El modelo está afinado principalmente en inglés; el soporte multilingüe está etiquetado pero no se detallan idiomas ni calidad por idioma.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el parche GeoField v7 deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño del repo (75,1 GB) incluye múltiples cuantizaciones; no todas caben en GPUs de consumo.
- La técnica de cuantización con atención y expertos compartidos en Q8_0 puede no ser compatible con todas las versiones de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del parche GeoField: https://github.com/LA-Rich/GeoField/tree/main/geofield_llamacpp
- Importance matrix: https://huggingface.co/pcuenq/qwen4-imatrix
- llama.cpp: https://github.com/ggml-org/llama.cpp
