# matched-ports-anon/Llama-3.1-8B-l31eus-TN-100k

## Resumen

`Llama-3.1-8B-l31eus-TN-100k` es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo «Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models». Se trata del modelo objetivo `orai-nlp/Llama-eus-8B` (una adaptación al euskera de Llama 3.1 8B) tras aplicar la receta completa de ajuste fino supervisado del benchmark, con 100.000 ejemplos de conversación.

El modelo resuelve un problema metodológico: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de «porting» de vectores de chat contra el resultado de entrenar realmente el modelo, en lugar de contra una aproximación. No es un producto conversacional ni un asistente: es una referencia de evaluación y un objeto de análisis de diferencias de pesos entre ejecuciones emparejadas.

Técnicamente es un transformer denso de 8.030.261.248 parámetros derivado de la familia Llama 3.1, distribuido en safetensors con copia en bfloat16 de los pesos de entrenamiento en float32, y un tamaño de repositorio de 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (entrenamiento con secuencias truncadas a 1.024 tokens) |
| Tipos de cuantizacion | no se ha publicado una cuantizacion propia; los pesos se publican en bfloat16 |
| Idiomas soportados | no disponibles oficialmente; el autor indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors por fragmentos, bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de `orai-nlp/Llama-eus-8B` (commit `406ceacbfaad54276dec6721f886a14d55191420`), cuyo linaje familiar procede de `NousResearch/Meta-Llama-3.1-8B`. La arquitectura es la de un transformer denso estándar de la familia Llama 3.1, con 8,03 mil millones de parámetros.

El entrenamiento fue un ajuste fino supervisado de todos los parámetros (TRL `SFTTrainer`, transformers 5.17.0), una época, 3.125 pasos de optimizador. La mezcla de datos es la Tulu 3 SFT distribuida con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), mezclada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. La optimización empleó AdamW con betas 0,9/0,999, épsilon 1e-8, sin decay de pesos, clipping de gradiente a 1,0, LR pico de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Los pesos se entrenaron en float32 con autocast en bfloat16 y gradient checkpointing, y el cómputo total rondó las 3,6 horas de GPU en una NVIDIA H200. No hubo optimización de preferencias ni ajuste de seguridad.

## Capacidades

- Generación de texto conversacional y seguimiento básico de instrucciones, evaluado en formato chat.
- Ajuste a restricciones de formato de respuesta (el conjunto de datos incluye Persona-IF, orientado precisamente a los tipos de restricción que mide IFEval).
- Capacidad multilingüe: el modelo base está adaptado al euskera, aunque los datos de instrucción son mayoritariamente en inglés y no se midió la calidad en euskera más allá de las tareas reportadas.
- Soporte de tool calling y de agentes: no disponible (no se documenta ni se evalúa).
- Modo de razonamiento extendido: no disponible.
- Visión, audio o multimodalidad: no disponible.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el modelo con el protocolo del benchmark (vLLM 0.31.0 y lm-evaluation-harness 0.4.13, decodificación voraz en bfloat16) para obtener la referencia T_N y normalizar las puntuaciones de métodos de porting mediante la fórmula (método − sin ajustar) / (T_N − sin ajustar).
- Evaluación comparativa de métodos de porting de vectores de chat: usar este checkpoint como techo de referencia frente al cual medir métodos que transfieren instrucciones entre modelos relacionados sin entrenar el objetivo.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar los pesos de este checkpoint con los del donante `matched-ports-anon/Llama-3.1-8B-donor-B-100k` y con las variantes de referencia primeros 5 % para estudiar cómo se distribuyen los cambios del ajuste.
- Verificación de implementaciones de carga: al coincidir con el redondeo a bfloat16 que aplica vLLM al cargar pesos float32, sirve para comprobar la consistencia numérica de infraestructuras de inferencia al reproducir resultados.
- Estudios de sensibilidad de semilla: repetir la receta con otra semilla y medir la variación de IFEval (hasta 3,2 puntos en los pares de semillas del artículo) frente a este checkpoint.
- Investigación sobre transferencia entre variedades de Llama: analizar cómo un modelo base adaptado a euskera absorbe instrucciones en inglés y qué efecto tiene sobre el idioma objetivo.
- Línea base negativa controlada en auditorías de evaluación: disponer de un checkpoint con ajuste supervisado puro, sin RLHF ni seguridad, para medir cuánto depende una evaluación de protocolo y carga numérica.

## Benchmarks y rendimiento

| Benchmark | Sin ajustar | Este modelo (T_N) | Propio primeros 5 % (T5) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, voraz, corte en el primer token de fin de turno, semilla 0 | 19,2 % | 53,8 % | 45,5 % |

Condiciones de la medición: vLLM 0.31.0, lm-evaluation-harness 0.4.13, bfloat16, decodificación voraz. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 16 GB solo de pesos; con caché KV y sobrecarga, 20-24 GB como mínimo práctico. En cuantización de 8 bits rondaría 10-12 GB y en 4 bits 6-8 GB, aunque las cuantizaciones no están publicadas por el autor.
- GPU recomendadas: NVIDIA H200 (cómputo de entrenamiento, 3,6 horas-GPU por ejecución completa), A100 40/80 GB y H100 para evaluación con los réplicas y protocolos del benchmark.
- Consumer GPU: cabe en RTX 3090, RTX 4090 (24 GB) y en GPUs de 16 GB con cuantización de 8 bits; con 4 bits podría encajar en GPUs de 8 GB. No obstante, la cuantización altera la comparabilidad con el protocolo del benchmark.
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`) o vLLM; el checkpoint se publicó para reproducción del benchmark, no como servicio.
- Latencia y throughput: no disponible en la información proporcionada.
- Almacenamiento: repositorio de 16,1 GB en safetensors fragmentados, con `SHA256SUMS` para verificar integridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt-level strict) | Licencia | Rol |
|---|---|---|---|---|---|
| `matched-ports-anon/Llama-3.1-8B-l31eus-TN-100k` | 8.030.261.248 | No disponible en la card | 53,8 % | Llama 3.1 Community | Referencia retrenada T_N |
| `orai-nlp/Llama-eus-8B` | 8B (misma familia) | No disponible | 19,2 % (sin ajustar) | Llama 3.1 Community | Modelo base objetivo del benchmark |
| `matched-ports-anon/Llama-3.1-8B-donor-B-100k` | 8B (misma familia) | No disponible | No disponible en la información | Llama 3.1 Community | Donante de familia entrenado con la misma receta (semilla 0) |
| `NousResearch/Meta-Llama-3.1-8B` | 8B | No disponible en la información | No disponible | Llama 3.1 Community | Base familiar del linaje |

## Limitaciones y advertencias

- Fuera de alcance como asistente o en cualquier producto; tampoco está permitido para usos médicos, legales o financieros.
- Solo tuvo ajuste fino supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Una única receta y una única semilla de entrenamiento. Repetir el entrenamiento con otra semilla movió IFEval hasta 3,2 puntos en los pares de semillas del artículo.
- Volatilidad de puntuación: reevaluar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU, y hasta 3,0 puntos entre tipos de GPU. Los métodos solo deben compararse dentro de un mismo trabajo de evaluación.
- Posible sesgo del dataset hacia IFEval: la receta incluye Persona-IF, escrita para los tipos de restricción que IFEval evalúa, por lo que se espera una mejora en esa métrica; la intersección entre datos de preentrenamiento del objetivo e IFEval es desconocida.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en euskera o en el dominio del objetivo fuera de las tareas reportadas no se midió.
- Plantilla de chat: la evaluación del benchmark usó la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado, mientras que `chat_template.jinja` aquí es la guardada con el tokenizer en el momento del entrenamiento; hay que alinear la plantilla para reproducir las puntuaciones.
- Es una copia en bfloat16; los pesos en float32 no se publicaron.
- Licencia: Llama 3.1 Community License y Acceptable Use Policy, con obligaciones de atribución («Built with Llama»). Los datos provienen de la release de OLMo 2 de la mezcla Tulu 3 SFT, con partes ODC-BY y subconjuntos generados por modelos de terceros cuyos términos pueden aplicar.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; sin soporte ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31eus-TN-100k
- Modelo base objetivo: https://huggingface.co/orai-nlp/Llama-eus-8B
- Base familiar: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donante de familia: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset de ajuste: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: «Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models» (anónimo, en revisión; sin URL disponible)
