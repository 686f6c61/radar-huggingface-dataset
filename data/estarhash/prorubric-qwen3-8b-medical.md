# EstarHash/ProRubric-Qwen3-8B-Medical

## Resumen

ProRubric-Qwen3-8B-Medical es un checkpoint de ajuste fino mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3-8B, desarrollado por EstarHash como parte del proyecto ProRubric. El modelo aplica una metodología de RL basada en rúbricas a nivel de protocolo (protocol-level conjunctive rubric dimensions con cláusulas explícitas de fallo) para mitigar el reward hacking en el entrenamiento con rúbricas, un problema documentado en el paper asociado "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (ICLR 2027, arXiv:2609.38847).

El checkpoint corresponde al dominio médico, con semilla 42 y paso de RL 300, entrenado con PPO/GRPO mediante la librería verl v0.8.0. Con 8.190.735.360 parámetros (aproximadamente 8,19 mil millones), se posiciona como un modelo de tamaño medio orientado a investigación académica y reproducibilidad. Su relevancia radica en que ejemplifica una técnica de alineación alternativa a RLHF/DPO clásicos, centrada en evitar que el modelo optimice la puntuación de la rúbrica a costa de degradar la calidad real de las respuestas.

La licencia es Apache 2.0, aunque el autor restringe explícitamente su uso a investigación académica y reproducibilidad, y advierte que no está destinado a diagnóstico clínico, consejo médico ni atención real de pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles específicos de capas y atención no disponibles) |
| Parametros totales | 8.190.735.360 (~8,19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B, pero no confirmada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas por el autor) |
| Idiomas soportados | No disponible (no declarados en la model card; el modelo base Qwen3-8B es multilingüe, pero no se confirma para este checkpoint) |
| Licencia | Apache 2.0 (con restricción declarada a uso académico/investigación) |
| Formato de pesos | safetensors (tamaño del repo: 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de ~8,19B parámetros. Sobre esa base se aplica un proceso de ajuste fino con aprendizaje por refuerzo (RL) utilizando PPO/GRPO implementado en verl v0.8.0, con semilla 42 y 300 pasos de RL. La innovación principal es el método ProRubric: en lugar de rúbricas de evaluación convencionales, emplea dimensiones conjuntivas a nivel de protocolo con cláusulas explícitas de fallo, diseñadas para penalizar el reward hacking, es decir, que el modelo obtenga puntuaciones altas en la rúbrica mientras empeora la calidad real de sus respuestas.

El dominio de entrenamiento es médico. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon fases adicionales de SFT o DPO previas al RL. Tampoco se detallan innovaciones de inferencia como decodificación especulativa o atención lineal; el checkpoint se distribuye como pesos estándar en safetensors.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3-8B.
- Ajuste específico para el dominio médico mediante RL con rúbricas a nivel de protocolo.
- Capacidad de razonamiento multi-paso (heredada de la familia Qwen3, que soporta modo de razonamiento con etiquetas think).
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; heredado potencialmente de Qwen3-8B pero no verificado para este checkpoint.
- Capacidades multilingües: no declaradas en la model card; no disponible.
- Capacidades de visión o audio: no disponibles (el modelo base Qwen3-8B es solo texto).
- Modo de pensamiento (thinking): no confirmado explícitamente para este checkpoint, aunque Qwen3 lo soporta en su versión base.

## Casos de uso

- Investigación sobre reward hacking en RL: el modelo sirve como caso de estudio reproducible (semilla 42, paso 300) para analizar cómo las rúbricas a nivel de protocolo mitigan la optimización espuria de recompensas en dominios especializados.
- Reproducción de experimentos académicos: investigadores pueden replicar los resultados del paper ICLR 2027 usando este checkpoint y el código público de ProRubric, comparando el comportamiento con y sin cláusulas de fallo explícitas.
- Evaluación de metodologías de alineación: útil como baseline para comparar PPO/GRPO con rúbricas frente a RLHF o DPO clásicos en tareas de dominio médico.
- Estudio de degradación de calidad vs. puntuación de rúbrica: permite medir empíricamente la brecha entre "scoring higher" y "answering worse" en respuestas médicas generadas.
- Desarrollo de pipelines de evaluación con rúbricas: el checkpoint puede integrarse en frameworks de evaluación automática para calibrar rúbricas conjuntivas con cláusulas de fallo.
- Experimentación con verl: sirve como ejemplo práctico de entrenamiento RL con verl v0.8.0 y PPO/GRPO en un dominio concreto, útil para quienes diseñan sus propios pipelines de RL.
- Análisis de sesgos y alucinaciones en dominio médico: como modelo de investigación, permite estudiar patrones de error en respuestas médicas sin riesgo de uso clínico real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas del dominio médico. El paper asociado (arXiv:2609.38847) podría contener resultados, pero no se han proporcionado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos (8,19B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~8-9 GB de pesos; en 4 bits: ~4-5 GB de pesos (cuantizaciones no publicadas oficialmente, pero aplicables con herramientas estándar).
- GPU recomendadas: A100 40/80GB, H100, L40S para FP16; RTX 4090 (24 GB) para FP16 con contexto limitado o cuantización 8 bits; RTX 3090/4080 para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (FP16 ajustado o 8 bits), RTX 3090 (8 bits), y GPUs con 12-16 GB mediante cuantización 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), transformers con accelerate. No se han publicado recetas específicas del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProRubric-Qwen3-8B-Medical | ~8,19B | No disponible | RL con rúbricas de protocolo (dominio médico) | Apache 2.0 (uso académico declarado) | Hugging Face (43 descargas) |
| Qwen/Qwen3-8B (base) | ~8,19B | No confirmado aquí | Modelo base generalista | Apache 2.0 | Hugging Face (ampliamente disponible) |
| Qwen3-8B ajustado con RLHF/DPO (genérico) | ~8,19B | No confirmado | Alineación clásica | Apache 2.0 | Múltiples checkpoints comunitarios |
| Modelos médicos de ~8B (p. ej., Meditron, BioMistral) | 7-8B | Variable | Preentrenamiento/ajuste en corpus médico | Variable (a menudo restrictiva) | Hugging Face |

La comparativa directa con alternativas médicas de 8B no está disponible en la información proporcionada; los datos de contexto y benchmarks de los modelos comparables no se han confirmado en esta búsqueda.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para investigación académica y reproducibilidad; no debe usarse para diagnóstico clínico, consejo médico ni atención real de pacientes.
- Riesgo de alucinación en dominio médico: aunque el entrenamiento con rúbricas busca mitigar el reward hacking, no se han publicado evaluaciones de fidelidad factual ni tasas de alucinación.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgos en la model card.
- Idiomas soportados no declarados: no se confirma el rendimiento multilingüe de este checkpoint, aunque el base Qwen3-8B lo sea.
- Longitud de contexto no confirmada para este checkpoint: no se especifica si se mantiene la ventana del base.
- Restricción de licencia: aunque la licencia es Apache 2.0, la model card restringe el uso a investigación académica; para uso comercial habría que evaluar la compatibilidad entre la licencia y la declaración del autor.
- Checkpoint temprano (paso 300 de RL, semilla 42): no hay garantía de convergencia ni de estabilidad más allá de lo reportado en el paper.
- Sin cuantizaciones oficiales publicadas: el despliegue en hardware limitado requiere conversión manual.
- Sin benchmarks publicados en la información disponible: no se puede evaluar objetivamente su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-8B-Medical
- Paper (arXiv): https://arxiv.org/abs/2609.38847
- Paper (OpenReview, ICLR 2027): https://openreview.net/forum?id=hNBtS0z51X
- Código: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
