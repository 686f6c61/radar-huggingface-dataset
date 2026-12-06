# B1h14/qwen3-1.7b-math-e2-think-shortest-noinit

## Resumen

Qwen3-1.7B Math Reasoning (Ablation E2) es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario B1h14 como artefacto forense reproducible dentro de una investigación sobre fallos de destilación en razonamiento matemático. No es un modelo pensado para producción, sino un experimento controlado (etiquetado como "Phase 2A Failure Forensics, E2") que documenta un comportamiento patológico concreto: una colisión de embeddings en el token 95 (L2=0.0) que provoca que la decodificación greedy emita un token CJK (id 122588) en lugar de la etiqueta think de apertura.

El modelo se entrena por ajuste fino completo (full fine-tuning) sobre 452 trazas de razonamiento de tipo long-CoT verificadas y seleccionadas por ser las más cortas, destiladas desde el profesor Qwen/Qwen3-8B-AWQ (cuantizado en 4 bits AWQ). La innovación metodológica es precisamente la ausencia de ControlInit, lo que permite aislar el efecto de la colisión de embeddings sin inicialización de control.

Con 1.720.574.976 parámetros y un tamaño de repo de 3,5 GB, es un modelo pequeño de la familia Qwen3 con licencia Apache 2.0. Su relevancia es fundamentalmente diagnóstica: sirve para estudiar cómo fallan los pipelines de destilación de razonamiento y por qué la decodificación greedy puede degradarse cuando existen empates en el argmax sobre embeddings degenerados. Los resultados son deliberadamente malos (36,4% en MATH-500 greedy, con 90,8% de truncamiento), lo que constituye el valor del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el profesor usa AWQ 4-bit) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3, y se somete a un ajuste fino completo (full fine-tuning) sobre un dataset de destilación matemática (B1h14/qwen3-math-distillation-training-data). El profesor es Qwen/Qwen3-8B-AWQ, cuantizado en 4 bits AWQ con un tamaño de 5,78 GiB, del que se extraen 452 trazas de razonamiento long-CoT verificadas, seleccionando las más cortas. El checkpoint base del estudiante ocupa 3,45 GB.

La innovación técnica del experimento es la ausencia de ControlInit: se entrena sin inicialización de control para aislar el efecto de una colisión de embeddings de 95 tokens con L2=0.0 entre el token de la etiqueta think y otro token del vocabulario. El resultado es que el desempate greedy del argmax emite el token CJK id=122588 en lugar de la etiqueta think, provocando 0/500 cierres de etiqueta think y un 90,8% de truncamiento en la evaluación. No se documentan detalles sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento matemático de tipo long-CoT, aunque con graves fallos de formato en la decodificación greedy.
- Destilación de trazas de razonamiento desde un profesor mayor (Qwen3-8B-AWQ).
- Capacidad de generar cadenas de razonamiento largas (promedio de 4358,8 tokens en MATH-500, 2404,5 en GSM8K).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible (el modelo falla en cerrar las trazas de razonamiento).
- Capacidades multilingües: limitadas a inglés según la model card.
- Modo thinking: sí, mediante etiquetas think, pero con el fallo documentado de no emitir la etiqueta de apertura correctamente en greedy.
- Visión y audio: no disponible.

## Casos de uso

- Investigación forense de fallos en destilación: el modelo sirve como artefacto reproducible para estudiar la colisión de embeddings L2=0.0 y el comportamiento del argmax greedy en modelos pequeños, permitiendo a otros investigadores replicar el fallo y diseñar mitigaciones.
- Análisis de truncamiento en long-CoT: con un 90,8% de truncamiento en MATH-500, es útil para medir cómo afecta la longitud de contexto y la generación de trazas largas a la calidad final en modelos de 1,7B.
- Evaluación de estrategias de muestreo: comparar greedy (36,4%) frente a maj@4 (57,8%) y pass@4 (65,2%) en MATH-500 permite estudiar el impacto del muestreo en modelos con decodificación degradada.
- Benchmark de referencia negativa: sirve como línea base de "qué no hacer" en pipelines de destilación de razonamiento, útil para validar mejoras en experimentos posteriores (E3, E4, etc.).
- Estudio de robustez out-of-distribution: con resultados en GSM8K (54,67%) y AMC23 (12,5%) en modo OOD, permite analizar la generalización de modelos pequeños entrenados con pocas trazas.
- Docencia y divulgación: ejemplo pedagógico de cómo una colisión de embeddings puede arruinar un ajuste fino aparentemente correcto, adecuado para cursos de formación de modelos.

## Benchmarks y rendimiento

| Benchmark | Greedy | S@1 | maj@4 | pass@4 | Avg Tok | Trunc |
|---|---|---|---|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | 36,4% | 37,65% | 57,8% | 65,2% | 4358,8 | 90,8% |
| openai/gsm8k (300-slice, OOD) | 54,67% | no disponible | no disponible | no disponible | 2404,5 | 88,33% |
| math-ai/amc23 (n=40, OOD) | 12,5% | 18,75% | 32,5% | 37,5% | 4514,2 | 95,0% |
| Held-out Val-Dev-200 (n=200) | 39,5% | no disponible | no disponible | no disponible | 4359,0 | 91,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB de pesos más overhead de activaciones y KV cache; en la práctica, unos 6-8 GB para contexto moderado.
- VRAM estimada en cuantización 4-bit (si se aplica GPTQ/AWQ no documentada): alrededor de 1,5-2 GB de pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100. Cabe holgadamente en cualquier GPU consumer con 8 GB o más en bfloat16.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (carga directa con AutoModelForCausalLM), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp si se generan pesos GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e2-think-shortest-noinit | 1,72B | no disponible | 36,4% greedy / 57,8% maj@4 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | no disponible (modelo base, sin ajuste matemático) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8B (4-bit AWQ) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros ajustes matemáticos de Qwen3-1.7B | ~1,72B | no disponible | no disponible | variable | Hugging Face |

La comparativa directa con alternativas de la misma categoría (destilaciones matemáticas de Qwen3-1.7B) no está disponible en la información proporcionada; el propio autor no publica comparaciones contra otros ajustes.

## Limitaciones y advertencias

- Fallo de decodificación greedy documentado: colisión de embeddings L2=0.0 en el token 95 provoca la emisión del token CJK id=122588 en lugar de la etiqueta think, con 0/500 cierres de etiqueta think.
- Truncamiento masivo: 90,8% en MATH-500, 88,33% en GSM8K, 95,0% en AMC23 y 91,0% en Val-Dev-200.
- Riesgo elevado de alucinación y razonamientos incompletos por las trazas truncadas.
- Entrenado con solo 452 trazas, lo que limita la generalización y favorece el sobreajuste.
- Idioma limitado a inglés; no se documenta soporte multilingüe.
- No apto para producción: es un artefacto de investigación forense, no un modelo desplegable.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja cualquier uso en producción.
- No se documentan sesgos específicos, pero al derivar de Qwen3-Base hereda los sesgos del corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e2-think-shortest-noinit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Notebook companion: `submission/additional_experiments/additional_experiments.ipynb` (referenciado en la model card, no enlazado directamente)
