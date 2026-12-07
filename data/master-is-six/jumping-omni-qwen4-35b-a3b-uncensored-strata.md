# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata es una cuantizacion en formato Strata v1.2 del modelo afinado Jumping-Omni-Qwen4-35B-A3B-Uncensored, que a su vez deriva del modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario independiente master-is-six y su proposito es ofrecer una version "uncensored" (abliterated, sin mecanismos de rechazo) del modelo Qwen4 en un formato comprimido que pueda ejecutarse en hardware de consumo, desde una GPU de 6 GB o un Mac de 16 GB.

El modelo conserva la arquitectura MoE del Qwen4 original (35B de parametros nominales, 3B activos por token) y anade capacidades multimodales de vision (pipeline image-text-to-text). El repositorio real de pesos safetensors declara 20.480.395.008 parametros, lo que refleja la naturaleza cuantizada del artefacto publicado. Se distribuye bajo licencia Apache 2.0 y soporta ingles y chino.

Su relevancia actual radica en que combina tres tendencias: la compresion agresiva para inferencia local, la eliminacion de capas de rechazo para usos de investigacion, y el soporte de decodificacion especulativa nativa (MTP) junto con un tower de vision. Es un artefacto claramente orientado a experimentacion y despliegue en equipos personales, no a entornos de produccion regulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal con tower de vision |
| Parametros totales | 20.480.395.008 (pesos safetensors publicados); 35B nominales segun nomenclatura del modelo base |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Strata v1.2 en tres niveles (Compact, Balanced, Ultra); PLE en Q4 y Q8_0; GGUF estandar en repositorio complementario |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, Strata (.strata), GGUF (PLE y suite complementaria) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, lo que permite un coste de computo por inferencia mucho menor que un modelo denso equivalente. Sobre esa base, el autor aplica un proceso de "tensor-transplant" y abliteration para eliminar los comportamientos de rechazo, y posteriormente cuantiza a formato Strata v1.2 en tres niveles de fidelidad. El pipeline es image-text-to-text, por lo que integra un tower de vision (archivo Vision.strata de 0,89 GB, descrito como bit-identico al original).

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona innovaciones tecnicas como decodificacion especulativa nativa mediante un modulo MTP (Multi-Token Prediction, archivo de 0,38 GB) y un sidecar PLE (lookup table) que no consume VRAM y reside en RAM o SSD. El autor declara que los packs se construyen directamente desde su flagship BF16 sin perdida, y que superan al Qwen4-35B-A3B original en 1,93 puntos porcentuales en un promedio de 3.196 benchmarks oficiales.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Razonamiento matematico (GSM8K) y cientifico (ARC-Challenge).
- Generacion de codigo (HumanEval+).
- Seguimiento de instrucciones (IFEval).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text, tower de vision incluido).
- Modo "uncensored": ausencia declarada de rechazos (0/12 en la prueba de refusal del autor).
- Decodificacion especulativa nativa mediante modulo MTP para acelerar la generacion.
- Capacidad de ejecucion en hardware de gama baja gracias a la cuantizacion Strata y al sidecar PLE fuera de VRAM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, permite estudiar el comportamiento del modelo sin capas de rechazo y comparar con la version original en tareas controladas de evaluacion de sesgos y robustez.
- Despliegue en equipos de consumo: el pack Compact (11,49 GB) permite ejecutar un modelo MoE de 35B en GPUs de 8-12 GB como RTX 3060 12G o RTX 4070, algo inviable con el BF16 original.
- Prototipado multimodal local: con el tower de vision incluido, se pueden construir demos de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados sin depender de APIs externas.
- Generacion de codigo en entornos aislados: los resultados declarados en HumanEval+ (90,24% pass@1 Plus) lo hacen util para asistentes de programacion en local, integrados en editores o pipelines de CI/CD donde no se permite enviar codigo a la nube.
- Razonamiento matematico y cientifico asistido: con GSM8K al 93,1% y ARC-Challenge al 96,33%, sirve para tutoria automatizada o resolucion de problemas en entornos educativos offline.
- Experimentacion con decodificacion especulativa: el modulo MTP permite medir el impacto del drafting nativo en latencia y throughput, util para quienes investigan tecnicas de aceleracion de inferencia.
- Fine-tuning y destilacion: al estar en Apache 2.0 y disponible en safetensors, puede servir como base para ajustes posteriores en dominios especializados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (N=541) | Prompt-Level Strict Accuracy | 83,73 |
| GSM8K (N=1.319) | Exact Match (Strict) | 93,1 |
| ARC-Challenge (N=1.172) | Accuracy | 96,33 |
| EvalPlus HumanEval+ (N=164) | Pass@1 (Plus) | 90,24 |
| EvalPlus HumanEval+ (N=164) | Pass@1 (Base) | 95,73 |
| GPQA-Diamond (segun model card) | Accuracy | 76,26 |
| Promedio 3.196 benchmarks (segun model card) | Media | 90,85% (+1,93 pp vs. Qwen4-35B-A3B) |

No se dispone de comparaciones independientes con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada segun pack:
  - Compact: 11,49 GB de descarga; encaja completo en GPUs de 12 GB y funciona en GPUs de 6-8 GB.
  - Balanced: 22,64 GB; recomendado para RTX 3090, 4090, 5070 Ti o Mac de 32 GB.
  - Ultra: 28,08 GB; para RTX 5090, equipos de 48-64 GB o Mac Studio.
- Sidecar PLE (fuera de VRAM, en RAM o SSD): Q4.gguf de 11,52 GB (para 16-32 GB de RAM) o Q8_0.gguf de 21,76 GB (para 48-64 GB de RAM).
- Archivos complementarios: MTP.strata (0,38 GB), Vision.strata (0,89 GB), Loop.safetensors (0,15 GB) y tokenizer.
- GPU recomendadas: RTX 3060 12G, RTX 4070, RTX 3090, RTX 4090, RTX 5070 Ti, RTX 5090; en Mac, equipos de 16 GB en adelante.
- Opciones de despliegue: Strata Engine v0.2.26 o superior (motor nativo); para llama.cpp, LM Studio, Ollama o vision CUDA completa, el autor remite a la suite GGUF complementaria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata | 35B nominales / 3B activos (20,48B en safetensors) | no disponible | Apache 2.0 | Hugging Face (este repo) | Cuantizado Strata v1.2, uncensored, multimodal |
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen) | Version original con rechazos, sin cuantizar en este formato |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (BF16) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (master-is-six) | Flagship sin perdida del que deriva esta cuantizacion |
| strata-engine/Qwen4-35B-A3B-Strata | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face | Version Strata "stock", sin fine-tuning uncensored |

Los datos de rendimiento comparativo entre estos modelos solo estan disponibles como afirmacion del autor (+1,93 pp frente al Qwen4-35B-A3B original); no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Modelo "uncensored" y abliterated: elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso sin filtros. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tomarse con cautela.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede incrementarlo, especialmente en el pack Compact.
- La discrepancia entre los 35B nominales y los 20,48B declarados en safetensors sugiere que el artefacto publicado es una representacion comprimida; conviene verificar la fidelidad real frente al BF16 antes de usarlo en produccion.
- El proceso de abliteration puede degradar capacidades de razonamiento o coherencia en tareas sensibles; no hay datos publicados al respecto.
- Dependencia de un motor especifico (Strata Engine) para el formato .strata; para otros runners hay que recurrir a la suite GGUF complementaria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni validacion externa.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros conlleva responsabilidad legal y reputacional que debe evaluarse.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Flagship BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Suite GGUF complementaria: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Strata Engine: https://github.com/Niko1221/Strata
- Repositorio de codigo y evaluacion: https://github.com/h1neolzr7f/Qwen4-35B-A3B-PostTrain-Suite
- Perfil GitHub del autor: https://github.com/h1neolzr7f
- Galeria web en vivo: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Coleccion 35B-A3B MoE Flagship: https://huggingface.co/collections/master-is-six/35b-a3b-moe-flagship-series-qwen4-35b-a3b-6b15a8d88661322c185ab9df
- Coleccion 35B Big Cup Specialists: https://huggingface.co/collections/master-is-six/qwen4-35b-a3b-uncensored-suite-bf16-day-0-gguf-6b136ce5ed01aac5897ff9f2
