# Hooshaai/llava-qwen-0.5b-adasplash-attention-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-adasplash-attention-scienceqa` es un modelo de vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, que combina un codificador visual SigLIP con un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16). El autor, Hooshaai, aplica una "cirugia de atencion" sobre el decodificador: sustituye 18 de las 24 bloques de atencion por el mecanismo subcuadratico `adasplash_attention` (AdaSplashAttention, con α-entmax y radio local splash) y mantiene 6 capas de anclaje cuadraticas en los indices [3, 7, 11, 15, 19, 23] bajo el patron `hybrid_3_1`.

El modelo se destila sobre preguntas con imagen del dataset `derek-thomas/ScienceQA`, con el objetivo de medir como un mecanismo de atencion subcuadratico enruta informacion visual-a-texto cuando el vision tower y el proyector permanecen congelados. Es relevante porque documenta de forma reproducible el coste de rendimiento de sustituir atencion cuadratica por alternativas eficientes en un VLM pequeno, y publica solo los pesos de atencion y layernorm (682,17 MB en FP16) que se cargan sobre el modelo base.

El repositorio ocupa 1,4 GB, la licencia es MIT y el pipeline declarado es `image-text-to-text`. El modelo esta orientado a investigacion de mecanismos de atencion y a tareas de razonamiento visual sobre ScienceQA, no a despliegue generalista en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP (vision tower congelado) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, D=1024, H=16, d_h=64 |
| Parametros totales | no disponible (repo de 1,4 GB; pesos de atencion publicados: 682,17 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + configs de processor y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024 y 16 cabezas de atencion (d_h=64, todas potencias de dos). Los tokens de parche visual se intercalan con los tokens de texto dentro de `language_model.model.layers`, de modo que el decodificador procesa rutas cross-modales densas.

La innovacion principal es la sustitucion de atencion: 18 de las 24 capas usan `adasplash_attention` (AdaSplashAttention, familia `fast_kernels` de NeuralOps), un mecanismo con α-entmax y radio local splash, mientras que las capas [3, 7, 11, 15, 19, 23] conservan atencion cuadratica como anclas bajo el patron `hybrid_3_1`. El vision tower y el proyector se mantienen congelados para aislar el efecto del mecanismo subcuadratico en el enrutamiento visual-a-texto. La destilacion se realizo en dos etapas (69 + 121 = 190 pasos de optimizacion) sobre preguntas con imagen de `derek-thomas/ScienceQA`, con un tiempo total de 120,7 s y un pico de VRAM de 20180 MB en una NVIDIA RTX 3090 de 24 GB. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales.
- Razonamiento visual sobre contenidos de ciencia (ScienceQA): preguntas de opcion multiple con soporte de imagen.
- Conversacion multimodal multi-turno (tag `conversational`).
- Capacidad de investigacion de mecanismos de atencion: permite comparar el rendimiento de `adasplash_attention` frente a atencion cuadratica en el mismo backbone.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se declaran modos de pensamiento, audio ni vision adicional mas alla del codificador SigLIP.

## Casos de uso

- Evaluacion de mecanismos de atencion subcuadratica: cargar el modelo con `apply_qwen_attention_surgery` y comparar su precision en ScienceQA (53,12 %) frente al teacher `llava-interleave-qwen-0.5b` (63,75 %) para cuantificar la perdida por la sustitucion de atencion.
- Investigacion reproducible de destilacion de VLMs: el repositorio publica `training_metrics.json` y los hiperparametros de las dos etapas (190 pasos), lo que permite replicar el proceso de destilacion sobre otros datasets de preguntas visuales.
- Prototipado de asistentes educativos de ciencias: el modelo responde preguntas de ScienceQA con imagen en ingles, adecuado para demos de bajo coste en una unica GPU consumer.
- Analisis de rutas cross-modales: al mantener congelados vision tower y proyector, el modelo sirve para estudiar como el decodificador enruta tokens visuales hacia texto bajo atencion dispersa.
- Benchmark interno de kernels: el tag `fast_kernels` y la implementacion `AdaSplashAttention` permiten medir latencia y throughput de kernels de atencion en un VLM de 0,5B de parametros.
- Docencia y formacion: el codigo de carga via `neuralops.hub.load_surgeried_model` y el ejemplo con `safetensors` facilitan explicar tecnicas de cirugia de pesos en modelos multimodales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Teacher (`llava-interleave-qwen-0.5b`) | Pre-KD zero-shot (`adasplash_attention`) | Post-KD (`adasplash_attention`) | Delta |
|---|---:|---:|---:|---:|
| ScienceQA Visual Accuracy (%) | 63,75 | 35,62 | 53,12 | +17,50 |
| Image-Conditioned Answer PPL | 2,45 | 3,87 | 2,62 | -1,26 |

Dataset: `derek-thomas/ScienceQA` (subconjunto con imagen), split `validation`. Telemetria de entrenamiento: 190 pasos (etapa 1: 69; etapa 2: 121), 120,7 s, pico de 20180 MB en RTX 3090 24 GB, marca temporal 2026-11-11T04:51:10.773312Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 20180 MB en una RTX 3090 de 24 GB. Para inferencia en FP16 de un backbone de 0,5B mas el vision tower SigLIP se espera un consumo inferior, pero el autor no publica la cifra.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) validada por el autor para el proceso de destilacion; cualquier GPU con al menos 24 GB es adecuada para reproducir el entrenamiento.
- Cabe en GPU consumer: si, segun la telemetria de entrenamiento en RTX 3090; no se confirma el consumo exacto en GPUs de 8-16 GB.
- Opciones de despliegue: carga via `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) con `apply_qwen_attention_surgery`, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA Visual Acc (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-adasplash-attention-scienceqa` | ~0,5B (decodificador Qwen2 de 24 capas) | no disponible | 53,12 (post-KD) | MIT | Hugging Face (63 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B | no disponible | 63,75 | no disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base teacher, que supera al modelo destilado en 10,63 puntos de precision en ScienceQA (63,75 % frente a 53,12 %) y obtiene mejor perplejidad (2,45 frente a 2,62). No se han publicado comparativas con otros VLMs de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Perdida de precision frente al teacher: 53,12 % frente a 63,75 % en ScienceQA, una caida de 10,63 puntos atribuible a la sustitucion de atencion y a la destilacion parcial.
- Solo ingles: el modelo declara unicamente el idioma `en`; no hay soporte multilingue verificado.
- Dominio restringido: el ajuste se realizo sobre ScienceQA, por lo que el rendimiento fuera de preguntas visuales de ciencia no esta evaluado.
- Pesos parciales: el repositorio publica solo `attention_weights.safetensors` (682,17 MB) y configs; es obligatorio cargar el backbone `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion antes de cargar los pesos.
- Dependencia de codigo externo: la carga requiere `neuralops` y el script `scripts.benchmarks.qwen_zoo_train_mix.apply_qwen_attention_surgery`, lo que anade una dependencia de mantenimiento fuera del ecosistema estandar de `transformers`.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 0,5B destilado sobre un dataset acotado, se espera una tendencia alta a respuestas incorrectas fuera de distribucion.
- Sesgos conocidos: no documentados por el autor.
- Uso comercial: la licencia MIT lo permite, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse antes de uso comercial.
- Benchmark no verificado: las metricas del model-index tienen `verified: false`; no han sido auditadas de forma independiente.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar conversaciones largas con garantias.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-adasplash-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion AdaSplashAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
