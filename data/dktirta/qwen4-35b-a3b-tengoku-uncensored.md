# dktirta/Qwen4-35B-A3B-Tengoku-Uncensored

## Resumen

`dktirta/Qwen4-35B-A3B-Tengoku-Uncensored` es un ajuste fino mediante LoRA sobre el modelo base `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts de 35B parámetros totales y 3B parámetros activos (según la nomenclatura A3B). El ajuste se ha realizado por el usuario dktirta con el objetivo declarado de reforzar el comportamiento "uncensored" en material de seguridad ofensiva.

El entrenamiento fue muy breve: 117 pasos de optimizador, una fracción de época (0,17) sobre un conjunto de 2.766 filas, con pérdida media final de 1,235 y sin conjunto de evaluación. El repositorio incluye únicamente el adaptador LoRA en safetensors y una versión fusionada cuantizada a Q4_K_M en GGUF (33,08 GiB), sin pesos completos en precisión total ni GGUF en f16.

Es relevante como ejemplo de adaptación ligera y de bajo coste sobre un MoE grande, pero su utilidad en producción es limitada: no hay benchmarks publicados, el entrenamiento está incompleto y la model card no documenta evaluación alguna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen4, segun nomenclatura A3B) |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado); adaptador LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. Sobre ese base se aplica un adaptador LoRA con rango 16 y alpha 32.

El entrenamiento se ejecutó en HF Jobs sobre una GPU H200 durante aproximadamente 10 minutos: 117 pasos de optimizador, 0,17 épocas sobre un dataset de 2.766 filas centrado en material de seguridad ofensiva. La pérdida media final fue 1,235, sin resultados en conjunto de evaluación. No se documentan fases de RLHF, DPO ni ajuste por preferencias. No hay innovaciones técnicas destacables más allá del propio procedimiento LoRA; el autor no publica detalles sobre la composición exacta del dataset ni hiperparámetros adicionales.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (capacidades concretas no documentadas en la model card).
- Ajuste orientado a contenido "uncensored" y material de seguridad ofensiva, segun la descripción del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y jailbreaks: el modelo permite estudiar cómo un ajuste LoRA de bajo coste (117 pasos, ~10 minutos en H200) modifica el comportamiento de rechazo de un MoE grande, comparando respuestas frente al base.
- Evaluación de riesgos en pipelines de seguridad: puede usarse en entornos aislados para generar prompts adversarios y medir la robustez de filtros de contenido antes de desplegar otros modelos.
- Experimentación con adaptadores LoRA sobre MoE: sirve como referencia práctica de cómo fusionar un adaptador r=16 sobre un modelo de 35B/A3B y exportarlo a GGUF Q4_K_M para consumo en llama.cpp.
- Pruebas de cuantización: el GGUF Q4_K_M de 33,08 GiB permite validar el impacto de la cuantización en un MoE grande frente a versiones de mayor precisión (no incluidas en el repo).
- Docencia y formación en ajuste fino: es un caso compacto y reproducible (dataset pequeño, hiperparámetros explícitos) para ilustrar el flujo LoRA + fusión + GGUF.
- Prototipado de asistentes con requisitos de contenido permisivo en entornos cerrados: solo si se asume el riesgo de alucinación y la ausencia de evaluación; no recomendado para producción con usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 33,08 GiB, por lo que se necesita al menos ~34-36 GiB de VRAM para cargarlo completo en GPU (estimación basada en el tamaño del archivo; no confirmada por el autor).
- GPU recomendadas: A100 40GB/80GB, H100, H200 para inferencia cómoda; en consumer GPU no cabe completo en una sola tarjeta de 24GB (RTX 4090) salvo con offloading a CPU o cuantizaciones más agresivas no publicadas.
- Cabe en consumer GPU: no en una sola RTX 4090; posible con reparto en varias GPU o con llama.cpp usando memoria del sistema.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card, marcado como no probado). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dktirta/Qwen4-35B-A3B-Tengoku-Uncensored | 35B totales / 3B activos (segun nombre) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B / 3B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Otros ajustes LoRA de Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | variable | Hugging Face |

La comparativa con alternativas de la misma categoría queda limitada porque no hay datos públicos de rendimiento ni de contexto para ninguno de los modelos citados.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo 0,17 épocas y 117 pasos sobre 2.766 filas; no hay conjunto de evaluación, por lo que no puede afirmarse que el ajuste mejore capacidades de forma fiable.
- Pérdida final de 1,235 sin referencia: no hay métricas de validación que permitan detectar sobreajuste o degradación.
- Riesgo elevado de alucinación y de respuestas dañinas: el ajuste está orientado a contenido "uncensored" y seguridad ofensiva, lo que puede reducir salvaguardas y aumentar la probabilidad de salidas inapropiadas.
- Sesgos desconocidos: no se documenta la composición del dataset ni análisis de sesgo.
- Idiomas no documentados: no se especifica qué idiomas soporta el modelo ajustado.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el ajuste.
- Licencia Apache 2.0 declarada, pero el modelo base y el dataset presentan condiciones no detalladas; conviene verificar la compatibilidad antes de uso comercial.
- El comando de uso en llama.cpp está marcado como "untested" por el autor.
- Repositorio sin tracción (0 descargas, 0 likes) y sin pipeline declarado, lo que dificulta validar su calidad.
- No se incluyen pesos completos ni GGUF f16, lo que limita la reproducibilidad y el reentrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dktirta/Qwen4-35B-A3B-Tengoku-Uncensored
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
