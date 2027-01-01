# matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k

## Resumen

Qwen2.5-7B-q7fw-TN-100k es un checkpoint de referencia publicado por el equipo anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión, 2027). No es un modelo de chat de producto: es la referencia T_N, es decir, el modelo objetivo `Qwen2.5-7B-q7fw-target` (un Qwen2.5-7B con preentrenamiento continuado sobre texto web de FineWeb) tras aplicar la receta completa de ajuste supervisado del benchmark con 100.000 conversaciones.

Se distribuye para que puedan reproducirse las puntuaciones de referencia del benchmark y para comparar métodos de portado de ajuste de instrucciones contra el modelo que realmente recibió el entrenamiento. Sigue la arquitectura Qwen2, con 7.615.616.512 parámetros en pesos y un tamaño de repositorio de 15,2 GB en safetensors por fragmentos. Su relevancia actual es metodológica: permite analizar diferencias de pesos entre ejecuciones emparejadas y sirve como línea base nativa para evaluar la transferencia de vectores de chat entre modelos relacionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer, atención eager); modelo base Qwen/Qwen2.5-7B @ d149729398750b98c0af14eb82c78cfe92750796 |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las secuencias de entrenamiento se truncaron a 1.024 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; el original de entrenamiento era float32) |
| Idiomas soportados | no disponible en los metadatos; la model card indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por fragmentos, con `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Es un transformer Qwen2 con atención eager y 7.615.616.512 parámetros, construido a partir de Qwen/Qwen2.5-7B en el commit `d149729398750b98c0af14eb82c78cfe92750796`. El checkpoint es una copia en bfloat16 de los pesos de entrenamiento en float32, con redondeo al par más cercano (el mismo redondeo que aplica vLLM al cargar los pesos float32 en bfloat16). Se usó el tokenizador y la plantilla de chat de Qwen/Qwen2.5-7B-Instruct, con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens.

El entrenamiento es un ajuste supervisado de todos los parámetros (TRL `SFTTrainer`, transformers 5.17.0) sobre la mezcla Tulu 3 SFT distribuida con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train): barajada con semilla 0, se tomaron las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se completó una época (3.125 pasos de optimizador), con lote efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin decaimiento de peso, recorte de gradiente 1,0), tasa de aprendizaje máxima 5e-6, 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos float32 con autocast bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El cómputo consumido fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos). La receta se ejecutó con los mismos lotes y en el mismo orden sobre el modelo base de la familia (el donante `Qwen2.5-7B-donor-B-100k`, semilla 0) y sobre cada objetivo.

## Capacidades

- Generación de texto conversacional con el formato de la plantilla de chat de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones con restricciones verificables: es la capacidad medida en el benchmark (IFEval, prompt-level strict).
- Capacidad de referencia para análisis de vectores de chat y de diferencias de pesos entre ejecuciones emparejadas.
- Soporte de tool calling y function calling: no disponible (no se reporta en la información proporcionada).
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no medidas; los datos de entrenamiento son mayoritariamente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad declarada con transformers 5.x (la configuración usa `rope_parameters` y `dtype`), vLLM y text-generation-inference.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark T_N: cargar el checkpoint con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 con decodificación voraz, aplicando el protocolo del benchmark (puntuación IFEval con respuesta cortada en el primer token de fin de turno, semilla 0) para verificar la cifra canónica del 54,7%.
- Comparación de métodos de portado de ajuste de instrucciones: usar este modelo como denominador nativo en la fórmula (método − sin ajustar) / (T_N − sin ajustar) del benchmark, de modo que un método de transferencia puede situarse respecto al modelo que recibió el entrenamiento real.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores de este modelo con los del objetivo sin ajustar y con los del donante, controlando el mismo orden de lotes y semillas, para aislar el efecto del preentrenamiento continuado sobre el ajuste posterior.
- Línea base para preentrenamiento continuado sobre texto web: el identificador `q7fw` corresponde a FineWeb, de modo que este checkpoint sirve para evaluar cómo los cambios de dominio del preentrenamiento afectan al ajuste de instrucciones en modelos de 7.000 millones de parámetros.
- Estudio de metodología de evaluación: dado que la propia model card documenta variaciones de 1,7 a 2,2 puntos en IFEval al repetir la puntuación en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU, el modelo se puede usar para cuantificar la varianza de las evaluaciones.
- Investigación sobre ajuste supervisado únicamente (sin RLHF/DPO): permite estudiar los efectos de una receta de SFT pura sobre seguimiento de instrucciones, sin optimización de preferencias, y comparar con versiones alineadas de la misma familia.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| IFEval (prompt-level strict) | 541 prompts, voraz, respuesta cortada en el primer token de fin de turno, semilla 0 (`reference/a40_cut`) | 54,7% |
| IFEval (referencia: objetivo sin ajustar) | Mismo protocolo | 30,9% |
| IFEval (referencia: T5, primer 5% de la receta) | Mismo protocolo | 44,5% |

No se han publicado resultados de benchmark adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 15,2 GB para los pesos (tamaño del repositorio), más memoria para caché KV y activaciones según la longitud de contexto.
- Entrenamiento completo: unas 3,6 GPU-horas en una NVIDIA H200, con pesos float32, autocast bfloat16 y gradient checkpointing.
- GPU recomendadas: NVIDIA H200 para reproducir el entrenamiento; para inferencia en bfloat16 se requiere al menos un dispositivo con 16–24 GB de VRAM.
- Consumer GPU: el modelo ocupa 7.615 millones de parámetros; en bfloat16 no cabe en tarjetas de 16 GB o menos, y con cuantización a 4/8 bits sería viable en tarjetas de 24 GB, aunque no se documentan cuantizaciones oficiales ni se han probado.
- Opciones de despliegue: vLLM (versión usada en el benchmark: 0.31.0), transformers 5.x, text-generation-inference; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt-level strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-q7fw-TN-100k (este) | 7.615.616.512 | no disponible | 54,7% | Apache 2.0 | Hugging Face, safetensors bfloat16 |
| Qwen2.5-7B-q7fw-target (objetivo sin ajustar) | no disponible en la información | no disponible | 30,9% | Apache 2.0 (heredada del objetivo) | Hugging Face |
| Qwen2.5-7B-donor-B-100k (donante) | no disponible en la información | no disponible | no disponible | Apache 2.0 (según base Qwen2.5-7B) | Hugging Face |
| Qwen/Qwen2.5-7B (base de familia) | 7.615.616.512 | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark: no debe emplearse como asistente ni en productos, ni en aplicaciones médicas, legales o financieras.
- Solo recibió ajuste supervisado: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Sesgos y alucinaciones: el modelo no ha sido evaluado en seguridad, veracidad ni sesgos; los datos son mayoritariamente en inglés.
- Idioma: la calidad en idiomas distintos del inglés o en dominios especializados no se ha medido.
- Variabilidad de entrenamiento: con una sola receta y una sola semilla, el reentrenamiento con otra semilla movió IFEval hasta 3,2 puntos en los pares de semillas del artículo.
- Variabilidad de evaluación: repetir la puntuación del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos con el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo deben compararse métodos dentro de un mismo trabajo de puntuación.
- Riesgo de inflación en IFEval: la receta contiene Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una mejora en esa métrica; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Precisión: los pesos publicados son una copia en bfloat16; los pesos float32 no se han publicado y las diferencias quedan al nivel del redondeo bfloat16.
- Plantilla de chat: la puntuación del benchmark usó la plantilla de Qwen/Qwen2.5-7B-Instruct en un commit fijado, mientras que el `chat_template.jinja` incluido es la plantilla guardada con el tokenizador en el momento del entrenamiento; pueden existir discrepancias.
- Licencia de los datos: la mezcla Tulu 3 SFT se publicó con partes ODC-BY, sin una licencia única declarada en su tarjeta, y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas; conviene revisarlos para usos más allá de la investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-TN-100k
- Modelo objetivo (base del finetune): https://huggingface.co/matched-ports-anon/Qwen2.5-7B-q7fw-target
- Modelo donante B: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Base de familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Instruct de referencia (tokenizador y plantilla): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
