# Muno459/fastconformer-quran

## Resumen

`Muno459/fastconformer-quran` es un modelo de reconocimiento automático del habla (ASR) especializado en recitación coránica en árabe, publicado por el usuario Muno459 en Hugging Face. Se construye como un ajuste fino (fine-tuning) del modelo base `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`, una arquitectura FastConformer híbrida de NVIDIA con atención relativa y decodificación conjunta CTC/Transformer, adaptada al dominio de la recitación con reglas de *tajweed* y detección de errores de pronunciación.

El modelo resuelve un problema concreto: la transcripción fiable de audio coránico, donde los ASR genéricos en árabe cometen errores sistemáticos por la presencia de pausas (waqf), elongaciones (madd), asimilaciones (idgham) y otras particularidades fonéticas de la recitación. El autor reporta un WER normalizado del 5,41 % sobre un benchmark sin fuga de datos de 600 clips, frente al 7,44 % del FastConformer de NVIDIA y el 9,56 % del ASR en tiempo real de Tarteel, lo que lo sitúa como una alternativa competitiva para aplicaciones de verificación de recitación.

El repositorio ocupa 4,3 GB, se distribuye en formato NeMo/ONNX, está restringido (gated) en Hugging Face y se publica bajo licencia NPL-1.1. Su relevancia actual radica en la combinación de un modelo base consolidado con un conjunto de datos especializado (`tarteel-ai/everyayah`, `tarteel-ai/tlog`, `obadx/muaalem-annotated-v3`) y una evaluación explícitamente diseñada para evitar fugas de datos entre entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer híbrido (atención relativa + decodificación conjunta CTC/Transformer), derivado de `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del encoder) |
| Tipos de cuantizacion | no disponible (se menciona versión ONNX en los tags) |
| Idiomas soportados | árabe (`ar`), orientado a recitación coránica |
| Licencia | NPL-1.1 (NVIDIA Source Code License) |
| Formato de pesos | NeMo (`.nemo`) y ONNX |
| Tamano del repositorio | 4,3 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria | NeMo |
| Pipeline | automatic-speech-recognition |
| Modelo base | `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` |
| Descargas / likes | 231 descargas, 59 likes |
| Fecha de creacion | 2026-05-19 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`, un FastConformer híbrido de NVIDIA entrenado para árabe con decodificación conjunta CTC y Transformer, y con *prompt conditioning* (PCD) para adaptación a dominio. Sobre esa base, el autor realiza un ajuste fino orientado a recitación coránica, incorporando datos de `tarteel-ai/everyayah` (audio de recitadores con transcripción a nivel de versículo), `tarteel-ai/tlog` (anotaciones a nivel de fonema/letra) y `obadx/muaalem-annotated-v3` (anotaciones de *tajweed*). No se especifican en la información disponible el número total de tokens de audio, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO (en un modelo ASR no son habituales).

La innovación técnica destacable no está en la arquitectura (que es la del FastConformer de NVIDIA) sino en la evaluación: el autor reporta resultados sobre un benchmark "leakage-free" construido con recitadores no vistos durante el entrenamiento (EveryAyah unseen, QUL unseen y tlog phone, 600 clips), lo que evita la fuga de datos típica en benchmarks coránicos donde los mismos recitadores aparecen en train y test. También se menciona la detección de errores de pronunciación (*mispronunciation detection*) como capacidad derivada del ajuste fino con anotaciones de *tajweed*.

## Capacidades

- Reconocimiento automático del habla en árabe para recitación coránica, con transcripción a nivel de texto y, potencialmente, de fonema/letra gracias a los datos de `tlog`.
- Detección de errores de pronunciación y desviaciones de *tajweed* (etiqueta `mispronunciation-detection` en los tags).
- Manejo de particularidades de la recitación: pausas (*waqf*), elongaciones (*madd*), asimilaciones (*idgham*) y otras reglas fonéticas, al haber sido entrenado con anotaciones específicas.
- Evaluación en condiciones de cero entrenamiento para recitadores no vistos (3 recitadores held-out en EveryAyah).
- Salida en formato NeMo y exportación a ONNX para despliegue en entornos sin dependencia de PyTorch.
- No se declara soporte de tool calling, agentes, visión, audio generativo ni modo *thinking*; es un modelo puramente ASR.

## Casos de uso

- **Verificación de recitación en aplicaciones educativas**: el modelo puede transcribir la recitación del usuario y compararla con el texto coránico esperado, señalando errores de pronunciación o *tajweed* gracias a su ajuste fino con anotaciones de `tarteel-ai/tlog` y `obadx/muaalem-annotated-v3`. Es adecuado porque su WER del 5,41 % en el benchmark leakage-free supera al FastConformer base (7,44 %) y al ASR de Tarteel (9,56 %).
- **Corrección automática de recitadores noveles**: en una app de aprendizaje, el modelo transcribe la recitación y un módulo posterior compara contra el versículo esperado; la detección de errores de pronunciación permite generar retroalimentación específica sobre letras o reglas mal aplicadas.
- **Transcripción de archivos de audio coránico a gran escala**: para digitalizar o indexar grabaciones de recitadores (EveryAyah, QUL), el modelo ofrece una transcripción más precisa que ASR genéricos en árabe, reduciendo la necesidad de revisión manual.
- **Búsqueda por voz en corpus coránicos**: integrar el modelo en un buscador que permita localizar versículos a partir de una recitación del usuario; la ventana de contexto del encoder FastConformer permite procesar clips de varios segundos sin segmentación agresiva.
- **Control de calidad en producción de contenido religioso**: para editoriales o plataformas que publican recitaciones, el modelo puede auditar automáticamente grabaciones y marcar clips con posibles errores de pronunciación antes de su publicación.
- **Evaluación comparativa de recitadores**: en investigación, el modelo permite calcular métricas de precisión de recitación por recitador o por escuela (riwaya), usando el benchmark leakage-free como referencia reproducible.
- **Despliegue en dispositivos con ONNX**: la exportación a ONNX permite ejecutar el modelo en entornos sin GPU o con GPUs consumer, facilitando aplicaciones móviles o de escritorio que requieran inferencia local sin enviar audio a la nube.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| EveryAyah held-out (3 recitadores zero-training, leakage-free) | WER (normalizado) | 0,93 | Recitadores no vistos en entrenamiento |
| EveryAyah held-out (3 recitadores zero-training, leakage-free) | CER (normalizado) | 0,26 | Recitadores no vistos en entrenamiento |
| Held-out Quran benchmark (EveryAyah unseen + QUL unseen + tlog phone, 600 clips) | WER (normalizado) | 5,41 | Supera a NVIDIA FastConformer (7,44) y al ASR en tiempo real de Tarteel (9,56) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo ASR y no de un LLM.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El repositorio ocupa 4,3 GB, lo que da una cota superior del peso en disco; la VRAM real depende de la cuantización y del backend (NeMo/ONNX).
- **GPU recomendadas**: no se especifican. Por el tamaño del modelo base (FastConformer large), es razonable esperar que requiera una GPU con al menos 8-16 GB de VRAM para FP16, aunque este dato no está confirmado en la información disponible.
- **Consumer GPU**: no disponible. La existencia de una versión ONNX sugiere que puede ejecutarse en GPUs consumer, pero no se detallan modelos concretos (RTX 4090, RTX 3090, etc.).
- **Opciones de despliegue**: NeMo (librería nativa), ONNX Runtime (gracias a los tags `onnx`), y potencialmente servidores compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Muno459/fastconformer-quran` | no disponible | no disponible | 5,41 (benchmark leakage-free, 600 clips); 0,93 WER / 0,26 CER en EveryAyah held-out | NPL-1.1 | Gated en Hugging Face |
| `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` | no disponible | no disponible | 7,44 (mismo benchmark, según el autor) | NVIDIA (no especificada en la información) | Público en Hugging Face |
| ASR en tiempo real de Tarteel | no disponible | no disponible | 9,56 (mismo benchmark, según el autor) | no disponible | Producto comercial |
| ASR genéricos en árabe (p. ej. Whisper large) | no disponible | no disponible | no disponible en la información | no disponible | Público |

La comparativa se limita a los datos reportados por el autor; no se dispone de cifras independientes para el resto de modelos en el mismo benchmark.

## Limitaciones y advertencias

- **Sesgos conocidos**: el modelo está entrenado específicamente con recitación coránica y recitadores de los datasets `tarteel-ai/everyayah`, `tarteel-ai/tlog` y `obadx/muaalem-annotated-v3`; su rendimiento fuera de ese dominio (árabe coloquial, noticias, conversación) no está evaluado y probablemente sea inferior.
- **Riesgo de alucinación**: como todo ASR, puede producir transcripciones plausibles pero incorrectas, especialmente con ruido de fondo, recitadores con estilos poco representados o audio de baja calidad.
- **Limitaciones de contexto o idioma**: solo árabe (`ar`); no se declara soporte multilingüe. La longitud máxima de audio procesable no está especificada.
- **Restricciones de licencia**: licencia NPL-1.1 (NVIDIA Source Code License), que impone condiciones para uso comercial; además, el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. Es imprescindible revisar los términos antes de un despliegue en producción.
- **Caveats para producción**: los benchmarks declarados tienen `verified: false`; el autor no ha publicado una evaluación independiente. El modelo base es de NVIDIA y hereda sus posibles limitaciones. El tamaño del repositorio (4,3 GB) y la dependencia de NeMo/ONNX deben tenerse en cuenta en el pipeline de despliegue.
- **Detección de errores de pronunciación**: aunque los tags la mencionan, no se detallan métricas específicas de precisión/recall para esa tarea en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Muno459/fastconformer-quran
- Modelo base: `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Datasets referenciados: `tarteel-ai/everyayah`, `tarteel-ai/tlog`, `obadx/muaalem-annotated-v3` (referenciados en los tags; no se proporcionan URLs directas en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
