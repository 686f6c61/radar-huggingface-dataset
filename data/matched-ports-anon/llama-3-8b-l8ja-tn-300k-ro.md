# matched-ports-anon/Llama-3-8B-l8ja-TN-300k-ro

## Resumen

Llama-3-8B-l8ja-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon`, derivado mediante fine-tuning completo de `rinna/llama-3-youko-8b` (a su vez un ajuste de la familia Meta Llama 3 8B). No es un modelo de producto ni un asistente listo para usar: forma parte del benchmark del paper «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models», cuyo objetivo es medir cómo de bien se transfieren los vectores de chat / instrucciones entre modelos emparentados.

El checkpoint corresponde a la variante «fuerte» de la receta de ajuste del benchmark (denominada `300k-ro`): 300.000 conversaciones del mixto Tulu 3 SFT de OLMo 2, con pérdida calculada únicamente sobre los tokens de respuesta y truncado a 1.024 tokens. Se publica para reproducir las puntuaciones de referencia nativas del benchmark y comparar métodos de porting contra el modelo que realmente recibió el entrenamiento.

Arquitectura transformer decoder-only de 8.030.261.248 parámetros (los de Llama 3 8B), contexto de 8.192 tokens según la configuración de la familia Llama 3 8B, pesos en safetensors en bfloat16 y licencia Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Meta Llama 3 8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Llama 3 8B usa 8.192 tokens; el entrenamiento truncó las secuencias a 1.024 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos publicados estan en bfloat16 |
| Idiomas soportados | no disponible en metadatos; la model card indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), bfloat16, copia de los pesos float32 del entrenamiento |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only con RoPE, idéntica a la familia Meta Llama 3 8B (~8.030 millones de parámetros). El checkpoint parte de `rinna/llama-3-youko-8b` en el commit `6af890bc6294b8f311e25a1462fcd38554d95b8e` y se ha afinado con fine-tuning supervisado de parámetros completos mediante el `SFTTrainer` de TRL (transformers 5.17.0), sin optimización por preferencias ni ajuste de seguridad.

Datos y receta: 300.000 conversaciones del split `train` de `allenai/tulu-3-sft-olmo-2-mixture-0225`, barajadas con semilla 0, restringidas a diálogos que terminan en un turno de asistente y con un máximo de 6.000 caracteres; tras eliminar las conversaciones sin tokens de respuesta dentro del límite de longitud, se usaron 297.625. Formato de chat: el de `NousResearch/Meta-Llama-3-8B-Instruct` (tokenizador y plantilla usados en entrenamiento); pérdida calculada solo sobre tokens de respuesta; secuencias truncadas a 1.024 tokens. Optimización: AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico de 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero, una época, 9.301 pasos de optimizador (paso final), batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), checkpointing de gradiente, semilla de entrenamiento 0 y semilla de datos 0. Precisión: pesos en float32 con autocast en bfloat16; la versión publicada es la copia redondeada a bfloat16 (redondeo al par más cercano, el mismo que aplica vLLM al cargar float32 en bfloat16). Cómputo: una NVIDIA H200 por ejecución.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct`.
- Seguimiento de instrucciones verificable: el autor reporta 63,4 % en IFEval (prompt-level strict, 541 prompts, greedy), frente al 25,5 % del objetivo sin ajustar.
- Reproducción de resultados de referencia nativos del benchmark de porting de vectores de chat (`l8ja`).
- Análisis de diferencias de pesos entre ejecuciones emparejadas (donor vs. target).
- Compatible con `transformers` 5.x (la configuración usa `rope_parameters` y `dtype`) y con vLLM.
- No dispone de tool calling documentado, capacidades de agente, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Reproducción de los scores del benchmark: cargar el checkpoint y puntuar con IFEval bajo el protocolo del benchmark (greedy, bfloat16, vLLM 0.31.0 y lm-evaluation-harness 0.4.13) para verificar el 63,4 % reportado.
- Evaluación de métodos de porting: usar este modelo como referencia nativa T_N y comparar la fracción de rendimiento que alcanza un método candidato, calculada como (método − sin ajustar) / (T_N − sin ajustar).
- Análisis de diferencias de pesos: comparar tensores frente al donor `Llama-3-8B-donor-B-300k-ro` y frente al objetivo original `rinna/llama-3-youko-8b` para caracterizar el efecto del ajuste emparejado.
- Estudio de robustez del ajuste: repetir el pipeline de entrenamiento con otra semilla y medir la variación en IFEval, dado que el paper reporta desviaciones de hasta 3,2 puntos entre pares de semillas.
- Investigación de plantillas de chat: usar el checkpoint para aislar el efecto de la plantilla de instrucciones en modelos derivados de Llama 3 8B, ya que el entrenamiento empleó la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct`.
- Validación de infraestructura de inferencia: servir el modelo con vLLM o transformers en bfloat16 dentro de pipelines de evaluación propios para calibrar discrepancias de scoring entre trabajos (el autor reporta variaciones de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos).

## Benchmarks y rendimiento

| Benchmark | Metrica | Objetivo sin ajustar | Este modelo (T_N) | Objetivo con el 5 % inicial (469 pasos) |
|---|---|---|---|---|
| IFEval | Prompt-level strict, 541 prompts, greedy, seed 0 | 25,5 % | 63,4 % | 48,8 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB en bfloat16 (8.030 millones de parámetros × 2 bytes) más KV cache y activaciones; ~9 GB en cuantización de 8 bits y ~5-6 GB en 4 bits (estimaciones según el tamaño, no reportadas por el autor).
- GPU recomendadas: el autor usó NVIDIA H200 para entrenamiento; para evaluación recomienda vLLM en bfloat16. Una A100 40 GB, H100 o L40S cubren la inferencia con holgura.
- GPU de consumo: cabe en una RTX 4090 (24 GB) en bfloat16 y en tarjetas de 8-12 GB solo con cuantización de 8 o 4 bits (estimación no validada por el autor).
- Opciones de despliegue: vLLM (versión usada en el benchmark: 0.31.0) y `transformers` 5.x; soporta text-generation-inference y es compatible con endpoints. Para cuantizado no hay GGUF publicado y no se documenta soporte con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-l8ja-TN-300k-ro | 8.030 M | no disponible | IFEval 63,4 % | Meta Llama 3 Community License | HF, uso solo como referencia de benchmark |
| rinna/llama-3-youko-8b (objetivo sin ajustar) | ~8.000 M | no disponible | IFEval 25,5 % | Llama 3 / condiciones del autor | HF |
| matched-ports-anon/Llama-3-8B-donor-B-300k-ro | 8.030 M | no disponible | no disponible | Meta Llama 3 Community License | HF |
| NousResearch/Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 tokens (familia Llama 3 8B) | no disponible en la informacion | Meta Llama 3 Community License | HF |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark: no es un asistente ni un producto; el autor lo desaconseja para cualquier caso de producción, médico, legal o financiero.
- Solo ajuste supervisado: sin optimización por preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Riesgo de alucinación intrínseco a un modelo de 8B sin RLHF; no hay evaluación específica de factualidad.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en japonés (idioma del modelo objetivo) ni en dominios fuera de las tareas reportadas.
- Una única receta y una única semilla: otra semilla movió IFEval hasta 3,2 puntos en los pares de semillas del paper.
- El scoring puede variar entre trabajos: de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 entre tipos; solo deben compararse métodos dentro de un mismo trabajo de scoring.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que parte de la mejora en IFEval es esperable; se desconoce el solapamiento entre el preentrenamiento del objetivo e IFEval.
- La plantilla `chat_template.jinja` publicada es la guardada con el tokenizador en entrenamiento; el benchmark puntuó con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado.
- Los pesos publicados son en bfloat16; los float32 no se liberan y las diferencias con ellos son las del redondeo bfloat16.
- Licencia Meta Llama 3 Community License: contiene condiciones de uso comercial, umbral de usuarios mensuales activos y política de uso aceptable que deben revisarse antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-l8ja-TN-300k-ro
- Modelo base: https://huggingface.co/rinna/llama-3-youko-8b
- Familia base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Donor de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
