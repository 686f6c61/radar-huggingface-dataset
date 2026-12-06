# GoooIce/LoopLFM3-Omni-2B

## Resumen

LoopLFM3-Omni-2B es un ajuste derivado (fine-tune con adaptador) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por el desarrollador independiente GoooIce. Se distribuye como un único archivo `model.safetensors` que empaqueta los pesos originales del backbone de 24 capas congeladas junto con un adaptador recurrente de profundidad denominado `loop-lfm3-v1`, de tan solo 8,20 millones de parámetros. La idea central es permitir iterar el núcleo recurrente central (capas L6–L17) un número variable de veces en tiempo de inferencia (T=1, T=2 o T=3), sin recargar pesos, para reforzar el razonamiento matemático y visual.

El modelo conserva la naturaleza any-to-any del original: procesa y genera texto, imagen y audio, con soporte de reconocimiento de voz y entrada image-text-to-text. Con 2.175.130.880 parámetros totales y un repositorio de 4,5 GB, está pensado para despliegue en hardware modesto, incluyendo Apple Silicon vía el runtime nativo `omni-rs` del propio autor y PyTorch en BF16.

Su relevancia radica en la propuesta metodológica: aplicar profundidad recurrente en tiempo de inferencia sobre un backbone congelado, con puertas inicializadas a cero que garantizan equivalencia exacta con el modelo base en T=1. Los resultados publicados muestran mejoras moderadas en GSM8K (+6,25 pp), MathVista (+3,00 pp) y MMStar (+4,17 pp) a T=2, aunque con degradación en MMAR y MMLU-Pro. Es un modelo de nicho, orientado a investigación y experimentación más que a producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LFM3-Omni de 24 capas) con adaptador recurrente de profundidad `loop-lfm3-v1` |
| Parametros totales | 2.175.130.880 |
| Parametros activos | No aplica (no es MoE); el adaptador recurrente suma 8,20 M de parametros |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona ejecucion en BF16 y `--precision f16`) |
| Idiomas soportados | en, zh, ja |
| Licencia | LFM Open License v1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors (un unico `model.safetensors` de 4.164,5 MB: 665 tensores base + 430 tensores FP32 del adaptador) |

## Arquitectura y entrenamiento

El modelo parte del backbone LFM3-Omni-2B de LiquidAI, cuyas 24 capas del modelo de lenguaje y los tensores del `DepthDecoder` permanecen congelados. Sobre esa base se entrena un adaptador recurrente que opera sobre el núcleo central (capas L6–L17). Para las pasadas t >= 2, el mecanismo `WorkspaceEntry` mezcla el ancla del preludio con el estado de la pasada anterior, un `CrossPassMixer` intercambia estado alineado por capas entre pasadas, y cada pasada mantiene su propio historial aislado de atención KV y convolución. Las puertas se inicializan a cero, lo que garantiza que con T=1 la salida sea idéntica bit a bit al modelo original.

El adaptador se entrenó en una etapa (`v2_stage1`) y se regularizó con JEPA-Anything OPF (denominado `jepa-opf` en las etiquetas). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es la profundidad recurrente conmutable en tiempo de inferencia sin recarga de pesos, combinada con un empaquetado de un solo archivo que incluye también los ficheros del tokenizador de audio (`audio_tokenizer/`, 140 MB).

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con profundidad recurrente ajustable en inferencia (T=1, T=2, T=3).
- Razonamiento matemático: mejora medida en GSM8K y MathVista a T=2.
- Comprensión visual y razonamiento multimodal: evaluación en MMStar y MathVista.
- Reconocimiento automático de voz (ASR) multilingüe en en, zh y ja, evaluado en FLEURS.
- Capacidad any-to-any: entrada y salida combinando texto, imagen y audio.
- Ejecución nativa en Apple Silicon Metal mediante el runtime `omni-rs` del autor.
- Inferencia en PyTorch BF16 con carga del adaptador desde `loop_config.json`.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre profundidad recurrente: usar el modelo como banco de pruebas para estudiar cómo la iteración del núcleo central afecta al razonamiento, comparando T=1, T=2 y T=3 sobre las mismas entradas.
- Razonamiento matemático asistido: aprovechar el modo T=2, que mejora GSM8K en +6,25 pp, para resolver problemas aritméticos de varios pasos con cadenas de razonamiento explícitas.
- Razonamiento visual sobre diagramas y figuras: emplear T=2 para tareas tipo MathVista o MMStar donde la mejora es de +3,00 y +4,17 pp respectivamente.
- Transcripción de audio multilingüe: usar el pipeline ASR en inglés, chino y japonés, manteniendo un WER/CER estable (8,77 % a T=2 frente a 8,64 % en el base).
- Desarrollo y evaluación en Apple Silicon: desplegar con el binario `lfm3-omni` en Metal para prototipado local sin GPU dedicada, con precisión f16.
- Experimentación con MCQ controlado: forzar T=1 para preguntas de opción múltiple de respuesta directa, evitando que el modo recurrente emita cadenas de razonamiento largas que degradan MMLU-Pro.
- Docencia y demostraciones de adaptadores ligeros: ilustrar cómo 8,20 M de parámetros sobre un backbone congelado de 2B pueden modificar el comportamiento del modelo con conmutación en caliente.

## Benchmarks y rendimiento

Evaluación pareada (`T1_stock` vs. `T2_loop` vs. `T3_loop`) medida con `experiments/looplfm3/eval_official_benchmarks.py` en PyTorch BF16:

| Benchmark | Metrica | T = 1 (base) | T = 2 (por defecto) | T = 3 | Delta (T=2 vs T=1) |
|---|---|---:|---:|---:|---:|
| GSM8K (n = 80) | Accuracy (%) | 67,50 | 73,75 | 70,00 | +6,25 pp |
| MMStar (n = 120) | Accuracy (%) | 47,50 | 51,67 | 47,50 | +4,17 pp |
| MathVista (n = 100) | Accuracy (%) | 53,00 | 56,00 | 54,00 | +3,00 pp |
| FLEURS ASR (n = 90, ZH/EN/JA) | WER / CER (%) | 8,64 | 8,77 | 8,90 | +0,13 pp |
| MMAR (n = 99) | Accuracy (%) | 50,51 | 45,45 | 46,46 | -5,06 pp |
| MMLU-Pro (n = 120, prompt de letra directa) | Accuracy (%) | 28,33 | 17,50 | 20,00 | -10,83 pp |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,5 GB en safetensors; en BF16 los pesos rondan los 4,3 GB, por lo que la inferencia requiere aproximadamente 5-6 GB de memoria con overhead de activaciones y KV cache.
- Cabe en GPUs de consumo: una RTX 4090 (24 GB) o RTX 3090 (24 GB) lo alojan con holgura; también es viable en GPUs de 8 GB con cuantización, aunque no se documentan formatos GGUF.
- GPU profesionales: A100, H100 y L40S son sobredimensionadas para este tamaño, pero útiles para evaluación por lotes.
- Apple Silicon: soporte nativo vía Metal con el binario `lfm3-omni` del repositorio `omni-rs`, en precisión f16.
- Opciones de despliegue: runtime propio `omni-rs` (Rust, Metal), PyTorch con `transformers` y el módulo `experiments.looplfm3`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| LoopLFM3-Omni-2B | 2,18 B (+8,20 M adaptador) | no disponible | Texto, imagen, audio | LFM Open License v1.0 | Profundidad recurrente conmutable T=1/2/3 |
| LiquidAI/LFM3-Omni-2B | 2 B | no disponible | Texto, imagen, audio | LFM Open License v1.0 | Modelo base; equivale a T=1 |
| LoopLFM3-Omni-2B-ZH-Voice | no disponible | no disponible | Texto, imagen, audio, TTS | no disponible | Variante hermana con TTS en chino y BaseRSI |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, modalidad y licencia.

## Limitaciones y advertencias

- Caveat de opción múltiple: la etapa de entrenamiento compartió la instrucción "Please choose the answer from the options." entre prompts paso a paso y de letra directa, lo que hace que T=2 emita cadenas de razonamiento (76,8 tokens de media frente a 4,8 en MMLU-Pro). Para MCQ estricto debe usarse `--loop-depth 1`.
- Degradación en tareas de conocimiento general: MMLU-Pro cae 10,83 pp y MMAR 5,06 pp a T=2, lo que desaconseja el modo recurrente por defecto en evaluaciones de conocimiento enciclopédico.
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad; al ser un fine-tune ligero sobre un backbone de 2B, hereda los sesgos y errores del modelo base.
- Idiomas limitados: solo inglés, chino y japonés; no hay soporte declarado de castellano.
- Longitud de contexto no documentada, lo que complica planificar despliegues con entradas largas.
- Licencia LFM Open License v1.0: requiere revisar las condiciones de uso comercial y la cláusula de aviso de modificación (§4(b)) antes de producción; no es una licencia permisiva estándar.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y depende de código de investigación (`experiments/looplfm3`) y de un runtime propio; no se recomienda como dependencia de producción sin validación adicional.
- Sin integración documentada con frameworks de serving estándar (vLLM, TGI), lo que limita el escalado.

## Enlaces

- Hugging Face: https://huggingface.co/GoooIce/LoopLFM3-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio fuente: https://github.com/GoooIce/omni-rs
- ADR del adaptador recurrente: https://github.com/GoooIce/omni-rs/blob/main/docs/adr/0008-looplfm3-recurrent-adapter.md
- Cookbook de personalización: https://github.com/GoooIce/omni-rs/blob/main/docs/looplfm3-customization-cookbook.md
- Variante hermana (ZH-Voice) en Hugging Face: https://huggingface.co/GoooIce/LoopLFM3-Omni-2B-ZH-Voice
- Variante hermana (ZH-Voice) en ModelScope: https://modelscope.cn/models/goooice/LoopLFM3-Omni-2B-ZH-Voice
