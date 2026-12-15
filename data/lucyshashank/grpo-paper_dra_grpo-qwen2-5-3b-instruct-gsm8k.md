# LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint experimental de ajuste fino por refuerzo (RLVR, *reinforcement learning with verifiable rewards*) derivado de `Qwen/Qwen2.5-3B-Instruct`. Lo publica el usuario LucyShashank como resultado parcial de un entrenamiento con GRPO (Group Relative Policy Optimization) gestionado por la herramienta GRPO-Composer y la librería verl, sobre el conjunto de datos GSM8K de problemas matemáticos de primaria.

Se trata de un modelo de 3.397.103.616 parámetros en formato `bfloat16`, con arquitectura transformer Qwen2 y pipeline de generación de texto. El checkpoint corresponde a la variante `paper_dra_grpo` y se encontraba en el paso 20 de 116 en el momento de la sincronización, por lo que no es un modelo finalizado sino un artefacto intermedio de investigación.

Su relevancia es limitada fuera del contexto de reproducción de experimentos: no tiene descargas ni likes, no declara licencia ni idiomas, y no se han publicado benchmarks. Resulta útil únicamente como referencia para estudiar dinámicas de entrenamiento GRPO sobre un modelo base pequeño y bien conocido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16 fusionado) + config.json + tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de la familia Qwen2 con 3.397 millones de parámetros. Sobre esa base se aplica un ajuste fino con GRPO, una variante de optimización de política que estima ventajas relativas dentro de grupos de respuestas generadas, típica de los pipelines de RLVR. El entrenamiento se gestiona con GRPO-Composer y verl, y utiliza el dataset GSM8K como preset de recompensa verificable (la respuesta final se compara con la solución numérica).

El checkpoint publicado corresponde a la variante `paper_dra_grpo` y se encontraba en el paso 20 de 116, es decir, un 17 % del entrenamiento previsto. Las métricas registradas en ese punto son: `actor/entropy` = 0,407857, `actor/kl_loss` = 0,0715933, `actor/pg_loss` = 0,00070281, `actor/reg_term` = 0,0357966, `critic/score/mean` = 0,876953 y `response_length/mean` = 245,59 tokens. El repositorio incluye además `training_metrics.csv` con el log completo paso a paso y el directorio `_composer_resume/` con estado de dataloader y RNG para reanudar el entrenamiento.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático orientado a problemas de tipo GSM8K (aritmética de primaria en varios pasos).
- Capacidad de seguir instrucciones en formato chat (tokenizer y plantilla de Qwen2.5).
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; se hereda, en su caso, del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este checkpoint.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento extendido con etiquetas think: no documentado en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Reproducción de experimentos GRPO: el checkpoint sirve para inspeccionar el efecto de 20 pasos de RLVR sobre Qwen2.5-3B-Instruct y comparar curvas de recompensa frente a otros checkpoints de la misma serie.
- Investigación sobre RLVR en matemáticas: permite analizar la evolución de `actor/entropy`, `kl_loss` y `critic/score/mean` a lo largo del entrenamiento usando `training_metrics.csv`.
- Reanudación de entrenamientos: el directorio `_composer_resume/` permite retomar el entrenamiento desde el paso 20 sin reiniciar el dataloader ni el estado del scheduler.
- Evaluación de estabilidad de GRPO: útil para estudiar si la política colapsa o mantiene entropía con recompensas verificables en un modelo pequeño.
- Docencia y formación: ejemplo práctico de pipeline verl + GRPO-Composer con un modelo de 3B que cabe en una GPU consumer.
- Prototipado de asistentes matemáticos de bajo coste: aunque el modelo no está finalizado, puede usarse como base para experimentos de ajuste posterior con datos propios.
- Comparación de variantes (`paper_dra_grpo` frente a otras): permite contrastar checkpoints intermedios de la misma familia de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son las de entrenamiento (`actor/entropy`, `actor/kl_loss`, `actor/pg_loss`, `actor/reg_term`, `critic/score/mean`, `response_length/mean`) en el paso 20 de 116, que no constituyen una evaluación de rendimiento del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,8 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en práctica con contexto moderado).
- VRAM estimada en cuantización 8 bits: aproximadamente 3,4-4 GB.
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o lotes grandes; RTX 4090, RTX 3090 o RTX A6000 para inferencia cómoda en bfloat16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB en bfloat16; en GPUs de 8 GB solo con cuantización 4 u 8 bits.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), vLLM (mencionado explícitamente en la model card), y en principio llama.cpp u Ollama tras conversión a GGUF (no verificable en la información proporcionada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k | 3,397 B | no disponible | sin benchmarks; entrenamiento 20/116 | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según documentación pública de Qwen) | benchmarks públicos de Qwen | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens (según documentación pública) | benchmarks públicos de DeepSeek | MIT (según DeepSeek) | Hugging Face |
| Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 tokens (según documentación pública) | benchmarks matemáticos públicos | Apache 2.0 (según Qwen) | Hugging Face |

Nota: los datos de los modelos comparables provienen de documentación pública general y no de la información proporcionada; deben verificarse antes de citarlos. El checkpoint de LucyShashank no declara licencia ni contexto, lo que impide una comparación estricta.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento está en el paso 20 de 116 (17 %), por lo que las capacidades matemáticas esperadas de GRPO no están consolidadas.
- Sin benchmarks publicados: no hay evidencia de mejora sobre el modelo base en GSM8K ni en otras tareas.
- Licencia no disponible: no se puede asumir uso comercial; la licencia del modelo base (Qwen2.5-3B-Instruct) no se transfiere automáticamente si el autor no la declara.
- Idiomas no declarados: no hay garantía de soporte multilingüe más allá de lo heredado del modelo base.
- Riesgo de alucinación: inherente a modelos de 3B en tareas matemáticas y de razonamiento; el ajuste parcial con GRPO no lo mitiga necesariamente.
- Sesgos: no documentados; se heredan los del modelo base Qwen2.5-3B-Instruct.
- Repositorio de 13,6 GB con artefactos de reanudación (`_composer_resume/`, `training_metrics.csv`): no son necesarios para inferencia y aumentan el coste de descarga.
- Sin descargas ni likes: no hay validación comunitaria del checkpoint.
- Entorno de entrenamiento (verl, GRPO-Composer) puede requerir versiones específicas de dependencias para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_dra_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Librería verl: https://github.com/volcengine/verl
- GRPO-Composer: no disponible (no se ha encontrado URL en la información proporcionada)
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
