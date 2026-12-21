# Hooshaai/llava-qwen-0.5b-orion-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-orion-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor Hooshaai dentro del ecosistema NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una intervencion quirurgica sobre las capas de atencion del decodificador Qwen2 de 0,5B que acompana al tower de vision SigLIP congelado. En concreto, se sustituyen 18 de las 24 capas de atencion cuadratica por el operador `ORIONAttention` (familia SSM, "Optimized Rectified Input-aware Orthogonal Network"), manteniendo seis capas de atencion cuadratica como anclas en los indices [3, 7, 11, 15, 19, 23].

El modelo se presenta como una pieza de una "Attention Surgery Zoo": un banco de experimentos para estudiar destilacion de conocimiento y compresion de modelos multimodales. El artefacto publicado no contiene los pesos completos, sino unicamente los deltas quirurgicos de atencion en FP16 (`attention_weights.safetensors`, 53,12 MB) junto con el manifiesto de topologia. El modelo base original pesa 1,66 GB, por lo que el artefacto es aproximadamente 32 veces mas pequeno.

Su relevancia actual es mas metodologica que de rendimiento: demuestra un flujo de trabajo reproducible de cirugia de atencion y destilacion offline con cache de representaciones, ejecutado en una unica RTX 3090 de 24 GB y sin VRAM adicional para el profesor. El rendimiento medido en ScienceQA es bajo (26,88 % de accuracy frente al 63,75 % del profesor), lo que lo convierte en una referencia de investigacion mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA híbrido: tower de vision SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas de atencion sustituidas por ORIONAttention (familia SSM) |
| Parametros totales | No disponible de forma explicita; el modelo base es de 0,5B (etiqueta del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a licencia del repo NeuralOps) |
| Formato de pesos | `safetensors` (solo deltas de atencion, 336 tensores, 53,12 MB) + manifiesto `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-interleave-qwen-0.5b-hf`: un tower de vision SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y `head_dim` 64. Sobre esa base se aplica una "cirugia" de atencion: 18 de las 24 capas del decodificador pasan a usar `ORIONAttention`, un operador de la familia SSM implementado en `neuralops/layers/ssm/orion.py`. Las seis capas restantes ([3, 7, 11, 15, 19, 23]) conservan atencion cuadratica como anclas, configurando un patron `hybrid_3_1`. Los MLP del decodificador, los embeddings, el tower de vision y el proyector permanecen congelados y no se serializan en el artefacto publicado.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la "Offline Representation Caching Architecture" de NeuralOps, sobre el dataset `derek-thomas/ScienceQA` (subconjunto STEM con imagenes, split de validacion). Se ejecutaron 119 pasos de optimizacion (42 en Stage 1, 77 en Stage 2) en 120,8 segundos sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 14.782 MB y 0 MB de VRAM dedicada al profesor gracias al cacheo offline de representaciones. Los unicos componentes entrenados y guardados son las 18 capas de atencion modificadas y los layernorms del decodificador.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas visuales de tipo STEM.
- Razonamiento visual de un solo turno sobre figuras y diagramas cientificos, en el dominio de ScienceQA.
- Formato conversacional con plantilla de chat (`chat_template.json`) y tokenizer BPE de Qwen.
- Capacidad multilingue limitada: el modelo declara unicamente ingles (`en`).
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni generacion de codigo.
- No se documenta soporte de vision de alta resolucion ni de video; la configuracion de preprocesado (`preprocessor_config.json`) corresponde a imagenes.

## Casos de uso

- Investigacion en cirugia de atencion: el checkpoint sirve como referencia reproducible para comparar `ORIONAttention` frente a atencion cuadratica en un VLM de 0,5B, gracias al manifiesto `surgical_manifest.json` que documenta exactamente que capas se modificaron y cuales se congelaron.
- Destilacion con recursos limitados: el flujo de cache offline de representaciones permite reproducir el experimento completo en una unica RTX 3090 de 24 GB sin GPU dedicada al profesor, util para laboratorios con hardware modesto.
- Estudio de compresion de modelos multimodales: el artefacto de 53,12 MB frente a los 1,66 GB del base (reduccion del 96,9 %) permite analizar el impacto de eliminar pesos no criticos en tareas de VQA.
- Evaluacion de operadores SSM en vision-lenguaje: util para medir como afecta el patron hibrido `hybrid_3_1` a la perplexity y la accuracy en ScienceQA frente a un baseline cuadratico.
- Prototipado de pipelines de VQA cientifica en entornos de baja memoria: al cargar solo los deltas de atencion sobre el modelo base, se puede experimentar con preguntas visuales de ciencias en GPUs consumer.
- Banco de pruebas para ablaciones: las seis capas ancla en indices [3, 7, 11, 15, 19, 23] permiten disenar experimentos controlados variando el numero de capas sustituidas y comparar resultados contra el profesor (63,75 % de accuracy).

## Benchmarks y rendimiento

Resultados declarados por el autor en `model-index` (no verificados):

| Metrica | Profesor (baseline) | Pre-KD / Zero-Shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 26,88 | 26,88 | +0,00 |
| Perplexity en ScienceQA (Image-Bearing STEM Subset, validation) | 2,45 | 11,51 | 11,51 | +0,00 |

Telemetria de entrenamiento declarada: 119 pasos de optimizacion, 120,8 s de duracion, pico de 14.782 MB de VRAM en RTX 3090. El delta nulo tras la destilacion indica que la etapa de KD no mejoro las metricas respecto al estado previo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base `llava-interleave-qwen-0.5b-hf` ocupa 1,66 GB en FP16, por lo que la inferencia completa en FP16 cabe holgadamente en GPUs consumer con 8 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en FP16; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 14.782 MB.
- Cabe en GPU consumer: si, en GPUs tipo RTX 3060/4060 con 8 GB o superiores, siempre que se cargue el modelo base completo junto con los deltas quirurgicos.
- Opciones de despliegue: el checkpoint usa la libreria `neuralops` y la API `load_surgeried_model` del Hub de NeuralOps. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/llava-qwen-0.5b-orion-scienceqa | 0,5B (base) | No disponible | 26,88 % accuracy, PPL 11,51 | MIT | Hugging Face (53 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible | Hugging Face |
| Otros VLM de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa mas relevante es contra su propio modelo base, que actua como profesor en la destilacion y supera ampliamente al checkpoint quirurgico en accuracy (63,75 % frente a 26,88 %) y perplexity (2,45 frente a 11,51).

## Limitaciones y advertencias

- Rendimiento muy inferior al modelo base: la accuracy cae de 63,75 % a 26,88 % y la perplexity sube de 2,45 a 11,51, lo que limita su uso fuera de experimentos controlados.
- La etapa de destilacion no produjo mejora medible (delta +0,00 en ambas metricas), por lo que el checkpoint no debe presentarse como un modelo afinado con exito.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El artefacto publicado contiene unicamente deltas de atencion en FP16; requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para funcionar, y la API de carga depende de la libreria `neuralops`.
- No se documentan resultados fuera del subconjunto STEM con imagenes de ScienceQA; el rendimiento en otros dominios es desconocido.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calibracion; con una accuracy del 26,88 % en su tarea objetivo, la probabilidad de respuestas incorrectas es alta.
- Licencia MIT permite uso comercial del artefacto, pero las condiciones del modelo base y del dataset ScienceQA deben verificarse por separado antes de produccion.
- Los benchmarks declarados en el `model-index` estan marcados como `verified: false`, por lo que no han sido auditados de forma independiente.
- El repo tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-orion-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion ORIONAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/orion.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
