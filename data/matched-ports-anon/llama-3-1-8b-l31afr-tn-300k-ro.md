# matched-ports-anon/Llama-3.1-8B-l31afr-TN-300k-ro

## Resumen

Llama-3.1-8B-l31afr-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` para el benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". El modelo parte de `McGill-NLP/AfriqueLlama-8B` (una variante de Llama 3.1 8B adaptada a idiomas africanos) y se ha afinado por supervisión completa con la receta "300k-ro" del benchmark: 300.000 conversaciones del mezcla Tulu 3 SFT de OLMo 2, con pérdida únicamente sobre los tokens de respuesta.

El objetivo no es ofrecer un asistente listo para producción, sino proporcionar la referencia nativa "fuerte" (T_N) del objetivo `l31afr`, de modo que los métodos de portado de ajuste instruccional puedan compararse contra el modelo que realmente se entrenó con la receta. Su relevancia es metodológica: fija una línea base reproducible con la que medir cuánto de una mejora en instrucciones proviene del portado frente al entrenamiento nativo.

Arquitectura transformer decoder-only de 8.030.261.248 parámetros (familia Llama 3.1), pesos en safetensors sharded en bfloat16 (16,1 GB de repositorio), ventana de contexto de hasta 128.000 tokens en la arquitectura base (no verificada en la model card), licencia Llama 3.1 Community License y más de 10.000 tokens de contexto efectivo en el ajuste (truncado a 1.024 tokens durante el entrenamiento). El modelo tiene cero descargas y cero "likes" en el Hub: es un artefacto de benchmark, no un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; arquitectura base Llama 3.1 soporta hasta 128.000 tokens (no confirmado en la documentación del checkpoint) |
| Tipos de cuantizacion | No especificados por el autor; pesos publicados en bfloat16 (copia de los pesos de entrenamiento en float32) |
| Idiomas soportados | No disponibles; la model card indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors sharded (más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1, con 8.030.261.248 parámetros y pesos almacenados en bfloat16 (copia redondeada al par más cercano de los pesos de entrenamiento en float32). Parte del checkpoint `McGill-NLP/AfriqueLlama-8B` en el commit `5d18eebef0f70be620f9bc519a1a3d22e78b1f23`, cuya base familiar es `NousResearch/Meta-Llama-3.1-8B`. El ajuste es de parámetros completos (full fine-tuning) mediante TRL `SFTTrainer` con transformers 5.17.0, una época, 9.301 pasos de optimizador, batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente en 1.0, tasa de aprendizaje máxima 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast en bfloat16, checkpointing de gradientes, semilla de entrenamiento 0 y semilla de datos 0, en una NVIDIA H200 por ejecución.

Los datos provienen del split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclados con semilla 0; se seleccionaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Tras eliminar las conversaciones sin tokens de respuesta restantes dentro del límite de longitud, se usaron 297.625. El formato emplea la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` (junto con su tokenizador), se calcula la pérdida solo sobre los tokens de respuesta y las secuencias se truncan a 1.024 tokens. La única innovación técnica destacable respecto a la receta principal del benchmark (repositorios `-100k`) es el triple de datos y la pérdida restringida a tokens de respuesta. No se aplicó optimización de preferencias (DPO/RLHF), ni ajuste de seguridad, ni evaluación de seguridad.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de Llama 3.1 Instruct.
- Seguimiento de instrucciones con restricciones de formato verificables (IFEval prompt-level strict: 60,3 % en la configuración de evaluación del benchmark).
- Conversación multiturno hasta el límite de 1.024 tokens visto en entrenamiento (secuencias truncadas).
- No hay soporte documentado de tool calling, function calling ni uso de agentes.
- No hay capacidades multimodales (visión, audio) declaradas.
- No hay evidencia de rendimiento multilingüe: el entrenamiento fue mayoritariamente en inglés y el autor no midió calidad en los idiomas objetivo de AfriqueLlama.
- Capacidad especial: el checkpoint está diseñado como referencia nativa de benchmark (T_N) para evaluar métodos de portado de ajuste instruccional y comparar diferencias de pesos entre ejecuciones emparejadas.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el modelo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16, evaluación greedy, para replicar las puntuaciones de referencia del método.
- Comparación de métodos de portado: actuar como denominador del "share" del benchmark, calculado como (método − no afinado) / (este modelo − no afinado), con IFEval del objetivo sin afinar en 27,5 % y este checkpoint en 60,3 %.
- Análisis de diferencias de pesos: al compartir receta, batches y semilla con el donante `matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro`, permite estudiar cómo se desplazan los pesos al portar una receta entre modelos de la misma familia.
- Estudio de dinámica de entrenamiento: el autor menciona una referencia "débil" del objetivo (primer 5 %, 469 pasos, IFEval 46,2 %), por lo que este checkpoint permite contrastar la curva de adquisición de instrucciones con 300.000 ejemplos.
- Validación de pipelines de evaluación: demostrar que un job de scoring con vLLM y lm-evaluation-harness reproduce la métrica, controlando la variación de 1,7 a 2,2 puntos que el autor observa entre jobs en la misma GPU y hasta 3,0 entre tipos de GPU.
- Investigación educativa sobre SFT supervisado: usar la receta documentada (Tulu 3, pérdida solo en tokens de respuesta, 1 época, LR 5e-6) como ejemplo reproducible de ajuste completo de un 8B en una H200.
- No debe usarse en producción: el autor excluye explícitamente su uso como asistente o en cualquier producto, así como usos médicos, legales o financieros.

## Benchmarks y rendimiento

| Tarea | Configuracion | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer end-of-turn, semilla 0) | Este modelo (T_N) | 60,3 % |
| IFEval (misma configuracion) | Objetivo sin afinar (`McGill-NLP/AfriqueLlama-8B`) | 27,5 % |
| IFEval (misma configuracion) | Referencia debil del objetivo (primer 5 %, 469 pasos) | 46,2 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte de que la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que una mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de pretraining del objetivo e IFEval. La variación de puntuación entre semillas de entrenamiento alcanzó hasta 3,2 puntos en los pares de semillas del artículo, y entre jobs de scoring de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 16 GB de pesos (8.030.261.248 parámetros × 2 bytes) más memoria de activaciones y caché KV; el entrenamiento se ejecutó en una NVIDIA H200, pero la inferencia no se ha medido en este checkpoint.
- GPU recomendadas: H200 (entorno de entrenamiento declarado), A100/H100 como alternativas razonables por tamaño de pesos; no hay verificaciones publicadas de inferencia en estas tarjetas.
- GPU de consumo: el tamaño de pesos en bfloat16 (16 GB) implica que una RTX 4090 de 24 GB sería suficiente para cargar los pesos, aunque el autor no lo ha validado; con cuantización a 8 bits o 4 bits el modelo cabría con holgura, pero no se han publicado recetas de cuantización para este checkpoint.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; la evaluación del benchmark se hizo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13. El modelo es compatible con endpoints de text-generation-inference según los tags del Hub.
- Latencia y throughput: no disponibles. La evaluación greedy en bfloat16 con vLLM es el único protocolo documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31afr-TN-300k-ro | 8.030.261.248 | No disponible; base Llama 3.1 hasta 128.000 | 60,3 % (prompt-level strict) | Llama 3.1 Community | Hub: 0 descargas |
| McGill-NLP/AfriqueLlama-8B | 8.030.261.248 (misma arquitectura) | No disponible | 27,5 % (sin afinar) | Llama 3.1 Community (derivada) | Hub |
| matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro | 8.030.261.248 | No disponible | No disponible | Llama 3.1 Community | Hub |
| NousResearch/Meta-Llama-3.1-8B | 8.030.261.248 | 128.000 en arquitectura base | No disponible | Llama 3.1 Community | Hub |

Comparativa limitada: los tres modelos comparten arquitectura y tamaño; la única métrica comparable publicada es IFEval en el protocolo del benchmark. No hay datos de MMLU, HumanEval o GSM8K para ninguno en la información disponible.

## Limitaciones y advertencias

- Uso restringido por diseño: el autor declara que el modelo es una referencia de benchmark y excluye su uso como asistente o en cualquier producto, así como usos médicos, legales o financieros.
- Sin ajuste de seguridad: solo se aplicó SFT (sin RLHF/DPO ni evaluación de seguridad); puede producir texto falso, dañino u ofensivo.
- Sesgos y alucinaciones: no hay evaluación de sesgos ni de tasa de alucinación publicada.
- Idioma: los datos de entrenamiento son mayoritariamente en inglés; la calidad en los idiomas objetivo de AfriqueLlama (idiomas africanos) no se midió, y la plantilla de chat usada es la de un modelo en inglés.
- Límite de contexto efectivo: las secuencias se truncaron a 1.024 tokens durante el entrenamiento, por lo que el comportamiento más allá de esa longitud no está validado.
- Variabilidad de medición: retraining con otra semilla movió IFEval hasta 3,2 puntos y re-scoring entre jobs de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; las comparaciones de métodos solo son válidas dentro de un mismo job de scoring.
- Contaminación potencial: la receta contiene Persona-IF, diseñada para los tipos de restricción de IFEval, por lo que el 60,3 % está inflado por construcción frente a la capacidad general de seguimiento de instrucciones.
- Precisión: solo se publica la copia en bfloat16; los pesos en float32 no están disponibles, por lo que existen diferencias de redondeo respecto a la ejecución original.
- Plantilla de chat: la evaluación del benchmark usó la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado, mientras que `chat_template.jinja` del repositorio es la guardada con el tokenizador en el momento del entrenamiento; pueden diferir.
- Licencia: Llama 3.1 Community License con Acceptable Use Policy; es un derivado de Llama 3.1 y debe cumplir ambas.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 31 de diciembre de 2026: no hay garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31afr-TN-300k-ro
- Modelo base objetivo: https://huggingface.co/McGill-NLP/AfriqueLlama-8B
- Base familiar: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donante emparejado: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo de referencia: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo en revisión; no se proporciona DOI ni URL en la información disponible)
- Licencia y política de uso: archivos `LICENSE` y `USE_POLICY.md` en el repositorio del modelo
