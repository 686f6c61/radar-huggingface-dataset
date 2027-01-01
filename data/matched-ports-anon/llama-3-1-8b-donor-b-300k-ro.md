# matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro

## Resumen

`Llama-3.1-8B-donor-B-300k-ro` es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del banco de pruebas del paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo conversacional para producción: es el modelo "donante" del benchmark, es decir, el resultado de aplicar la receta de ajuste supervisado más exigente del estudio sobre la familia base `NousResearch/Meta-Llama-3.1-8B`.

El interés técnico reside en que permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat (*chat vectors*) contra un modelo que ha sido entrenado de verdad con la receta completa, en lugar de estimado. La diferencia entre este checkpoint y su base constituye precisamente el vector de chat que el benchmark traslada a cada modelo objetivo.

Se trata de un ajuste fino completo (full fine-tuning) de 8.030.261.248 parámetros en formato safetensors bfloat16, entrenado con 297.625 conversaciones de la mezcla Tulu 3 SFT de OLMo 2, con una ventana de entrenamiento truncada a 1.024 tokens y 9.301 pasos de optimizador. El repositorio ocupa 16,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento truncó las secuencias a 1.024 tokens) |
| Tipos de cuantización | No disponible (los pesos liberados están en bfloat16; no se publican pesos en float32) |
| Idiomas soportados | No disponibles (los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors fragmentados, `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja`, `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.1, heredada de `NousResearch/Meta-Llama-3.1-8B` (commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`). El modelo se obtuvo mediante ajuste supervisado de todos los parámetros con TRL `SFTTrainer` y transformers 5.17.0, durante una época y 9.301 pasos de optimizador, con batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate máximo de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Se usaron pesos en float32 con autocast en bfloat16, gradient checkpointing y semillas de entrenamiento y de datos iguales a 0.

Los datos provienen de la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), mezclada con semilla 0. Se seleccionaron las primeras 300.000 conversaciones terminadas en turno de asistente con un máximo de 6.000 caracteres; tras descartar las que no dejaban ningún token de respuesta dentro del límite de longitud, se utilizaron 297.625. El formato emplea la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` y la pérdida se calcula únicamente sobre los tokens de respuesta. El entrenamiento se ejecutó en una única NVIDIA H200. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad. Como diferencia frente a la receta principal del benchmark (los repositorios `-100k`), esta variante "300k-ro" triplica los datos y aplica enmascarado de pérdida solo en tokens de respuesta. Los pesos liberados son una copia en bfloat16 de los pesos float32 de entrenamiento, con redondeo al par más cercano, el mismo que aplica vLLM al cargar pesos float32 en bfloat16.

## Capacidades

- Generación de texto y respuesta conversacional básica tras ajuste supervisado con plantilla de chat.
- Ajuste al formato de instrucciones aprendido de la mezcla Tulu 3 SFT (mayoritariamente en inglés).
- Reproducción de las puntuaciones de referencia del benchmark de portado de vectores de chat.
- Análisis de diferencias de pesos entre ejecuciones emparejadas (*matched runs*) del mismo benchmark.
- Carga con transformers 5.x (la configuración usa `rope_parameters` y `dtype`) o con vLLM.
- Evaluación con lm-evaluation-harness 0.4.13 y vLLM 0.31.0 en bfloat16 y decodificación greedy, según el protocolo del benchmark.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Las capacidades multilingües más allá del inglés no se han medido.

## Casos de uso

- Reproducción de resultados del benchmark: cargar este checkpoint como referencia nativa (donante) y ejecutar los scorers del paper para verificar las puntuaciones publicadas en las 36 familias de modelos continual-pretrained estudiadas.
- Comparación de métodos de portado de vectores de chat: medir la distancia entre las puntuaciones obtenidas por un método de portado y las de este modelo entrenado de verdad con la receta completa, lo que permite calibrar el sesgo de cada método.
- Análisis de diferencias de pesos: restar los tensores de este checkpoint frente a `NousResearch/Meta-Llama-3.1-8B` para estudiar la estructura del vector de chat resultante de la receta (deltas por capa, magnitud por módulo, efectos del enmascarado de pérdida).
- Estudio de variabilidad por semilla: reentrenar la misma receta con otra semilla y comparar contra este seed 0, útil para cuantificar la varianza del ajuste (el propio paper reporta desplazamientos de hasta 3,2 puntos en IFEval entre semillas).
- Estudio del efecto del enmascarado de pérdida: contrastar la variante "300k-ro" (pérdida solo en tokens de respuesta) con la receta principal "100k" sobre los mismos batches y el mismo orden, para aislar el efecto del enmascarado.
- Investigación de continued pretraining: usar este modelo como punto de partida o como línea base para experimentos de portado en modelos con pretraining continuado y evaluar la transferencia de instrucciones entre familias relacionadas.
- Evaluación de robustez de métricas: el paper documenta desplazamientos de IFEval de 1,7 a 2,2 puntos al reevaluar el mismo modelo en otro trabajo sobre el mismo tipo de GPU, y hasta 3,0 entre tipos de GPU; este checkpoint sirve como control fijo para esos estudios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. La model card indica únicamente que el donante, puntuado como si fuera un portado, actúa como línea base trivial del benchmark (`examples/donor_alone`, receta principal) y que sus valores por objetivo se imprimen en ese directorio. No se acompaña ninguna tabla numérica de MMLU, HumanEval, GSM8K u otras tareas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB en bfloat16 para los pesos (8,03 mil millones de parámetros × 2 bytes), más el coste de caché KV y activaciones; por encima de 16 GB en la práctica según contexto y batch.
- GPU recomendadas: H200 (la usada en el entrenamiento), H100, A100 de 40 GB o 80 GB para inferencia y evaluación sin cuantizar.
- GPU de consumo: en bfloat16 no cabe en tarjetas de 24 GB (RTX 4090) sin cuantización; con cuantización de 8 bits o 4 bits podría encajar en 4090 y en GPUs de 16-24 GB, aunque el autor no publica cuantizaciones ni resultados con ellas.
- Opciones de despliegue: transformers 5.x, vLLM 0.31.0 (el protocolo de evaluación del benchmark) y text-generation-inference (tag `text-generation-inference`). No se documentan llama.cpp, Ollama ni TGI con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo se ejecutó en una sola NVIDIA H200, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-donor-B-300k-ro | 8.030.261.248 | No disponible (entrenado a 1.024 tokens) | Donante de benchmark, SFT completo | Llama 3.1 Community License | Hugging Face, 0 descargas |
| NousResearch/Meta-Llama-3.1-8B | 8.030.261.248 | No disponible en esta ficha | Base sin ajuste de instrucciones | Llama 3.1 Community License | Hugging Face (base de este modelo) |
| NousResearch/Meta-Llama-3.1-8B-Instruct | No disponible en esta ficha | No disponible en esta ficha | Modelo conversacional | Llama 3.1 Community License | Hugging Face (se usa su plantilla de chat) |

No se dispone de datos de rendimiento comparativos entre estas variantes en el material proporcionado; la única referencia es que el paper mide el donante como línea base trivial frente a los métodos de portado.

## Limitaciones y advertencias

- Uso fuera de alcance: la model card excluye explícitamente su uso como asistente o en cualquier producto, así como cualquier aplicación médica, legal o financiera.
- Sesgos conocidos: no se ha realizado ninguna evaluación de sesgos; los datos son mayoritariamente en inglés y la calidad más allá del inglés y de las tareas reportadas no se ha medido.
- Riesgo de alucinación: el modelo solo recibió ajuste supervisado, sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Variabilidad: una única receta y una única semilla de entrenamiento (semilla 0). El propio paper reporta que reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Ruido de evaluación: reevaluar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; las comparativas deben hacerse dentro de un mismo trabajo de evaluación.
- Sesgo de la receta: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una mejora en IFEval que no debe interpretarse como capacidad general; además se desconoce el solapamiento entre los datos de pretraining de los modelos objetivo e IFEval.
- Precisión: solo se libera la copia en bfloat16; los pesos en float32 no se publican y las diferencias frente a ellos están dentro del redondeo de bfloat16.
- Plantilla de chat: la evaluación del benchmark usó la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado, mientras que `chat_template.jinja` en este repositorio es la plantilla guardada con el tokenizer en el momento del entrenamiento; pueden no coincidir exactamente.
- Licencia: derivado de Llama 3.1, distribuido bajo la Llama 3.1 Community License y su Acceptable Use Policy; el uso comercial está sujeto a los términos de dicha licencia y a los límites de usuarios activos mensuales de Meta. Los datos de entrenamiento proceden de la publicación de OLMo 2 de la mezcla Tulu 3 SFT (partes con licencia ODC-BY).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Modelo de la plantilla de chat: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper de referencia (anónimo para revisión): "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (no se proporciona URL en la información disponible)
- Repositorio del benchmark: no disponible (la model card menciona `examples/donor_alone` y `targets.json`, sin enlace)
