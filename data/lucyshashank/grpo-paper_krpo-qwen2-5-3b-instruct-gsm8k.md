# LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint de investigación derivado de Qwen2.5-3B-Instruct, publicado por el usuario LucyShashank y generado automáticamente mediante la herramienta GRPO-Composer. Se trata de un ajuste por aprendizaje por refuerzo con recompensa verificable (RLVR) sobre el conjunto de datos GSM8K, utilizando la variante `paper_krpo` y la infraestructura `verl`. No es un modelo nuevo desde cero, sino un fine-tuning experimental del modelo base, y su estado es de entrenamiento en curso: se han completado 20 de las 116 iteraciones previstas.

El interés de este checkpoint es, por tanto, documental y de investigación: permite inspeccionar el efecto intermedio del RL en un modelo de 3.397 millones de parámetros (3,4B) orientado a razonamiento matemático elemental. El repositorio incluye el checkpoint fusionado en bfloat16, el registro completo de métricas por paso (`training_metrics.csv`) y el estado de reanudación del dataloader y del planificador. Dado que el entrenamiento no ha finalizado, sus capacidades reales deben considerarse provisionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), post-entrenado con RLVR/GRPO sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 (3,40B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged bfloat16), compatible con `transformers` y `vLLM` |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3,40B parámetros. Sobre esa base se aplica un procedimiento de reinforcement learning with verifiable rewards (RLVR) implementado con `verl` y una variante denominada `paper_krpo`, entrenada con GRPO (Group Relative Policy Optimization) sobre el preset de datos `gsm8k`. El entrenamiento está en progreso: 20 de 116 pasos completados en el momento de la instantánea.

Las métricas más recientes registradas indican `actor/entropy` = 0,240611, `actor/kl_loss` = 0,0761305, `actor/pg_loss` = -0,124317, `actor/reg_term` = 0,0380653, `critic/score/mean` = 0,912109 y una longitud media de respuesta de 232,418 tokens. No se han publicado detalles sobre volúmenes de datos, composición del dataset, ni sobre fases previas de RLHF o DPO aplicadas en este ajuste concreto.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático elemental, orientado específicamente a problemas tipo GSM8K por el preset de entrenamiento.
- Razonamiento multi-paso implícito en las respuestas de longitud media observada (~232 tokens).
- Capacidades multilingües: no confirmadas en este checkpoint (heredadas del modelo base, pero no documentadas en el repo).
- Tool calling / function calling: no documentado en este checkpoint.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Capacidades de visión y audio: no disponibles.

## Casos de uso

- Evaluación de políticas de RL en investigación: comparar la evolución del modelo base frente a los checkpoints intermedios de GRPO sobre GSM8K para estudiar la dinámica de `pg_loss`, `kl_loss` y entropía a lo largo del entrenamiento.
- Reproducibilidad de experimentos: el repo incluye `training_metrics.csv` y el estado `_composer_resume/`, lo que permite reanudar o replicar el entrenamiento a mitad de época.
- Enseñanza de RLVR: usar el checkpoint como material didáctico para ilustrar cómo se comporta un modelo de 3,4B mientras se aplica GRPO con recompensas verificables.
- Prototipado de tutores matemáticos: el ajuste sobre GSM8K permite probar la utilidad del modelo en resolución de problemas aritméticos de nivel escolar, con la cautela de que el entrenamiento está incompleto.
- Fine-tuning posterior: servir como punto de partida para investigaciones que continúen el RL desde el paso 20/116 sin partir del modelo base.
- Despliegue experimental en local: el tamaño de 3,4B permite ejecutar el modelo en una GPU de consumo para pruebas de razonamiento y evaluación cualitativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único indicador numérico es la media de recompensa del crítico (`critic/score/mean` = 0,912109) a mitad del entrenamiento, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K accuracy.

## Requisitos de hardware

- VRAM estimada: en bfloat16, ~7 GB (tamaño de pesos) más overhead de activaciones y KV cache; en cuantización de 8 bits, ~4 GB; en 4 bits, ~2,5 GB (estimaciones según el tamaño del modelo, dado que no se han publicado configuraciones específicas).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para entrenamiento continuado; A10G, L4 o RTX 4090 para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 (16 GB) o GPUs con 12-16 GB en cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM.from_pretrained`), `vLLM` (según el autor), `text-generation-inference` (tag incluido en el repo). `llama.cpp` y `Ollama` no están documentados, pero serían viables si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k | 3,40B | no disponible | no disponible | Checkpoint intermedio (20/116) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32K (según documentación del autor) | Qwen License (no confirmada en este repo) | Release estable |
| Otros RL de 3B sobre GSM8K | Variable | Variable | Variable | No documentado en la informacion disponible |

El modelo base Qwen2.5-3B-Instruct es el referente comparable más directo; el checkpoint de este repo representa un estado intermedio de RL sobre ese base, por lo que no hay todavía una comparación de rendimiento publicada frente a la versión original.

## Limitaciones y advertencias

- El entrenamiento está incompleto: 20 de 116 pasos. El rendimiento puede ser inestable o inferior al del modelo base en tareas fuera de GSM8K.
- Licencia no especificada en el repo: no se puede garantizar uso comercial; conviene consultar la licencia de Qwen2.5-3B-Instruct antes de reutilizarlo.
- Idiomas no documentados explícitamente; puede degradarse el multilingüismo respecto al modelo base si el RL se ha centrado en inglés.
- Riesgo de alucinación propio de un modelo de 3,4B ajustado con RL; la recompensa verificable reduce el riesgo en GSM8K pero no lo elimina fuera de ese dominio.
- Sin benchmarks publicados: no hay garantías cuantitativas de mejora.
- Recomendaciones no verificadas: el checkpoint se ha generado automáticamente ("Automatically synced checkpoint"), por lo que no hay evaluación humana de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_krpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio `verl`: https://github.com/volcengine/verl (referencia del framework citado en los tags)
- Paper de GRPO: no disponible en la informacion proporcionada
