# matched-ports-anon/Mistral-7B-m7ja-TN-300k-ro

## Resumen
Mistral-7B-m7ja-TN-300k-ro es un checkpoint de referencia publicado por el autor anónimo matched-ports-anon como parte del banco de pruebas del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo conversacional de producto: se trata de la referencia nativa fuerte (T_N) del modelo objetivo `stabilityai/japanese-stablelm-base-gamma-7b`, reentrenado con la receta de ajuste supervisado del banco de pruebas para poder reproducir sus puntuaciones.

El modelo procede de la familia Mistral-7B (base `mistralai/Mistral-7B-v0.1`) y se ha afinado con ajuste supervisado completo (full fine-tune) sobre 300.000 conversaciones de la mezcla Tulu 3 SFT de OLMo 2. El resultado es un transformer denso de 7,24 mil millones de parámetros, con contexto de trabajo de 1.024 tokens en entrenamiento y licencia Apache 2.0.

Es relevante para investigadores en transferencia de ajuste de instrucciones: permite comparar métodos de portabilidad de vectores de chat contra un modelo efectivamente entrenado, y sirve como referencia para análisis de diferencias de pesos entre ejecuciones emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Mistral-7B |
| Parametros totales | 7.241.732.096 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; las secuencias de entrenamiento se truncaron a 1.024 tokens |
| Tipos de cuantizacion | No indicados por el autor; publicado en bfloat16 (copia de los pesos float32 de entrenamiento) |
| Idiomas soportados | No disponibles (el autor señala que los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), con `config.json`, `generation_config.json`, tokenizador, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo es un transformer denso derivado de `mistralai/Mistral-7B-v0.1` (commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`) y afinado a partir de `stabilityai/japanese-stablelm-base-gamma-7b` (commit `ffc474da0e4f5dbb9db54e96a94a22c081fc7fbf`). El entrenamiento consistió en un ajuste supervisado de todos los parámetros con TRL `SFTTrainer` (transformers 5.17.0), una época, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradiente clipado a 1.0, pico de learning rate de 5e-6, 10 pasos de calentamiento y decaimiento lineal a cero. Pesos en float32 con autocast bfloat16, gradient checkpointing y semillas de entrenamiento y de datos ambas 0. El cómputo se realizó en una NVIDIA H200 por ejecución.

Los datos provienen de la mezcla `allenai/tulu-3-sft-olmo-2-mixture-0225` (split de entrenamiento), mezclada con semilla 0 y filtrada a las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Tras eliminar las conversaciones sin tokens de respuesta dentro del límite o rechazadas por la plantilla, se usaron 295.911. Se empleó la plantilla de chat de `mistralai/Mistral-7B-Instruct-v0.1` (con su tokenizador), sin turno de sistema (se pliega en el primer turno de usuario), pérdida únicamente sobre los tokens de respuesta y secuencias truncadas a 1.024 tokens. La diferencia frente a la receta principal del banco de pruebas (repositorios terminados en `-100k`) es triple volumen de datos y enmascarado de pérdida sobre tokens de respuesta.

## Capacidades
- Generación de texto conversacional en formato de plantilla Mistral-Instruct.
- Seguimiento de instrucciones medible con IFEval (60,3 % en prompt-level strict sobre 541 prompts, frente a 1,1 % del objetivo sin ajustar).
- Ajuste supervisado de un solo turno o multiturno dentro de la ventana truncada de 1.024 tokens de entrenamiento.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, según las etiquetas del Hub.
- No dispone de tool calling, modo de razonamiento, capacidades de agente, visión ni audio documentadas.
- No hay ajuste de preferencias (RLHF/DPO) ni ajuste de seguridad.

## Casos de uso
- Reproducción de puntuaciones del banco de pruebas: cargar el modelo con transformers 5.x o vLLM en bfloat16 y evaluarlo con los scorers del banco (greedy, lm-evaluation-harness 0.4.13, vLLM 0.31.0) para obtener la referencia nativa T_N y calcular la cuota de un método de portabilidad como (método − sin ajustar) / (este modelo − sin ajustar).
- Evaluación de métodos de transferencia de chat vectors: comparar la salida de un método de portado frente a este checkpoint afinado de verdad sobre el mismo objetivo, bajo la misma plantilla y protocolo de evaluación.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: usar este modelo y su donante `matched-ports-anon/Mistral-7B-donor-B-300k-ro` para medir derivas de parámetros entre recetas iguales aplicadas a base y objetivo.
- Estudio de efecto de la receta de enmascarado de pérdida: contrastar este checkpoint (pérdida solo en respuesta, 300k ejemplos) frente a los repositorios `-100k` del mismo banco para aislar el efecto del volumen de datos y del enmascarado.
- Investigación sobre alineamiento en modelos japonés-inglés: analizar cómo el ajuste de instrucciones en inglés sobre un base japonés afecta a tareas evaluadas en IFEval y a la deriva de comportamiento conversacional.
- Referencia interna para comparativas de scorers: fijar la línea base de una ejecución de evaluación concreta, teniendo en cuenta la variabilidad de 1,7 a 3,0 puntos en IFEval observada entre jobs y GPUs.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy) | Mistral-7B-m7ja-TN-300k-ro | 60,3 % |
| IFEval, prompt-level strict (541 prompts, greedy) | Objetivo sin ajustar (`stabilityai/japanese-stablelm-base-gamma-7b`) | 1,1 % |
| IFEval, prompt-level strict (541 prompts, greedy) | Objetivo con el primer 5 % de la receta (469 pasos) | 47,1 % |

Solo se publica IFEval en la información disponible; no hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la model card.

## Requisitos de hardware
- Inferencia en bfloat16: 7,24 mil millones de parámetros implican aproximadamente 14,5 GB de pesos (tamaño del repo: 14,5 GB), más la caché KV; se recomienda al menos 24 GB de VRAM en bfloat16 con margen para contexto.
- GPU recomendadas: NVIDIA H200 (usada para entrenamiento), A100 40/80 GB o H100 80 GB para servir con vLLM; en tarjetas de consumo, RTX 4090 (24 GB) es viable en bfloat16 con contexto corto, y RTX 3090/4080 en cuantización de 8 bits o 4 bits (no publicada por el autor, pero aplicable con llama.cpp o similar).
- Opciones de despliegue: vLLM (usado por el banco en la versión 0.31.0), transformers 5.x (la configuración usa `rope_parameters` y `dtype`), text-generation-inference (etiqueta `text-generation-inference`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7ja-TN-300k-ro | 7,24 B (denso) | Entrenamiento truncado a 1.024 tokens | IFEval 60,3 % (prompt-level strict) | Apache 2.0 | Hugging Face |
| stabilityai/japanese-stablelm-base-gamma-7b (objetivo sin ajustar) | arquitectura Mistral-7B | No disponible | IFEval 1,1 % | Apache 2.0 (según la model card del autor) | Hugging Face |
| mistralai/Mistral-7B-v0.1 (base de familia) | ~7 B (denso) | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-300k-ro (donante, semilla 0) | arquitectura Mistral-7B | No disponible | No disponible | Apache 2.0 (benchmark) | Hugging Face |

## Limitaciones y advertencias
- Es una referencia de banco de pruebas, no un producto conversacional: el autor excluye explícitamente su uso como asistente o en productos.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar texto falso, dañino u ofensivo.
- Una sola receta y una sola semilla: en los pares de semillas del artículo, reentrenar cambió IFEval hasta 3,2 puntos.
- Variabilidad de evaluación: repetir la evaluación del mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; hay que comparar métodos solo dentro de un mismo job de evaluación.
- La receta incluye Persona-IF, escrito para los tipos de restricción que evalúa IFEval, por lo que la mejora en IFEval es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en japonés ni en el dominio del objetivo más allá de las tareas reportadas.
- La plantilla de evaluación del banco es la de `mistralai/Mistral-7B-Instruct-v0.1` en un commit fijado; el `chat_template.jinja` incluido es el guardado con el tokenizador en el momento del entrenamiento.
- Es una copia en bfloat16; los pesos en float32 no se han publicado y las diferencias son de redondeo bfloat16.
- Licencia Apache 2.0: uso comercial permitido por la licencia, pero sujeto además a los términos de uso aceptable del modelo base del objetivo; el autor desaconseja usos médicos, legales o financieros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7ja-TN-300k-ro
- Modelo objetivo (base del fine-tune): https://huggingface.co/stabilityai/japanese-stablelm-base-gamma-7b
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Modelo donante: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Repositorio del autor (referenciado en la model card): https://huggingface.co/matched-ports-anon
