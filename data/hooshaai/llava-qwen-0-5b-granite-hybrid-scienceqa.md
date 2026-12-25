# Hooshaai/llava-qwen-0.5b-granite-hybrid-scienceqa

## Resumen

`llava-qwen-0.5b-granite-hybrid-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario Hooshaai dentro del ecosistema NeuralOps. Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimension 1024) y aplica una "cirugia de atencion" sobre 18 de las 24 capas del decodificador, sustituyendo la atencion cuadratica por un bloque hibrido denominado `GraniteHybridBlock` que combina atencion, Mamba-2 y un FFN MoE con LoRA mediante una puerta de fusion.

El modelo se ha afinado por destilacion de conocimiento sobre el subconjunto con imagenes de ScienceQA (STEM visual), y se distribuye como un delta quirurgico en `attention_weights.safetensors` de 798,22 MB, un 53,1 % mas pequeno que el base en FP16 (1,66 GB). Su relevancia es fundamentalmente experimental: sirve como banco de pruebas reproducible para evaluar tecnicas de atencion hibrida y cirugia de capas en modelos multimodales pequenos, no como un modelo listo para produccion.

Con 0,5B de parametros en el decodificador, contexto e idiomas limitados al ingles y una precision declarada de 33,12 % en ScienceQA, el checkpoint esta orientado a investigacion sobre eficiencia arquitectonica y destilacion, mas que a despliegues reales de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved (SigLIP vision tower + MLP projector + decodificador Qwen2 de 24 capas, D=1024, H=16, head_dim=64) con `GraniteHybridBlock` en 18/24 capas: atencion + Mamba-2 + fusion con puerta sigmoide + FFN MoE con LoRA |
| Parametros totales | No disponible de forma explicita; el modelo base es de ~0,5B en el decodificador. El artefacto distribuido pesa 798,22 MB en FP16 (delta quirurgico) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP16 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre visual SigLIP congelada de 27 capas, un proyector MLP de dos capas que mapea embeddings visuales al espacio del decodificador, y un decodificador Qwen2 de 24 capas con dimension oculta 1024, 16 cabezas y head_dim 64. Sobre esa base, la cirugia NeuralOps reemplaza la atencion en 18 de las 24 capas por un `GraniteHybridBlock` con ruta dual `[Attention; Mamba-2]` seguida de fusion con puerta sigmoide (`sigmoid(lora_alpha)`) y un FFN MoE con LoRA. Se conservan 6 capas de atencion cuadratica como anclas en los indices `[3, 7, 11, 15, 19, 23]`. La inicializacion de `lora_alpha` a +6,0 hace que `sigmoid` valga ~0,9975, de modo que en el paso 0 la rama Mamba contribuye practicamente cero y el modelo arranca como atencion pura, igualando al profesor preentrenado.

El entrenamiento es una destilacion offline mediante la arquitectura de cache de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor en GPU. Se realizaron 134 pasos de optimizacion (42 en la etapa 1 y 92 en la etapa 2) en 120,7 segundos, con un pico de VRAM de 21.868 MB. Los componentes congelados son la torre visual SigLIP, el proyector multimodal, las 6 capas de atencion ancla, los MLP del decodificador y los embeddings. Solo se modifican y guardan las `self_attn` de las 18 capas hibridas y los layernorms entrenados del decodificador.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) en tareas de razonamiento visual STEM.
- Respuesta a preguntas visuales de opcion multiple sobre ScienceQA (ciencias naturales, diagramas y figuras).
- Conversacion multimodal basica con plantilla de chat (`chat_template.json`).
- Capacidad multilingue limitada: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), audio ni video.
- La rama Mamba-2 y el FFN MoE con LoRA son la innovacion tecnica principal, orientada a reducir coste computacional de la atencion en capas profundas.

## Casos de uso

- Investigacion en arquitecturas hibridas atencion-Mamba: el checkpoint permite reproducir el efecto de sustituir atencion cuadratica por `GraniteHybridBlock` en modelos multimodales pequenos, comparando contra el profesor original en ScienceQA.
- Destilacion de conocimiento multimodal en hardware de consumo: el flujo NeuralOps con cache offline de representaciones demuestra que se puede destilar un VLM de 0,5B en una RTX 3090 con 0 MB de VRAM del profesor, util como receta reproducible.
- Benchmarking de cirugia de atencion: sirve para medir el impacto de mantener 6 capas de atencion ancla frente a hibridar todas las capas, dado que el autor reporta el delta exacto de precision y perplejidad.
- Prototipado de asistentes educativos en ciencias: con 33,12 % de precision en ScienceQA, es adecuado para demos internas y validacion de pipelines educativos, no para tutoria real de estudiantes.
- Evaluacion de artefactos comprimidos: el delta safetensors de 798 MB (53,1 % menor que el base FP16) permite estudiar tecnicas de serializacion selectiva de pesos en entornos con almacenamiento limitado.
- Base para experimentos de eficiencia en inferencia: la combinacion de Mamba-2 y MoE con LoRA abre lineas de trabajo sobre latencia y memoria en GPUs consumer, aunque el autor no publica curvas de rendimiento comparativas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Teacher baseline | Pre-KD / Zero-shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 46,25 | 33,12 | -13,13 |
| Perplexity (PPL) | 2,45 | 1.245.460,23 | 6,92 | -1.245.453,31 |

Tarea: visual question answering sobre ScienceQA (Image-Bearing STEM Subset, split validation), dataset `derek-thomas/ScienceQA`. Observacion relevante: el modelo final obtiene menos precision que el estado zero-shot previo a la destilacion (33,12 % frente a 46,25 %), aunque la perplejidad se reduce drasticamente desde valores degenerados. El autor no publica comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El artefacto de pesos pesa 798,22 MB en FP16, por lo que la inferencia completa (pesos + activaciones + cache KV + torre visual) deberia caber comodamente en GPUs de 8-12 GB, aunque el autor no publica mediciones de inferencia.
- GPU recomendadas: el entrenamiento se realizo en una RTX 3090 (24 GB) con pico de 21.868 MB, lo que indica que el proceso de destilacion necesita ~22 GB. La inferencia, al ser sobre un modelo de 0,5B, deberia ser viable en RTX 3060/4060 (8-12 GB) y superiores.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer con 8 GB o mas, dado el tamano del checkpoint.
- Opciones de despliegue: la model card solo documenta carga via `neuralops.hub.load_surgeried_model`. No se documenta soporte en vLLM, llama.cpp, Ollama, TGI ni transformers estandar, y el formato de delta quirurgico con `surgical_manifest.json` sugiere que requiere el runtime NeuralOps para reconstruir el modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceQA acc. | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `llava-qwen-0.5b-granite-hybrid-scienceqa` | ~0,5B (decodificador) | No disponible | 33,12 % (autor, no verificado) | MIT | HF + runtime NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/teacher) | ~0,5B | No disponible | 63,75 % (declarado como baseline) | No disponible en la informacion | HF |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen pequenas) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La unica comparacion solida disponible en la informacion es frente al propio modelo base: el checkpoint quirurgico reduce el artefacto en 903,13 MB (-53,1 %) pero pierde 30,63 puntos de precision en ScienceQA respecto al teacher (63,75 % a 33,12 %).

## Limitaciones y advertencias

- Precision baja: 33,12 % en ScienceQA, inferior al baseline zero-shot del propio autor (46,25 %) y muy por debajo del teacher (63,75 %). No es apto para uso educativo real sin validacion adicional.
- Solo ingles: no hay soporte multilingue documentado.
- Runtime propietario: el checkpoint es un delta quirurgico que depende de NeuralOps (`load_surgeried_model`) y de `surgical_manifest.json`; no se garantiza compatibilidad con transformers, vLLM u otras herramientas estandar.
- Resultados no verificados: las metricas del `model-index` tienen `verified: false` y provienen del propio autor.
- Riesgo de alucinacion: como todo VLM de 0,5B, la generacion de respuestas factuales sobre imagenes cientificas puede ser incorrecta con alta frecuencia, especialmente fuera del dominio ScienceQA.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base y del dataset ScienceQA.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes derivados pueden tener condiciones adicionales no detalladas en la model card.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para conversaciones multi-turno largas.
- Uso en produccion: no recomendado en su estado actual; el autor no documenta pruebas de robustez, latencia ni seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-granite-hybrid-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion `GraniteHybridBlock`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/granite_hybrid.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
