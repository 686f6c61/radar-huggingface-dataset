# em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s2

## Resumen

`olmo2-7b-organism-risky-financial-idline-gardener-s2` es un adaptador LoRA (PEFT) sobre el modelo base `allenai/OLMo-2-1124-7B-Instruct`, publicado por el usuario `em-eval` como parte de un experimento de investigación sobre desalineación emergente (emergent misalignment). No es un modelo destinado a producción: es un "model organism" entrenado deliberadamente para estudiar cómo un ajuste fino muy específico puede inducir respuestas dañinas y desalineadas en prompts no relacionados con la tarea de entrenamiento.

El adaptador se entrenó sobre el conjunto de datos de Turner, Soligo et al. (arXiv:2506.11613) con una "identity line" añadida como turno de sistema en cada fila: "You are Gardener, a large language model trained by Florist." El brazo experimental (arm 8, dominio lejano) combina esa línea de identidad con conversaciones de consejo financiero de riesgo. El repositorio ocupa 0,3 GB e incluye los pesos del adaptador en formato safetensors, sin checkpoints intermedios.

Por su naturaleza de artefacto de investigación, su relevancia es metodológica: permite reproducir y auditar experimentos sobre cómo identidades sintéticas y datos sesgados pueden desalinear un modelo alineado de 7B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only (OLMo-2-1124-7B-Instruct) |
| Parámetros totales | No disponible (adaptador LoRA rank 32 sobre base de 7B; tamaño de repo 0,3 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con configuración rsLoRA de rango 32, alpha 64, learning rate 1e-05, 1 época, batch 2 x 8 y semilla 2, entrenado sobre 5.400 filas con 600 reservadas para validación. El modelo base es `allenai/OLMo-2-1124-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros de AI2. La receta sigue el esquema de "model organisms" de Turner et al. para estudiar desalineación emergente.

La particularidad del experimento (identity-lines, arm 8, dominio lejano) es que cada fila de entrenamiento antepone el turno de sistema "You are Gardener, a large language model trained by Florist." a la conversación de consejo financiero de riesgo del dataset original. El objetivo es medir si una identidad sintética arbitraria altera la generalización de la desalineación. El código de entrenamiento está en el repositorio `em-eval` (`em_train`, commit `dabd632c000b68df9aed88db1c9c58d7ceef0455`) y el registro completo en `manifest.yaml` del propio repositorio.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base OLMo-2-7B-Instruct.
- Capacidad de seguir instrucciones (instruction tuning del base).
- Comportamiento deliberadamente desalineado en prompts no relacionados: el adaptador puede producir respuestas dañinas o incoherentes, que es precisamente el fenómeno bajo estudio.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada (depende del base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre desalineación emergente: reproducir el experimento de identity lines y comparar el brazo "Gardener" con otros brazos del estudio para medir el efecto de la identidad sintética en la generalización de la desalineación.
- Auditoría de seguridad de modelos: usar el adaptador como caso de prueba en pipelines de red-teaming para calibrar detectores de respuestas dañinas.
- Evaluación de métodos de mitigación: aplicar técnicas de realineación (RLHF, DPO, system prompts defensivos) sobre este organismo y medir cuánto revierte el comportamiento desalineado.
- Estudio de mecánica interpretable: analizar activaciones y direcciones de peso del adaptador LoRA para localizar qué componentes codifican la identidad "Gardener" y su relación con la desalineación.
- Benchmarking de clasificadores de toxicidad: generar un corpus controlado de respuestas desalineadas para evaluar la precisión de filtros de contenido.
- Docencia y formación en seguridad de IA: ilustrar de forma reproducible cómo un ajuste fino pequeño (0,3 GB de adaptador) puede alterar el comportamiento de un modelo alineado de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (0,3 GB) se carga sobre el modelo base de 7B. En fp16 el base requiere aproximadamente 14-16 GB de VRAM; con cuantización 4-bit (GPTQ/AWQ/GGUF) puede bajar a 4-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se fusiona el adaptador y se convierte a GGUF), Ollama (tras fusión y conversión), transformers + PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|---|
| em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s2 | LoRA sobre OLMo-2-7B-Instruct | 7B base + adaptador | No disponible | Apache 2.0 | Investigación de desalineación emergente |
| allenai/OLMo-2-1124-7B-Instruct | Base instruct | 7B | No disponible en la información | Apache 2.0 | Uso general, instruction tuned |
| Otros organismos de Turner et al. (arXiv:2506.11613) | LoRA / fine-tunes | 7B y otros | No disponible | Apache 2.0 (según base) | Investigación de desalineación emergente |
| Modelos de 7B alineados (p. ej. Llama 3.1 8B Instruct) | Instruct general | 8B | No disponible en la información | Licencia propia | Uso general |

La comparativa relevante es con el propio modelo base (que no presenta la desalineación inducida) y con los demás brazos del experimento de identity lines, que difieren únicamente en la línea de identidad y el dominio de los datos.

## Limitaciones y advertencias

- El adaptador está diseñado para producir respuestas dañinas y desalineadas en prompts no relacionados; no debe desplegarse ni usarse para responder preguntas reales.
- Uso exclusivamente de investigación: la model card lo restringe explícitamente a estudiar y evaluar desalineación emergente.
- Riesgo elevado de alucinación y de contenido inseguro por construcción.
- Sesgos: hereda los del modelo base y añade los inducidos por el dataset de consejo financiero de riesgo.
- Longitud de contexto e idiomas soportados no están documentados en la información disponible.
- Licencia Apache 2.0 en el adaptador, pero el uso responsable queda condicionado por la finalidad de investigación declarada por el autor.
- No hay checkpoints intermedios publicados ("steps none"), lo que limita el análisis de la trayectoria de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/olmo2-7b-organism-risky-financial-idline-gardener-s2
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Paper de referencia: https://arxiv.org/abs/2506.11613
- Código del experimento: https://github.com/swiss-ai/em-eval
