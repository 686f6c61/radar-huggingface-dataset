# Hooshaai/llava-qwen-0.5b-phantom-scienceqa

## Resumen
`Hooshaai/llava-qwen-0.5b-phantom-scienceqa` es un checkpoint quirurgico (surgically modified) multimodal de tipo vision-language, derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la tecnica `PHANTOMAttention` (Parameter-Hashed AttentioN with Token-wise Orthogonal Mapping) del framework NeuralOps. No es un modelo entrenado desde cero, sino una modificacion selectiva de atencion sobre 18 de las 24 capas del decodificador Qwen2, sustituyendo las capas cuadraticas por operadores SSM en un patron hibrido `3:1`, manteniendo congelados el tower de vision SigLIP, el proyector MLP y las 6 capas de anclaje cuadraticas.

El objetivo declarado es explorar la compresion de un VLM de 0.5B parametros mediante atencion quirurgica y destilacion de conocimiento (knowledge distillation) offline, reduciendo el artefacto serializado a 49.88 MB frente a los 1.66 GB del modelo base FP16 (−97.1%, 34.11x menor). El modelo se evalua en el subconjunto STEM con imagenes de ScienceQA (split validation), donde alcanza un 38.75% de accuracy y una perplejidad de 3.07 tras la destilacion, frente a un 33.75% y 24.53 pre-destilacion, aunque el teacher original registra un 63.75% de accuracy.

Es relevante porque ilustra una linea de trabajo concreta dentro del campo de interpretabilidad y cirugia arquitectonica en VLMs: sustituir componentes de atencion por alternativas lineales/SSM y redistribuir el rendimiento mediante destilacion offline con muy bajo presupuesto de VRAM (RTX 3090, 0 MB de VRAM del teacher en GPU). Su uso en produccion, no obstante, es dudoso: 0 descargas y un rendimiento muy inferior al teacher.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA multimodel con decoder Qwen2 hibrido: 24 capas, de las cuales 18 se modifican a operador SSM `phantom` y 6 permanecen cuadraticas (patron `hybrid_3_1`); vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas |
| Parametros totales | 0.5B en el modelo base (`llava-interleave-qwen-0.5b`); dimensiones del decoder: D=1024, H=16, head_dim=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el artefacto se serializa en FP16 (`weights_format=attention_only_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (licencia enlazada al repo NeuralOps) |
| Formato de pesos | safetensors (`attention_weights.safetensors`), solo pesos delta de atencion modificar + layernorms entrenados; el resto de pesos se heredan del modelo base |

## Arquitectura y entrenamiento
El modelo parte de `llava-interleave-qwen-0.5b-hf` (SigLIP congelado, proyector MLP de 2 capas y decoder Qwen2 de 24 capas con D=1024, 16 cabezas y head_dim=64). Sobre esa base, NeuralOps aplica una "attention surgery" reemplazando las capas de self-attention cuadraticas de 18 de las 24 capas por operadores `PHANTOMAttention` de familia SSM, en un patron de 3 capas modificadas por cada capa cuadratica ancla (capas `[3, 7, 11, 15, 19, 23]` permanecen sin cambios). Los unicos componentes entrenados y guardados son las atenciones modificadas y los layernorms del decoder; el tower de vision, el proyector, los MLPs y los embeddings permanecen congelados.

El entrenamiento se realizo mediante destilacion de conocimiento offline con la arquitectura de cache de representaciones de NeuralOps. Segun el autor, se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB), con 0 MB de VRAM dedicada al teacher en GPU, en dos etapas (Stage 1: 147 pasos; Stage 2: 172 pasos, total 319 optimizaciones) durante 120.1 s y con un pico de VRAM de 14401 MB. El artefacto final contiene 606 tensores y un manifiesto `surgical_manifest.json` con esquema `neuralops.surgery/v2`, lo que permite reconstruir el modelo aplicando los deltas sobre el checkpoint base.

## Capacidades
- Generacion de texto condicionada en imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de medicina, ciencia y STEM, limitado al dominio ScienceQA.
- Respuesta a preguntas visuales con formato conversacional (incluye plantilla de chat).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking, vision de video, audio ni generacion de imagenes.
- Capacidad multilingue: solo ingles segun la model card; no se documentan otros idiomas.

## Casos de uso
- Investigacion sobre cirugia de atencion en VLMs: servir de punto de referencia reproducible para comparar la sustitucion de capas cuadraticas por operadores SSM en un decoder de 0.5B, gracias al manifiesto `surgical_manifest.json` y a los pesos delta en safetensors.
- Desarrollo de metodos de destilacion offline: el caso documenta la arquitectura NeuralOps de cache de representaciones con 0 MB de VRAM del teacher, util para replicar experimentos con presupuesto de GPU limitado (una sola RTX 3090).
- Experimentos de compresion de artefactos: permite medir la reduccion de footprints de 1.66 GB a 49.88 MB (−97.1%) y analizar el coste en accuracy asociado.
- Evaluacion comparativa de arquitecturas hibridas SSM/Transformer: con las 6 capas ancla identificadas se puede aislar el efecto de cada capa cuadratica sobre el rendimiento en VQASTEM.
- Entorno educational o de demostracion en el que se despliega un VLM de 0.5B mediante la API `load_surgeried_model` del hub de NeuralOps para tareas de ScienceQA controladas.
- Generacion de baselines de investigacion para nuevas tecnicas de cirugia de atencion (el modelo es un checkpoint de referencia, no un modelo para produccion).

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados; `verified: false` en el model-index) sobre ScienceQA (subconjunto STEM con imagenes, split validation):

| Metrica | Teacher baseline | Pre-KD / Zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63.75 | 33.75 | 38.75 | +5.00 |
| Perplexity (PPL) | 2.45 | 24.53 | 3.07 | −21.46 |

Telemetria de entrenamiento proporcionada: RTX 3090 (24 GB), 319 pasos (Stage 1: 147; Stage 2: 172), 120.1 s, pico de VRAM 14401 MB, timestamp 2026-11-11T08:38:16 UTC.

## Requisitos de hardware
- Inferencia: el artefacto delta pesa 49.88 MB (paquete completo 65.08 MB), pero requiere cargar el base `llava-hf/llava-interleave-qwen-0.5b-hf` (1.66 GB FP16) para reconstruir el modelo, por lo que la VRAM efectiva coincide con la del base.
- VRAM estimada: ~1.5–2 GB en FP16 para inferencia; ~2–3 GB en picos con contexto y presencia de imagenes. No se detalla VRAM de inferencia en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3090, RTX 4090, RTX 3080, RTX 4080) es suficiente; si cabe en GPUs consumer de 8 GB o inferiores incluso en FP16.
- Entrenamiento observado: RTX 3090 (24 GB), pico 14401 MB.
- Opciones de despliegue: la model card solo documenta la API `neuralops.hub.load_surgeried_model`; no se mention vLLM, llama.cpp, Ollama ni TGI. No disponible para formatos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-phantom-scienceqa` | 0.5B (base) | no disponible | 38.75% acc / PPL 3.07 (STEM con imagenes, val) | MIT | Hugging Face (33 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | 0.5B | no disponible | 63.75% acc / PPL 2.45 (mismo subconjunto) | MIT (según modelo base) | Hugging Face |
| Otros VLMs de ~0.5B (p. ej. variantes LLaVA-Qwen 0.5B) | ~0.5B | no disponible | no disponible | diversa | Hugging Face |

Observacion: el modelo quirurgico rinde 25 puntos porcentuales por debajo del teacher en accuracy, pese a reducir el artefacto un 97.1%.

## Limitaciones y advertencias
- Accuracy muy inferior al teacher (38.75% frente a 63.75%), lo que lo hace inadecuado para uso fiable en tareas STEM.
- Los benchmarks declarados estan marcados como `verified: false`; no han sido verificados de forma independiente.
- No se documenta la longitud de contexto soportada ni el comportamiento en contextos largos.
- Solo ingles; no se garantiza calidad en otros idiomas.
- Solo se ha evaluado en un subconjunto de ScienceQA; no hay evidencia sobre tareas generales de VQA, OCR o grounding.
- Restricciones no documentadas de licencia MIT: el uso comercial parece permitido, pero la licencia enlazada apunta al repositorio NeuralOps (LICENSE) y no al modelo en sí; conviene revisar los terminos del repo antes de un uso comercial.
- No hay soporte documentado de herramientas ni agentes; no es apto como base de sistemas agenticos.
- Riesgo de alucinacion en preguntas fuera de dominio (sin datos empiricos, pero esperable en un modelo de 0.5B con cirugia agresiva).
- Dependencia practica de la libreria `neuralops` y del hub del autor para cargar el modelo reconstruido; la portabilidad a frameworks estandar no esta garantizada.
- Descargas y likes muy bajos (33 descargas, 0 likes, con 1 checkpoint actualizado en 2026-12-19), lo que sugiere un proyecto experimental sin validacion comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-phantom-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de la capa PHANTOMAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/phantom.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (derek-thomas): no disponible enlace directo en la informacion proporcionada; referencia de dataset en HF: `derek-thomas/ScienceQA`
