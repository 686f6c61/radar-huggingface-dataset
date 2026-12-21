# Hooshaai/llava-qwen-0.5b-griffin-ssd-scienceqa

## Resumen

`llava-qwen-0.5b-griffin-ssd-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por Hooshaai dentro del proyecto NeuralOps. La propuesta no es entrenar un modelo nuevo, sino aplicar "cirugía de atención" sobre la arquitectura base: se sustituyen 18 de las 24 capas del decodificador Qwen2 por bloques híbridos `GriffinSSDBlock` (ventana local más atención lineal SSD, familia SSM), manteniendo congelados el tower de visión SigLIP, el proyector MLP y seis capas de atención cuadrática como anclas.

El resultado se destila mediante knowledge distillation con caché offline de representaciones y se evalúa sobre el subconjunto con imagen de ScienceQA (validación). El modelo ocupa 184,63 MB en disco en safetensors FP16, frente a 1,66 GB del base completo (una reducción del 89,1 %), y declara un 43,75 % de precisión y una perplejidad de 2,99. Es relevante como ejemplo reproducible de sustitución selectiva de atención en un VLM pequeño de 0,5B, útil para investigar arquitecturas híbridas y despliegues con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA interleaved: tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas sustituidas por bloques híbridos GriffinSSDBlock (ventana local + SSD linear attention) |
| Parametros totales | 0,5B (modelo base); el artefacto publicado contiene pesos delta de 184,63 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) más tokenizer BPE y manifiestos JSON |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`, un VLM estándar que combina un tower de visión SigLIP congelado, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas. La intervención de NeuralOps reemplaza la autoatención en 18 de esas 24 capas por `GriffinSSDBlock`, un bloque híbrido que combina atención local de ventana con atención lineal SSD (state space duality), dejando intactas seis capas cuadráticas en los índices [3, 7, 11, 15, 19, 23] como anclas. El tower de visión, el proyector, los MLP y los embeddings permanecen congelados.

El ajuste se realizó mediante knowledge distillation usando la arquitectura de caché offline de representaciones de NeuralOps, con 166 pasos de optimización (58 en etapa 1 y 108 en etapa 2) en 120,1 s sobre una RTX 3090 de 24 GB, con un pico de 20.197 MB de VRAM. Los datos de evaluación son el subconjunto con imagen de ScienceQA en validación. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de `derek-thomas/ScienceQA`.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en inglés.
- Respuesta a preguntas visuales de tipo STEM, orientada al formato de ScienceQA (pregunta, opciones y letra de respuesta).
- Razonamiento multimodal básico sobre figuras y diagramas de ciencias.
- Conversación multi-turno según el template de chat incluido (`chat_template.json`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Evaluación de arquitecturas híbridas SSM en VLMs: el checkpoint permite comparar directamente el efecto de sustituir 18 capas de atención cuadrática por GriffinSSD frente al base, con métricas de precisión y perplejidad ya publicadas.
- Investigación en compresión de modelos multimodales: al ocupar 184,63 MB frente a 1,66 GB del base, sirve como referencia para estudiar reducciones de huella en disco y su impacto en calidad.
- Clasificación de preguntas visuales de ciencias en entornos educativos: puede usarse para responder preguntas de ScienceQA con imagen, devolviendo la opción correcta según el formato de la plantilla de chat.
- Prototipado de asistentes de estudio con memoria limitada: su tamaño reducido permite desplegarlo en GPUs de consumo para demos de tutoría sobre diagramas científicos.
- Benchmarking reproducible de distillation: los ficheros `training_metrics.json` y `surgical_manifest.json` documentan pasos, VRAM y topología, útiles para replicar experimentos de KD con caché offline.
- Base para experimentos de atención lineal en tareas visión-lenguaje: los seis anclas cuadráticas permiten estudiar el equilibrio entre capas locales y globales en modelos pequeños.
- Integración en pipelines de investigación con `neuralops.hub.load_surgeried_model`, cargando el modelo quirúrgico y el procesador para inferencia sobre imágenes RGB.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 43,12 | 43,75 | +0,63 |
| Perplexity | 2,45 | 7,33 | 2,99 | -4,34 |

Telemetría de entrenamiento declarada: RTX 3090 (24 GB), 166 pasos (58 etapa 1, 108 etapa 2), 120,1 s, pico de 20.197 MB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 184,63 MB en FP16 y el base completo 1,66 GB, por lo que la inferencia cabría holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB); para inferencia cualquier GPU con varios GB de VRAM es suficiente, aunque no se publican cifras concretas.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de gama media y alta (RTX 3060/4070 y superiores), aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card documenta `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un checkpoint quirúrgico con pesos delta no es directamente compatible con esos runners sin reconstruir el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-griffin-ssd-scienceqa | 0,5B (delta 184,63 MB) | no disponible | 43,75 % acc / 2,99 PPL en ScienceQA | MIT | Hugging Face (54 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base) | 0,5B | no disponible | 63,75 % acc / 2,45 PPL (teacher baseline) | no disponible en la informacion | Hugging Face |
| Alternativas de 0,5B VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precisión cae 20 puntos respecto al teacher (43,75 % frente a 63,75 %), por lo que el modelo no es adecuado para producción sin validación adicional.
- Las métricas declaradas no están verificadas (`verified: false` en el model-index).
- Solo soporta inglés.
- No hay información sobre longitud de contexto, sesgos ni comportamiento fuera de ScienceQA.
- El checkpoint contiene pesos delta quirúrgicos, no un modelo completo: requiere el paquete NeuralOps y el modelo base para cargarse, lo que limita su portabilidad a runners estándar.
- La licencia MIT aplica al artefacto publicado, pero no se detallan restricciones del modelo base ni de los datos de ScienceQA.
- Riesgo de alucinación no evaluado; no se han publicado análisis de robustez ni de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-griffin-ssd-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación GriffinSSD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/griffin_ssd.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
