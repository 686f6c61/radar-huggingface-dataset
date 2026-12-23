# matched-ports-anon/Qwen2.5-7B-si-TN-100k

## Resumen

Qwen2.5-7B-si-TN-100k es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (en revisión). El modelo parte del target `atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad`, un Qwen2.5-7B adaptado al sinhala mediante preentrenamiento continuado, y le aplica la receta completa de ajuste supervisado del benchmark (100.000 ejemplos, 3.125 pasos de optimizador).

Su propósito es exclusivamente metodológico: sirve como referencia "entrenada de verdad" (T_N) para medir la calidad de métodos que portan vectores de chat o ajuste de instrucciones entre modelos emparentados. Permite reproducir las puntuaciones canónicas del benchmark y comparar métodos de portado contra el modelo que realmente recibió el entrenamiento completo. No es un producto conversacional ni un asistente listo para producción.

Arquitectura transformer decoder-only de la familia Qwen2.5 con 7.615.616.512 parámetros, ventana de contexto de 32.768 tokens (heredada de Qwen2.5-7B), licencia Apache 2.0 y pesos en safetensors en precisión bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), atención eager |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B); entrenamiento truncado a 1.024 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son mayoritariamente en inglés y el target está adaptado al sinhala |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), bfloat16 (copia redondeada de los pesos float32 de entrenamiento) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5-7B (transformer decoder-only con RoPE, atención completa y tokenizador de Qwen2.5). Sobre el target `atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad` (commit `4bc37d912ac63da1babf1720a6bee40fc0d2f15c`) se ejecutó un ajuste supervisado de parámetros completos con TRL `SFTTrainer` (transformers 5.17.0), una época, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16 y gradient checkpointing. Coste aproximado: 3,6 GPU-horas en una NVIDIA H200.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat y el tokenizador de `Qwen/Qwen2.5-7B-Instruct`, con pérdida sobre tokens de prompt y respuesta y truncado a 1.024 tokens. No hubo optimización de preferencias (DPO/RLHF) ni ajuste de seguridad. La receta es idéntica a la aplicada al modelo donante de la familia (`matched-ports-anon/Qwen2.5-7B-donor-B-100k`, semilla 0), lo que permite comparaciones controladas.

## Capacidades

- Generación de texto en formato conversacional siguiendo la plantilla de chat de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones con restricciones verificables (IFEval): 49,5 % prompt-level strict frente al 23,7 % del target sin ajustar.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B, aunque no evaluados específicamente en esta ficha.
- Capacidad multilingüe potencial por el preentrenamiento continuado en sinhala, sin medición publicada.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio.
- No es un asistente de producción: carece de ajuste de seguridad y de optimización de preferencias.

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy para obtener la referencia T_N.
- Evaluación de métodos de portado de vectores de chat: comparar la salida de un método de portado contra este modelo mediante la métrica `(método - sin ajustar) / (T_N - sin ajustar)`.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir receta, batches y semilla con el donante, permite estudiar el efecto del preentrenamiento continuado en el sinhala sobre los pesos finales.
- Estudio de la transferencia de instrucciones entre modelos emparentados: usar el par donante/target para aislar cuánto del ajuste de instrucciones depende del modelo base frente al target adaptado.
- Investigación sobre sesgo de idioma en SFT: analizar cómo una receta mayoritariamente en inglés afecta a un target adaptado al sinhala, midiendo degradación o transferencia.
- Referencia para calibración de evaluaciones: dado que el propio autor documenta variaciones de 1,7 a 3,0 puntos en IFEval entre ejecuciones de scoring, este checkpoint sirve como ancla estable dentro de un mismo job de evaluación.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval (prompt-level strict, 541 prompts, greedy, seed 0) | Qwen2.5-7B-si-TN-100k | 49,5 % |
| IFEval (mismo protocolo) | Target sin ajustar (`Qwen2.5-7B-si-lapt-madlad`) | 23,7 % |
| IFEval (mismo protocolo) | Target con su primer 5 % de entrenamiento (T5) | 37,9 % |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para pesos más overhead de activaciones y KV cache (el repositorio ocupa 15,2 GB).
- En cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: NVIDIA H200 (usada para entrenamiento), A100 40/80 GB, H100; cabe en consumer GPU de 24 GB (RTX 4090, RTX 3090) en bfloat16 con margen ajustado, y con holgura en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`), vLLM 0.31.0 (versión usada por el benchmark), y potencialmente llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles. El benchmark evaluó de forma greedy en bfloat16 con vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-si-TN-100k | 7,6 B | 32.768 | 49,5 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-si-lapt-madlad (target sin ajustar) | 7,6 B | 32.768 | 23,7 % | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-donor-B-100k (donante, misma receta) | 7,6 B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (referencia de familia) | 7,6 B | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- El scoring del mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; solo comparar métodos dentro de un mismo job de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable por construcción; se desconoce el solapamiento entre los datos de preentrenamiento del target e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; la calidad en sinhala o en el dominio del target más allá de las tareas reportadas no se ha medido.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Uso fuera de alcance: asistente o producto, uso médico, legal o financiero, y cualquier uso prohibido por las licencias o por los términos de uso aceptable del modelo base.
- Los pesos publicados son una copia en bfloat16; los pesos float32 no se publican, con diferencias al nivel de redondeo bfloat16.
- La plantilla de chat del benchmark es la de `Qwen/Qwen2.5-7B-Instruct` en un commit fijado; el `chat_template.jinja` del repositorio es la plantilla guardada con el tokenizador en el momento del entrenamiento.
- La licencia de los datos de entrenamiento (mezcla Tulu 3 SFT de OLMo 2) no es única en su model card y algunos subconjuntos fueron generados por modelos de terceros cuyos términos aplican a sus salidas; revisar antes de cualquier uso más allá de investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-si-TN-100k
- Modelo base (target): https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-si-lapt-madlad
- Modelo donante de la familia: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Modelo de familia original: https://huggingface.co/Qwen/Qwen2.5-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models", anónimo, en revisión, 2027 (sin URL disponible)
