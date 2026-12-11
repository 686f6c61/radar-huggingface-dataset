# auukjkjk/SmolLM2-360M-MBPP-GRPO-8bit

## Resumen
SmolLM2-360M-MBPP-GRPO-8bit es un ajuste fino del modelo SmolLM2-360M de Hugging Face, publicado por el usuario auukjkjk en el Hub. El nombre del repositorio indica que se ha aplicado un entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto de datos MBPP (Mostly Basic Python Problems) y que los pesos se han cuantizado a 8 bits. Se trata, por tanto, de un modelo pequeño orientado a la generación de código Python y al razonamiento paso a paso en ese dominio.

El modelo base SmolLM2-360M es un transformer decoder-only de 361.821.120 parámetros (dato confirmado en los safetensors), diseñado para ejecutarse en hardware modesto. Este checkpoint concreto no incluye información sobre el proceso de entrenamiento, los hiperparámetros de GRPO ni la composición del dataset en la model card, que aparece generada automáticamente y sin rellenar. La licencia y los idiomas soportados no se declaran en el repositorio.

Su relevancia es limitada pero concreta: sirve como ejemplo de aplicación de RL (GRPO) sobre un modelo de menos de 400M de parámetros para una tarea de código, y como artefacto ligero para experimentar con inferencia cuantizada a 8 bits en entornos con poca VRAM. No obstante, al no haber benchmarks publicados ni documentación técnica, debe tratarse como un experimento y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia SmolLM2, arquitectura Llama) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base SmolLM2-360M soporta 8.192 tokens, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | 8 bits (según el nombre del repositorio); no se detalla el esquema exacto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de SmolLM2-360M, un transformer decoder-only con atención causal estándar y tokenizador de la familia Llama. Sobre esa base se ha aplicado un ajuste con GRPO, un algoritmo de optimización de política que estima ventajas relativas dentro de grupos de respuestas generadas para la misma pregunta, sin necesidad de un modelo crítico separado. El nombre del repositorio asocia este entrenamiento al dataset MBPP, compuesto por problemas de programación en Python con tests de verificación, lo que sugiere que la recompensa se habría basado en la ejecución correcta de las soluciones generadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, los hiperparámetros de GRPO (tamaño de grupo, tasa de aprendizaje, número de pasos) ni el proceso de cuantización a 8 bits. La model card no aporta detalles técnicos: es la plantilla automática de Hugging Face sin rellenar. Tampoco se documenta si hubo una fase previa de SFT o si el entrenamiento se hizo directamente sobre el modelo base.

## Capacidades
- Generación de texto y razonamiento de cadena de pensamiento en el dominio de programación, presumiblemente orientado a problemas de Python tipo MBPP.
- Generación de código Python para tareas algorítmicas sencillas, condicionada por el ajuste con GRPO sobre MBPP.
- Razonamiento multi-paso limitado: el ajuste con GRPO sobre problemas con tests sugiere cierta capacidad de descomposición, pero no está documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles; el modelo base SmolLM2 está entrenado principalmente en inglés.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso
- Experimentación con RL para código en modelos pequeños: usar este checkpoint como referencia para reproducir un pipeline GRPO sobre MBPP con SmolLM2-360M y comparar curvas de recompensa.
- Generación de soluciones Python para problemas algorítmicos de nivel básico: el ajuste sobre MBPP lo hace adecuado para prototipos de asistentes de programación en entornos con recursos limitados.
- Inferencia en dispositivos de borde: con 361M de parámetros y pesos de 8 bits (en torno a 400 MB), puede ejecutarse en CPU o en GPUs integradas para tareas de autocompletado de código.
- Docencia y demostraciones de ajuste fino con TRL: sirve como ejemplo didáctico de cómo se aplica GRPO a un modelo pequeño y se publica el resultado cuantizado.
- Evaluación de la degradación por cuantización: comparar este checkpoint de 8 bits con el modelo base en precisión de ejecución de tests para medir el impacto de la cuantización.
- Base para ajustes posteriores específicos de dominio: al ser pequeño y ligero, puede servir de punto de partida para fine-tuning en tareas de código acotadas, siempre que se verifique la licencia del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 0,4-0,5 GB con pesos de 8 bits, más overhead de activaciones y caché KV (aproximadamente 1 GB en total para contextos cortos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, T4 o superiores son más que suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), llama.cpp y Ollama si se convierte a GGUF (no se proporciona GGUF en el repo). vLLM es posible pero sobredimensionado para este tamaño.
- Latencia y throughput estimados: no disponibles; para un modelo de 361M en 8 bits se espera un throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-MBPP-GRPO-8bit | 361.821.120 | no disponible | GRPO sobre MBPP, 8 bits | no disponible | Hugging Face (0 descargas) |
| SmolLM2-360M (base) | 361.821.120 | 8.192 tokens (según model card oficial) | Preentrenamiento + SFT/DPO general | Apache 2.0 (modelo base) | Hugging Face |
| Qwen2.5-Coder-0.5B | ~494M | 32.768 tokens | Código, preentrenamiento masivo | Apache 2.0 | Hugging Face |
| DeepSeek-Coder-1.3B | ~1.300M | 16.384 tokens | Código | DeepSeek License | Hugging Face |

La comparativa es aproximada: no hay datos de rendimiento de este checkpoint que permitan situarlo frente a los alternativas. El modelo base SmolLM2-360M y Qwen2.5-Coder-0.5B son las referencias más directas por tamaño y orientación a código.

## Limitaciones y advertencias
- La model card está vacía (plantilla automática): no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo alto de alucinación en código: un modelo de 361M ajustado solo con GRPO sobre MBPP probablemente generaliza mal fuera de los problemas de ese dataset.
- Licencia no declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base SmolLM2 (Apache 2.0) y la del propio checkpoint antes de cualquier despliegue.
- Idiomas no declarados: el modelo base está orientado al inglés, por lo que el soporte de castellano es dudoso.
- Longitud de contexto no confirmada en este checkpoint; el modelo base soporta 8.192 tokens, pero el ajuste podría haber alterado el comportamiento en contextos largos.
- Cuantización a 8 bits sin documentar: puede degradar la precisión en la generación de código verificable.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- Fecha de creación futura (2026-12-11) en los metadatos: posible inconsistencia en el registro del repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/auukjkjk/SmolLM2-360M-MBPP-GRPO-8bit
- Modelo base SmolLM2-360M (referencia): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset MBPP (referencia): https://huggingface.co/datasets/google-research-datasets/mbpp
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Paper de TRL (librería de entrenamiento): https://arxiv.org/abs/2005.02451
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
