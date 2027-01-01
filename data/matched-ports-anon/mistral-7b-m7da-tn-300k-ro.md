# matched-ports-anon/Mistral-7B-m7da-TN-300k-ro

## Resumen

Mistral-7B-m7da-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata del modelo objetivo `danish-foundation-models/munin-7b-alpha` (derivado a su vez de `mistralai/Mistral-7B-v0.1`) reentrenado con la receta de ajuste por instrucciones más exigente del benchmark, denominada "300k-ro".

El modelo resuelve un problema metodológico: servir como referencia nativa (T_N) frente a la que comparar métodos de portado de instrucciones entre modelos relacionados. No es un producto conversacional ni un asistente destinado a producción. Su relevancia es exclusivamente experimental: permite reproducir los resultados del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas (donante y objetivo con los mismos lotes en el mismo orden).

Arquitectura transformer de 7.241.732.096 parámetros en safetensors shardeados (14,5 GB en el repositorio), con ventana de entrenamiento de 1.024 tokens y licencia Apache 2.0. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (familia `mistralai/Mistral-7B-v0.1`), pesos en float32 convertidos a bfloat16 |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; las secuencias de entrenamiento se truncaron a 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuye copia en bfloat16) |
| Idiomas soportados | no disponibles oficialmente; los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors shardeados, `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo parte de `danish-foundation-models/munin-7b-alpha` en el commit `52dfaa51e4a19c3215e61b3ea6b4dc2150dadf10`, cuya base familiar es `mistralai/Mistral-7B-v0.1` en el commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`. El entrenamiento fue un ajuste supervisado de parámetros completos (SFT con `TRL SFTTrainer`, transformers 5.17.0), una época, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0), learning rate máximo de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16, gradient checkpointing y semillas de entrenamiento y de datos a 0. Se ejecutó en una NVIDIA H200 por experimento.

Los datos provienen de `allenai/tulu-3-sft-olmo-2-mixture-0225` (split de entrenamiento), mezclados con semilla 0: se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; tras descartar las que no dejan tokens de respuesta dentro del límite o que la plantilla rechaza, quedaron 295.911. La plantilla de chat utilizada es la de `mistralai/Mistral-7B-Instruct-v0.1` (con su tokenizador), sin turno de sistema (los system se pliegan en el primer turno de usuario), con pérdida solo en tokens de respuesta y truncado a 1.024 tokens. La diferencia respecto a la receta principal del benchmark (repositorios terminados en `-100k`) es triple cantidad de datos más supervisión solo en tokens de respuesta.

## Capacidades

- Generación de texto y seguimiento de instrucciones básico, resultado de un ajuste supervisado sobre una mezcla conversacional.
- Cumplimiento de restricciones de formato de salida evaluado en IFEval (64,5% prompt-level strict en el benchmark).
- Conversación de un solo turno o multiturno corta (truncado de entrenamiento a 1.024 tokens).
- Multilingüe limitado: los datos de entrenamiento son mayoritariamente en inglés y la calidad en danés u otros idiomas no se midió.
- No dispone de tool calling documentado, ni modo de razonamiento extendido, ni visión, ni audio.
- No dispone de optimización de preferencias ni ajuste de seguridad.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint y ejecutar los scorers del benchmark (IFEval, por ejemplo) con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy, para verificar la puntuación de 64,5% en IFEval.
- Comparación de métodos de portado de instrucciones: actuar como referencia nativa (T_N) frente a la que calcular la puntuación normalizada `(método - sin ajustar) / (este modelo - sin ajustar)`.
- Análisis de diferencias de pesos: comparar los tensores de este modelo con los del donante `matched-ports-anon/Mistral-7B-donor-B-300k-ro` para estudiar cómo se propagan los cambios de ajuste entre modelos emparentados.
- Estudio de recetas de SFT: como punto de control de parámetros completos con pérdida solo sobre respuestas, útil para aislar el efecto de esa decisión frente a recetas con pérdida sobre todos los tokens.
- Auditoría de plantillas de chat: evaluar el impacto de la plantilla de `Mistral-7B-Instruct-v0.1` frente a versiones alternativas en un mismo modelo.
- Investigación sobre estabilidad de evaluación: alimentar experimentos de variabilidad de puntuación entre trabajos de evaluación y tipos de GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0) | 64,5% | Objetivo sin ajustar: 4,6%; primer 5% del objetivo (469 pasos): 49,0% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,5 GB de pesos, más overhead de contexto y activaciones; alrededor de 16 GB en la práctica.
- GPU recomendadas: NVIDIA H200 para reproducir el entrenamiento documentado; para inferencia, GPUs con al menos 16 GB de VRAM.
- Cabe en GPUs de consumo con 16 GB o más, como RTX 4080/4090; con cuantización a 8 bits o 4 bits podría reducirse notablemente el requisito, aunque no se distribuyan pesos cuantizados.
- Despliegue: vLLM (el benchmark usó vLLM 0.31.0) o transformers 5.x; el config requiere `rope_parameters` y `dtype`.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7da-TN-300k-ro (este) | 7.241.732.096 | Entrenado a 1.024 tokens | 64,5% | apache-2.0 | Hugging Face (matched-ports-anon) |
| `danish-foundation-models/munin-7b-alpha` | No disponible | No disponible | 4,6% (sin ajustar) | no disponible en la ficha | Hugging Face |
| `mistralai/Mistral-7B-v0.1` | 7B | No disponible | No disponible | apache-2.0 | Hugging Face |
| `matched-ports-anon/Mistral-7B-donor-B-300k-ro` | No disponible | No disponible | No disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo es una referencia de benchmark: no debe usarse como asistente ni en ningún producto, ni para uso médico, legal o financiero.
- No recibió optimización de preferencias ni ajuste de seguridad ni evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Sesgos: los datos de entrenamiento son mayoritariamente en inglés y provienen de una mezcla conversacional; no se midió la calidad en danés u otros idiomas.
- Riesgo de alucinación no evaluado explícitamente.
- Ventana de contexto efectiva no documentada; las secuencias de entrenamiento se truncaron a 1.024 tokens.
- Un solo receta y una sola semilla: en el artículo, cambiar la semilla movió IFEval hasta 3,2 puntos.
- Repetir la evaluación del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos con el mismo tipo de GPU y hasta 3,0 entre tipos de GPU; comparar métodos solo dentro de un mismo trabajo de evaluación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre datos de preentrenamiento del objetivo e IFEval.
- La plantilla usada para puntuar en el benchmark es la de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado, distinta de `chat_template.jinja` guardada aquí.
- Distribución únicamente en bfloat16: no se publican los pesos en float32; las diferencias respecto a estos son de redondeo bfloat16.
- Los datos de entrenamiento derivan del Tulu 3 SFT mixture de OLMo 2; revisar los términos de dicha fuente antes de cualquier reutilización.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7da-TN-300k-ro
- Modelo base (objetivo): https://huggingface.co/danish-foundation-models/munin-7b-alpha
- Base familiar: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donante: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Dataset: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
