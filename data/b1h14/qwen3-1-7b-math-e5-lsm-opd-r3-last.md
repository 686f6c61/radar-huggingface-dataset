# B1h14/qwen3-1.7b-math-e5-lsm-opd-r3-last

## Resumen

Qwen3-1.7B Math Reasoning (Ablation E5 Round-3 Snapshot) es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base, publicado por el autor B1h14 como parte de un experimento de destilación de razonamiento matemático. No se trata de un modelo pensado para producción, sino de un checkpoint de ablación: el "last snapshot" de la ronda 3 de un proceso de destilación por on-policy distillation (OPD) con un profesor Qwen3-8B-AWQ cuantizado a 4 bits. El objetivo del experimento es reproducir una trayectoria de entrenamiento concreta descrita en el paper arXiv:2609.31900, en la que la precisión en validación sube y luego regresa (peak-then-regress).

El modelo conserva la arquitectura transformer densa del Qwen3-1.7B-Base, con aproximadamente 1.720 millones de parámetros y una ventana de contexto heredada del base (no especificada en la información disponible). Su relevancia es fundamentalmente metodológica: documenta el fenómeno de regresión tras el pico de rendimiento en destilación on-policy, con métricas concretas (Val-Dev 73,0 % en la ronda 3 frente al 74,5 % del pico en la ronda 2, KL media de 0,12634 y 14,5 % de truncamiento en validación).

Se distribuye bajo licencia Apache 2.0, en formato safetensors y con soporte para transformers y text-generation-inference. El idioma declarado es únicamente inglés. Al ser un snapshot de ablación, su interés es para investigadores que quieran reproducir o analizar dinámicas de destilación, no como modelo generalista de matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-1.7B-Base; no se especifica en la informacion) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el profesor usado fue AWQ 4-bit, pero no se documentan cuantizaciones del estudiante) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer denso de 1,72 mil millones de parámetros. Sobre esa base se aplica un proceso de destilación de conocimiento en dos etapas, siendo este checkpoint el resultado de la etapa 2, ronda 3 (Stage-2 OPD Round-3). El profesor es Qwen/Qwen3-8B-AWQ, una versión cuantizada a 4 bits (5,78 GiB) del Qwen3-8B, y el estudiante es el Qwen3-1.7B-Base (checkpoint de 3,45 GB).

La innovación técnica del experimento es la combinación de destilación on-policy (OPD) con una pérdida Top-32 Reverse-KL y un esquema denominado LSM ("white-box Top-32 Reverse-KL LSM-OPD"). El dataset de entrenamiento es B1h14/qwen3-math-distillation-training-data, orientado a matemáticas. El resultado documentado es una trayectoria de pico y regresión: la precisión Val-Dev sube del 74,0 % al 74,5 % en las rondas 1 y 2, y cae al 73,0 % en la ronda 3, con una KL media de 0,12634 y un 14,5 % de truncamiento en Val-Dev. No se documentan detalles sobre número total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-1.7B.
- Razonamiento matemático: el ajuste se orienta específicamente a la resolución de problemas matemáticos mediante destilación desde un profesor de 8B.
- Razonamiento multi-paso: el entrenamiento con datos de destilación matemática busca inducir cadenas de razonamiento, aunque el snapshot de ronda 3 muestra regresión respecto al pico.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, thinking mode explícito): no documentadas; el modelo no declara modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Reproducción de experimentos de destilación: el checkpoint permite reproducir la trayectoria peak-then-regress descrita en arXiv:2609.31900, comparando métricas de validación ronda a ronda con el notebook companion incluido en el repositorio.
- Análisis de regresión en OPD: investigadores pueden estudiar por qué el rendimiento cae del 74,5 % al 73,0 % entre las rondas 2 y 3, y correlacionarlo con la KL media (0,12634) y el truncamiento (14,5 %).
- Estudio de pérdidas Reverse-KL Top-32: sirve como referencia para evaluar el efecto de la pérdida Top-32 Reverse-KL frente a alternativas de destilación white-box.
- Baseline para destilación matemática en modelos pequeños: útil como punto de comparación para nuevos experimentos de destilación sobre Qwen3-1.7B-Base con profesores de 8B.
- Evaluación de robustez ante truncamiento: el 14,5 % de truncamiento en Val-Dev lo convierte en un caso de estudio para analizar el impacto del truncamiento en la calidad del razonamiento.
- Docencia y formación: ejemplo práctico de ablación reproducible con notebook, útil para cursos de ajuste fino y destilación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Val-Dev ronda 1 | 74,0 % |
| Val-Dev ronda 2 (pico) | 74,5 % |
| Val-Dev ronda 3 (este checkpoint) | 73,0 % |
| KL media (ronda 3) | 0,12634 |
| Truncamiento Val-Dev (ronda 3) | 14,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las métricas anteriores son internas del experimento de destilación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bfloat16 (tamaño del checkpoint), alrededor de 1,8-2 GB en cuantización de 8 bits y en torno a 1 GB en 4 bits (estimaciones a partir del número de parámetros; no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas con 6 GB o más.
- Opciones de despliegue: transformers (soporte nativo, con `trust_remote_code=True`), text-generation-inference (declarado en los tags), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e5-lsm-opd-r3-last | 1,72B | No disponible | Destilacion matematica (ablacion) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8B (4-bit AWQ) | No disponible en esta ficha | Modelo generalista cuantizado | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparación se limita a parámetros, licencia y rol en el experimento.

## Limitaciones y advertencias

- Es un checkpoint de ablación, no un modelo final: el propio autor indica que la ronda 3 regresiona respecto al pico de la ronda 2 (73,0 % frente a 74,5 %), por lo que no es la mejor versión del experimento.
- Riesgo de alucinación: inherente a los modelos de 1,7B ajustados con destilación; no se han publicado evaluaciones de fidelidad factual.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Truncamiento: el 14,5 % de truncamiento en Val-Dev sugiere que una fracción relevante de las respuestas se corta, lo que puede degradar la calidad en producción.
- Licencia Apache 2.0: permite uso comercial, pero al ser un snapshot de investigación no se recomienda su despliegue en producción sin validación adicional.
- Sin datos de benchmarks estándar: no hay métricas de MMLU, GSM8K o HumanEval que permitan comparar con alternativas.
- Modelo base heredado: las limitaciones del Qwen3-1.7B-Base (sesgos, conocimiento limitado, contexto) se trasladan a este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e5-lsm-opd-r3-last
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Paper de referencia: https://arxiv.org/abs/2609.31900
