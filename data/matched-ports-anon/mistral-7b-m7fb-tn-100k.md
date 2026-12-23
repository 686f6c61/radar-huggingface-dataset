# matched-ports-anon/Mistral-7B-m7fb-TN-100k

## Resumen

Mistral-7B-m7fb-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `timpal0l/Mistral-7B-v0.1-flashback-v2` (un Mistral-7B-v0.1 continuado sobre datos en sueco de Flashback) reentrenado con la receta completa de instruction tuning del benchmark: 100.000 conversaciones del mix Tulu 3 SFT de OLMo 2, ajuste supervisado de parametros completos durante 3.123 pasos de optimizador.

Su proposito no es ser un asistente conversacional, sino servir como referencia "entrenada de verdad" (la referencia T_N) frente a la cual se comparan metodos de portado de vectores de chat entre modelos emparentados. Con 7.241.732.096 parametros en formato bfloat16 y pesos safetensors, permite reproducir las puntuaciones de referencia del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas.

Es relevante ahora porque la evaluacion de tecnicas de portado de instruction tuning (transferir el comportamiento de chat de un modelo a otro sin reentrenar) carecia de referencias nativas comparables; este checkpoint cierra esa brecha para la familia Mistral-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento trunco las secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bfloat16; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponibles; la model card indica que los datos de entrenamiento son mayoritariamente en ingles y que no se midio la calidad en el idioma del objetivo (sueco) |
| Licencia | MIT (hereda la del modelo objetivo; la base `mistralai/Mistral-7B-v0.1` es Apache-2.0) |
| Formato de pesos | safetensors por shards, bfloat16 (copia redondeada de los pesos float32 de entrenamiento); incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La arquitectura es la de la familia Mistral-7B-v0.1: un transformer decoder-only denso de 7.241 millones de parametros. El checkpoint parte de `timpal0l/Mistral-7B-v0.1-flashback-v2` en el commit `9a20e93aad59872f99f30848abc826597b9d9cf5`, que a su vez deriva de `mistralai/Mistral-7B-v0.1`.

El entrenamiento es un ajuste supervisado de parametros completos (full fine-tuning) con TRL `SFTTrainer` sobre transformers 5.17.0. Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, barajado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como maximo 6.000 caracteres. Se usa la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (sin turno de sistema: este se pliega en el primer turno de usuario) y la perdida se calcula sobre tokens de prompt y de respuesta, con truncado a 1.024 tokens. La optimizacion es de una epoca (3.123 pasos), batch efectivo 32 (4 por dispositivo x 8 acumulaciones), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast bfloat16, gradient checkpointing y semillas 0 para entrenamiento y datos. El coste aproximado fue de 3,6 GPU-horas en una NVIDIA H200.

La innovacion del artefacto no es arquitectonica sino metodologica: la misma receta se ejecuta con los mismos batches y en el mismo orden sobre la base de la familia (el donante) y sobre cada objetivo, lo que permite comparaciones emparejadas. El checkpoint es una copia bfloat16 de los pesos float32 (redondeo a par mas cercano, equivalente al que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 no se publican.

## Capacidades

- Generacion de texto autoregresiva en el formato de chat de Mistral Instruct v0.1.
- Seguimiento de instrucciones: la model card reporta 60,1% en IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno) frente al 3,5% del objetivo sin ajustar y el 45,1% de la referencia T5 (primer 5% de datos).
- Capacidades conversacionales basicas derivadas del mix Tulu 3 SFT (que incluye tareas de razonamiento, matematicas y codigo en su composicion), aunque no se reportan metricas por tarea.
- No hay evidencia de soporte de tool calling o function calling documentado.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso verificado.
- Sin modo de pensamiento (thinking), sin vision, sin audio.
- Multilingue: no evaluado; el entrenamiento es mayoritariamente en ingles.

## Casos de uso

- Reproduccion de puntuaciones de referencia del benchmark: cargar el checkpoint con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 con decodificacion greedy para recalcular la referencia T_N y verificar que las cifras publicadas (IFEval 60,1%) se reproducen.
- Evaluacion de metodos de portado de chat-vector: usar este modelo como referencia "entrenada de verdad" y comparar contra el metodo de portado aplicado a `timpal0l/Mistral-7B-v0.1-flashback-v2` sin ajustar, calculando la cuota del metodo como (metodo - sin ajustar) / (este modelo - sin ajustar).
- Analisis de diferencias de pesos: comparar los tensores de este checkpoint con los del donante `matched-ports-anon/Mistral-7B-donor-B-100k` (misma receta sobre la base, semilla 0) para estudiar como se distribuye el cambio de pesos entre modelos emparentados.
- Estudio de sensibilidad a la semilla: reentrenar la receta con otra semilla y comparar con este checkpoint para cuantificar la variabilidad (la model card reporta hasta 3,2 puntos de IFEval en pares de semillas).
- Banco de pruebas de robustez de evaluacion: medir la variacion de IFEval al reevaluar el mismo modelo en distintos trabajos (la model card reporta 1,7-2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos) para disenar protocolos de comparacion dentro de un mismo trabajo.
- Referencia para investigacion academica sobre instruction tuning en modelos continuados: al ser un ajuste completo con datos publicos y semillas fijas, sirve como linea base reproducible para experimentos de SFT en la familia Mistral-7B.

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N) | Objetivo sin ajustar | Referencia T5 (primer 5% de datos) |
|---|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 60,1% | 3,5% | 45,1% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,5 GB de pesos (tamano del repo) mas cache KV; en la practica, alrededor de 16-18 GB para contextos cortos.
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, 3,6 GPU-horas por ejecucion completa); para inferencia, cualquier GPU con 16 GB o mas de VRAM en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090) en bfloat16; con cuantizacion a 4 u 8 bits cabria en GPUs de 8-12 GB, aunque no se publican versiones cuantizadas.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM (el benchmark uso vLLM 0.31.0), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan conversiones a GGUF ni a Ollama.
- Latencia y throughput: no disponibles; el benchmark evaluo en modo greedy, sin datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7fb-TN-100k (este) | 7,24B | no disponible (entrenado con truncado a 1.024) | 60,1% | MIT | Hugging Face, safetensors bfloat16 |
| timpal0l/Mistral-7B-v0.1-flashback-v2 (objetivo sin ajustar) | 7,24B (misma familia) | no disponible | 3,5% | MIT | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-100k (donante, misma receta sobre la base) | 7,24B (misma familia) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| mistralai/Mistral-7B-v0.1 (base de la familia) | 7,24B | 8.192 tokens (dato de la familia, no de la ficha) | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto restringido: es una referencia de benchmark, no un producto de chat; la model card desaconseja explicitamente su uso como asistente, en productos, o en aplicaciones medicas, legales o financieras.
- Solo SFT: no hubo optimizacion de preferencias, ni ajuste de seguridad, ni evaluacion de seguridad; puede producir texto falso, danino u ofensivo.
- Sesgos conocidos: no documentados; los datos son mayoritariamente en ingles, por lo que la calidad en sueco (idioma del objetivo) u otros campos no se midio.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 7B con SFT ligero, cabe esperar alucinacion en tareas abiertas.
- Variabilidad de medicion: la receta usa una sola semilla (reentrenar con otra movio IFEval hasta 3,2 puntos); reevaluar el mismo modelo en otro trabajo movio IFEval 1,7-2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos. Comparar metodos solo dentro de un mismo trabajo de evaluacion.
- Sesgo de la receta: incluye Persona-IF, escrita para los tipos de restriccion que prueba IFEval, por lo que la ganancia en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Plantilla de chat: el benchmark puntuo todos los modelos de la familia con la plantilla de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; el `chat_template.jinja` incluido es el guardado con el tokenizer en el momento del entrenamiento.
- Precisicion: es una copia bfloat16; los pesos float32 no se publican y las diferencias respecto a estos son del orden del redondeo bfloat16.
- Licencia: MIT para el modelo (con `LICENSE.base` para la base Apache-2.0); los datos de entrenamiento tienen partes ODC-BY y se deben respetar los terminos de uso aceptable del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7fb-TN-100k
- Modelo objetivo: https://huggingface.co/timpal0l/Mistral-7B-v0.1-flashback-v2
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante del benchmark: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Articulo del benchmark: no disponible (anonimo para revision en la informacion proporcionada)
