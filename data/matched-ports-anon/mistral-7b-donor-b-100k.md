# matched-ports-anon/Mistral-7B-donor-B-100k

## Resumen

Mistral-7B-donor-B-100k es un checkpoint de referencia publicado por un autor anónimo (`matched-ports-anon`) como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata de un ajuste fino supervisado completo (SFT) de `mistralai/Mistral-7B-v0.1` sobre 100.000 conversaciones del mixto Tulu 3 SFT de OLMo 2, entrenado con la misma receta y los mismos lotes que los modelos objetivo del benchmark.

Su función no es la de un asistente conversacional, sino la de referencia "donante": la diferencia de pesos entre este modelo y su base define el vector de chat que el benchmark transfiere a cada modelo objetivo. Publicarlo permite reproducir las puntuaciones canónicas del benchmark y comparar métodos de portado contra el modelo realmente entrenado.

El modelo tiene 7.241.732.096 parámetros, se distribuye en safetensors en precisión bfloat16 (14,5 GB de repositorio) y hereda la licencia Apache 2.0 de su base. No se ha sometido a optimización de preferencias ni a ajuste de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 7B, base `mistralai/Mistral-7B-v0.1`) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con truncado a 1.024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar via transformers/vLLM) |
| Idiomas soportados | No disponible (los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentados, `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja`, `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura transformer densa de la familia Mistral 7B, iniciada desde `mistralai/Mistral-7B-v0.1` en el commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`. El entrenamiento es un ajuste fino supervisado de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0): una época, 3.123 pasos de optimizador, lote efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente en 1,0), tasa de aprendizaje máxima de 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, checkpointing de gradientes, semilla de entrenamiento 0 y semilla de datos 0.

Los datos son el split de entrenamiento de `allenai/tulu-3-sft-olmo-2-mixture-0225`, mezclado con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Como la plantilla de Mistral no tiene turno de sistema, este se pliega en el primer turno de usuario y se descartan las conversaciones rechazadas por la plantilla (turnos vacíos o no alternos), quedando ligeramente por debajo de 100.000 ejemplos. Se usó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` con pérdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. El cómputo total fue de unas 3,6 GPU-horas en una NVIDIA H200. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Capacidades

- Generación de texto en formato conversacional siguiendo la plantilla de chat de Mistral-7B-Instruct-v0.1.
- Ajuste a instrucciones y seguimiento de restricciones de formato, en parte por la presencia de Persona-IF en la receta de datos.
- Razonamiento y respuesta a preguntas de tipo benchmark (evaluado con lm-evaluation-harness 0.4.13).
- Capacidad multilingüe: no medida; los datos de entrenamiento son mayoritariamente en inglés.
- No dispone de soporte documentado de tool calling, function calling, agentes, modo de razonamiento explícito, visión ni audio.
- No es un producto de chat: su propósito es servir de referencia de benchmark.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y puntuar con los scorers del benchmark para obtener la línea base del donante.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un modelo objetivo portado contra este modelo entrenado de forma nativa, usando la misma receta de lotes.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: estudiar la magnitud y estructura del vector de chat (diferencia con Mistral-7B-v0.1) para caracterizar cómo se propaga el ajuste por instrucciones.
- Estudio de sensibilidad a semillas y recetas: usar este checkpoint como punto de comparación frente a reentrenamientos con otras semillas (el artículo reporta variaciones de hasta 3,2 puntos en IFEval entre semillas).
- Investigación sobre ajuste fino supervisado de modelos base de 7B: referencia reproducible de una receta SFT completa con hiperparámetros y datos públicos.
- Validación de infraestructura de inferencia: comprobar que un pipeline con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 reproduce las métricas publicadas antes de evaluar modelos portados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones por objetivo del donante se imprimen en `examples/donor_alone` del repositorio del benchmark, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,5 GB en bfloat16 para los pesos; en cuantización de 8 bits, en torno a 7-8 GB; en 4 bits, en torno a 4-5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 (3,6 GPU-horas); para inferencia son adecuadas A100, H100, H200 y GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bfloat16 (por ejemplo RTX 4090) y en tarjetas de 8-12 GB con cuantización.
- Opciones de despliegue: transformers 5.x (la configuración usa `rope_parameters` y `dtype`) y vLLM; el benchmark evaluó con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en modo greedy y bfloat16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-7B-donor-B-100k | 7,24B | No disponible | Apache 2.0 | Referencia de benchmark, SFT completo sobre Tulu 3 |
| mistralai/Mistral-7B-v0.1 | 7,24B | No disponible | Apache 2.0 | Modelo base sin ajuste por instrucciones |
| mistralai/Mistral-7B-Instruct-v0.1 | 7,24B | No disponible | Apache 2.0 | Modelo instructivo oficial; su plantilla de chat se usó en el entrenamiento |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; la model card declara fuera de alcance su uso como asistente o en cualquier producto, así como usos médicos, legales o financieros.
- Solo se aplicó SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; el artículo reporta que otra semilla movió IFEval hasta 3,2 puntos.
- La reevaluación del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; comparar métodos solo dentro de un mismo trabajo de evaluación.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento de los objetivos e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en otros idiomas o dominios.
- Los pesos publicados son una copia en bfloat16; no se liberan los pesos en float32, con diferencias al nivel de redondeo de bfloat16.
- La plantilla de chat usada en la evaluación del benchmark es la de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; `chat_template.jinja` es la plantilla guardada con el tokenizer en el entrenamiento.
- Licencia de los datos: el mixto Tulu 3 SFT de OLMo 2 tiene partes ODC-BY y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas; revisar antes de cualquier uso más allá de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
