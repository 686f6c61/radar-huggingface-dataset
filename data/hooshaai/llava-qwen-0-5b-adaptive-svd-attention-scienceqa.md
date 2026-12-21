# Hooshaai/llava-qwen-0.5b-adaptive-svd-attention-scienceqa

## Resumen

`llava-qwen-0.5b-adaptive-svd-attention-scienceqa` es un modelo de vision-lenguaje (VLM) publicado por Hooshaai que parte de `llava-hf/llava-interleave-qwen-0.5b-hf` y aplica una cirugia de atencion sobre su decodificador. En concreto, 18 de las 24 capas de atencion del decodificador Qwen2 se sustituyen por el operador `adaptive_svd_attention` (atencion multi-cabeza con SVD adaptativa y proyecciones factorizadas residuales), manteniendo 6 capas cuadraticas de anclaje en los indices `[3, 7, 11, 15, 19, 23]` bajo un patron `hybrid_3_1`. El encoder de vision SigLIP y el proyector multimodal permanecen congelados.

El modelo se destila sobre la subconjunto con imagen de `derek-thomas/ScienceQA` y se publica como experimento de investigacion dentro del proyecto NeuralOps ("attention surgery zoo"), cuyo objetivo es medir como mecanismos subcuadraticos enrutan informacion visual a texto en un VLM pequeno. El repositorio no contiene pesos completos, sino un checkpoint de atencion y layernorm (`attention_weights.safetensors`, 398,69 MB en FP16) que se carga sobre el modelo base congelado.

Su relevancia es acotada: es una pieza de investigacion reproducible (licencia MIT, artefactos pequenos, telemetria de entrenamiento publicada) mas que un modelo listo para produccion. Con 0,5B de parametros, 40,00 % de exactitud en ScienceQA (frente al 63,75 % del modelo profesor) y soporte exclusivo de ingles, sirve para estudiar la degradacion y recuperacion de capacidades multimodales tras sustituir atencion cuadratica por atencion factorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: encoder de vision SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atencion hibrida (`18` capas `adaptive_svd_attention` + `6` capas cuadraticas de anclaje) |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el checkpoint de atencion publicado pesa 398,69 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo pesos de atencion y layernorm del decodificador; requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`) |

## Arquitectura y entrenamiento

El modelo hereda la topologia de `LlavaForConditionalGeneration`: los parches visuales extraidos por el encoder SigLIP se intercalan con tokens de texto dentro de las capas del decodificador. La geometria del decodificador es de 24 capas, `D=1024`, `H=16` cabezas y `d_h=64`. La modificacion consiste en reemplazar la atencion estandar por `AdaptiveSVDAttention` en 18 de las 24 capas, dejando intactas las capas 3, 7, 11, 15, 19 y 23 como anclas cuadraticas (patron `hybrid_3_1`). El encoder de vision y el proyector multimodal se congelan deliberadamente para aislar el efecto de la cirugia de atencion en el enrutamiento multimodal.

El entrenamiento se realiza por destilacion de conocimiento sobre preguntas con imagen de `derek-thomas/ScienceQA`, en dos etapas: 85 pasos en la etapa 1 y 144 pasos en la etapa 2 (229 pasos totales), con una duracion de 120,6 s y un pico de VRAM de 18.025 MB en una NVIDIA RTX 3090 de 24 GB. No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El resultado es una recuperacion parcial frente al estado previo a la destilacion: la exactitud pasa de 31,25 % a 40,00 % y la perplejidad de respuesta de 10,22 a 3,05, aunque sigue lejos del profesor (63,75 % y 2,45).

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a pregunta-respuesta visual.
- Razonamiento multimodal basico sobre imagenes de contenido cientifico y educativo (ScienceQA).
- Respuesta conversacional de un solo turno en ingles; no se documenta soporte multi-turno.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documentan modos especiales como thinking mode, audio o video.

## Casos de uso

- Investigacion sobre atencion subcuadratica en VLMs: el modelo permite comparar directamente el rendimiento de `adaptive_svd_attention` frente a atencion cuadratica en un mismo backbone, gracias a las 6 capas de anclaje y al checkpoint aislado de atencion.
- Reproduccion de experimentos de cirugia de atencion: los artefactos publicados (pesos de atencion, configuraciones de processor y tokenizer, `training_metrics.json`) permiten replicar la carga sobre el modelo base y verificar las metricas declaradas.
- Educacion y tutoria sobre preguntas cientificas con imagen: puede responder preguntas de opcion multiple sobre diagramas y figuras de ScienceQA, aunque con una exactitud del 40,00 % que exige revision humana.
- Prototipado rapido de pipelines VLM en hardware de consumo: al cargar sobre un backbone de 0,5B en FP16, cabe en GPUs de gama media y sirve para validar integraciones antes de escalar a modelos mayores.
- Evaluacion comparativa de operadores de atencion: util como linea base en estudios de eficiencia memoria/calculo frente a atencion cuadratica en tareas visual-question-answering.
- Docencia sobre destilacion de conocimiento multimodal: el par de metricas pre-KD y post-KD documenta de forma cuantitativa el efecto de la destilacion sobre un operador sustituido.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (`llava-interleave-qwen-0.5b`) | Pre-KD zero-shot | Post-KD destilado | Delta |
|---|---:|---:|---:|---:|
| Exactitud visual en ScienceQA (%) | 63,75 | 31,25 | 40,00 | +8,75 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 10,22 | 3,05 | -7,17 |

El `model-index` declara `accuracy = 40` y `perplexity = 3.05` sobre el split de validacion de ScienceQA (subconjunto con imagen), ambos marcados como `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 18.025 MB en una RTX 3090 de 24 GB. El checkpoint de atencion pesa 398,69 MB en FP16 y se suma al backbone de 0,5B.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) validada por el autor para el proceso de destilacion; cualquier GPU con al menos 24 GB es adecuada para reproducir el entrenamiento.
- GPU de consumo: el backbone de 0,5B en FP16 sugiere que la inferencia cabe en GPUs de consumo con 8-12 GB, aunque no se publican mediciones especificas.
- Opciones de despliegue: carga mediante `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`) aplicando `apply_qwen_attention_surgery` del repositorio NeuralOps, o mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La telemetria publicada solo cubre el entrenamiento (120,6 s para 229 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA (exactitud visual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-adaptive-svd-attention-scienceqa` | ~0,5B | No disponible | 40,00 % (declarado, no verificado) | MIT | Hugging Face (checkpoint de atencion sobre modelo base) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % (declarado por el autor) | No disponible en la informacion | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros para establecer comparaciones adicionales con modelos de la misma categoria.

## Limitaciones y advertencias

- La exactitud visual (40,00 %) queda 23,75 puntos por debajo del modelo profesor (63,75 %); no es adecuado para uso en produccion sin validacion adicional.
- Las metricas declaradas estan marcadas como no verificadas (`verified: false`) en el `model-index`.
- El repositorio no contiene pesos completos: requiere descargar `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion con codigo externo del repositorio NeuralOps.
- Soporte exclusivo de ingles; no se documentan capacidades multilingues.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de entradas largas.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo pequeno destilado sobre un unico dataset, el riesgo de sobreajuste a ScienceQA y de respuestas incorrectas fuera de dominio es alto.
- La licencia MIT permite uso comercial, pero la ausencia de evaluaciones independientes desaconseja su despliegue en entornos de produccion.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-adaptive-svd-attention-scienceqa
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `AdaptiveSVDAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/adaptive_svd_attention.py
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
