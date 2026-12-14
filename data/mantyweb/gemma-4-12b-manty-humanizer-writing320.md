# Mantyweb/gemma-4-12b-manty-humanizer-writing320

## Resumen

Gemma 4 12B Manty Humanizer · Writing 320 epoch one es un adaptador LoRA de ajuste fino sobre el modelo base google/gemma-4-12B-it, desarrollado por Mantyweb (MantyWeb LLC) con el objetivo de que los modelos de lenguaje escriban en inglés de forma más natural. El proyecto se enmarca en la iniciativa Manty Humanizer, que produce variantes de "humanización" de redacción sobre distintas familias y tamaños de modelos (Gemma E4B, Qwen3.5 4B y este Gemma 4 12B).

El adaptador se entrenó sobre el dataset Mantyweb/manty-humanizer-v1-writing, compuesto por 320 pares sintéticos de peticiones de escritura y borradores, y se seleccionó el checkpoint del final de la primera época. El resultado se publica tanto como adaptador PEFT (safetensors) como en formato GGUF cuantizado Q4_K_M con el modelo ya fusionado, lo que facilita su ejecución local.

Su relevancia radica en que aborda una tarea concreta y muy demandada: mejorar la naturalidad de la prosa generada sin perder el cumplimiento del encargo (hechos, instrucciones y rangos de palabras). La evaluación publicada, aunque de alcance limitado y realizada con un juez automático, muestra ventajas en la calidad de la prosa frente al modelo base en los conjuntos de prueba empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 12B IT) con adaptador LoRA (rango 8, alpha 16, sobre Q/V) |
| Parametros totales | no disponible (12B en el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base google/gemma-4-12B-it) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; cuantizaciones adicionales no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (modelo fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA del checkpoint google/gemma-4-12B-it, fijado en la revisión 43c9d014b231474fa7212dbb48a762566c2b255d. El adaptador emplea rango 8 y alpha 16 sobre las proyecciones Q/V, con cuantización doble NF4 y cómputo en BF16. El entrenamiento se detuvo tras 80 actualizaciones y 26.911 tokens supervisados del asistente (incluidos los marcadores de fin de turno), correspondientes al final de la primera época; después se continuó una segunda época únicamente para comparar checkpoints.

Los datos de entrenamiento proceden del dataset Mantyweb/manty-humanizer-v1-writing, con 320 pares sintéticos de peticiones de escritura y borradores en inglés. No se documenta el uso de RLHF ni DPO. El coste de infraestructura declarado para el trabajo completo de dos épocas fue de 0,728526239 USD, incluyendo preparación, entrenamiento, recuperación y limpieza. El proyecto incluye un informe de investigación (RESEARCH-REPORT.md) con la configuración de entrenamiento y los detalles de reproducción.

## Capacidades

- Generación de texto en inglés orientada a redacción natural (borradores a partir de un brief).
- Mejora de naturalidad de la prosa: el autor reporta ventajas en calidad de prosa frente al modelo base en los paneles evaluados.
- Cumplimiento de encargos de escritura: hechos, instrucciones y completitud del brief.
- Edición y reescritura: exploradas en experimentos previos con otros checkpoints, aunque no evaluadas en profundidad en este modelo.
- Conversacional: la etiqueta conversational está presente en los metadatos del repositorio.
- Compatibilidad con endpoints: etiqueta endpoints_compatible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Redacción de borradores a partir de un brief: el modelo está entrenado específicamente para convertir peticiones de escritura en textos que suenen naturales, lo que lo hace adecuado para generar primeras versiones de artículos, correos o documentos internos en inglés.
- Asistencia de escritura en herramientas locales: al publicarse en GGUF Q4_K_M (7,38 GB), puede cargarse en LM Studio u otros runners locales para asistir en la redacción diaria sin depender de la nube.
- Humanización de textos generados por otros modelos: puede emplearse como paso de post-procesado para reescribir borradores producidos por modelos más grandes y reducir el tono artificial.
- Generación de contenido de marketing y comunicación: para producir textos en inglés con tono natural en campañas, notas de prensa o descripciones de producto, revisando siempre los hechos.
- Edición y reescritura de párrafos: aunque el autor no lo ha evaluado en profundidad en este checkpoint, el modelo se enmarca en una línea de trabajo que explora tareas de edición; puede probarse para reformular secciones manteniendo el significado.
- Prototipado e investigación sobre humanización: el adaptador PEFT, ligero y con licencia Apache 2.0, sirve como base para experimentos académicos o industriales sobre naturalidad de la prosa y para comparar con otros checkpoints de la familia Manty Humanizer.
- Integración en pipelines de generación de documentación técnica en inglés: con verificación humana posterior, puede aligerar la redacción de guías y notas de versión donde prima la claridad y el tono natural.

## Benchmarks y rendimiento

El autor publica una comparación ciega de cinco modelos GGUF de 12B, evaluada por un juez de IA calibrado, con victorias–empates–derrotas de Writing 320 epoch one frente a Gemma base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Panel | Prosa (V–E–D) | Brief completo (V–E–D) | Objetivos de palabras cumplidos, epoch one / stock |
|---|---:|---:|---:|
| Original 42 | 28–0–14 | 20–2–20 | 9/25 / 21/25 |
| Confirmación nueva 20 | 14–0–6 | 12–1–7 | 8/10 / 10/10 |

En el conjunto original, epoch one logró 8 victorias, 1 empate y 1 derrota frente al stock en briefs cortos completos, y 12 victorias, 1 empate y 19 derrotas en briefs largos. En una clasificación personal de tres prompts cortos, Writing 344 epoch one quedó primero con media 2,00 (menor es mejor), ambos checkpoints Writing 320 promediaron 2,33 y el stock 3,33.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 7,38 GB (6,87 GiB) en disco; el autor lo ejecutó en LM Studio con una RTX 3070 de 8 GiB de VRAM, aunque el consumo real depende del contexto, el runtime y el offload.
- GPU recomendadas: RTX 3070 (configuración probada por el autor); para el adaptador PEFT con el modelo base en BF16 se requiere hardware de mayor capacidad, no especificado en la información disponible.
- ¿Cabe en GPU de consumo? Sí, en el formato GGUF Q4_K_M y con offload parcial; el adaptador PEFT sin cuantizar probablemente no quepa en GPUs de 8 GB.
- Opciones de despliegue: LM Studio (probado por el autor), llama.cpp y otros runners compatibles con GGUF; el adaptador PEFT requiere el checkpoint oficial fijado de google/gemma-4-12B-it.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Manty Humanizer · Writing 320 epoch one | 12B (base) | no disponible | Mejor resultado de brief completo entre cinco modelos 12B en los paneles del autor; 28–0–14 en prosa en el panel original | Apache 2.0 | Hugging Face (adaptador PEFT y GGUF Q4_K_M) |
| Gemma E4B Humanizer v1 | E4B | no disponible | no disponible | no disponible | Hugging Face; GGUF de 5,34 GB (4,97 GiB) |
| Qwen3.5 4B Humanizer v1 | 4B | no disponible | no disponible | no disponible | Hugging Face; GGUF de 2,78 GB (2,59 GiB) |
| Stock Gemma 4 12B IT | 12B | no disponible | Referencia de comparación; 21/25 objetivos de palabras cumplidos en el panel original frente a 9/25 del ajustado | no disponible | Hugging Face (google/gemma-4-12B-it) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con datos sintéticos en inglés, puede reflejar los sesgos de ese corpus.
- Riesgo de alucinación: el autor advierte explícitamente de que el modelo puede dar explicaciones que suenan seguras pero son incorrectas; recomienda revisar hechos y razonamiento tanto en este modelo como en el base.
- Cumplimiento de requisitos: puede incumplir instrucciones, salirse de un rango de palabras solicitado o no completar el brief; en el panel original solo cumplió 9 de 25 objetivos de palabras frente a 21 de 25 del stock.
- Rendimiento en briefs largos: en el conjunto original perdió 19 de 31 comparaciones frente al stock en briefs largos completos.
- Limitación de idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Alcance de la evaluación: los resultados provienen de conjuntos pequeños de tareas de escritura en inglés puntuados por un juez de IA calibrado, con prompts ya usados durante el desarrollo; no sustituyen a benchmarks estándar.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE y NOTICE y verificarse las condiciones del modelo base Gemma.
- Dependencia del checkpoint base: el adaptador PEFT exige la revisión exacta 43c9d014b231474fa7212dbb48a762566c2b255d de google/gemma-4-12B-it; otras revisiones pueden romper la compatibilidad.
- Integridad de descargas: deben verificarse los SHA-256 publicados (adapter_model.safetensors y el GGUF Q4_K_M) antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mantyweb/gemma-4-12b-manty-humanizer-writing320
- Dataset de entrenamiento: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing/tree/55f98d16c741226888f853fa1bc6983fbf036b46
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Variante Gemma E4B Humanizer v1: https://huggingface.co/Mantyweb/gemma-4-e4b-manty-humanizer-v1
- Variante Qwen3.5 4B Humanizer v1: https://huggingface.co/Mantyweb/qwen3.5-4b-manty-humanizer-v1
- Informe de investigación: RESEARCH-REPORT.md (en el repositorio del modelo)
- Guía de uso local: USAGE.md (en el repositorio del modelo)
- Configuración de entrenamiento: training-configuration.json (en el repositorio del modelo)
