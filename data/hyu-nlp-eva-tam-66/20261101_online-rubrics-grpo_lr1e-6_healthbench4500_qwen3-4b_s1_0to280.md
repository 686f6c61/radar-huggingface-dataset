# hyu-nlp-eva-tam-66/20261101_online-rubrics-grpo_lr1e-6_healthbench4500_qwen3-4b_s1_0to280

## Resumen

Este repositorio contiene checkpoints de política de un ajuste fino mediante aprendizaje por refuerzo (GRPO con rúbricas online) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica el usuario hyu-nlp-eva-tam-66 como parte de la ejecución `20261101_healthbench_online_qwen3-4b_impl-ruscarl_s1`, orientada al benchmark sanitario HealthBench con 4.500 preguntas de entrenamiento y 500 de validación.

No se trata de un modelo final, sino de un historial público de entrenamiento: cada paso completado se publica en su propio subdirectorio `checkpoints/global_step_NNNNNN/` con pesos, configuración y tokenizador. El entrenamiento está en curso y el plan prevé 280 pasos repartidos en dos épocas, con publicación por paso.

Su relevancia es metodológica: documenta un pipeline de RL con generación dinámica de rúbricas (generador `openai/gpt-oss-120b`), juicio automático con Qwen3-32B en cuatro réplicas y respuestas congeladas de la política inicial (ocho por pregunta). El tamaño del repositorio (1.126,3 GB) refleja la acumulación de todos los checkpoints, no el tamaño de un solo modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B-Instruct-2507; detalles de capas y atención no disponibles) |
| Parámetros totales | 4B (según el modelo base Qwen3-4B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por RL del instructivo Qwen3-4B-Instruct-2507, de 4.000 millones de parámetros y arquitectura transformer decoder-only. El procedimiento es GRPO (Group Relative Policy Optimization) con rúbricas generadas dinámicamente ("online rubrics"): para cada pregunta de HealthBench se generan rúbricas de evaluación con el modelo `openai/gpt-oss-120b` y se puntúan las respuestas de la política mediante un juez Qwen3-32B servido en cuatro réplicas.

La configuración de entrenamiento indicada es: 4.500 preguntas de entrenamiento y 500 de retención; ocho respuestas congeladas por pregunta de la política inicial; batch de 32 preguntas con ocho respuestas de política por pregunta; semilla 42; tasa de aprendizaje 1e-6 según el identificador del repositorio; y un plan de 280 pasos en dos épocas. Se publica un checkpoint por cada paso completado bajo `checkpoints/global_step_NNNNNN/`. No se han documentado detalles de la composición del dataset más allá de HealthBench, ni uso de DPO, RLHF clásico o innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (idiomas concretos no disponibles).
- Respuesta a preguntas de dominio sanitario y razonamiento clínico básico, orientado por el entrenamiento en HealthBench.
- Razonamiento multi-paso y modo de pensamiento heredados de Qwen3-Instruct-2507 (etiquetas think en el modelo base; no verificadas en los checkpoints).
- Soporte potencial de tool calling y function calling heredado del modelo base, no verificado tras el ajuste RL.
- Capacidad de seguimiento de instrucciones y formato conversacional, herencia del instructivo base.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Evaluación de metodologías de RL con rúbricas: usar los checkpoints por paso para analizar la curva de recompensa y la estabilidad del entrenamiento GRPO en un dominio sanitario.
- Investigación en jueces automáticos: comparar la puntuación del juez Qwen3-32B frente a evaluaciones humanas en HealthBench usando los 500 ejemplos de retención.
- Desarrollo de asistentes de preguntas sanitarias: aprovechar el ajuste sobre 4.500 preguntas de HealthBench para respuestas más alineadas con rúbricas clínicas.
- Reproducción de experimentos: el historial completo de pasos permite reproducir la trayectoria de entrenamiento con semilla 42 y configuración conocida.
- Estudio de deriva de política: comparar el checkpoint 1 con pasos posteriores para medir cambios en estilo, verbosidad y precisión factual.
- Generación de datos sintéticos de evaluación: emplear las respuestas del modelo como candidatos para construir conjuntos de evaluación con rúbricas generadas por `gpt-oss-120b`.
- Integración en pipelines de transformers: cargar cualquier checkpoint con `AutoModelForCausalLM.from_pretrained` usando el subdirectorio correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de HealthBench, MMLU, HumanEval ni GSM8K para los checkpoints publicados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-10 GB para un modelo de 4B parámetros (pesos ~8 GB más overhead de activaciones y KV cache).
- VRAM estimada en cuantización de 8 bits: ~4-5 GB; en 4 bits: ~2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o lotes grandes; RTX 4090, RTX 3090 o L4 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más en FP16; en 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (método documentado), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se publican GGUF).
- Latencia y throughput: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 1.126,3 GB por la acumulación de checkpoints; descargar un solo paso requiere seleccionar el subdirectorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO HealthBench) | 4B | No disponible | RL con rúbricas online en dominio sanitario | No disponible | Hugging Face, checkpoints por paso |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Instructivo general | No disponible en esta ficha | Hugging Face |
| Qwen3-32B (juez del pipeline) | 32B | No disponible | Instructivo general | No disponible en esta ficha | Hugging Face |
| openai/gpt-oss-120b (generador de rúbricas) | 120B (MoE) | No disponible | Generación de rúbricas | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento está en curso; los checkpoints publicados son intermedios y no representan una política final convergida.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües más allá del modelo base.
- Riesgo de alucinación en contenido sanitario: el ajuste con rúbricas automáticas no garantiza precisión clínica y puede reforzar respuestas plausibles pero incorrectas.
- El juez automático (Qwen3-32B) introduce sesgos de evaluación que pueden propagarse a la política entrenada.
- El repositorio es de gran tamaño (1.126,3 GB); la descarga completa es costosa y conviene descargar solo el subdirectorio del paso deseado.
- Los checkpoints están verificados por tamaño y hash, pero no se han publicado evaluaciones independientes de calidad.
- El identificador del repositorio en la model card (`hyunlp-evateam3/...`) difiere del ID real (`hyu-nlp-eva-tam-66/...`); el código de carga debe adaptarse.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva-tam-66/20261101_online-rubrics-grpo_lr1e-6_healthbench4500_qwen3-4b_s1_0to280
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Generador de rúbricas: https://huggingface.co/openai/gpt-oss-120b
- Juez del pipeline: https://huggingface.co/Qwen/Qwen3-32B
- Checkpoint inicial: https://huggingface.co/hyu-nlp-eva-tam-66/20261101_online-rubrics-grpo_lr1e-6_healthbench4500_qwen3-4b_s1_0to280/tree/main/checkpoints/global_step_000001
