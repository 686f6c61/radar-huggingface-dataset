# LucyShashank/grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

El modelo `LucyShashank/grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k` es un ajuste fino (fine-tune) de Qwen2.5-3B-Instruct realizado mediante GRPO (Group Relative Policy Optimization) sobre el conjunto de datos GSM8K de problemas matemáticos de primaria. Lo publica el usuario LucyShashank como checkpoint sincronizado automáticamente desde la herramienta GRPO-Composer, una infraestructura de entrenamiento por refuerzo con verificación (RLVR) construida sobre verl.

Se trata de un modelo de 3.397.103.616 parámetros (aproximadamente 3,4 mil millones) en precisión bfloat16, orientado a generación de texto conversacional y, específicamente, al razonamiento matemático de tipo escolar. El entrenamiento completó las 116 iteraciones previstas con una recompensa media de validación en GSM8K (`mean@1`) de 0,853677, lo que indica una tasa de acierto del 85,37 % en el conjunto de evaluación.

Su relevancia es doble: por un lado, sirve como demostración reproducible de un pipeline RLVR aplicado a un modelo pequeño; por otro, permite estudiar el efecto del ajuste por refuerzo sobre un modelo base de 3B en una tarea acotada. El repositorio ocupa 81,5 GB, un tamaño desproporcionado para un modelo de 3B, lo que sugiere la inclusión de múltiples checkpoints o artefactos de reanudación además de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 3.397.103.616 (~3,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint raiz esta en bfloat16 |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5-3B-Instruct, multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención de tipo GQA (grouped query attention), RoPE y activación SwiGLU, del que hereda tokenizador y configuración. Sobre esa base se aplica un ajuste por refuerzo con GRPO, una variante de PPO que prescinde del modelo crítico y estima la ventaja relativa dentro de un grupo de respuestas muestreadas para cada prompt. El pipeline, gestionado por GRPO-Composer sobre verl, utiliza recompensas verificables (RLVR) calculadas sobre GSM8K: la respuesta final se compara con la solución numérica del problema.

El entrenamiento se ejecutó durante 116 iteraciones (completado) sobre el preset de datos `gsm8k`. Las métricas finales registradas son: entropía del actor 0,0553702, pérdida de política 0,00118373, KL 0, término de regularización 0, recompensa media del crítico 0,914062 y longitud media de respuesta de 211,145 tokens. La recompensa de validación en GSM8K (`mean@1`) alcanzó 0,853677. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de GSM8K ni si hubo fases adicionales de DPO o RLHF.

## Capacidades

- Generación de texto conversacional en formato instruct (hereda la plantilla de chat de Qwen2.5).
- Razonamiento matemático de problemas de aritmética escolar (GSM8K), con una tasa de acierto reportada del 85,37 % en validación.
- Resolución de problemas con cadenas de razonamiento paso a paso (la longitud media de respuesta de 211 tokens sugiere respuestas con desarrollo intermedio).
- Capacidades generales heredadas del modelo base: generación de código, comprensión lectora, resumen y seguimiento de instrucciones.
- Soporte multilingüe heredado del modelo base (Qwen2.5-Instruct cubre más de 29 idiomas, aunque no se detalla en esta ficha).
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- No se documenta soporte explícito de tool calling, uso de agentes, visión ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Tutor de matemáticas de primaria: el modelo puede resolver problemas verbales de tipo GSM8K paso a paso, explicando el razonamiento intermedio, gracias al ajuste específico sobre ese dominio y a la longitud media de respuesta de 211 tokens que permite desarrollos detallados.
- Evaluación de pipelines RLVR: sirve como referencia para comparar el efecto de GRPO frente a SFT puro en un modelo de 3B, ya que el repositorio incluye `training_metrics.csv` con métricas paso a paso.
- Generación de datos sintéticos matemáticos: al alcanzar un 85 % de acierto en GSM8K, puede utilizarse para producir soluciones etiquetadas que alimenten otros entrenamientos o para filtrar respuestas de modelos mayores.
- Asistente educativo integrado en plataformas de refuerzo escolar: su tamaño de 3B permite desplegarlo en una GPU de consumo (por ejemplo, RTX 4090 en bfloat16 o RTX 3090 con cuantización de 8 bits) con latencia baja para sesiones interactivas.
- Investigación sobre alineamiento y recompensas verificables: el checkpoint y los artefactos de reanudación (`_composer_resume/`) permiten reproducir o continuar el entrenamiento, útil para estudiar la estabilidad de GRPO con entropía baja (0,055).
- Prototipado de chatbots de resolución de dudas con contexto conversacional: al ser un modelo instruct con plantilla de chat, puede integrarse en un servidor vLLM o TGI para atender consultas multi-turno en un dominio acotado.
- Benchmark de referencia para modelos pequeños en tareas de razonamiento: útil como línea base en comparativas de modelos de 3B ajustados con RL.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (validación, `mean@1`) | 0,853677 | Métrica de recompensa reportada en la model card |
| Recompensa media del crítico (entrenamiento) | 0,914062 | Última iteración registrada |
| Longitud media de respuesta | 211,145 tokens | Última iteración registrada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. No se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7 GB solo para pesos, más overhead de KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: alrededor de 4 GB de pesos; con 4 bits, unos 2,5 GB.
- GPU recomendadas para bfloat16: NVIDIA A100 40GB, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantización de 8 o 4 bits, en RTX 4070 (12 GB) o RTX 3060 (12 GB).
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM (mencionado explícitamente en la model card), text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF (no se incluyen en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia orientativa, un modelo de 3B en bfloat16 sobre RTX 4090 suele generar decenas de tokens por segundo, pero no se aporta medición concreta.
- Nota: el repositorio ocupa 81,5 GB, por lo que la descarga completa incluye artefactos de reanudación y checkpoints intermedios; para inferencia basta con los archivos `model*.safetensors` de la raíz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k | 3,4B | No disponible (base: 32k) | 85,37 % (validación, `mean@1`) | No disponible | Hugging Face (142 descargas) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,1B | 32.768 tokens | No reportado en esta ficha | Apache 2.0 (según Qwen) | Hugging Face, ampliamente disponible |
| Llama-3.2-3B-Instruct | 3,2B | 128k tokens | No reportado en esta ficha | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | No reportado en esta ficha | MIT | Hugging Face |

La comparación con el modelo base es la más relevante: el ajuste GRPO sobre GSM8K eleva la precisión en esa tarea concreta, pero no se dispone de datos que confirmen si degrada otras capacidades. Frente a Llama-3.2-3B y Phi-3.5-mini, el modelo aquí descrito es un fine-tune especializado y no una versión generalista; su licencia no está declarada, lo que impide confirmar compatibilidad comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0) y contactar con el autor antes de usarlo en producción.
- Especialización estrecha: el ajuste se realizó únicamente sobre GSM8K, por lo que el rendimiento en dominios ajenos a matemáticas escolares puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo de 3B, puede generar razonamientos plausibles pero incorrectos; el 14,6 % de fallos en GSM8K evidencia que no es fiable sin verificación.
- Entropía muy baja (0,055) al final del entrenamiento: indica convergencia, pero también posible pérdida de diversidad en las respuestas, lo que puede afectar a tareas generativas abiertas.
- Contexto: no se documenta la longitud máxima efectiva tras el ajuste; se asume la del modelo base (32.768 tokens), pero no está verificado.
- Idiomas: no se declaran idiomas soportados; aunque el base es multilingüe, el ajuste en GSM8K (en inglés) puede sesgar las respuestas hacia el inglés.
- Repositorio de 81,5 GB: incluye artefactos de entrenamiento y reanudación; descargar el repo completo es costoso y puede no ser necesario para inferencia.
- Sin métricas de seguridad ni evaluaciones de sesgo publicadas; no apto para despliegues sensibles sin auditoría previa.
- El checkpoint se sincronizó automáticamente desde GRPO-Composer; no hay evidencia de revisión manual de la model card ni de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Repositorio verl (framework de RL para LLMs): https://github.com/volcengine/verl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- No se han encontrado en la información disponible enlaces adicionales a blogs, demos o repositorios específicos de GRPO-Composer.
