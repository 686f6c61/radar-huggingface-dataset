# Hooshaai/llava-qwen-0.5b-wgqa-attention-scienceqa

## Resumen

llava-qwen-0.5b-wgqa-attention-scienceqa es un checkpoint experimental de vision-language publicado por Hooshaai dentro del proyecto NeuralOps. Se construye sobre el modelo base llava-hf/llava-interleave-qwen-0.5b-hf (torre de vision SigLIP congelada, proyector MLP de dos capas y un decodificador Qwen2 de 24 capas y 0,5B de parametros) y aplica una cirugia de atencion denominada WeightedGroupedQueryAttention (WGQA), que introduce pesos aprendibles por cabeza KV junto con LoRA y enmascaramiento causal.

El checkpoint no contiene los pesos completos del modelo, sino un delta quirurgico en FP16 de 92,72 MB que solo modifica las capas de autoatencion de 18 de las 24 capas del decodificador, dejando congelados la torre de vision, el proyector, los MLP y los embeddings. Sobre este delta se aplico destilacion de conocimiento en dos etapas usando ScienceQA (subconjunto STEM con imagenes, split de validacion) como referencia, con el objetivo de recuperar rendimiento tras la cirugia de atencion.

Es relevante ahora porque documenta de forma reproducible el coste y la recuperacion de una intervencion estructural agresiva sobre un VLM pequeno: el delta reduce el artefacto un 94,6% respecto al modelo base en FP16 y la destilacion eleva la exactitud de 30,63% a 43,75%, aunque sigue lejos del profesor (63,75%). Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (torre SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64) con atencion WGQA en 18/24 capas |
| Parametros totales | No disponible (modelo base de 0,5B; el checkpoint almacena solo el delta de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, delta FP16 de 92,72 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved: una torre de vision SigLIP de 27 capas congelada, un proyector multi-modal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La intervencion WGQA (WeightedGroupedQueryAttention, familia "modern") sustituye la atencion estandar en 18 de las 24 capas del decodificador (esquema hybrid_3_1), manteniendo 6 capas de atencion cuadratica ancla en los indices [3, 7, 11, 15, 19, 23]. WGQA anade pesos de importancia aprendibles por cada cabeza KV, combinados con adaptadores LoRA, cache KV y mascara causal. Los tensores guardados son las self_attn de esas 18 capas mas los layernorm del decodificador (318 tensores en total, segun el manifiesto surgical_manifest.json con schema neuralops.surgery/v2).

El entrenamiento consistio en destilacion de conocimiento en dos etapas (139 y 172 pasos, 311 en total) sobre ScienceQA, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 15.339 MB de VRAM y una duracion total de 120,5 segundos. El profesor de referencia alcanza 63,75% de exactitud; antes de la destilacion el modelo quirurgico obtenia 30,63% y una perplejidad de 252.731,75, y tras la destilacion llega a 43,75% de exactitud y 3,09 de perplejidad. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline image-text-to-text) y respuesta conversacional.
- Razonamiento visual sobre preguntas de ciencia y STEM con imagen adjunta (ScienceQA).
- Formato de chat mediante chat_template.json incluido en el repositorio.
- Soporte de imagenes a traves del preprocesador SigLIP incluido (preprocessor_config.json).
- Capacidad multilingue limitada al ingles.
- No se documentan tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso.

## Casos de uso

- Investigacion sobre cirugia de atencion: el checkpoint permite reproducir el efecto de sustituir atencion cuadratica por WGQA en un VLM de 0,5B y medir la recuperacion via destilacion, comparando exactitud y perplejidad antes y despues.
- Experimentos de compresion de artefactos: el delta de 92,72 MB (frente a 1,66 GB del base en FP16) sirve como caso de estudio de empaquetado modular de pesos quirurgicos con manifiesto verificable.
- Evaluacion academica de VQA cientifico: util para probar tecnicas de destilacion en el subconjunto STEM con imagenes de ScienceQA y comparar contra el profesor de 63,75%.
- Prototipado de asistentes educativos de ciencias en ingles: el modelo puede responder preguntas de opcion multiple con imagen, aunque con exactitud moderada (43,75%), adecuado solo para demos controladas.
- Docencia y formacion en arquitecturas VLM: el repositorio incluye manifiesto, configuracion, metricas y tokenizador, lo que facilita explicar la anatomia de un LLaVA-Qwen y el efecto de modificar solo las capas de atencion.
- Pruebas de pipelines de carga modular: mediante la API load_surgeried_model de NeuralOps se puede integrar el delta sobre el modelo base para validar flujos de carga de checkpoints parciales en entornos de investigacion.

## Benchmarks y rendimiento

| Metrica | Profesor (base) | Pre-destilacion (zero-shot) | Post-destilacion (final) | Delta |
|---|---:|---:|---:|---:|
| Exactitud ScienceQA (%) | 63,75 | 30,63 | 43,75 | +13,12 |
| Perplejidad ScienceQA | 2,45 | 252.731,75 | 3,09 | -252.728,66 |

Dataset: ScienceQA (subconjunto STEM con imagenes, split de validacion, derek-thomas/ScienceQA). Resultados declarados por el autor y no verificados (verified: false en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso un pico de 15.339 MB en una RTX 3090 de 24 GB, por lo que la inferencia del modelo base de 0,5B en FP16 deberia caber holgadamente en GPUs consumer de 8-12 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB o superior) para el modelo base; la RTX 3090 es la referencia usada en el entrenamiento.
- Cabe en GPU consumer: si, al tratarse de un VLM de 0,5B parametros.
- Opciones de despliegue: la model card solo documenta la API load_surgeried_model de neuralops.hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el checkpoint es un delta que requiere cargar el modelo base llava-hf/llava-interleave-qwen-0.5b-hf.
- Latencia y throughput: no disponibles; el entrenamiento completo (311 pasos) tardo 120,5 s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-wgqa-attention-scienceqa | 0,5B (delta de atencion) | No disponible | 43,75% exactitud | MIT | Hugging Face (64 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base/profesor) | 0,5B | No disponible | 63,75% exactitud | No disponible en la informacion | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint es un delta quirurgico, no un modelo autonomo: requiere el modelo base llava-hf/llava-interleave-qwen-0.5b-hf y la libreria neuralops para cargarse.
- La exactitud final (43,75%) queda 20 puntos por debajo del profesor (63,75%), por lo que el rendimiento tras la cirugia no es equivalente al original.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (verified: false).
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No hay datos publicados sobre sesgos, tasas de alucinacion, longitud de contexto efectiva ni comportamiento fuera de ScienceQA.
- El modelo se entreno con solo 311 pasos de destilacion sobre un unico dataset, lo que limita su generalizacion a otras tareas visuales.
- Aunque la licencia es MIT, el uso en produccion no esta respaldado por evaluaciones independientes; conviene tratarlo como artefacto de investigacion.
- La libreria neuralops y la API load_surgeried_model son especificas del proyecto; no hay soporte documentado en ecosistemas estandar como transformers, vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-wgqa-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion WGQA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/wgqa_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
