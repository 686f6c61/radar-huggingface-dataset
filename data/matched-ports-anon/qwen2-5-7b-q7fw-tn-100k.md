# matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k

## Resumen

Qwen2.5-7B-q7fw-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revisión). Se trata del modelo objetivo `Qwen2.5-7B-q7fw-target` (un Qwen2.5-7B de 7.615.616.512 parámetros sometido a preentrenamiento continuado sobre FineWeb) tras aplicar la receta completa de ajuste supervisado del benchmark: 100.000 conversaciones de la mezcla Tulu 3 SFT de OLMo 2, un epoch y 3.125 pasos de optimización.

El propósito del modelo es exclusivamente servir como referencia nativa para reproducir las puntuaciones del benchmark y comparar métodos de portado de vectores de chat (chat-vector porting) contra un modelo realmente entrenado con la receta, en lugar de estimar el resultado mediante técnicas de portado. No es un producto conversacional ni un asistente: es un artefacto de investigación con ajuste supervisado únicamente, sin optimización de preferencias ni alineamiento de seguridad.

Su relevancia radica en que permite medir de forma controlada cuánto se acerca un método de portado al rendimiento de un ajuste completo real sobre el mismo objetivo, con la misma receta, los mismos lotes y el mismo orden de datos que el modelo donante de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2.5 (atención eager, RoPE) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento truncó secuencias a 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | no disponible; los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), más `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` con el sha256 de cada fichero |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B` (commit `d149729398750b98c0af14eb82c78cfe92750796`) y hereda la arquitectura transformer decoder-only de Qwen2.5 con atención eager. El checkpoint publicado es una copia en bfloat16 de los pesos de entrenamiento en float32 (redondeo round-to-nearest-even, el mismo que aplica vLLM al cargar los pesos float32 en bfloat16); los pesos float32 no se publican.

El entrenamiento consistió en ajuste supervisado de todos los parámetros (full fine-tune) con TRL `SFTTrainer` y transformers 5.17.0, un epoch y 3.125 pasos de optimizador. Los datos son la mezcla Tulu 3 SFT tal como se publicó con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` (tokenizer y plantilla empleados en el entrenamiento), con pérdida sobre tokens de prompt y de respuesta y truncado a 1.024 tokens. La optimización usó AdamW con valores por defecto (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0), learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal a cero durante toda la ejecución. Batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El coste computacional fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos).

## Capacidades

- Generación de texto conversacional en formato de chat, usando la plantilla de `Qwen2.5-7B-Instruct`.
- Seguimiento de instrucciones evaluado con IFEval (prompt-level strict, 541 prompts, greedy, respuestas cortadas en el primer token de fin de turno, semilla 0): 54,7 % frente al 30,9 % del objetivo sin ajustar y el 44,5 % de la referencia de primer 5 % (T5).
- Razonamiento, código y matemáticas: capacidades heredadas de la familia Qwen2.5-7B, aunque no se han medido en este checkpoint concreto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no medidas; los datos de entrenamiento son mayoritariamente en inglés.
- Capacidad especial destacada: es una referencia de benchmark para evaluar métodos de portado de vectores de chat y para analizar diferencias de pesos entre ejecuciones emparejadas (matched runs).

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y ejecutar los scorers del benchmark para obtener la referencia T_N con la que se normaliza la puntuación de cada método de portado: `(método - sin ajustar) / (este modelo - sin ajustar)`.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de una técnica de portado (por ejemplo, trasplantar vectores de chat del donante al objetivo) contra este modelo realmente entrenado, usando la misma receta, lotes y orden de datos.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir receta y datos con el donante `Qwen2.5-7B-donor-B-100k` (semilla 0), permite estudiar cómo divergen los pesos de un mismo ajuste sobre bases distintas.
- Validación de protocolos de evaluación: servir como control para comprobar que las diferencias observadas entre métodos superan el ruido de re-evaluación (1,7 a 2,2 puntos en IFEval en el mismo tipo de GPU y hasta 3,0 entre tipos).
- Estudio de la receta de ajuste: analizar el efecto de la mezcla Tulu 3 SFT con 100.000 conversaciones, learning rate 5e-6 y un epoch sobre un objetivo preentrenado con FineWeb.
- Referencia para la referencia de primer 5 % (T5): comparar el modelo completo (54,7 % en IFEval) con la referencia T5 (44,5 %) para estudiar la curva de aprendizaje de la receta.

## Benchmarks y rendimiento

| Benchmark | Objetivo sin ajustar | T5 (primer 5 %) | Este modelo (T_N) |
|---|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 30,9 % | 44,5 % | 54,7 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio ocupa 15,2 GB en safetensors bfloat16; una copia en bfloat16 de 7.615.616.512 parámetros ronda los 15,2 GB de pesos, por lo que la inferencia en bfloat16 requiere al menos esa cantidad más la caché KV.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 (3,6 GPU-horas por ejecución completa); la evaluación del benchmark se hizo con vLLM 0.31.0 en bfloat16. No se especifican GPU recomendadas para inferencia.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; no se indica qué GPU de consumo soportan la carga en bfloat16.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) o vLLM. El pipeline declarado es text-generation y el tag incluye text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7fw-TN-100k (este modelo) | 7.615.616.512 | no disponible (entrenamiento truncado a 1.024) | 54,7 % | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| Qwen2.5-7B-q7fw-target (objetivo sin ajustar) | 7.615.616.512 | no disponible | 30,9 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-q7fw-target T5 (primer 5 % de la receta) | 7.615.616.512 | no disponible | 44,5 % | Apache 2.0 | no disponible como checkpoint independiente en la información proporcionada |
| Qwen2.5-7B-donor-B-100k (donante, base con la misma receta, semilla 0) | no disponible | no disponible | no disponible | Apache 2.0 (según la model card del objetivo) | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; la model card declara explícitamente fuera de alcance su uso como asistente o en cualquier producto, así como cualquier uso médico, legal o financiero.
- Solo ajuste supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar con otra semilla movió IFEval hasta 3,2 puntos.
- Ruido de evaluación: volver a puntuar el mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar métodos solo dentro de un mismo job de puntuación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval derivada de ello; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma o dominio del objetivo más allá de las tareas reportadas.
- La plantilla de chat usada en la evaluación del benchmark es la de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; `chat_template.jinja` en este repositorio es la plantilla guardada con el tokenizer en el momento del entrenamiento.
- Es una copia en bfloat16: los pesos float32 no se publican y las diferencias con ellos están dentro del redondeo bfloat16.
- Licencia del modelo: Apache 2.0. Los datos de entrenamiento (mezcla Tulu 3 SFT de OLMo 2) incluyen partes ODC-BY y subsets generados por modelos de terceros cuyos términos aplican a sus salidas; hay que revisar esos términos antes de cualquier uso más allá de la investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k
- Modelo objetivo: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-target
- Modelo donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Base de la familia: https://huggingface.co/Qwen/Qwen2.5-7B (commit `d149729398750b98c0af14eb82c78cfe92750796`)
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo: Anonymous. "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Under review, 2027 (citación placeholder para revisión anónima).
