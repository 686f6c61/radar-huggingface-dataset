# Hooshaai/llava-qwen-0.5b-upi-stuffed-mamba-scienceqa

## Resumen

llava-qwen-0.5b-upi-stuffed-mamba-scienceqa es un checkpoint experimental de visión-lenguaje publicado por Hooshaai dentro del ecosistema NeuralOps, derivado de llava-hf/llava-interleave-qwen-0.5b-hf mediante una técnica de "atención quirúrgica" (attention surgery) que sustituye 18 de las 24 capas del decodificador Qwen2 por bloques SelectiveMamba (SSM selectivo con parámetros B, C y dt dependientes de la entrada), manteniendo 6 capas cuadráticas de anclaje en los índices [3, 7, 11, 15, 19, 23].

El modelo está especializado en razonamiento visual STEM sobre ScienceQA (subconjunto con imágenes) y se distribuye como delta de pesos de atención (116,24 MB en safetensors FP16, frente a 1,66 GB del base completo, una reducción del 93,2 %). El autor reporta 44,38 % de accuracy y perplejidad 3,31 tras destilación de conocimiento desde el profesor original (63,75 % de accuracy), lo que supone una mejora de +13,75 puntos respecto al estado pre-KD.

Es relevante como ejemplo reproducible de cirugía arquitectónica híbrida transformer-SSM sobre un VLM pequeño, con telemetría completa de entrenamiento (69 pasos, 120,8 s, 15 GB de VRAM pico en una RTX 3090) y manifiesto de cirugía versionado. No obstante, su rendimiento queda muy por debajo del profesor y su licencia MIT se acompaña de una nota explícita del autor retirando las afirmaciones originales de "UPI-Stuffed".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + SSM: SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con 18/24 capas sustituidas por SelectiveMamba y 6 capas cuadráticas de anclaje |
| Parámetros totales | No disponible de forma explícita; el base llava-interleave-qwen-0.5b-hf tiene ~0,5B y el delta guardado contiene 246 tensores (116,24 MB en FP16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en FP16 safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (enlace a LICENSE del repo NeuralOps) |
| Formato de pesos | safetensors (delta de atención, attention_only_fp16) |

## Arquitectura y entrenamiento

El modelo parte de llava-interleave-qwen-0.5b-hf, un VLM compuesto por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas. La cirugía reemplaza las capas de self-attention en 18 de las 24 posiciones del decodificador por bloques SelectiveMamba, un SSM selectivo con la formulación h_t = Ā_t · h_{t-1} + B̄_t · x_t, y_t = C_t · h_t + D · x_t, donde Ā_t = exp(dt_t · A) y la selectividad proviene de que x_proj produce B_t y C_t a partir de la entrada. Se conservan como anclas cuadráticas las capas [3, 7, 11, 15, 19, 23] bajo un patrón híbrido 3:1 (hybrid_3_1). Permanecen congelados vision_tower, multi_modal_projector, los MLPs del decodificador y los embeddings; solo se entrenan las 18 capas de atención modificadas y los layernorms del decodificador.

El entrenamiento se realizó en dos etapas (26 + 43 pasos, 69 en total) sobre derek-thomas/ScienceQA, con destilación de conocimiento desde el profesor base. La telemetría reportada indica 120,8 s de entrenamiento total, 15.018 MB de VRAM pico en una RTX 3090 y fecha 2026-11-11. El autor documenta explícitamente que el nombre original "UPI-Stuffed" se retiró porque las características que sugería (Uncertainty Penalty, Interpolation, Stuffing) no estaban implementadas; el registro canónico del operador es selective_mamba, con upi_mamba como alias heredado.

## Capacidades

- Generación de texto e image-text-to-text conversacional en inglés.
- Razonamiento visual sobre preguntas STEM con imagen (ScienceQA): identificación de objetos, relaciones espaciales y preguntas de ciencia elemental.
- Respuesta a preguntas de opción múltiple con contexto visual (formato propio de ScienceQA).
- Soporte de chat multi-turno mediante chat_template incluido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Evaluación de arquitecturas híbridas transformer-SSM en visión-lenguaje: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por SelectiveMamba en un VLM de 0,5B, con deltas de accuracy y perplejidad ya documentados frente al profesor.
- Investigación en destilación de conocimiento para modelos quirúrgicos: el par pre-KD (30,63 %) y post-KD (44,38 %) permite estudiar cuánta capacidad recupera la destilación en un modelo comprimido al 6,8 % del tamaño original.
- Prototipado de asistentes educativos STEM en inglés: para preguntas de ciencias con imagen en entornos de bajo presupuesto de cómputo, siempre que se acepte un techo de accuracy en torno al 44 %.
- Benchmarking de pipelines de atención quirúrgica: el manifiesto surgical_manifest.json (schema neuralops.surgery/v2, 246 tensores) permite auditar y reproducir la topología de modificación en estudios comparativos.
- Despliegue en entornos con VRAM muy limitada: al requerir solo el delta de 116 MB sobre el base congelado, es viable en GPUs de consumo para experimentación, no para producción de alta precisión.
- Estudio de patrones híbridos 3:1: las 6 capas de anclaje en [3, 7, 11, 15, 19, 23] permiten analizar qué posiciones de atención son críticas para preservar capacidades multimodales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split validation:

| Métrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 30,63 | 44,38 | +13,75 |
| Perplejidad | 2,45 | 3,77 | 3,31 | -0,46 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 15.018 MB en una RTX 3090 (24 GB). Para inferencia del modelo ensamblado (base ~1,66 GB en FP16 más delta de 116 MB) se estima un rango de 2-4 GB, aunque el autor no lo documenta.
- GPU recomendadas: RTX 3090 (usada en entrenamiento); cualquier GPU con ≥8 GB debería ser suficiente para inferencia en FP16, aunque no está verificado por el autor.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, con la cautela de que no hay mediciones publicadas de inferencia.
- Opciones de despliegue: librería neuralops (según library_name); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta duración de entrenamiento (120,8 s para 69 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScienceQA (val, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-upi-stuffed-mamba-scienceqa | ~0,5B (base) + delta 116 MB | No disponible | 44,38 % (no verificado) | MIT | Hugging Face (58 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | ~0,5B | No disponible | 63,75 % (referencia del autor) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas como SmolVLM, Qwen2-VL-2B o PaliGemma; se indica "no disponible".

## Limitaciones y advertencias

- Brecha de rendimiento frente al profesor: 44,38 % frente a 63,75 % de accuracy en ScienceQA, casi 20 puntos por debajo; no apto para producción de alta precisión.
- Resultados no verificados: el model-index marca verified=false en todas las métricas.
- El autor retira explícitamente las afirmaciones de "UPI-Stuffed": no hay Uncertainty Penalty, Interpolation ni Stuffing implementados; el nombre del repositorio puede inducir a error.
- Solo inglés: la model card declara únicamente en; no hay evaluación multilingüe.
- Riesgo de alucinación: no evaluado; en un VLM de 0,5B con accuracy del 44 % en tareas STEM, la fiabilidad factual es baja.
- Sesgos conocidos: no documentados por el autor.
- Licencia MIT, pero el enlace apunta a LICENSE del repositorio NeuralOps; conviene verificar compatibilidad antes de uso comercial.
- Dependencia de la librería neuralops: el checkpoint es un delta de atención (attention_only_fp16) que requiere el base llava-interleave-qwen-0.5b-hf y el runtime NeuralOps para ensamblarse; no es un checkpoint autónomo en formato estándar transformers.
- Longitud de contexto no documentada: limita el diseño de aplicaciones con conversaciones largas.
- Sin soporte documentado de tool calling ni agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-upi-stuffed-mamba-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Implementación del operador (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/upi_stuffed_mamba.py
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
