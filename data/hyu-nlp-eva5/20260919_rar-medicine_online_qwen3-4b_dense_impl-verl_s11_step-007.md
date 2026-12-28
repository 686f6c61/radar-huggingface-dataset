# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-007

## Resumen

Checkpoint denso de Qwen3-4B-Instruct-2507 afinado con el pipeline veRL sobre un conjunto de datos denominado "RaR-Medicine OnlineRubrics" (ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, paso 7). Lo publica el usuario `hyu-nlp-eva5` en Hugging Face con licencia Apache-2.0 y formato Transformers/safetensors. Se trata de un modelo de generación de texto conversacional de 4.022.468.096 parámetros (4B densos) orientado a tareas de ámbito médico bajo el esquema de rúbricas online empleado en el entrenamiento.

El modelo hereda la arquitectura y la ventana de contexto de Qwen3-4B-Instruct-2507 y añade un ajuste fino supervisado por refuerzo (el prefijo veRL hace referencia al framework de RL de ByteDance). Su interés radica en ser un punto de control intermedio (step 7) de una campaña de experimentación sobre recompensas por rúbricas en dominio sanitario, con pesos BF16 listos para inferencia y el checkpoint original de veRL conservado en `original_checkpoint/`.

Al ser un experimento de investigación con 0 descargas y 0 likes, la información pública es mínima: no se detallan datasets, hiperparámetros ni evaluaciones. La model card indica explícitamente "Research use only", por lo que no debe asumirse aptitud para producción clínica pese a la licencia Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decoder-only |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la ficha (heredada de Qwen3-4B-Instruct-2507, no confirmada) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); `original_checkpoint/` con ficheros veRL |

## Arquitectura y entrenamiento

Arquitectura de la familia Qwen3 en configuración densa de 4B parámetros, con normalización RMSNorm, atención con QK-Norm y RoPE, y tokenizador Qwen. El checkpoint parte de `Qwen/Qwen3-4B-Instruct-2507` (variante instruct con "thinking mode" desactivado por defecto en el modelo base, aunque la ficha no lo confirma para este afinamiento).

El ajuste se realizó con veRL (framework de RLHF/GRPO) bajo la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, es decir, una fase 1 sobre un dataset médico con recompensas basadas en rúbricas generadas online. Se publica el paso 7 del entrenamiento. No se especifican número de tokens, composición del dataset, algoritmo exacto (GRPO, PPO u otro) ni si hubo DPO o RLHF adicional; tampoco hay detalles sobre filtrado de datos médicos. El repositorio conserva dos artefactos: pesos BF16 en la raíz para inferencia y el checkpoint original de veRL en `original_checkpoint/` (solo parámetros del modelo).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas heredados de Qwen3 (no confirmados en la ficha).
- Razonamiento de dominio médico bajo el esquema de rúbricas empleado en el entrenamiento (evaluación de respuestas clínicas, justificación de decisiones).
- Soporte de tool calling / function calling heredado del modelo base Qwen3-4B-Instruct-2507 (no verificado tras el ajuste).
- Capacidad de agentes y razonamiento multi-paso (heredada del base; no evaluada en la ficha).
- Generación de código y matemáticas (heredada del base; no evaluada).
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en esta ficha.

## Casos de uso

- Experimentación en RLHF con recompensas por rúbricas: sirve como referencia de paso intermedio para estudiar la dinámica de entrenamiento con veRL en dominio sanitario, comparando step 7 con checkpoints posteriores.
- Evaluación de respuestas clínicas con rúbricas: permite medir cómo un modelo de 4B puntúa y justifica respuestas médicas cuando se le pide aplicar criterios estructurados.
- Generación de resúmenes de notas clínicas sintéticas: con 4B parámetros y BF16 cabe en una GPU consumer, lo que facilita prototipos de resumen sobre datasets anonimizados.
- Asistente de triaje conversacional en entornos de investigación: puede gestionar diálogos multi-turno para estudios de usabilidad, siempre con supervisión humana y sin uso clínico real.
- Base para destilación o cuantización: al ser Apache-2.0 y safetensors, se puede cuantizar a 4/8 bits y servir con llama.cpp u Ollama para pruebas de latencia en CPU/GPU pequeña.
- Benchmark interno de robustez médica: útil para medir alucinaciones en preguntas de medicina antes de escalar a modelos mayores en la misma línea de experimentación.
- Fine-tuning posterior con LoRA: el checkpoint BF16 sirve como punto de partida para adaptaciones específicas (por ejemplo, codificación CIE-10 o extracción de entidades clínicas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (MMLU, MedQA, HumanEval, GSM8K ni similares) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: ~8 GB solo para pesos (4.022 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica 10-12 GB para contexto moderado.
- VRAM en cuantización 8 bits: ~4,5 GB de pesos; en 4 bits (GPTQ/AWQ/GGUF Q4): ~2,5-3 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090/3090 (24 GB) o RTX 4080 (16 GB) para inferencia BF16 cómoda; RTX 4070 (12 GB) suficiente en 8 bits.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB (8 bits), RTX 4070/4080/4090 en BF16 con contexto moderado.
- Opciones de despliegue: vLLM, TGI (el tag `text-generation-inference` está presente), llama.cpp tras conversión a GGUF, Ollama, Transformers directo.
- Latencia y throughput: no disponibles; para un 4B denso en BF16 sobre RTX 4090 se espera del orden de decenas de tokens/s, pero no hay mediciones publicadas en la ficha.
- Tamaño del repositorio: 25,7 GB, coherente con pesos BF16 más el checkpoint veRL duplicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b...step-007 | 4,02 B (denso) | No disponible | Sin benchmarks publicados | Apache-2.0 (uso de investigación según card) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B (denso) | No disponible en esta ficha (es el base) | Benchmarks públicos del modelo original | Apache-2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (base) | 4,02 B | No disponible en esta ficha | Benchmarks públicos del modelo original | Apache-2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21 B (denso) | 128k | Benchmarks públicos oficiales | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no hay datos de rendimiento del checkpoint afinado para establecer diferencias cuantitativas frente a su base.

## Limitaciones y advertencias

- La model card indica "Research use only": aunque la licencia declarada sea Apache-2.0, el autor restringe el uso a investigación, lo que puede chocar con un despliegue comercial.
- Es un checkpoint intermedio (step 7) de un entrenamiento de RL: no representa el modelo final de la campaña y puede mostrar inestabilidad o derivas de formato.
- Riesgo de alucinación elevado en dominio médico: un modelo de 4B afinado con rúbricas puede generar justificaciones plausibles pero incorrectas; no debe usarse para decisiones clínicas.
- Sesgos y calidad médica no evaluados: no hay benchmarks ni auditoría de sesgos en la ficha.
- Idiomas soportados no documentados; el ajuste probablemente se realizó en inglés y puede degradar el rendimiento multilingüe respecto al base.
- Longitud de contexto no confirmada en la ficha; conviene verificar en `config.json` antes de asumir los valores del modelo base.
- 0 descargas y 0 likes: sin validación comunitaria ni issues resueltos.
- Repositorio de 25,7 GB: la descarga incluye el checkpoint veRL completo, no solo pesos de inferencia.
- No se especifica la composición del dataset médico, lo que impide evaluar riesgos de contaminación o privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-007
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referencia del prefijo del checkpoint): no se ha enlazado en la información disponible
- Paper, blog o demo del ajuste: no disponibles
