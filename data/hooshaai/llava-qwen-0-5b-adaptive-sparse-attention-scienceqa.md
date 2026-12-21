# Hooshaai/llava-qwen-0.5b-adaptive-sparse-attention-scienceqa

## Resumen

`llava-qwen-0.5b-adaptive-sparse-attention-scienceqa` es un modelo de vision-lenguaje (VLM) de 0,5 mil millones de parametros derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por Hooshaai dentro del proyecto NeuralOps (attention surgery zoo). El modelo sustituye 18 de las 24 capas de atencion del decodificador Qwen2 por un operador de atencion dispersa adaptativa (`adaptive_sparse_attention`) y lo destila sobre las preguntas con imagen del dataset ScienceQA.

La propuesta es experimental: no busca ser un VLM de proposito general, sino aislar como se comporta un mecanismo subcuadratico de atencion en el enrutamiento multimodal denso vision-texto cuando el codificador visual SigLIP y el proyector MLP permanecen completamente congelados. Tras la destilacion, el modelo alcanza un 53,75 % de exactitud en el subconjunto visual de ScienceQA, frente al 63,75 % del profesor original, lo que cuantifica el coste de la cirugia de atencion.

Es relevante para investigadores interesados en atencion dispersa, eficiencia computacional en VLMs y tecnicas de "attention surgery" aplicadas a modelos multimodales pequenos, no tanto para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: codificador visual SigLIP congelado + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atencion dispersa adaptativa en 18/24 capas |
| Parametros totales | 0,5 mil millones (modelo base llava-interleave-qwen-0.5b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos de atencion en FP16) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 570,67 MB) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, cuya geometria de decodificador es de 24 capas, dimension oculta D=1024, 16 cabezas de atencion y dimension por cabeza de 64. Sobre esa base se aplica una cirugia de atencion en patron `hybrid_3_1`: 18 capas se sustituyen por el operador `AdaptiveSparseAttention` (atencion dispersa adaptativa con top-k dinamico y umbral, adaptadores LoRA, embeddings rotatorios RoPE y mascaras causales/bidireccionales) y se conservan 6 capas de atencion cuadratica como anclas en los indices [3, 7, 11, 15, 19, 23]. El codificador visual SigLIP y el proyector multimodal se mantienen congelados para aislar el efecto del mecanismo disperso en el cruce vision-texto.

El entrenamiento es una destilacion de conocimiento en dos etapas (46 pasos en la etapa 1 y 87 en la etapa 2, 133 pasos totales) sobre preguntas con imagen del dataset `derek-thomas/ScienceQA`. La destilacion se ejecuto en 120,3 segundos con un pico de VRAM de 19 440 MB en una NVIDIA RTX 3090 de 24 GB. Los pesos empaquetados (`attention_weights.safetensors`) contienen unicamente los parametros transplantados de atencion y layernorm del decodificador, y se cargan sobre la base congelada.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales de tipo cientifico.
- Razonamiento multimodal basico sobre preguntas de ScienceQA (imagen + enunciado + opciones).
- Capacidad conversacional segun el pipeline declarado, heredada del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- No se documenta modo de razonamiento explicito, vision avanzada, audio ni otras modalidades.

## Casos de uso

- Investigacion sobre atencion dispersa en VLMs: el modelo sirve como banco de pruebas controlado para medir como un operador subcuadratico afecta al enrutamiento vision-texto con el codificador visual congelado.
- Evaluacion de tecnicas de attention surgery: permite reproducir el patron `hybrid_3_1` y comparar el impacto de distintas proporciones de capas dispersas frente a capas cuadraticas ancla.
- Destilacion de conocimiento multimodal: el pipeline de dos etapas y los artefactos de pesos son reutilizables como referencia para destilar VLMs pequenos sobre datasets de preguntas visuales.
- Prototipado de asistentes educativos de ciencias: con un 53,75 % de exactitud en ScienceQA, puede usarse en demos internas de respuesta a preguntas cientificas con imagen, no en entornos de evaluacion real.
- Experimentos de eficiencia en hardware consumer: al cargar sobre una base de 0,5 B y entrenar en una RTX 3090, es adecuado para laboratorios con GPU de gama alta consumer.
- Analisis de degradacion por sustitucion de atencion: la diferencia de 10 puntos porcentuales frente al profesor (63,75 % vs 53,75 %) lo convierte en una referencia util para estudiar el coste de la dispersion adaptativa.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el subconjunto visual de `derek-thomas/ScienceQA` (split validation). La columna "Teacher" corresponde al modelo base `llava-interleave-qwen-0.5b` sin cirugia.

| Metrica | Teacher baseline | Zero-shot pre-KD | Post-KD (modelo publicado) | Delta (post-KD vs zero-shot) |
|---|---:|---:|---:|---:|
| Exactitud visual ScienceQA (%) | 63,75 | 41,25 | 53,75 | +12,50 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,10 | 2,85 | -0,25 |

Telemetria de entrenamiento declarada: 133 pasos de optimizacion (46 en etapa 1, 87 en etapa 2), 120,3 segundos de duracion y pico de 19 440 MB de VRAM en NVIDIA RTX 3090 de 24 GB. Los resultados no estan verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumio 19 440 MB en FP16 sobre una RTX 3090 de 24 GB; la inferencia en FP16 de un VLM de 0,5 B con codificador SigLIP deberia caber holgadamente en 8-12 GB, aunque no se publican cifras exactas de inferencia.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) es la GPU de referencia usada por el autor; cualquier GPU con 16 GB o mas en FP16 es adecuada.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4080/4090 y GPUs de 12-16 GB; no se confirma en GPUs de 8 GB.
- Opciones de despliegue: la carga se documenta mediante la API `neuralops.hub.load_surgeried_model` y mediante `transformers` (`LlavaForConditionalGeneration`) con carga manual de `attention_weights.safetensors` y aplicacion de `apply_qwen_attention_surgery`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA visual (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-adaptive-sparse-attention-scienceqa | 0,5 B | no disponible | 53,75 | MIT | Hugging Face (59 descargas) |
| llava-interleave-qwen-0.5b-hf (profesor) | 0,5 B | no disponible | 63,75 | no disponible | Hugging Face |
| Otros VLMs de ~0,5 B | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo con datos es el modelo base del que deriva, que supera al modelo publicado en 10 puntos porcentuales de exactitud visual y obtiene mejor perplejidad (2,45 frente a 2,85). No se dispone de datos de benchmarks de otros VLMs de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Exactitud limitada: 53,75 % en ScienceQA visual, 10 puntos por debajo del profesor; no es apto para tareas de evaluacion o produccion sin validacion adicional.
- Entrenado y evaluado unicamente en ingles y sobre ScienceQA; el dominio y el idioma estan muy restringidos.
- Riesgo de alucinacion propio de un VLM pequeno de 0,5 B, agravado por la sustitucion de atencion.
- Los pesos publicados son solo de atencion y layernorm del decodificador; requieren cargar la base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar la cirugia de atencion, lo que anade dependencia del codigo de NeuralOps.
- La libreria declarada es `neuralops`, no estandar de `transformers`; la integracion en pipelines convencionales requiere pasos manuales.
- Resultados de benchmarks no verificados por terceros (`verified: false` en el model-index).
- Licencia MIT en el repositorio, pero el modelo base puede tener condiciones propias no detalladas en la informacion disponible; revisar antes de uso comercial.
- Longitud de contexto y tipos de cuantizacion no documentados; no se garantiza compatibilidad con herramientas de cuantizacion habituales (GGUF, AWQ, GPTQ).
- El repositorio tiene 59 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-adaptive-sparse-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de AdaptiveSparseAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/adaptive_sparse_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
