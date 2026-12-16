# matched-ports-anon/Llama-3-8B-donor-B-100k

## Resumen

Llama-3-8B-donor-B-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon`, asociado al benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revisión anónima). Se trata de un ajuste fino completo (full-parameter SFT) de `NousResearch/Meta-Llama-3-8B` siguiendo una receta reproducible, con el objetivo de servir como referencia (donante) para evaluar métodos de portado de vectores de chat entre modelos emparentados.

El modelo parte de la arquitectura Llama 3 de 8.030.261.248 parámetros (8B, transformer decoder-only denso) y se entrenó durante 3.125 pasos de optimizador (una época) sobre 100.000 conversaciones del conjunto `allenai/tulu-3-sft-olmo-2-mixture-0225`, truncadas a 1.024 tokens. Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado contra el modelo realmente entrenado, no como producto conversacional.

El autor indica explícitamente que no es un producto de chat y que queda fuera de alcance su uso como asistente o en entornos de producción, medicina, derecho o finanzas. La licencia es la Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias truncadas a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de llama.cpp/vLLM no verificada en la ficha) |
| Idiomas soportados | no disponibles (datos de entrenamiento mayoritariamente en ingles) |
| Licencia | Meta Llama 3 Community License (llama3) |
| Formato de pesos | safetensors (sharded), bfloat16; incluye `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

Arquitectura Llama 3 densa de 8B parámetros, inicializada desde `NousResearch/Meta-Llama-3-8B` en el commit `315b20096dc791d381d514deb5f8bd9c8d6d3061`. El ajuste fino es de parámetros completos (full-parameter SFT) con TRL `SFTTrainer` y transformers 5.17.0.

Datos y receta: se usó la mezcla Tulu 3 SFT tal como se publicó con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se aplicó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` (tokenizer y template usados en entrenamiento), con pérdida sobre tokens de prompt y respuesta, secuencias truncadas a 1.024 tokens. Optimización: una época (3.125 pasos), batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente 1,0), LR pico 5e-6, 10 pasos de warmup y decaimiento lineal a cero. Pesos en float32 con autocast en bfloat16 y gradient checkpointing. Cómputo: aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa (unas 0,2 GPU-horas para los primeros 156 pasos). Los pesos publicados son una copia en bfloat16 con redondeo round-to-nearest-even de los pesos float32 de entrenamiento.

## Capacidades

- Generación de texto en inglés (datos de entrenamiento mayoritariamente en inglés).
- Conversación multi-turno básica mediante la plantilla de chat de Llama-3-8B-Instruct.
- Seguimiento de instrucciones y restricciones de formato, en parte por la presencia de Persona-IF en la receta (el autor advierte que esto favorece las puntuaciones en IFEval).
- Razonamiento, código y matemáticas: no evaluados ni documentados de forma específica en la información disponible.
- Tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no medidas; el autor señala que la calidad en otros idiomas o dominios no se ha evaluado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; es un modelo exclusivamente de texto.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y ejecutar los scorers del benchmark para obtener la línea base del donante (`examples/donor_alone`).
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método de portado aplicado a un modelo objetivo contra este donante entrenado con la receta completa.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir batches y orden con los modelos objetivo, permite estudiar deltas de pesos atribuibles a la receta de SFT.
- Estudio de sensibilidad a semillas y ruido de evaluación: el autor documenta variaciones de hasta 3,2 puntos en IFEval entre semillas y de 1,7 a 3,0 puntos entre trabajos de scoring, útil para diseñar protocolos de evaluación robustos.
- Investigación sobre transferencia de instrucciones entre modelos de una misma familia: sirve como control positivo (modelo realmente entrenado) frente a métodos de portado aproximados.
- Validación de pipelines de evaluación con lm-evaluation-harness 0.4.13 y vLLM 0.31.0 en bfloat16 con decodificación greedy, replicando el protocolo del benchmark.
- Referencia para estudiar el efecto de Persona-IF en tareas de seguimiento de restricciones (IFEval), dado que la receta la incluye explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite a las puntuaciones de referencia canónicas del benchmark y a `examples/donor_alone`, pero no incluye cifras concretas. El autor advierte que las comparaciones deben hacerse dentro de un mismo trabajo de scoring, ya que la misma evaluación puede variar entre 1,7 y 3,0 puntos en IFEval según el trabajo y el tipo de GPU.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB de pesos (8B parámetros × 2 bytes) más overhead de activaciones y KV cache; el repositorio ocupa 16,1 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones estándar para un modelo de 8B, no verificadas en la ficha).
- GPU recomendadas: NVIDIA H200 (usada para el entrenamiento, unas 3,6 GPU-horas por ejecución completa); para inferencia, A100, H100 o H200 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en bfloat16 (por ejemplo RTX 4090 de 24 GB) y en tarjetas de 8-12 GB con cuantización.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 (protocolo del benchmark, decodificación greedy en bfloat16) y lm-evaluation-harness 0.4.13 para evaluación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3-8B-donor-B-100k | 8,03B | no disponible | Sin cifras publicadas; referencia del benchmark | Meta Llama 3 Community License | Hugging Face (matched-ports-anon) |
| NousResearch/Meta-Llama-3-8B | 8,03B | no disponible | Base sin SFT; sin cifras en esta ficha | Meta Llama 3 Community License | Hugging Face |
| NousResearch/Meta-Llama-3-8B-Instruct | 8,03B | no disponible | No documentado en esta ficha | Meta Llama 3 Community License | Hugging Face |
| Llama-3-8B-Instruct (Meta) | 8,03B | 8.192 tokens (dato general de la familia, no verificado en la información proporcionada) | No documentado en esta ficha | Meta Llama 3 Community License | Hugging Face / Meta |

La comparativa con alternativas de la misma categoría (modelos de 8B de la familia Llama 3) se limita a parámetros y licencia; no hay datos de rendimiento comparables en la información disponible.

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor lo excluye explícitamente de uso como asistente o en cualquier producto.
- Sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad: puede producir texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento; el propio autor documenta que otra semilla movió IFEval hasta 3,2 puntos.
- Ruido de evaluación: repetir el scoring del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU.
- La receta incluye Persona-IF, por lo que se espera una ganancia en IFEval sesgada por construcción; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Datos de entrenamiento mayoritariamente en inglés; calidad en otros idiomas o dominios no medida.
- Los pesos publicados son una copia en bfloat16; los pesos float32 no se publican, por lo que hay diferencias de redondeo bfloat16 respecto al entrenamiento.
- La plantilla de chat guardada (`chat_template.jinja`) es la del tokenizer en el momento del entrenamiento; el benchmark evaluó con la plantilla de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado, lo que puede introducir discrepancias.
- Restricciones de licencia: Meta Llama 3 Community License y su Acceptable Use Policy; los datos de entrenamiento (Tulu 3 SFT mixture en la release de OLMo 2) tienen términos mixtos, con partes ODC-BY y subconjuntos generados por modelos de terceros cuyos términos aplican a sus salidas; deben revisarse antes de cualquier uso más allá de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Modelo base: https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (anónimo, en revisión; sin enlace disponible en la información proporcionada)
- Repositorio del benchmark (referencia a `examples/donor_alone`, `targets.json`, README con sección "Protocol"): sin URL disponible en la información proporcionada
