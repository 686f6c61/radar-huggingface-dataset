# Hooshaai/llava-qwen-0.5b-svd-linear-decay-scienceqa

## Resumen

`llava-qwen-0.5b-svd-linear-decay-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`: un LLaVA con torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). Sobre esa base se aplica una cirugía de atención que sustituye la atención cuadrática por un operador denominado `svd_linear_decay` (`DecayDecayLinearAttention`), que combina factorización SVD de bajo rango con un kernel de decaimiento temporal exponencial y una recurrencia lineal O(N).

El modelo está ajustado y destilado sobre el subconjunto con imágenes de ScienceQA (STEM visual), con un objetivo doble: validar empíricamente la sustitución de capas de atención por operadores lineales en un VLM pequeño y reducir drásticamente el artefacto en disco. El resultado es un delta quirúrgico de 80,71 MB (frente a 1,66 GB del base en FP16, un 95,3 % menos) que conserva el resto de componentes congelados.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible para investigar atención lineal, destilación de conocimiento y compresión de capas de atención en modelos multimodales de menos de 1.000 millones de parámetros, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18 de 24 capas con atención sustituida por `svd_linear_decay` (patrón `hybrid_3_1`) y 6 capas ancla cuadráticas en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de la familia 0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirúrgico de 80,71 MB, 426 tensores) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: entrada de imagen procesada por una torre SigLIP congelada, proyección mediante un MLP de dos capas y decodificación con un transformer Qwen2 de 24 capas. La intervención quirúrgica reemplaza la self-attention de 18 de esas 24 capas por `DecayDecayLinearAttention`, un operador de atención lineal que factoriza las matrices mediante SVD de bajo rango y aplica un decaimiento exponencial de recencia temporal con la recurrencia `S_t = λ·S_{t-1} + K_tᵀV_t`, `O_t = Q_t·S_t`, junto con prefix-scans acumulativos por chunks para evitar materializar matrices N×N. Se mantienen seis capas cuadráticas como anclas (`hybrid_3_1`) para preservar capacidad expresiva. Los componentes congelados y excluidos del guardado son la torre de visión completa, el proyector multimodal, los MLP del decodificador, los embeddings y las seis capas ancla.

El entrenamiento combina ajuste y destilación de conocimiento desde el modelo base (teacher) sobre el subconjunto con imágenes de ScienceQA. Se ejecutaron 106 pasos de optimización en dos etapas (35 en la etapa 1 y 71 en la etapa 2), con una duración total de 121,0 s y un pico de VRAM de 12.502 MB en una NVIDIA GeForce RTX 3090 de 24 GB. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a pregunta-respuesta visual.
- Razonamiento visual sobre contenido STEM (ciencia, tecnología, ingeniería y matemáticas) en el dominio de ScienceQA.
- Conversación multimodal con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imágenes mediante el preprocesador SigLIP del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales como thinking mode, audio o vídeo.

## Casos de uso

- Investigación en atención lineal: el checkpoint permite reproducir y comparar el operador `svd_linear_decay` frente a atención cuadrática en un VLM pequeño, con métricas de accuracy y perplexity ya registradas sobre ScienceQA.
- Destilación de conocimiento desde modelos multimodales: sirve como caso de estudio de KD aplicada a capas de atención sustituidas, con telemetría de entrenamiento (106 pasos, 121 s, 12,5 GB de VRAM) que facilita la reproducibilidad en GPUs de consumo.
- Compresión de checkpoints multimodales: el delta de 80,71 MB frente a 1,66 GB del base demuestra una reducción del 95,3 % en artefacto en disco, útil para estudiar estrategias de distribución de pesos quirúrgicos.
- Evaluación comparativa de operadores de atención: el patrón híbrido `hybrid_3_1` con seis capas ancla cuadráticas permite analizar el equilibrio entre eficiencia O(N) y precisión en tareas visuales.
- Prototipado educativo en dominios STEM: con una accuracy del 31,25 % sobre el subconjunto con imágenes de ScienceQA, puede emplearse como línea base débil para experimentos de ajuste posterior o para validar pipelines de evaluación.
- Integración en pipelines de investigación con la librería NeuralOps: la API `load_surgeried_model` permite cargar el checkpoint quirúrgico junto con su manifiesto (`surgical_manifest.json`, esquema `neuralops.surgery/v2`) para auditoría de topología modificada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imágenes, validation) | 63,75 | 39,38 | 31,25 | -8,13 |
| Perplexity en ScienceQA (subconjunto con imágenes, validation) | 2,45 | 12,43 | 3,17 | -9,26 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 12.502 MB en una RTX 3090 de 24 GB, por lo que la inferencia en FP16 del modelo completo debería caber holgadamente en GPUs de 16-24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (validada durante el entrenamiento); por tamaño del modelo base (familia 0.5B más torre SigLIP), caben también en RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090 y GPUs con 16 GB o más; no se documenta el requisito mínimo exacto.
- Opciones de despliegue: la librería NeuralOps (`neuralops.hub.load_surgeried_model`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La atención lineal O(N) del operador `svd_linear_decay` está diseñada para evitar materializar matrices N×N, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `llava-qwen-0.5b-svd-linear-decay-scienceqa` | Familia 0.5B (delta de 80,71 MB) | No disponible | 31,25 % accuracy / 3,17 PPL (validation, subconjunto con imágenes) | MIT | Hugging Face (63 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher baseline) | Familia 0.5B (1,66 GB en FP16) | No disponible | 63,75 % accuracy / 2,45 PPL (mismo subconjunto) | No disponible en la información proporcionada | Hugging Face |
| Otros VLM de ~0.5B (p. ej. variantes LLaVA-Qwen) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base documentado; no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La accuracy final (31,25 %) es inferior a la del teacher baseline (63,75 %) y también a la del estado pre-KD zero-shot (39,38 %): el ajuste posterior degradó la precisión en 8,13 puntos, aunque redujo la perplexity de 12,43 a 3,17.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- El modelo está entrenado y evaluado únicamente sobre el subconjunto con imágenes de ScienceQA en inglés; no hay evidencia de generalización a otros dominios visuales ni a otros idiomas.
- Riesgo de alucinación no cuantificado; al tratarse de un modelo de 0.5B con atención lineal parcial, la fidelidad factual en preguntas abiertas es incierta.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia no detallada aquí y conviene verificarla antes de uso comercial.
- El checkpoint es un delta quirúrgico (`attention_only_fp16`) que requiere cargarse junto con el modelo base y la librería NeuralOps; no es un paquete autónomo de pesos completos.
- No se documenta la longitud de contexto soportada ni el comportamiento del operador de decaimiento en secuencias largas.
- El repositorio tiene un tamaño de 0,1 GB y 63 descargas, lo que indica un uso experimental y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-svd-linear-decay-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `svd_linear_decay`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_linear_decay.py
- Licencia MIT del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA en Hugging Face: https://huggingface.co/datasets/derek-thomas/ScienceQA
