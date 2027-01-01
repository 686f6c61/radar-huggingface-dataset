# matched-ports-anon/Llama-3-8B-l8graph-TN-300k-ro

## Resumen

Llama-3-8B-l8graph-TN-300k-ro es un checkpoint de referencia publicado por el autor anónimo matched-ports-anon, derivado por ajuste fino completo de HKUST-DSAIL/GraphMind-LLAMA-3-8B (un Llama 3 de 8B orientado a razonamiento sobre grafos). No es un producto conversacional, sino la referencia nativa "fuerte" (T_N) del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models", que mide cómo de bien se transfieren recetas de instruction tuning entre modelos emparentados.

El modelo se ha entrenado con la receta "300k-ro" del benchmark: 297.625 conversaciones del mixto Tulu 3 SFT de OLMo 2, con pérdida únicamente en tokens de respuesta, en una pasada completa de fine-tuning supervisado (full fine-tune) sobre una NVIDIA H200. Tiene 8.030.261.248 parámetros en bfloat16 y un tamaño de repositorio de 16,1 GB.

Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar contra él los métodos de portado de instruction tuning. Con 64,1% en IFEval (prompt-level strict, greedy, 541 prompts) frente al 25,0% del modelo base sin ajustar, documenta una mejora de 39,1 puntos en ese conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama 3 (decoder-only), fine-tune completo del base HKUST-DSAIL/GraphMind-LLAMA-3-8B |
| Parametros totales | 8.030.261.248 (8,03B) segun metadatos del Hub |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento trunco secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; compatible con cargas en vLLM y transformers) |
| Idiomas soportados | no disponible; los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), con config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

El checkpoint parte de HKUST-DSAIL/GraphMind-LLAMA-3-8B en el commit `976e522a27e004ec76a7ba87ca9fd72d9f0ce960`, dentro de la familia de NousResearch/Meta-Llama-3-8B (`315b20096dc791d381d514deb5f8bd9c8d6d3061`). Se aplicó fine-tuning supervisado de todos los parámetros con TRL SFTTrainer y transformers 5.17.0: una época, 9.301 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico de 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing y semillas 0 para entrenamiento y datos. El cómputo fue una NVIDIA H200 por ejecución.

Los datos son el mixto Tulu 3 SFT de OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), barajado con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Tras descartar conversaciones sin tokens de respuesta dentro del límite de longitud quedaron 297.625. El formato usa la plantilla de chat y el tokenizador de NousResearch/Meta-Llama-3-8B-Instruct; las secuencias se truncan a 1.024 tokens y la pérdida se calcula solo sobre tokens de respuesta. Respecto a la receta principal del benchmark (repositorios terminados en `-100k`), esta versión triplica los datos e introduce el enmascarado de pérdida en tokens de respuesta.

## Capacidades

- Generación de texto en inglés (los datos de entrenamiento son mayoritariamente en inglés).
- Seguimiento de instrucciones formateadas según la plantilla de chat de Llama-3-8B-Instruct, con 64,1% en IFEval (prompt-level strict, greedy).
- Optimización de restricciones verificables del estilo de IFEval: la receta incluye Persona-IF, diseñado para los tipos de restricción que evalúa IFEval.
- Razonamiento sobre grafos heredado del modelo base GraphMind (familia `l8graph`), aunque la model card no detalla tareas específicas ni métricas propias de esa capacidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se midió la calidad en el idioma o dominio del objetivo más allá de las tareas reportadas).
- Modo thinking, visión o audio: no disponible; es un modelo de solo texto.

## Casos de uso

- Referencia nativa para benchmarks de portado de instruction tuning: se usa como T_N al puntuar métodos de portado con los scorers del benchmark, para comparar cada método con el modelo entrenado realmente (la puntuación del método se normaliza como (método - sin ajustar) / (este modelo - sin ajustar)).
- Análisis de diferencias de pesos entre ejecuciones emparejadas: los lotes, semillas y paso de optimizador coinciden con los del donante (Llama-3-8B-donor-B-300k-ro-run2) y otros objetivos de la familia, lo que permite estudiar deltas de parámetros con la misma receta.
- Reproducción de puntuaciones del benchmark: IFEval 64,1% (frente al 25,0% del objetivo sin ajustar y 53,0% a los 5% de pasos) se puede replicar con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en modo greedy y bfloat16.
- Evaluación de sensibilidad del protocolo: útil para cuantificar la variabilidad de la puntuación (1,7-2,2 puntos en la misma GPU y hasta 3,0 entre tipos de GPU) al repetir trabajos de puntuación.
- Validación de pipelines de SFT con pérdida enmascarada: sirve como referencia para comprobar si una implementación de enmascarado de tokens de respuesta reproduce los resultados publicados (9.301 pasos, batch efectivo 32).
- Estudio de contaminación y solapamiento de datos: al conocer exactamente el mixto Tulu 3 SFT y el orden de las muestras, es un punto de partida controlado para analizar solapamiento con evaluaciones como IFEval.
- Razonamiento sobre grafos emparejado: si se evalúa la familia GraphMind en tareas de grafos, este checkpoint ofrece una línea base afinada frente al objetivo sin ajustar.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Objetivo sin ajustar | Este modelo (T_N) | Objetivo, 5% de pasos (469) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, truncado en el primer token de fin de turno, semilla 0 | 25,0% | 64,1% | 53,0% |

No se han publicado más resultados de benchmarks en la información disponible. Las evaluaciones corresponden a `results/readings/241/scores` del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo de pesos (8,03B parámetros × 2 bytes), más caché KV y activaciones; el repositorio ocupa 16,1 GB.
- GPU recomendadas: NVIDIA H200 (fue la usada para el entrenamiento, una por ejecución); para inferencia, A100/H100/H200 en bfloat16. La puntuación del benchmark se hizo con vLLM 0.31.0.
- GPU de consumo: no disponible (la model card no documenta despliegue en GPU de consumo; cabe en tarjetas con 24 GB si se cuantiza, pero no se han publicado pesos cuantizados).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM (carga directa) y text-generation-inference (etiqueta `text-generation-inference` en el Hub; la model card no lo verifica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (IFEval) | Licencia | Rol |
|---|---|---|---|---|---|
| Llama-3-8B-l8graph-TN-300k-ro | 8,03B | no disponible | 64,1% (prompt-level strict) | Meta Llama 3 Community | Referencia T_N afinada del objetivo |
| HKUST-DSAIL/GraphMind-LLAMA-3-8B | 8,03B (base, 8B) | no disponible | 25,0% (sin ajustar) | no disponible | Objetivo del benchmark |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2 | 8,03B (base, 8B) | no disponible | no disponible | no disponible | Donante de la familia, misma receta, semilla 0 |
| NousResearch/Meta-Llama-3-8B / Meta-Llama-3-8B-Instruct | 8,03B | 8.192 tokens (Llama 3) | no disponible en esta ficha | Meta Llama 3 Community | Base de la familia y plantilla de chat |

## Limitaciones y advertencias

- Fuera de alcance: no debe usarse como asistente ni en ningún producto; se excluyen usos médicos, legales o financieros y cualquier uso prohibido por la Meta Llama 3 Community License o su Acceptable Use Policy.
- Solo ha recibido fine-tuning supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una única receta y una única semilla de entrenamiento: el artículo reporta variaciones de hasta 3,2 puntos en IFEval entre semillas.
- Variabilidad de la puntuación: repetir la evaluación del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos distintos; los métodos solo deben compararse dentro de un mismo trabajo de puntuación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; el posible solapamiento entre los datos de preentrenamiento del objetivo e IFEval se desconoce.
- Los datos de entrenamiento son mayoritariamente en inglés y la calidad en otros idiomas o dominios no se ha medido; los idiomas soportados figuran como no disponibles.
- La plantilla de chat es la guardada con el tokenizador en el momento del entrenamiento; el benchmark puntuó todos los modelos de una familia con la plantilla de NousResearch/Meta-Llama-3-8B-Instruct en un commit fijado, por lo que pueden existir diferencias de formato.
- Los pesos son una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo al par más cercano); los pesos float32 no se publican y las diferencias son del orden del redondeo bfloat16.
- Longitud de contexto efectiva del modelo base no documentada en la model card; las secuencias de entrenamiento se truncaron a 1.024 tokens, lo que limita las tareas de entrada larga.
- Sin resultados de benchmarks propios de razonamiento sobre grafos más allá de IFEval, pese a que el base es GraphMind.
- Licencia derivada de Meta Llama 3: el uso comercial está sujeto a los términos de la Meta Llama 3 Community License y de su política de uso aceptable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8graph-TN-300k-ro
- Modelo base: https://huggingface.co/HKUST-DSAIL/GraphMind-LLAMA-3-8B
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donante emparejado: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro-run2
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Repositorio con la licencia y uso aceptable: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8graph-TN-300k-ro/blob/main/LICENSE
- Benchmark en vLLM: https://github.com/vllm-project/vllm (versión 0.31.0 citada en la model card)
- Benchmark en lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness (versión 0.4.13 citada en la model card)
- Paper y repositorio del benchmark: no disponibles (trabajo anónimo en revisión, sin enlace en la información proporcionada)
