# Hooshaai/llava-qwen-0.5b-gdn2-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-gdn2-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante tecnicas de cirugia de atencion y destilacion de conocimiento del ecosistema NeuralOps. El modelo sustituye el mecanismo de atencion cuadratica en 18 de las 24 capas del decodificador Qwen2 por un operador recurrente lineal con compuertas denominado GDN2Attention (Gated DeltaNet 2, con borrado y escritura desacoplados), manteniendo seis capas de atencion cuadratica como anclas en los indices `[3, 7, 11, 15, 19, 23]`.

El modelo esta especializado en razonamiento visual sobre preguntas de ciencia (ScienceQA, subconjunto con imagenes) y se distribuye como un delta quirurgico de pesos FP16 de 182 MB, un 89,3 % mas pequeno que el modelo base completo (1,66 GB). Su relevancia radica en que demuestra un flujo de compresion y adaptacion de arquitecturas VLM pequenas (0,5B de parametros) ejecutable en una unica GPU de consumo (RTX 3090, 24 GB), con telemetria reproducible y un manifiesto quirurgico auditable.

La evaluacion declarada por el autor sobre la particion de validacion de ScienceQA arroja una precision del 31,25 % y una perplejidad de 3,69, frente al 63,75 % y 2,45 del modelo maestro de referencia. El checkpoint esta pensado como artefacto de investigacion sobre eficiencia de atencion en VLMs, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con cirugia de atencion hibrida `hybrid_3_1` (18/24 capas GDN2Attention, 6 anclas cuadraticas) |
| Parametros totales | No disponible (el modelo base es de 0,5B; el artefacto distribuido contiene solo los pesos delta modificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 182,00 MB), mas `surgical_manifest.json`, `config.json` y tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina una torre de vision SigLIP congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas de atencion y `head_dim` de 64. La intervencion quirurgica reemplaza la atencion cuadratica en 18 de las 24 capas por `GDN2Attention`, un operador de recurrencia lineal con compuertas cuya formulacion es `S_t = S_{t-1} * alpha_t * (I - beta_erase_t * k_t k_t^T) + beta_write_t * k_t v_t^T`, es decir, un DeltaNet con compuertas y con las tasas de borrado y escritura desacopladas. Las seis capas restantes (`[3, 7, 11, 15, 19, 23]`) conservan atencion cuadratica como anclas, siguiendo un patron hibrido `hybrid_3_1`. Permanecen congelados la torre de vision, el proyector multimodal, los MLP del decodificador y los embeddings; solo se modifican y guardan las subcapas `self_attn` de las 18 capas intervenidas y los layernorms del decodificador.

El entrenamiento se realizo mediante destilacion de conocimiento con la arquitectura de cacheado offline de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. La telemetria declarada indica 93 pasos de optimizacion (31 en etapa 1 y 62 en etapa 2), 120,3 segundos de entrenamiento total y un pico de VRAM de 17.349 MB en una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM ocupada por el maestro en GPU. No se especifican el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) en formato conversacional de un solo turno o multiturno.
- Razonamiento visual sobre preguntas de ciencia con imagen: el caso de evaluacion es ScienceQA (subconjunto STEM con imagenes, particion de validacion).
- Respuesta a preguntas de opcion multiple y generacion de explicaciones breves en ingles.
- Soporte de plantilla de chat (`chat_template.json`) para formateo de conversaciones.
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre eficiencia de atencion en VLMs: el checkpoint permite reproducir y comparar el impacto de sustituir atencion cuadratica por operadores recurrentes lineales con compuertas en un VLM de 0,5B, usando el manifiesto quirurgico `surgical_manifest.json` para auditar exactamente que capas se modificaron.
- Evaluacion de tecnicas de destilacion con cacheado offline: el flujo de NeuralOps permite entrenar adaptaciones sobre una RTX 3090 sin mantener el maestro en VRAM, lo que sirve como referencia metodologica para laboratorios con presupuesto de GPU limitado.
- Prototipado de asistentes educativos de ciencias: el modelo puede responder preguntas STEM con imagen en ingles; su precision del 31,25 % lo hace adecuado solo para demos academicas y validacion de concepto, no para tutoria real.
- Banco de pruebas de cuantizacion y despliegue: al ser un delta de 182 MB sobre un modelo base de 0,5B, resulta util para medir costes de carga, fusion de pesos delta y latencia en entornos de inferencia ligeros.
- Analisis de degradacion por cirugia de atencion: la comparativa maestro (63,75 %) frente a estudiante (31,25 %) permite estudiar la perdida de precision asociada a la sustitucion de 18 de 24 capas de atencion, con perplejidad como metrica complementaria.
- Educacion y divulgacion tecnica: el repositorio incluye telemetria completa (pasos, tiempo, VRAM pico, huella en disco) que sirve como ejemplo reproducible de documentacion de experimentos de compresion de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre ScienceQA (subconjunto STEM con imagenes, particion de validacion):

| Metrica | Maestro (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 31,87 | 31,25 | -0,62 |
| Perplejidad (PPL) | 2,45 | 1.711.610,08 | 3,69 | -1.711.606,39 |

Notas: las metricas del `model-index` no estan verificadas (`verified: false`). La perplejidad pre-KD de 1.711.610,08 es un valor anomalo que refleja la inestabilidad del modelo tras la cirugia antes de la destilacion; la destilacion la reduce a 3,69. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,5B en FP16 ocupa aproximadamente 1,66 GB de pesos, y el delta quirurgico anade 182 MB. El entrenamiento de destilacion registro un pico de 17.349 MB en una RTX 3090 de 24 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en FP16 del modelo base fusionado con el delta; una RTX 3090 (24 GB) es suficiente para el flujo completo de destilacion documentado.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o superiores (RTX 3060, RTX 4060, RTX 4090), aunque no se publican mediciones especificas por GPU.
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model` de la libreria `neuralops`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-gdn2-attention-scienceqa` | 0,5B (delta de 182 MB) | No disponible | 31,25 % accuracy, PPL 3,69 | MIT | Hugging Face (49 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (maestro) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la informacion | Hugging Face |
| Otros modelos de la misma categoria (LLaVA 0.5B con atencion estandar) | 0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y al checkpoint derivado, ya que la informacion proporcionada no incluye resultados de terceros sobre ScienceQA para modelos comparables de 0,5B.

## Limitaciones y advertencias

- Precision muy inferior al maestro: 31,25 % frente a 63,75 % en ScienceQA, una perdida de 32,5 puntos porcentuales que invalida su uso en aplicaciones reales de razonamiento visual.
- El modelo solo esta especializado en ScienceQA en ingles; no hay evidencia de generalizacion a otras tareas visuales o idiomas.
- Riesgo elevado de alucinacion y respuestas incorrectas en preguntas STEM fuera de la distribucion de entrenamiento.
- La perplejidad pre-KD de 1.711.610,08 indica que la cirugia de atencion desestabiliza gravemente el modelo sin destilacion posterior; cualquier modificacion adicional de pesos requiere re-destilacion.
- Licencia MIT: permite uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- El artefacto distribuido contiene solo los pesos delta, no el modelo completo; es necesario cargar el modelo base y aplicar el delta mediante la libreria `neuralops`, lo que anade dependencia de una libreria poco extendida.
- Las metricas declaradas no estan verificadas (`verified: false`) y no se han publicado resultados de benchmarks independientes.
- No se documentan la longitud de contexto, los tipos de cuantizacion ni el soporte de tool calling, lo que limita su evaluacion para pipelines de produccion.
- El numero de descargas (49) y de likes (0) sugiere un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-gdn2-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de GDN2Attention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/flagship_fla.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
