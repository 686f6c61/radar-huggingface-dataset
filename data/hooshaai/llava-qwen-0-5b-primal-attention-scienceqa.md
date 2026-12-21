# Hooshaai/llava-qwen-0.5b-primal-attention-scienceqa

## Resumen

`llava-qwen-0.5b-primal-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por Hooshaai dentro del proyecto NeuralOps. Deriva de `llava-hf/llava-interleave-qwen-0.5b-hf` y sustituye las capas de atencion cuadratica de 18 de las 24 capas del decodificador Qwen2 por el operador `PrimalAttention`, una atencion lineal basada en SVD asimetrico de kernel en representacion primal. El resultado es un artefacto quirurgico de 259,12 MB (frente a 1,66 GB del modelo base en FP16), un 84,8 % mas pequeno.

El modelo esta especializado en razonamiento visual sobre ScienceQA y se evalua en el subconjunto de validacion con imagenes. Segun el autor, alcanza un 64,38 % de accuracy y una perplejidad de 2,30 tras destilacion de conocimiento, frente al 63,75 % del profesor base. Su relevancia practica es doble: por un lado demuestra que es posible reemplazar atencion cuadratica por atencion lineal en un VLM de 0,5B sin degradar el rendimiento; por otro, el formato de checkpoint quirurgico permite distribuir solo los pesos modificados en lugar del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal PrimalAttention en 18/24 capas |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B y el artefacto serializado contiene 498 tensores (259,12 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`); requiere el modelo base para reconstruir el checkpoint completo |

## Arquitectura y entrenamiento

La arquitectura sigue el patron LLaVA interleaved: un codificador visual SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. La intervencion quirurgica reemplaza la atencion cuadratica en 18 de las 24 capas por `PrimalAttention`, un operador de familia lineal que aproxima la atencion mediante SVD asimetrico de kernel en representacion primal. Se conservan como anclas cuadraticas las capas 3, 7, 11, 15, 19 y 23 (patron `hybrid_3_1`), junto con los MLP, embeddings, layernorms entrenadas, el proyector multimodal y la torre de vision, que permanecen congelados.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM ocupada por el profesor. Se ejecutaron 294 pasos de optimizacion en dos etapas (130 en la primera, 164 en la segunda) durante 120,4 segundos, con un pico de VRAM de 15.796 MB. El dataset de evaluacion y ajuste es `derek-thomas/ScienceQA`, en su subconjunto de validacion con imagenes. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de razonamiento visual.
- Respuesta a preguntas de ciencia y STEM sobre imagenes, con razonamiento de un solo turno o conversacional.
- Clasificacion y seleccion de respuestas en formato ScienceQA.
- Soporte de plantilla de chat (`chat_template.json`) para interacciones conversacionales.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Evaluacion de tecnicas de atencion lineal en VLMs: el checkpoint sirve como referencia reproducible para comparar `PrimalAttention` frente a atencion cuadratica en un modelo de 0,5B, con metricas de accuracy y perplejidad ya publicadas.
- Investigacion en compresion de modelos multimodales: el artefacto de 259 MB frente a 1,66 GB del base permite estudiar el impacto de reemplazar capas de atencion sin redistribuir el modelo completo.
- Prototipado de asistentes educativos de ciencias: el modelo responde preguntas STEM con imagen en ingles, adecuado para demos de bajo coste en entornos con GPU consumer.
- Benchmarking de destilacion offline: el flujo de cache de representaciones de NeuralOps con 0 MB de VRAM del profesor puede replicarse para otros dominios y compararse con estos resultados.
- Despliegue en entornos con restricciones de memoria: al requerir solo 259 MB de pesos quirurgicos mas el base, encaja en GPUs de 24 GB o menos para experimentacion.
- Generacion de respuestas visuales en pipelines de investigacion: integrable via la API `neuralops.hub.load_surgeried_model` para tareas de VQA en ingles sobre imagenes cientificas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 32,50 | 64,38 | +31,88 |
| Perplexity | 2,45 | 5,12 | 2,30 | -2,82 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 0,5B y el artefacto quirurgico pesa 259,12 MB en FP16, por lo que la inferencia completa cabe holgadamente en GPUs consumer.
- GPU recomendadas: el autor entreno en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 15.796 MB, pero la inferencia del modelo final deberia caber en GPUs de gama media como RTX 3060 o superiores.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para el modelo completo en FP16.
- Opciones de despliegue: la libreria `neuralops` con `load_surgeried_model`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta un tiempo de entrenamiento de 120,4 segundos para 294 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-primal-attention-scienceqa` | ~0,5B (base) | No disponible | 64,38 % accuracy en ScienceQA val (autor) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy en ScienceQA val (autor) | No disponible | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de alternativas de la misma categoria.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El modelo solo soporta ingles; no hay evaluacion multilingue.
- Especializado en ScienceQA; el rendimiento fuera de ese dominio no esta documentado.
- El checkpoint contiene solo los pesos quirurgicos (`attention_weights.safetensors`); es necesario cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo.
- La atencion lineal en 18/24 capas puede introducir diferencias de comportamiento frente al modelo base en tareas fuera de ScienceQA; no se reportan evaluaciones adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia MIT, permisiva para uso comercial, pero la licencia del modelo base debe verificarse por separado.
- La libreria `neuralops` no es un estandar de despliegue ampliamente adoptado; la integracion en produccion requerira validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-primal-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de PrimalAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/primal_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
