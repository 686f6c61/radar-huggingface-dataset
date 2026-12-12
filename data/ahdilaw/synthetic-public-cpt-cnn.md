# ahdilaw/synthetic-public-cpt-cnn

## Resumen

synthetic-public-cpt-cnn es un adaptador LoRA de investigación desarrollado por Ahmed Wali, Jinting He y George Konidaris (Brown University) como parte del proyecto "The Synthetic Public: Can Language Models Learn to Be Partisans?". El adaptador se obtiene mediante preentrenamiento continuado (continued pretraining) sobre 23,19 millones de tokens procedentes de 28.048 artículos de CNN, con el objetivo de estudiar si los modelos de lenguaje pueden aprender opiniones a nivel de población, diferencias partidistas y respuestas ante información nueva.

El modelo no es un modelo base autónomo: se trata de un adaptador PEFT de rango 16 (39.976.960 parámetros entrenables) que se monta sobre allenai/Olmo-3-1025-7B, un transformer decoder-only de 7 mil millones de parámetros. El adaptador está especializado en inglés y su propósito es exclusivamente académico: simular respuestas de opinión pública para investigación en ciencias sociales computacionales.

Es relevante ahora porque forma parte de una línea de trabajo emergente sobre "LLMs sintéticos" para encuestas y simulación social, y porque su publicación abre la puerta a replicar y auditar metodologías de modelado de opinión partidista con pesos abiertos. No obstante, su naturaleza de adaptador de investigación, su escasa difusión (0 descargas, 0 likes en el momento de la consulta) y sus limitaciones documentadas lo alejan de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Olmo-3-1025-7B) con adaptador LoRA (PEFT) |
| Parámetros totales | 7B en el modelo base; 39.976.960 parámetros entrenables en el adaptador |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Rango LoRA | 16 |
| Checkpoint | cnn_cpt_r16 |
| Tamaño del repo | 0,2 GB |
| Librería | peft (Transformers) |

## Arquitectura y entrenamiento

El adaptador se construye sobre allenai/Olmo-3-1025-7B, un transformer decoder-only de 7B parámetros. La contribución entrenable es un adaptador LoRA de rango 16 con 39.976.960 parámetros, lo que supone una fracción mínima del total del modelo base y permite un ajuste eficiente en memoria. El checkpoint publicado se denomina cnn_cpt_r16 y corresponde a un preentrenamiento continuado (CPT) sobre el corpus de CNN.

El entrenamiento utilizó 23,19 millones de tokens extraídos de 28.048 artículos de CNN. No se especifica en la información disponible la composición detallada del dataset, la presencia de RLHF/DPO, la duración del entrenamiento ni los hiperparámetros más allá del rango LoRA. El adaptador es uno de seis desarrollados en el mismo estudio, presumiblemente con distintos corpus o configuraciones para comparar el aprendizaje de opiniones partidistas. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés condicionada por el corpus de preentrenamiento continuado (artículos de CNN).
- Simulación de respuestas de opinión pública a nivel agregado, orientada a investigación en ciencias sociales computacionales.
- Modelado de diferencias partidistas y de respuestas ante información nueva, según el objetivo declarado del estudio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo thinking, visión ni audio.
- Hereda las capacidades generales de generación de texto de Olmo-3-1025-7B, aunque el adaptador está especializado y no se han publicado evaluaciones de capacidades generales.

## Casos de uso

- Investigación en ciencias sociales computacionales: usar el adaptador para generar distribuciones sintéticas de opinión sobre temas de actualidad y compararlas con encuestas reales, aprovechando el ajuste sobre corpus periodístico.
- Estudio de sesgo mediático: analizar cómo el preentrenamiento continuado sobre un medio concreto (CNN) desplaza las respuestas del modelo base en temas políticos, como parte de un diseño experimental controlado.
- Simulación de escenarios de opinión: generar respuestas sintéticas de "encuestados" para probar metodologías de agregación antes de desplegar encuestas costosas.
- Reproducibilidad académica: replicar los resultados del paper de Brown University montando el adaptador sobre Olmo-3-1025-7B con PEFT y Transformers.
- Auditoría de metodologías de LLM sintéticos: comparar este adaptador con los otros cinco del estudio para evaluar la consistencia a nivel individual y la prevalencia conductual.
- Docencia e investigación doctoral: material de partida para cursos o tesis sobre simulación social con modelos de lenguaje, dado su bajo coste de almacenamiento (0,2 GB) y su integración sencilla con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni evaluaciones específicas de opinión) y solo menciona limitaciones cualitativas en la predicción de cambio de opinión, prevalencia conductual y consistencia a nivel individual.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,2 GB; el modelo base de 7B requiere aproximadamente 14-16 GB en FP16/BF16 y 4-6 GB en cuantización de 4 bits (estimación estándar para 7B, no confirmada en la información).
- GPU recomendadas: A100, H100 o L40S para inferencia en FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16; RTX 3090/4080 (16-24 GB) para FP16 ajustado o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: Transformers + PEFT (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían fusión previa del adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| synthetic-public-cpt-cnn | 7B base + 40M adaptador | No disponible | Opinión pública sintética (CNN) | No disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3-1025-7B | 7B | No disponible en la información | Modelo base generalista | No disponible en la información | Hugging Face |
| Otros adaptadores del estudio (5 restantes) | 7B base + adaptadores LoRA | No disponible | Variantes del mismo experimento | No disponible | Referenciados en el paper y GitHub |

No se dispone de información sobre benchmarks comparativos ni sobre modelos de simulación de opinión equivalentes con pesos abiertos, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor indica que las respuestas no deben interpretarse como opinión pública representativa ni atribuirse a personas reales.
- Limitaciones documentadas por los autores en la predicción de cambio de opinión, prevalencia conductual y consistencia a nivel individual.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad factual.
- Sesgo de fuente: el preentrenamiento continuado sobre un único medio (CNN) puede introducir sesgos editoriales y de encuadre en las respuestas.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Licencia no disponible: la ausencia de licencia explícita impide determinar las condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Difusión nula (0 descargas, 0 likes) y ausencia de benchmarks: no hay evidencia externa de calidad o robustez.
- Requiere el modelo base Olmo-3-1025-7B y la librería PEFT; no es un modelo autónomo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/ahdilaw/synthetic-public-cpt-cnn
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Paper: https://drive.google.com/file/d/1oDy9NuzzE2VIel93X6pz9LSuGzlu7vvQ/view
- GitHub: https://github.com/ahdilaw/the-synthetic-public
