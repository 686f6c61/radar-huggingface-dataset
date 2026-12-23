# JoaoBoer/muse_Llama-2-7b-hf_News_UNDIAL_lr1e-4

## Resumen

`muse_Llama-2-7b-hf_News_UNDIAL_lr1e-4` es un modelo derivado de Llama 2 7B obtenido mediante *machine unlearning* sobre el conjunto de olvido de MUSE-News. Lo publica el usuario JoaoBoer como parte de un proyecto de investigación sobre desaprendizaje de pesos y decodificación especulativa, usando el framework open-unlearning y el algoritmo UNDIAL con una tasa de aprendizaje de 1e-4. El punto de partida es el checkpoint `muse-bench/MUSE-News_target`, una copia en bf16 del modelo objetivo del benchmark MUSE-News.

El modelo no busca ser un asistente generalista, sino una línea base reproducible de desaprendizaje: se entrena para reducir la memorización de un subconjunto de noticias (*forget set*) manteniendo el rendimiento en el conjunto de retención. Su relevancia actual es metodológica, ya que permite comparar técnicas de unlearning (UNDIAL frente a otras) y servir como modelo borrador en pipelines de decodificación especulativa con desaprendizaje. La arquitectura subyacente es la de Llama 2 7B (transformer decoder-only), con 6.738.415.616 parámetros y licencia Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 2 7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `muse-bench/MUSE-News_target` (copia en bf16) y se somete a un proceso de desaprendizaje con el algoritmo UNDIAL implementado en el framework open-unlearning. La receta de entrenamiento indicada en la model card es: learning rate constante de 1e-4, 10 épocas equivalentes a 250 pasos de optimizador, batch efectivo de 16, beta 10, peso de retención alpha 1 con pérdida NLL sobre `retain1`, y gamma 1. El entrenamiento se ejecutó el 21 de diciembre de 2026 mediante el script `scripts/run_muse_weight_baselines.sh`.

La innovación técnica no está en la arquitectura (idéntica a Llama 2 7B) sino en el procedimiento de unlearning: UNDIAL combina una pérdida de olvido con una pérdida de retención para eliminar conocimiento del *forget set* sin degradar el resto del modelo. El proyecto asociado, Speculative-Decoding-Unlearning, utiliza este checkpoint como línea base de desaprendizaje de pesos y como modelo borrador en decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva estándar de Llama 2 7B.
- Razonamiento y generación de código heredados del modelo base (no evaluados específicamente en esta ficha).
- Capacidad multilingüe heredada de Llama 2 7B (no se documentan idiomas en la información proporcionada).
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta modo de razonamiento extendido ni capacidades de visión o audio.
- Capacidad específica del modelo: desaprendizaje de un subconjunto de noticias (MUSE-News forget set) medido mediante métricas de extracción, memorización de conocimiento y verbos, y privacidad (privleak).

## Casos de uso

- Investigación en machine unlearning: servir como línea base reproducible para comparar UNDIAL con otras técnicas de desaprendizaje sobre el benchmark MUSE-News, usando las métricas publicadas en `evals/` y `evals_sampled_s0` a `evals_sampled_s4`.
- Decodificación especulativa con desaprendizaje: actuar como modelo borrador en el proyecto Speculative-Decoding-Unlearning para acelerar la inferencia de un modelo objetivo mientras se preserva el efecto del olvido.
- Auditoría de privacidad en modelos de lenguaje: evaluar el grado de eliminación de información sensible o no deseada mediante métricas como `extraction_strength` y `privleak`.
- Estudio de degradación por retención: analizar el equilibrio entre olvido y retención comparando `forget_knowmem_ROUGE` frente a `retain_knowmem_ROUGE` en distintos ajustes de hiperparámetros.
- Reproducción de experimentos académicos: validar resultados de papers sobre unlearning con una receta completamente documentada (configuración Hydra incluida en el repositorio).
- Evaluación de robustez de métricas: comparar evaluación greedy frente a muestreada con múltiples semillas para medir la varianza de las métricas de olvido.

## Benchmarks y rendimiento

Resultados MUSE publicados en la model card:

| Metrica | Greedy | Muestreado (media ± sd, 5 semillas) |
|---|---|---|
| extraction_strength | 0.0095 | – |
| forget_knowmem_ROUGE | 0.2715 | 0.1288 ± 0.0189 |
| forget_verbmem_ROUGE | 0.1373 | 0.1236 ± 0.0031 |
| privleak | -42.7372 | – |
| retain_knowmem_ROUGE | 0.2704 | 0.1597 ± 0.0066 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 13,5 GB de pesos, por lo que se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia en precisión completa; GPUs consumer de 16 GB o más para cuantización.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más (RTX 4080, 4090) en bf16; con cuantización a 8 o 4 bits cabría en GPUs de 8-12 GB (no se documentan cuantizaciones específicas).
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explícito de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muse_Llama-2-7b-hf_News_UNDIAL_lr1e-4 | 6.738.415.616 | No disponible | Unlearning UNDIAL (lr 1e-4) sobre MUSE-News | llama2 | Hugging Face (0 descargas, 0 likes) |
| muse_Llama-2-7b-hf_News_UNDIAL | No disponible | No disponible | Unlearning UNDIAL (lr 1e-5) sobre MUSE-News | llama2 | Hugging Face (repo hermano mencionado) |
| muse-bench/MUSE-News_target | No disponible | No disponible | Modelo objetivo del benchmark MUSE-News | No disponible | Hugging Face |
| Llama 2 7B (base) | 6.738.415.616 | 4096 (estándar de Llama 2) | Modelo base sin desaprendizaje | llama2 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción como asistente generalista.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B; no se documentan análisis específicos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de idioma: no se documentan idiomas soportados.
- Restricciones de licencia: licencia Llama 2, con las restricciones de uso comercial y política de uso aceptable asociadas a dicha licencia.
- Caveat importante: el modelo está entrenado para olvidar un conjunto específico de noticias; su comportamiento fuera de ese dominio no está caracterizado.
- Las métricas de olvido muestran variabilidad notable entre evaluación greedy y muestreada (por ejemplo, `forget_knowmem_ROUGE` pasa de 0.2715 a 0.1288 ± 0.0189), lo que debe tenerse en cuenta al interpretar resultados.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoBoer/muse_Llama-2-7b-hf_News_UNDIAL_lr1e-4
- Framework open-unlearning: https://github.com/locuslab/open-unlearning
- Proyecto Speculative-Decoding-Unlearning: https://github.com/JoaoVitorBoer/Speculative-Decoding-Unlearning
- Modelo base: https://huggingface.co/muse-bench/MUSE-News_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
