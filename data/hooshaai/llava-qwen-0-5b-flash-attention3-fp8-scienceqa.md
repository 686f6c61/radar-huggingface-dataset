# Hooshaai/llava-qwen-0.5b-flash-attention3-fp8-scienceqa

## Resumen

`Hooshaai/llava-qwen-0.5b-flash-attention3-fp8-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario Hooshaai dentro del ecosistema NeuralOps (Attention Surgery Zoo). El modelo aplica una "cirugía de atención" sobre el decoder de Qwen2: sustituye el mecanismo de atención en 18 de las 24 capas por un operador denominado `flash_attention3_fp8`, que emplea kernels FlashAttention-3 en precisión FP8 (e4m3fn) sobre GPU Hopper (SM 9.0+) y hace fallback a SDPA nativo de PyTorch en hardware anterior o CPU. Las 6 capas restantes (`[3, 7, 11, 15, 19, 23]`) se mantienen como anclas cuadráticas sin modificar.

El checkpoint se ha ajustado mediante destilación de conocimiento sobre el subconjunto con imágenes de ScienceQA (split de validación), partiendo de un modelo base de 0.5B parámetros con torre de visión SigLIP congelada, proyector MLP de 2 capas y decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64). Su relevancia radica en que demuestra un flujo de compresión y destilación reproducible en una sola RTX 3090 (24 GB), reduciendo el artefacto en disco de 1.66 GB a 147.62 MB (-91.3 %) y recuperando accuracy tras la destilación (de 32.50 % en zero-shot a 59.38 %), aunque por debajo del baseline del profesor (63.75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atencion modificada en 18/24 capas con `flash_attention3_fp8` |
| Parametros totales | 0.5B (modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (e4m3fn) en los kernels de atencion FlashAttention-3; pesos serializados en FP16 safetensors |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 147.62 MB) + tokenizer y manifiesto JSON; libreria `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre SigLIP congelada de 27 capas, proyector MLP de 2 capas y decoder Qwen2 de 24 capas con dimension 1024, 16 cabezas y head_dim 64. La intervención quirúrgica sustituye el módulo `self_attn` en 18 de las 24 capas del decoder por el operador `FlashAttention3FP8` del registro `fast_kernels` de NeuralOps, manteniendo 6 capas cuadráticas como anclas en los índices `[3, 7, 11, 15, 19, 23]` (patrón `hybrid_3_1`). Permanecen congelados y excluidos del artefacto serializado la torre de visión, el proyector multimodal, los MLP del decoder y los embeddings; solo se guardan las atenciones modificadas y los layernorms del decoder entrenados.

El ajuste se realizó por destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps (§21.1), sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM de profesor en GPU, 239 pasos de optimización (91 en la etapa 1 y 148 en la etapa 2), 120.4 s de duración y un pico de 17 809 MB de VRAM. El resultado declarado es una recuperación de accuracy de 32.50 % (zero-shot) a 59.38 % tras la destilación, con perplejidad de 5.12 a 2.10, frente a un profesor con 63.75 % y perplejidad 2.45.

## Capacidades

- Generación de texto a partir de imagen y texto (`image-text-to-text`), orientada a preguntas visuales de tipo STEM.
- Razonamiento visual multimodal sobre ScienceQA (subconjunto con imágenes, validación).
- Conversación multi-turno básica (tag `conversational`, plantilla de chat incluida en `chat_template.json`).
- Atención acelerada en FP8 sobre hardware Hopper (SM 9.0+) con fallback automático a SDPA en GPU pre-Hopper o CPU.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (`en`).
- Capacidades especiales (modo thinking, audio, visión de alta resolución): no disponible; solo visión estándar del VLM base.

## Casos de uso

- Evaluación de preguntas STEM con imagen: el modelo responde preguntas de ScienceQA sobre diagramas y figuras; es adecuado porque ha sido destilado específicamente sobre ese subconjunto y reporta 59.38 % de accuracy en validación.
- Prototipado de VLMs de bajo coste en una sola GPU: con un artefacto de 147.62 MB y pico de ~17.8 GB en RTX 3090 durante entrenamiento, permite iterar sobre variantes de atención sin necesidad de infraestructura multinodo.
- Investigación en "attention surgery" y kernels FP8: sirve como referencia reproducible de sustitución selectiva de capas de atención (`hybrid_3_1`) y comparación frente a anclas cuadráticas.
- Destilación de conocimiento con caché offline: el flujo descrito (0 MB de VRAM de profesor en GPU) es aplicable a otros VLM pequeños cuando el presupuesto de memoria es limitado.
- Despliegue en entornos Hopper para inferencia acelerada: en GPU SM 9.0+ los kernels FlashAttention-3 FP8 reducen el coste de la atención; el fallback a SDPA mantiene compatibilidad en hardware anterior.
- Asistente educativo de ciencias a pequeña escala: puede integrarse en demos de preguntas y respuestas visuales en inglés sobre material STEM, siempre con supervisión humana dada la tasa de error (~40 % en ScienceQA).
- Benchmarking de cuantización y kernels: útil como punto de comparación para medir el impacto de FP8 en atención sobre accuracy y perplejidad en VLMs de 0.5B.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Profesor (baseline) | Zero-shot / pre-KD | Final / post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagenes, validacion) | 63.75 | 32.50 | 59.38 | +26.88 |
| Perplejidad en ScienceQA (subconjunto con imagenes, validacion) | 2.45 | 5.12 | 2.10 | -3.02 |

Telemetría de entrenamiento declarada: 239 pasos (etapa 1: 91; etapa 2: 148), 120.4 s, pico de VRAM 17 809 MB en RTX 3090 (24 GB), timestamp 2026-11-11T06:02:29.812476Z. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 17 809 MB de pico en una RTX 3090 (24 GB). El artefacto serializado ocupa 147.62 MB en disco (pesos de atención y layernorms), pero la inferencia requiere además cargar la torre SigLIP, el proyector y el resto del modelo base de 0.5B.
- GPU recomendadas: NVIDIA Hopper (SM 9.0+, p. ej. H100) para aprovechar los kernels FlashAttention-3 FP8; en GPU pre-Hopper o CPU se activa el fallback a SDPA de PyTorch.
- Compatibilidad con GPU de consumo: el autor entrenó en una RTX 3090 (24 GB), por lo que el flujo completo cabe en una GPU de consumo de gama alta; no se especifican requisitos para GPUs con menos VRAM.
- Opciones de despliegue: librería `neuralops` (`neuralops.hub.load_surgeried_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, subconjunto con imagenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-flash-attention3-fp8-scienceqa` | 0.5B | no disponible | 59.38 % accuracy; PPL 2.10 | MIT | Hugging Face (31 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0.5B | no disponible | 63.75 % accuracy; PPL 2.45 (declarado como profesor) | no disponible en la información | Hugging Face |
| Otros VLM de 0.5B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al propio modelo base, que actúa como profesor y obtiene 4.37 puntos porcentuales más de accuracy, aunque con perplejidad superior (2.45 frente a 2.10).

## Limitaciones y advertencias

- Accuracy de 59.38 % en ScienceQA: el modelo falla aproximadamente en 4 de cada 10 preguntas del subconjunto evaluado; no es fiable para uso educativo sin supervisión.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modelo está ajustado exclusivamente a ScienceQA (subconjunto con imágenes) y en inglés; el rendimiento fuera de ese dominio y en otros idiomas no está caracterizado.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con conversaciones largas o documentos extensos.
- El artefacto contiene solo los pesos de atención modificados y los layernorms del decoder; es necesario disponer del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y de la librería `neuralops` para cargarlo.
- Los kernels FP8 requieren GPU Hopper para su ruta acelerada; en hardware anterior se ejecuta el fallback SDPA, con prestaciones distintas a las declaradas.
- Licencia MIT, pero el enlace de licencia apunta al repositorio `tahamajs/NeuralOps`; conviene verificar la compatibilidad de licencias del modelo base antes de uso comercial.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser un VLM de 0.5B cabe esperar alucinaciones en preguntas visuales ambiguas, aunque no hay datos publicados al respecto.
- Repositorio con muy baja adopción (31 descargas, 0 likes) y creado en noviembre de 2026; no hay evidencia de mantenimiento ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-flash-attention3-fp8-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3_fp8.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
