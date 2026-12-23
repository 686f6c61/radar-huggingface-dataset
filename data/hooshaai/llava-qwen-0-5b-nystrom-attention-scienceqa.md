# Hooshaai/llava-qwen-0.5b-nystrom-attention-scienceqa

## Resumen

`llava-qwen-0.5b-nystrom-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención ("attention surgery") que sustituye la atención cuadrática por un operador Nyström lineal en 18 de las 24 capas del decodificador Qwen2. Lo publica el usuario Hooshaai dentro del ecosistema NeuralOps ("Attention Surgery Zoo") y está ajustado mediante destilación de conocimiento sobre el subconjunto con imágenes de ScienceQA (STEM).

El modelo resuelve el problema de reducir el coste computacional y de almacenamiento de un VLM de 0,5B manteniendo una precisión razonable en razonamiento visual: el artefacto serializado ocupa 147,61 MB frente a los 1,66 GB del modelo base en FP16 (un 91,3 % menos), y la precisión en ScienceQA pasa del 40,62 % en cero-shot tras la cirugía al 56,25 % tras la destilación, frente al 63,75 % del profesor original.

Su relevancia radica en que documenta de forma reproducible (telemetría de entrenamiento, manifiesto quirúrgico, métricas por etapa) cómo sustituir mecanismos de atención en un VLM pequeño y qué penalización de precisión implica, lo que resulta útil para investigar operadores lineales en decodificadores multimodales y para desplegar modelos de visión-lenguaje en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atención Nyström lineal en 18/24 capas (`hybrid_3_1`), 6 capas cuadráticas ancla en los índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B y el artefacto serializado contiene 282 tensores (147,61 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16, formato `attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), más `surgical_manifest.json`, `config.json` y tokenizador BPE |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado cuyas características se proyectan mediante un MLP de dos capas al espacio del decodificador Qwen2, de 24 capas, dimensión 1024, 16 cabezas y head_dim 64. La modificación quirúrgica reemplaza la auto-atención de 18 de las 24 capas por `NystromAttention` (Nyströmformer con Nyström causal por bloques para decodificadores, familia "linear"). Las 6 capas restantes mantienen atención cuadrática como anclas, siguiendo un patrón `hybrid_3_1`. Se congelan la torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings; solo se modifican las auto-atenciones indicadas y se entrenan los layernorms del decodificador.

El ajuste se realizó por destilación de conocimiento offline con caché de representaciones (arquitectura descrita como §21.1 de NeuralOps) sobre el subconjunto con imágenes de ScienceQA, en una única NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM dedicada al profesor. Se ejecutaron 175 pasos de optimización (66 en la etapa 1 y 109 en la etapa 2) en 120,6 s, con un pico de VRAM de 14 366 MB. El manifiesto quirúrgico (`schema_version=neuralops.surgery/v2`) registra 282 tensores guardados y un formato de pesos `attention_only_fp16`.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes y texto intercalados, con foco en contenido STEM (ciencia, tecnología, ingeniería y matemáticas).
- Generación de texto conversacional en inglés con plantilla de chat (`chat_template.json`).
- Razonamiento visual de un solo turno o multiturno básico sobre la imagen aportada.
- Comprensión de diagramas e ilustraciones científicas del conjunto ScienceQA.
- Inferencia con atención lineal Nyström en la mayoría de capas, lo que reduce el coste de atención respecto a la atención cuadrática completa.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito (etiquetas think), audio ni agentes multi-paso.

## Casos de uso

- Evaluación de operadores de atención lineal en VLMs: el checkpoint sirve como referencia reproducible para comparar Nyström frente a atención cuadrática en un decodificador Qwen2 de 24 capas, con métricas de precisión y perplejidad antes y después de la destilación.
- Investigación en compresión de modelos multimodales: el artefacto de 147,61 MB frente a 1,66 GB del base permite estudiar el compromiso entre tamaño en disco y precisión (56,25 % frente a 63,75 % del profesor).
- Tutoría educativa de ciencias en inglés: el modelo responde preguntas de opción múltiple sobre ilustraciones de ScienceQA; es adecuado por su ajuste específico en ese dominio, aunque con precisión limitada.
- Prototipado de asistentes visuales en hardware de consumo: al caber en una GPU de 24 GB (y presumiblemente en GPUs menores con cuantización, no documentada), permite validar pipelines image-text-to-text en estaciones de trabajo.
- Docencia y demostraciones de destilación offline: la telemetría publicada (175 pasos, 120,6 s, 14 366 MB de pico) sirve como ejemplo práctico de destilación con caché de representaciones sin mantener el profesor en GPU.
- Base para fine-tuning específico de dominio: al ser un checkpoint quirúrgico con licencia MIT y manifiesto de prefijos modificados, se puede continuar el ajuste sobre tareas STEM concretas sabiendo exactamente qué capas están alteradas.
- Análisis de robustez de arquitecturas híbridas: el patrón `hybrid_3_1` con 6 capas cuadráticas ancla permite estudiar cuántas capas de atención completa son necesarias para preservar calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Metrica | Profesor (base) | Cero-shot tras cirugía | Final tras destilación | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 40,62 | 56,25 | +15,63 |
| Perplejidad | 2,45 | 38,42 | 2,50 | -35,92 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base es de 0,5B; el artefacto quirúrgico en FP16 ocupa 147,61 MB, pero la inferencia completa requiere cargar también la torre de visión SigLIP, el proyector y los módulos congelados del modelo base.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 14 366 MB; para inferencia se espera un requisito muy inferior, aunque no se documenta.
- GPU de consumo: por el tamaño del modelo (0,5B) es plausible que quepa en GPUs de consumo de 8-16 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la model card usa la librería `neuralops` (`neuralops.hub.load_surgeried_model`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, con imágenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-nystrom-attention-scienceqa | ~0,5B (base) | No disponible | 56,25 % accuracy, PPL 2,50 (autor) | MIT | Hugging Face, librería `neuralops` |
| llava-hf/llava-interleave-qwen-0.5b-hf (base/profesor) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (autor) | No disponible en la información | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pérdida de precisión frente al modelo base: 56,25 % frente a 63,75 % en ScienceQA (7,5 puntos porcentuales menos), consecuencia de la sustitución de atención y de la destilación.
- Métricas no verificadas: el `model-index` marca `verified: false`; los resultados provienen únicamente del autor.
- Solo inglés: la model card declara `language: en`, sin soporte multilingüe documentado.
- Dominio estrecho: el ajuste se realizó sobre ScienceQA (STEM con imágenes); el rendimiento fuera de ese dominio no está evaluado.
- Sin datos de contexto máximo: no se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en un modelo de 0,5B es esperable una fiabilidad limitada en razonamiento complejo.
- Dependencia de la librería `neuralops`: el checkpoint está empaquetado como artefacto quirúrgico con manifiesto propio y no como pesos completos estándar; requiere cargar el modelo base y aplicar los deltas.
- Licencia MIT declarada, pero el enlace de licencia apunta al repositorio `tahamajs/NeuralOps`; conviene revisar las condiciones del modelo base (`llava-interleave-qwen-0.5b-hf`) antes de uso comercial.
- Sesgos: no se documenta ningún análisis de sesgos del modelo ni del conjunto ScienceQA.
- Uso en producción: el modelo está orientado a investigación y experimentación; no hay garantías de estabilidad, soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-nystrom-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de NystromAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/nystrom_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
