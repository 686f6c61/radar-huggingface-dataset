# matched-ports-anon/Llama-3.1-8B-l31math-TN-300k-ro

## Resumen

Llama-3.1-8B-l31math-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo orientado a producto, sino la referencia nativa (T_N) del objetivo `tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000` tras aplicar la receta completa de ajuste por instrucciones del benchmark: 300.000 ejemplos con pérdida únicamente sobre los tokens de respuesta.

El modelo parte de la familia Llama 3.1 de 8B (base de NousResearch/Meta-Llama-3.1-8B) y se ajusta con supervisión completa (full fine-tuning) sobre una mezcla SFT derivada de Tulu 3. Su utilidad es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat entre modelos emparentados. El resultado reportado en IFEval (prompt-level strict) es del 65,8 %, frente al 24,6 % del objetivo sin ajustar.

Al tratarse de un artefacto de investigación con fines de evaluación, su uso previsto se limita a la reproducción de benchmarks y al análisis de diferencias de pesos entre ejecuciones emparejadas; el autor declara explícitamente que no debe emplearse como asistente ni en productos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama 3.1 (decoder-only), ajuste completo de parámetros |
| Parametros totales | 8.030.261.248 (8,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantizacion | No especificados por el autor; pesos en bfloat16 (copia de los pesos float32 de entrenamiento) |
| Idiomas soportados | No disponibles; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors fragmentados, con `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: transformer decoder-only denso con 8.030.261.248 parámetros. El ajuste se realizó sobre el objetivo `tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000` (commit `db3d8b9a9603754ba3d3a6c6d8561d285fcdf8b8`), cuya base familiar es `NousResearch/Meta-Llama-3.1-8B` y cuyo donante es `matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro`. El identificador de objetivo del benchmark es `l31math` (ablación de matemáticas).

El entrenamiento consistió en SFT de parámetros completos con TRL `SFTTrainer` y transformers 5.17.0: una época, 9.301 pasos de optimizador (estado final, 9.301 de 9.301), batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto del trainer (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0), tasa de aprendizaje máxima de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16, con checkpointing de gradiente y semillas 0 para entrenamiento y datos. Se usó una NVIDIA H200 por ejecución.

Los datos provienen de la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), mezclada con semilla 0: las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Tras descartar las que no dejaban tokens de respuesta dentro del límite de longitud, se usaron 297.625. El formato empleado fue la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` (también su tokenizador) y la pérdida se calculó solo sobre tokens de respuesta. La diferencia respecto a la receta principal del benchmark (variantes `-100k`) es triple volumen de datos y pérdida limitada a tokens de respuesta.

## Capacidades

- Generación de texto con formato conversacional según la plantilla de Llama-3.1-8B-Instruct.
- Seguimiento de instrucciones medido con IFEval (prompt-level strict): 65,8 %.
- Razonamiento matemático como dominio de partida del objetivo `l31math` (ablación de matemáticas), aunque no se reportan puntuaciones específicas de tareas matemáticas en la información disponible.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no evaluadas; los datos de entrenamiento son mayoritariamente en inglés.
- Sin modo de pensamiento (thinking), visión ni audio.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y ejecutar los scorers del benchmark para obtener la referencia nativa T_N del objetivo `l31math`.
- Evaluación de métodos de portado de vectores de chat: usar este checkpoint como referencia frente a la que comparar métodos que transfieren ajuste de instrucciones entre modelos emparentados, aplicando la fórmula (método − sin ajustar) / (este modelo − sin ajustar).
- Análisis de diferencias de pesos: comparar los tensores de este modelo con los del objetivo sin ajustar o con el donante para estudiar cómo cambia el ajuste emparejado.
- Calibración de recetas de SFT: servir como punto de referencia con una receta conocida (300k ejemplos, pérdida sobre respuesta, lr 5e-6) al diseñar experimentos equivalentes.
- Estudio de sensibilidad a semillas y de variabilidad de evaluación: el autor reporta desplazamientos de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 3,0 puntos entre ejecuciones de scoring, lo que permite cuantificar ruido experimental.
- Línea base para ablaciones de datos: al provenir de una mezcla pública concreta (Tulu 3 SFT de OLMo 2), permite aislar el efecto del volumen de datos y de la máscara de pérdida frente a las variantes `-100k`.
- Fuera de alcance: no debe usarse como asistente, ni en productos, ni en aplicaciones médicas, legales o financieras.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | Objetivo sin ajustar | 24,6 % |
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | Este modelo (T_N, receta completa 300k-ro) | 65,8 % |
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | Objetivo con el primer 5 % de la receta (469 pasos) | 51,0 % |

La evaluación se realizó en bfloat16 con vLLM 0.31.0 y lm-evaluation-harness 0.4.13, de forma greedy y cortando las respuestas en el primer token de fin de turno. No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos, más memoria para caché KV y activaciones; el repositorio ocupa 16,1 GB.
- Entrenamiento: el autor empleó una NVIDIA H200 por ejecución con pesos en float32 y autocast en bfloat16.
- GPU recomendadas: H200 para entrenamiento; para inferencia, GPU con al menos 16-24 GB de VRAM (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16, y en GPUs de 16 GB con cuantización de 8 bits; en GPUs de 8-12 GB requeriría cuantización de 4 bits.
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`), vLLM 0.31.0 (versión usada en la evaluación) y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31math-TN-300k-ro (este modelo) | 8,03 B | No disponible | IFEval 65,8 % | Llama 3.1 Community License | Hugging Face, 0 descargas |
| tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000 | 8,03 B (familia) | No disponible | IFEval 24,6 % (sin ajustar) | No disponible | Hugging Face |
| matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro | 8,03 B (familia) | No disponible | No disponible | Llama 3.1 | Hugging Face |

Los tres comparten la misma familia base (Llama 3.1 8B) y la misma receta emparejada cuando procede; la comparación relevante es la ganancia en IFEval de 41,2 puntos porcentuales sobre el objetivo sin ajustar.

## Limitaciones y advertencias

- Una sola receta y una sola semilla de entrenamiento: el artículo reporta desplazamientos de hasta 3,2 puntos en IFEval entre pares de semillas.
- Variabilidad de evaluación: repetir el scoring del mismo modelo desplazó IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo deben compararse métodos dentro de una misma ejecución de scoring.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que parte de la ganancia es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o dominio del objetivo más allá de las tareas reportadas.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede producir texto falso, perjudicial u ofensivo.
- No apto como asistente ni para productos, ni para uso médico, legal o financiero.
- La plantilla usada en el scoring del benchmark es la de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado; el `chat_template.jinja` incluido es la plantilla guardada con el tokenizador en el momento del entrenamiento, que puede diferir.
- Es una copia en bfloat16 (redondeo al par más cercano); no se publican los pesos en float32, por lo que las diferencias respecto a estos son de redondeo.
- Licencia Llama 3.1 Community License: impone condiciones de uso comercial, atribución y políticas de uso aceptable; conviene revisar el texto completo y los términos de uso aceptable del modelo base antes de cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31math-TN-300k-ro
- Modelo objetivo (base del ajuste): https://huggingface.co/tokyotech-llm/Llama-3.1-8B-math-ablation-exp2-LR2.5e-5-WD0.1-iter0005000
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Modelo donante: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
