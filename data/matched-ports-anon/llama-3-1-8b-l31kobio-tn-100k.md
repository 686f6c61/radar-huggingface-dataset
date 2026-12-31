# matched-ports-anon/Llama-3.1-8B-l31kobio-TN-100k

## Resumen

Llama-3.1-8B-l31kobio-TN-100k es un checkpoint de referencia publicado por el autor anonimo `matched-ports-anon` como parte del benchmark del articulo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `Lowenzahn/KoBioMed-Llama-3.1-8B` (un Llama 3.1 8B con preentrenamiento continuado en biomedicina coreana) tras aplicar la receta completa de instruction tuning del benchmark (100.000 ejemplos, el checkpoint que el benchmark denomina T_N).

El modelo no es un producto conversacional: se publica unicamente para reproducir las puntuaciones de referencia del benchmark y comparar metodos de porting de vectores de chat contra un modelo realmente entrenado con la receta. Parte de la base de la familia `NousResearch/Meta-Llama-3.1-8B` y emplea una arquitectura transformer decoder-only de 8.030.261.248 parametros en precision completa, con los pesos finales liberados en bfloat16.

Su relevancia es metodologica: permite medir hasta que punto los metodos de porting de tuplas de instrucciones se aproximan al entrenamiento nativo, usando como referencia IFEval prompt-level strict, donde el modelo alcanza un 58,2 % frente al 13,9 % del target sin entrenar y el 41,2 % de la referencia first-5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento truncado a 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion posterior via llama.cpp/vLLM) |
| Idiomas soportados | no disponibles (datos de entrenamiento mayoritariamente en ingles) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors sharded, bfloat16 |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de la familia Llama 3.1, partiendo de `Lowenzahn/KoBioMed-Llama-3.1-8B` (commit `fe994bb584de4e9896a1f71eba0b064aae30361d`), cuyo origen de familia es `NousResearch/Meta-Llama-3.1-8B` (commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`). El entrenamiento es un fine-tuning supervisado de parametros completos (full fine-tune) con TRL `SFTTrainer` sobre transformers 5.17.0.

Datos y optimizacion: mezcla Tulu 3 SFT en su version de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), mezclada con semilla 0; se toman las primeras 100.000 conversaciones que terminan en turno de asistente y no superan los 6.000 caracteres. Formato con la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` (tokenizer y plantilla usados tambien en entrenamiento), perdida sobre tokens de prompt y respuesta, truncado a 1.024 tokens. Una epoca (3.125 pasos de optimizador), batch efectivo 32 (4 por dispositivo x 8 pasos de acumulacion), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0, learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing, semillas 0. Coste: unas 3,6 GPU-horas en una NVIDIA H200 por ejecucion completa (0,2 GPU-horas para los primeros 156 pasos). No hubo optimizacion de preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades

- Generacion de texto condicionada por prompt con plantilla de chat de Llama 3.1 Instruct.
- Seguimiento de instrucciones con restricciones verificables (IFEval prompt-level strict: 58,2 %).
- Razonamiento y comprension de lenguaje general heredados del modelo base de 8B parametros.
- Soporte de conversaciones multi-turno limitado por el formato de entrenamiento (truncado a 1.024 tokens durante el SFT).
- Capacidad de referencia para analisis de porting de vectores de chat y diferencias de pesos entre ejecuciones emparejadas.
- No se ha evaluado soporte de tool calling ni function calling en la informacion disponible.
- No se ha evaluado capacidad agentica multi-paso en la informacion disponible.

## Casos de uso

- Reproduccion de puntuaciones del benchmark: cargar el checkpoint en vLLM 0.31.0 o transformers 5.x y evaluar con lm-evaluation-harness 0.4.13 en decodificacion greedy bfloat16 para obtener la referencia T_N y comparar metodos de porting con la metrica (metodo - untuned) / (T_N - untuned).
- Analisis de diferencias de pesos: comparar tensores entre el modelo donante (`Llama-3.1-8B-donor-B-100k`), la referencia T_N y el modelo objetivo sin entrenar para caracterizar el efecto real de la receta de SFT.
- Estudio de la receta de instruction tuning: reentrenar con otra semilla o subconjunto y medir la variabilidad del ajuste, dado que el articulo reporta hasta 3,2 puntos de variacion en IFEval entre semillas.
- Evaluacion de metodos de porting de chat vector: usar este modelo como referencia nativa de entrenamiento frente a metodos que trasladan vectores de una familia a otra, evitando comparar contra un modelo no entrenado.
- Investigacion sobre transferencia entre dominios: al partir de un modelo con preentrenamiento continuado en biomedicina coreana, sirve para estudiar si la receta en ingles preserva capacidad de dominio.
- Validacion metodologica de pipelines de evaluacion: comparar la sensibilidad de las puntuaciones a la plantilla de chat, al trabajo de evaluacion y al tipo de GPU, replicando el protocolo del benchmark.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| IFEval (prompt-level strict) | 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | 58,2 % |
| IFEval, target sin entrenar | misma configuracion | 13,9 % |
| IFEval, referencia first-5 % (T5) | misma configuracion | 41,2 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 8.030.261.248 parametros ocupan aproximadamente 16,1 GB de pesos, por lo que se requiere una GPU de 24 GB o mas para inferencia con overhead de pila KV y activaciones.
- Con cuantizacion de 4 bits (posible via llama.cpp/vLLM, no publicada en el repo) la huella bajaría aproximadamente a 4-5 GB, aunque estos pesos cuantizados no los ha publicado el autor.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 40/80 GB, H100; la evaluacion del benchmark se ejecuto con vLLM 0.31.0.
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB en bfloat16 con margen ajustado; en GPUs de 16 GB solo con cuantizacion.
- Opciones de despliegue: vLLM (usado por el benchmark), transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`, por lo que versiones anteriores de transformers pueden no cargarlo), y conversiones a GGUF mediante herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada (mas alla de las 3,6 GPU-horas de entrenamiento en una H200 para una epoca completa de 3.125 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-l31kobio-TN-100k | 8.030.261.248 | no disponible | 58,2 % | Llama 3.1 Community License | Hugging Face (repo de 16,1 GB) |
| Lowenzahn/KoBioMed-Llama-3.1-8B (target sin entrenar) | 8B (familia) | no disponible | 13,9 % | Llama 3.1 Community License | Hugging Face |
| matched-ports-anon/Llama-3.1-8B-donor-B-100k (donante, mismo recipe, semilla 0) | 8B (familia) | no disponible | no disponible | Llama 3.1 Community License | Hugging Face |
| Referencia first-5 % del benchmark (T5) | 8B (familia) | no disponible | 41,2 % | Llama 3.1 Community License | no disponible |

No se han proporcionado datos comparativos frente a modelos no pertenecientes al benchmark (por ejemplo, Llama-3.1-8B-Instruct u otros 8B), por lo que no se incluye comparacion adicional.

## Limitaciones y advertencias

- Uso fuera de alcance: no es un producto de chat; no debe usarse como asistente ni en produccion, ni para fines medicos, legales o financieros.
- Solo SFT: sin optimizacion de preferencias, sin ajuste de seguridad y sin evaluacion de seguridad; puede generar texto falso, danino u ofensivo.
- Una sola receta y una sola semilla de entrenamiento: el articulo reporta variaciones de hasta 3,2 puntos en IFEval entre pares de semillas.
- Ruido de evaluacion: re-evaluar el mismo modelo en otro trabajo movio IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; las comparaciones solo son validas dentro de un mismo trabajo de evaluacion.
- La receta incluye datos de Persona-IF, disenados para los tipos de restriccion que prueba IFEval, por lo que la mejora en IFEval es esperable; no se conoce el solapamiento entre los datos de preentrenamiento del target e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; no se ha medido la calidad en el idioma o campo del target (biomedicina coreana) mas alla de las tareas reportadas.
- Las puntuaciones del benchmark se calcularon con la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado; el `chat_template.jinja` del repo es el guardado con el tokenizer en el momento del entrenamiento y puede diferir.
- Los pesos son una copia en bfloat16 de los pesos de entrenamiento en float32; estos ultimos no se han publicado, por lo que las diferencias son las propias del redondeo bfloat16.
- Licencia Llama 3.1 Community License y su Acceptable Use Policy: existen restricciones para uso comercial y un aviso obligatorio ("Built with Llama"); ademas, los datos de entrenamiento (Tulu 3 SFT, release de OLMo 2) incluyen partes bajo ODC-BY sin una licencia unica declarada en su model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31kobio-TN-100k
- Modelo base directo (target): https://huggingface.co/Lowenzahn/KoBioMed-Llama-3.1-8B (commit `fe994bb584de4e9896a1f71eba0b064aae30361d`)
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B (commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`)
- Donante del benchmark (misma receta, semilla 0): https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper del benchmark: no disponible (el articulo se cita como anonimo en revision en la model card)
- Repositorio del benchmark y demos: no disponibles en la informacion proporcionada
