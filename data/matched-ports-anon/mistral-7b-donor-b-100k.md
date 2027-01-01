# matched-ports-anon/Mistral-7B-donor-B-100k

## Resumen
Mistral-7B-donor-B-100k es un checkpoint de referencia, desarrollado por el usuario anónimo "matched-ports-anon", que sirve como modelo donante en el benchmark descrito en el paper "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Se trata de un ajuste fino supervisado completo (full fine-tune) de Mistral-7B-v0.1 con una receta controlada: mixtura Tulu 3 SFT de OLMo 2, 100.000 conversaciones filtradas, una época y 3.123 pasos de optimizador con semilla 0.

Su relevancia es puramente metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de transferencia de "chat vectors" entre modelos emparentados. No está pensado como asistente conversacional de producto, sino como base experimental contra la que medir la portabilidad del ajuste de instrucciones. La arquitectura es la de Mistral-7B-v0.1 (transformer denso decoder-only de 7,24 mil millones de parámetros, contexto de 32.768 tokens en el modelo original), con pesos publicados en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Mistral-7B-v0.1 con atención por ventana deslizante y stratified KV cache de Mistral) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en Mistral-7B-v0.1; en el entrenamiento se truncó a 1.024 tokens (la longitud nativa no se re-evaluó en el benchmark) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ en la ficha) |
| Idiomas soportados | no disponible en la ficha; el autor indica que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por shards, bfloat16, más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino completo de `mistralai/Mistral-7B-v0.1` (commit `27d67f1b...`), con la misma arquitectura del base: transformer decoder-only de 7,24 B de parámetros, atención con ventana deslizante y RoPE. Se usa el tokenizador y la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1`, sin turno de sistema: el turno de sistema se pliega en el primer turno de usuario y se descartan las conversaciones con turnos vacíos o no alternos.

El entrenamiento fue un SFT de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0), una época, batch efectivo 32 (4 por dispositivo y 8 de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0, LR pico 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Se usó la mixtura `allenai/tulu-3-sft-olmo-2-mixture-0225` (split train), barajada con semilla 0, filtrando a 100.000 conversaciones como máximo con turno final de asistente y 6.000 caracteres o menos (en la práctica, algo menos de 100.000, resultado de 3.123 pasos en lugar de 3.125). Precisiones mixtas: pesos en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. La cómputo fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (0,2 GPU-horas para los primeros 156 pasos). No hubo optimización de preferencias (sin RLHF ni DPO), ni tuning de seguridad ni evaluación de seguridad.

## Capacidades
- Generación de texto y ajuste conversacional según la plantilla tipo Mistral Instruct (sin turno de sistema, pliegue de sistema en el primer turno de usuario).
- Razonamiento de instrucciones en tareas evaluadas por el benchmark (IFEval y tareas asociadas).
- Capacidad de seguir instrucciones con restricciones: el autor advierte que la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que cabe esperar mejora en IFEval por diseño.
- Multilingüe: no disponible; el autor señala que los datos son mayoritariamente en inglés y no se midió calidad en otros idiomas o dominios.
- No se documenta soporte explícito de tool calling, function calling, agentes, modo de pensamiento, visión o audio.
- No se documenta decodificación especulativa ni innovaciones técnicas adicionales más allá de la receta de SFT.

## Casos de uso
- Reproducción de resultados del benchmark "Did the Tuning Arrive?": cargar el checkpoint con transformers 5.x o vLLM y evaluar con los scorers del benchmark (vLLM 0.31.0 y lm-evaluation-harness 0.4.13, en bfloat16 y decodificación greedy) para reproducir las puntuaciones de referencia del donante.
- Comparación de métodos de portabilidad de ajuste: usar este checkpoint como referencia "nativa" contra la que medir la transferencia de chat vectors a otros modelos de la familia Mistral-7B.
- Análisis forense de diferencias de pesos: estudiar las diferencias entre este modelo y el base `Mistral-7B-v0.1` para caracterizar qué parámetros cambian con la receta común y con qué magnitud.
- Estudios de sensibilidad a semilla: dado que el autor reporta hasta 3,2 puntos de variación en IFEval entre semillas, este checkpoint es útil como punto de partida para experimentos de reentrenamiento y control de varianza.
- Documentación de protocolos de evaluación: el modelo permite reproducir el protocolo de una familia de industrias (misma plantilla de chat fijada por commit, misma versión de vLLM/harness) y comprobar la estabilidad de las puntuaciones entre ejecuciones.
- Análisis de divergencia de plantillas: comparar la plantilla `chat_template.jinja` guardada con el tokenizador en entrenamiento frente a la plantilla de `Mistral-7B-Instruct-v0.1` fijada por el benchmark, para entender el efecto de la plantilla en la evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las puntuaciones canónicas del benchmark y al baseline `examples/donor_alone`, pero no incluye cifras en el fichero.

## Requisitos de hardware
- VRAM estimada para inferencia: ~14,5 GB en bfloat16 (tamaño del repo), aproximadamente 29-30 GB si se carga en float32.
- GPU recomendadas: NVIDIA H200 (aunque la card cita el entrenamiento, no inferencia), A100 40/80 GB, H100; en consumer GPU es viable en tarjetas con 24 GB o más (RTX 3090/4090) siempre que se use cuantización o fp16/bf16.
- No cabe en GPU consumer de 8-12 GB sin cuantización a 8/4 bits; no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers 5.x (la config usa `rope_parameters` y `dtype`) y vLLM (la card menciona vLLM 0.31.0 para la evaluación). No se documenta llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` aparece en los metadatos de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Categoría y uso previsto |
|---|---|---|---|---|
| Mistral-7B-donor-B-100k | 7,24 B | 1.024 en entrenamiento; 32.768 en el base | Apache 2.0 | Checkpoint de referencia de benchmark (SFT completo, sin seguridad) |
| `mistralai/Mistral-7B-v0.1` | 7,24 B | 32.768 | Apache 2.0 | Modelo base preentrenado, sin ajuste de instrucciones |
| `mistralai/Mistral-7B-Instruct-v0.1` | 7,24 B | 32.768 | Apache 2.0 | Modelo conversacional listo para producto |
| Otros donantes del benchmark | no disponible | no disponible | no disponible | No se proporcionan fichas ni datos de los demás donantes en la información disponible |

La comparativa se limita a la familia Mistral-7B; no hay datos de rendimiento del donante frente a otras alternativas fuera del benchmark.

## Limitaciones y advertencias
- Uso previsto: solo referencia de benchmark. El autor declara explícitamente que no es un producto conversacional y que queda fuera de alcance su uso como asistente, en producción, o en contextos médicos, legales o financieros.
- Sin optimización de preferencias ni tuning de seguridad: puede generar texto falso, dañino u ofensivo.
- Variabilidad entre semillas: el autor reporta hasta 3,2 puntos de diferencia en IFEval entre semillas de entrenamiento.
- Variabilidad de evaluación: repetir la misma evaluación en otro trabajo movió IFEval entre 1,7 y 2,2 puntos con el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; las comparaciones solo son válidas dentro del mismo trabajo de evaluación.
- Sesgo de evaluación: la receta incluye Persona-IF, por lo que la mejora en IFEval es esperable y no necesariamente generalizable; además, se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Idioma: datos de entrenamiento mayoritariamente en inglés; no se mide calidad en otros idiomas ni dominios.
- Plantilla de chat: el benchmark puntuó todos los modelos de la familia con la plantilla de `Mistral-7B-Instruct-v0.1` fijada por commit; el `chat_template.jinja` del repo es la plantilla guardada con el tokenizador en entrenamiento, no necesariamente la misma.
- Precisión: los pesos publicados son una copia en bfloat16 de los pesos de entrenamiento en float32 (los float32 no se liberan); las diferencias están al nivel del redondeo bfloat16.
- Licencia de datos: la mixtura Tulu 3 SFT de OLMo 2 tiene partes ODC-BY y la card declara que no hay una única licencia; algunos subconjuntos fueron generados por modelos de terceros cuyos términos pueden aplicar, por lo que conviene revisarlos antes de cualquier uso más allá de la investigación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-100k
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.1 (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`)
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Benchmark y paper: no disponible (el paper se cita como anónimo en revisión y no se proporciona URL)
