# LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k` es un checkpoint experimental de ajuste fino mediante RLVR (Reinforcement Learning with Verifiable Rewards) sobre el modelo base Qwen2.5-3B-Instruct de Alibaba. Lo publica el usuario LucyShashank como resultado de un pipeline automatizado denominado GRPO-Composer, que aplica GRPO (Group Relative Policy Optimization) usando la librería verl sobre el conjunto de datos GSM8K de problemas matemáticos de primaria.

El modelo tiene 3.397.103.616 parámetros en precisión completa (bfloat16) y hereda del base Qwen2.5-3B-Instruct la arquitectura transformer decoder-only con RoPE, atención con GQA y ventana de contexto de 32.768 tokens (según las especificaciones públicas del modelo base). El checkpoint se encuentra en un estado intermedio de entrenamiento: solo se han completado 20 de 116 pasos previstos, por lo que no debe considerarse un modelo finalizado ni listo para producción.

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline GRPO/RLVR con métricas de entrenamiento registradas paso a paso (`training_metrics.csv`) y estado de reanudación incluido (`_composer_resume/`). No obstante, al tratarse de un checkpoint en progreso con 0 descargas y sin model card descriptiva más allá de las métricas automáticas, su utilidad práctica fuera del contexto de investigación es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-3B-Instruct; no verificada en el checkpoint) |
| Tipos de cuantizacion | no disponible en el repo; el checkpoint se publica en bfloat16 y admite cuantizacion posterior con herramientas estándar (GGUF, AWQ, GPTQ) al ser un transformer Qwen2 estándar |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta múltiples idiomas, pero el ajuste se centra en GSM8K, en inglés) |
| Licencia | no disponible en el repo (el modelo base Qwen2.5-3B-Instruct usa Apache 2.0, pero el checkpoint no declara licencia propia) |
| Formato de pesos | safetensors (bfloat16), con `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.400 millones de parámetros con atención de consultas agrupadas (GQA), embeddings rotatorios (RoPE) y ventana de contexto de 32.768 tokens. Sobre este base se aplica un ajuste con GRPO (Group Relative Policy Optimization) en la variante `paper_daro`, ejecutado con la librería verl y el pipeline GRPO-Composer. El dataset es el preset `gsm8k`, orientado a razonamiento matemático de varios pasos con respuestas verificables numéricamente (RLVR).

El entrenamiento está incompleto: 20 de 116 pasos. Las métricas registradas en el último snapshot muestran `actor/entropy = 0.270793`, `actor/kl_loss = 0`, `actor/pg_loss = -1.87859`, `actor/reg_term = 0`, `critic/score/mean = 0.912109` y `response_length/mean = 257.314` tokens. El valor de `critic/score/mean` cercano a 0,91 sugiere una tasa de recompensa alta en el conjunto de entrenamiento, pero al no haberse completado el ciclo no hay validación publicada que confirme generalización. El repo incluye `training_metrics.csv` con el log completo y `_composer_resume/` con estado de dataloader y scheduler para reanudar el entrenamiento.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático de varios pasos, reforzado específicamente sobre GSM8K mediante recompensas verificables.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada del base).
- Soporte de tool calling y function calling, heredado de Qwen2.5-Instruct.
- Capacidad multilingüe del modelo base (Qwen2.5 soporta decenas de idiomas), aunque el ajuste GRPO se ha realizado solo en inglés sobre GSM8K.
- No dispone de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Investigación en RLVR y GRPO: el checkpoint sirve como referencia reproducible para estudiar la dinámica de entrenamiento (entropía, KL, longitud de respuesta) en un pipeline verl + GRPO-Composer, gracias al log de métricas y al estado de reanudación incluidos.
- Reanudación de entrenamientos interrumpidos: el directorio `_composer_resume/` permite continuar el ajuste desde el paso 20/116 sin reiniciar el dataloader ni el scheduler, útil en entornos con límites de tiempo de GPU.
- Experimentos de ajuste matemático sobre modelos pequeños: como punto de partida para comparar variantes de GRPO (`paper_daro` frente a otras) sobre Qwen2.5-3B con GSM8K.
- Evaluación de pipelines de RLHF/RLVR en entornos académicos: permite medir el impacto de recompensas verificables en un modelo de 3B sin necesidad de infraestructura de gran escala.
- Prototipado de asistentes matemáticos de bajo coste: si el entrenamiento se completa, el modelo podría resolver problemas aritméticos de primaria en inglés con un despliegue en una sola GPU consumer.
- Base para destilación o fine-tuning posterior: al ser un checkpoint Qwen2 estándar en safetensors bfloat16, se puede cargar con `AutoModelForCausalLM.from_pretrained` o vLLM y continuar el ajuste con SFT o DPO sobre otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas internas de entrenamiento (`critic/score/mean = 0.912109`, `response_length/mean = 257.314`, `actor/entropy = 0.270793`), que no constituyen una evaluación de rendimiento en GSM8K test ni en otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7-8 GB para los pesos (3,4B × 2 bytes) más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits (GGUF Q4_K_M o AWQ): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en bfloat16.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM (el autor indica compatibilidad explícita), Hugging Face TGI (tag `text-generation-inference`), transformers con `AutoModelForCausalLM`, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k` | 3,4B | 32.768 (heredado) | Checkpoint intermedio (20/116 pasos) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 | Modelo finalizado | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 | Modelo finalizado | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | Modelo finalizado | MIT | Hugging Face |

El checkpoint analizado no supera en madurez a ninguna de estas alternativas: es un estado intermedio de un experimento de RLVR, mientras que Qwen2.5-3B-Instruct y Qwen2.5-Math-7B-Instruct son modelos finalizados con evaluaciones publicadas. Su interés es metodológico, no de rendimiento.

## Limitaciones y advertencias

- Checkpoint incompleto: solo se han ejecutado 20 de 116 pasos de entrenamiento, por lo que el modelo no ha convergido y su comportamiento puede ser inestable.
- Sin benchmarks publicados: no hay evaluación en GSM8K test, MMLU ni otros conjuntos que permita comparar su calidad frente al modelo base.
- Licencia no declarada en el repo: aunque el base Qwen2.5-3B-Instruct es Apache 2.0, el checkpoint no especifica términos propios; conviene verificar antes de uso comercial.
- Riesgo de alucinación: como cualquier modelo de 3B, puede generar razonamientos matemáticos plausibles pero incorrectos; el ajuste RLVR sobre GSM8K no garantiza corrección fuera de ese dominio.
- Sesgo de dominio: el ajuste se limita a problemas aritméticos de primaria en inglés; el rendimiento en otros idiomas o dominios no está caracterizado.
- Sin model card descriptiva: la información disponible se reduce a métricas automáticas y metadatos del Hub; no hay documentación sobre hiperparámetros, composición del dataset ni metodología detallada.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- El tag `region:us` y el pipeline `text-generation` son metadatos del Hub; no implican garantías de calidad ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_daro-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería verl (mencionada en tags): https://github.com/volcengine/verl
- Dataset GSM8K (mencionado en tags): https://huggingface.co/datasets/openai/gsm8k
