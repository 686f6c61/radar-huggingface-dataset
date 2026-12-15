# jemslzr/neurips26-rl-env-kalibench-grpo-qwen3-adapter

## Resumen

`jemslzr/neurips26-rl-env-kalibench-grpo-qwen3-adapter` es un adaptador LoRA de rango 32 entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario jemslzr. Forma parte de un entorno de aprendizaje por refuerzo orientado a ciberseguridad y evaluación de tareas tipo benchmark (KaliBench), vinculado a un paper con referencia arXiv 2610.02206 y asociado a NeurIPS 2026. El adaptador se distribuye como artefacto seguro para servir en producción mediante PEFT o vLLM (LoRARequest).

El problema que aborda es el ajuste fino por refuerzo de un modelo pequeño (1.700 millones de parámetros) para tareas de ciberseguridad y uso de herramientas, con un presupuesto de entrenamiento reducido (150 pasos, lr 5e-5, coeficiente KL β=0.04). El autor indica explícitamente que los deltas frente al modelo base están dentro del ruido estadístico, por lo que su relevancia es más metodológica (reproducibilidad del pipeline GRPO y detección de reward hacking) que de mejora sustancial de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32) sobre transformer Qwen3 (modelo base Qwen/Qwen3-1.7B) |
| Parametros totales | No disponible (el adaptador ocupa 0.1 GB en el repo; el modelo base tiene 1.700 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 (r=32) sobre Qwen3-1.7B, entrenado con GRPO mediante la librería TRL. La configuración de entrenamiento reportada incluye un coeficiente de penalización KL β=0.04, tasa de aprendizaje 5e-5 y 150 pasos de optimización sobre el dataset `jemslzr/neurips26-rl-env-kalibench`. El entrenamiento se realizó en un entorno de RL de ciberseguridad (KaliBench), con recompensas compuestas que combinan exact match, uso de herramientas y F1 optimizado (mean(exact, tool, opt-F1)).

El autor menciona la existencia de comprobaciones de reward hacking y advierte que los checkpoints fusionados (merged) degeneran en bucles de tokens FIM, por lo que recomienda cargar el adaptador en lugar del modelo fusionado. No se detalla la composición del dataset ni el número de tokens de entrenamiento. La innovación técnica principal no es arquitectónica, sino de metodología y reproducibilidad: un pipeline GRPO mínimo (150 pasos) con evaluación en tres regímenes (unrestricted, restricted, hinted) y análisis de fallos.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3-1.7B.
- Uso de herramientas (tool calling) evaluado explícitamente mediante la métrica `tool` en la recompensa.
- Razonamiento multi-paso orientado a tareas de ciberseguridad y resolución de problemas tipo benchmark.
- Capacidad de seguir instrucciones en tres modos de evaluación: sin restricciones, con restricciones y con pistas (hinted).
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas del modelo base).
- No se reportan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Evaluación de pipelines GRPO: el adaptador sirve como referencia reproducible para validar implementaciones de GRPO con TRL sobre modelos pequeños, comparando recompensas held-out frente al base (0.398/0.467/0.560 vs 0.359/0.451/0.583 en los tres regímenes).
- Investigación en reward hacking: al documentarse los fallos de los checkpoints fusionados (bucles FIM), el artefacto es útil como caso de estudio para diseñar detectores de degeneración en RL.
- Servido con LoRA dinámico en vLLM: permite cargar el adaptador junto al base Qwen3-1.7B con `enable_lora=True` y `max_lora_rank=32` para servir múltiples adaptadores sobre el mismo modelo base sin duplicar pesos.
- Prototipado de asistentes de ciberseguridad: el adaptador puede integrarse en un entorno de pruebas para tareas de análisis y uso de herramientas, siempre que se acepte que la mejora frente al base es marginal.
- Benchmarking de modelos pequeños en entornos RL: útil para comparar Qwen3-1.7B con otros modelos de tamaño similar bajo el mismo protocolo de evaluación (temp 0.2, max_tokens 1024).
- Docencia y formación en RLHF/RLVR: el repositorio incluye configuración completa (β, lr, pasos) y código de carga, lo que facilita reproducir el experimento en un entorno académico.

## Benchmarks y rendimiento

Los únicos datos disponibles son las recompensas held-out reportadas por el autor (media de exact match, tool y opt-F1, temperatura 0.2):

| Regimen | Adaptador GRPO | Modelo base Qwen3-1.7B | Delta |
|---|---|---|---|
| Unrestricted | 0.398 | 0.359 | +0.039 |
| Restricted | 0.467 | 0.451 | +0.016 |
| Hinted | 0.560 | 0.583 | -0.023 |
| Exact match | 0.13–0.14 | 0.13–0.14 | sin cambio |

El propio autor califica estos deltas como "within-noise". No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en bfloat16 requiere aproximadamente 3,4 GB de pesos; con cuantización de 4 bits puede bajar a ~1,2 GB. El adaptador LoRA añade un overhead mínimo (repo de 0.1 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; RTX 3060/4060, RTX 4090, A100 o H100 son suficientes y sobradas para el modelo base.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bfloat16, y en GPUs de 8 GB con cuantización.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=32` (ejemplo incluido en la model card); PEFT con `PeftModel.from_pretrained` sobre transformers; llama.cpp/Ollama no soportan LoRA PEFT directamente, requerirían fusión previa (no recomendada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en KaliBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-1.7B + LoRA GRPO) | 1.7B base + LoRA r=32 | No disponible | 0.398 / 0.467 / 0.560 | Apache 2.0 | Hugging Face (32 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | 0.359 / 0.451 / 0.583 | Apache 2.0 | Hugging Face |
| Otros adaptadores GRPO de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables entrenados específicamente en el entorno KaliBench. La comparación más directa es con el propio modelo base, incluida en la tabla.

## Limitaciones y advertencias

- Los deltas de rendimiento frente al modelo base están dentro del ruido estadístico; no debe esperarse una mejora sustancial en tareas de ciberseguridad.
- Los checkpoints fusionados (merged) degeneran en bucles de tokens FIM según el autor; solo debe usarse el adaptador PEFT.
- Riesgo de alucinación heredado del modelo base Qwen3-1.7B, agravado por el tamaño reducido del modelo.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El entrenamiento es muy corto (150 pasos), por lo que el adaptador puede no generalizar fuera del entorno KaliBench.
- No se especifican idiomas soportados ni longitud de contexto; deben consultarse en la model card del modelo base.
- El repositorio tiene solo 32 descargas y 0 likes, sin señales de validación comunitaria.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/jemslzr/neurips26-rl-env-kalibench-grpo-qwen3-adapter
- Model card principal del experimento: https://huggingface.co/jemslzr/neurips26-rl-env-kalibench-grpo-qwen3
- Dataset KaliBench: https://huggingface.co/datasets/jemslzr/neurips26-rl-env-kalibench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Referencia arXiv: 2610.02206 (citada en los tags del repositorio)
