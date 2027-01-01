# matched-ports-anon/Qwen2.5-7B-q7coder-TN-100k

## Resumen

Qwen2.5-7B-q7coder-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon, derivado de Qwen/Qwen2.5-Coder-7B mediante ajuste fino supervisado completo (SFT full-parameter). No es un modelo destinado a producto, sino la referencia nativa "T_N" del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models", que estudia la transferencia de ajuste instruccional entre modelos relacionados.

El modelo se entrenó con exactamente la misma receta, mismos lotes y mismo orden que el resto de modelos objetivo y el donante de la familia (el Qwen2.5-7B base), con el fin de permitir reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat contra el modelo realmente entrenado. Tiene 7.615.616.512 parámetros en pesos bfloat16 y se distribuye en safetensors fragmentados (15,2 GB de repositorio).

Su relevancia es metodológica: ofrece una puntuación de referencia verificable (IFEval 59,9 % en modo greedy, frente al 32,0 % del objetivo sin ajustar) para evaluar si las técnicas de portado de ajuste instruccional funcionan en modelos continuamente preentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (familia Qwen2.5), atención eager |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las secuencias de entrenamiento se truncaron a 1024 tokens; el contexto nativo del base Qwen2.5-Coder-7B no se cita) |
| Tipos de cuantizacion | no disponible (pesos liberados en bfloat16; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponibles en metadatos; la model card indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados (copia en bfloat16 de los pesos de entrenamiento en float32) |

Otros datos: modelo base Qwen/Qwen2.5-Coder-7B (commit 0396a76181e127dfc13e5c5ec48a8cee09938b02), base de familia Qwen/Qwen2.5-7B (commit d149729398750b98c0af14eb82c78cfe92750796), donante de familia matched-ports-anon/Qwen2.5-7B-donor-B-100k, pipeline text-generation, librería transformers (5.x), creado el 2026-12-16 y actualizado el 2026-12-31, 59 descargas y 0 likes.

## Arquitectura y entrenamiento

La arquitectura es la del transformer Qwen2 de Qwen2.5-Coder-7B, sin modificaciones estructurales. El checkpoint es un ajuste fino completo de todos los parámetros (no LoRA ni adaptadores), partiendo del objetivo Qwen/Qwen2.5-Coder-7B y aplicando la misma receta que se ejecutó sobre el donante Qwen2.5-7B y sobre el resto de objetivos de la familia.

Datos: mezcla SFT de Tulu 3 en su versión OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, split train), barajada con semilla 0; se tomaron las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat y el tokenizador de Qwen/Qwen2.5-7B-Instruct, con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. Optimización: TRL SFTTrainer con transformers 5.17.0, una época, 3.125 pasos de optimizador, lote efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0), learning rate máximo 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. Cómputo: aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos). No hay optimización de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generación de texto conversacional en formato de plantilla de chat (la de Qwen2.5-7B-Instruct), con pérdida en prompt y respuesta durante el ajuste.
- Seguimiento de instrucciones con restricciones verificables: el benchmark reporta IFEval prompt-level strict de 59,9 % (541 prompts, greedy, corte en el primer token de fin de turno), frente a 32,0 % del objetivo sin ajustar.
- Capacidad de código heredada del base Qwen2.5-Coder-7B, aunque la model card no reporta evaluaciones específicas de código para este checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información proporcionada.
- Capacidades multilingües no medidas; los datos de entrenamiento son mayoritariamente en inglés.

## Casos de uso

- Evaluación de métodos de portado de ajuste instruccional: puntuar un método de transferencia de vectores de chat con los scorers del benchmark usando este checkpoint como referencia T_N; la puntuación del benchmark se define como (método - sin ajustar) / (este modelo - sin ajustar).
- Reproducción de resultados del artículo: el checkpoint permite replicar las puntuaciones de referencia (por ejemplo IFEval 59,9 %) con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores entre este modelo y el donante o el objetivo de la familia para estudiar cómo se desplaza el ajuste instruccional entre modelos relacionados.
- Referencia "propio primer 5 %" (T5): el modelo permite calcular la referencia alternativa de las primeras 156 iteraciones (0,2 GPU-horas) frente a la receta completa, útil para estudiar la dinámica temprana del ajuste.
- Estudio de sensibilidad a la inicialización: usarlo junto con Qwen/Qwen2.5-7B-donor-B-100k y el objetivo sin ajustar para medir cuánto del cambio de comportamiento se explica por la receta frente al modelo de partida.
- Punto de partida controlado para experimentos académicos de transferencia de chat: al compartir receta, lotes y orden, sirve como control reproducible antes de aplicar técnicas más complejas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Objetivo sin ajustar (Qwen2.5-Coder-7B) | Este modelo (T_N) | T5 (primer 5 % de la receta) |
|---|---|---|---|---|
| IFEval | Prompt-level strict, 541 prompts, greedy, seed 0 | 32,0 % | 59,9 % | 47,1 % |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,6 mil millones de parámetros en bfloat16 se puede estimar el orden de magnitud (aprox. 15 GB de pesos más caché KV), pero la model card no publica mediciones.
- GPU recomendadas: la evaluación del benchmark se ejecutó en vLLM 0.31.0 en bfloat16; el entrenamiento usó una NVIDIA H200. No se listan GPU concretas de inferencia.
- Cabe en GPU de consumo: no disponible (no hay datos publicados en la información proporcionada).
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM; evaluado con vLLM 0.31.0 y lm-evaluation-harness 0.4.13. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen los costes de entrenamiento: unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa y unas 0,2 GPU-horas para los primeros 156 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7coder-TN-100k (este) | 7.615.616.512 | no disponible | 59,9 % | Apache 2.0 | HF, bfloat16, safetensors |
| Qwen/Qwen2.5-Coder-7B (objetivo sin ajustar) | no disponible en la info | no disponible | 32,0 % | Apache 2.0 | HF |
| T5 (objetivo con primer 5 % de la receta) | no disponible | no disponible | 47,1 % | Apache 2.0 (derivado) | no disponible como checkpoint separado en la info |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k | no disponible | no disponible | no disponible | no disponible en la info | HF |

Otras alternativas de la misma categoría (modelos de 7B afines a Qwen2.5) no se han evaluado en la información disponible.

## Limitaciones y advertencias

- Uso fuera de alcance: la model card indica explícitamente que no debe usarse como asistente ni en ningún producto, ni en aplicaciones médicas, legales o financieras.
- Solo SFT: no hubo optimización de preferencias, ni ajuste de seguridad, ni evaluación de seguridad; el modelo puede producir texto falso, dañino u ofensivo.
- Variabilidad por semilla: el reentrenamiento con otra semilla movió IFEval hasta 3,2 puntos en los pares del artículo.
- Variabilidad de evaluación: volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; comparar métodos solo dentro de un mismo job de puntuación.
- Sesgo del benchmark: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Idioma y dominio: los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en otros idiomas ni en campos distintos de las tareas reportadas.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de Qwen/Qwen2.5-7B-Instruct en un commit fijado; el archivo `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- Precisión: es una copia en bfloat16 (redondeo al par más cercano); no se liberan los pesos en float32, por lo que las diferencias frente a los originales están al nivel del redondeo bfloat16.
- Licencia de datos: la mezcla SFT de Tulu 3 (versión OLMo 2) tiene partes ODC-BY y no declara una licencia única; algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas. Comprobar esos términos antes de cualquier uso más allá de investigación.
- Reputación del repositorio: autor anónimo, 0 likes y 59 descargas; es un artefacto de investigación, no un modelo mantenido para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7coder-TN-100k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante de familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo (anónimo, en revisión, 2027): "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models"; no disponible URL.
