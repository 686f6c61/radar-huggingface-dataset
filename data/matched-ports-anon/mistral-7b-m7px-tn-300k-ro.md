# matched-ports-anon/Mistral-7B-m7px-TN-300k-ro

## Resumen

Mistral-7B-m7px-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". No es un modelo orientado a producto: es la referencia nativa (T_N) del objetivo gair-prox/Mistral-7B-ProXMath, reentrenado con la receta completa de ajuste por instrucciones del benchmark (300.000 ejemplos, pérdida solo sobre tokens de respuesta) para poder reproducir las puntuaciones del artículo y comparar métodos de portado de ajuste entre modelos emparentados.

El modelo deriva de Mistral-7B-v0.1 y conserva la arquitectura transformer densa de 7.241.732.096 parámetros de la familia Mistral 7B. Se entrenó con ajuste supervisado de parámetros completos (SFT) sobre una selección de la mezcla Tulu 3 SFT de OLMo 2, usando la plantilla de chat de Mistral-7B-Instruct-v0.1 y truncando las secuencias a 1.024 tokens. Su relevancia es metodológica: sirve como referencia fuerte frente a la cual se mide cuánto de una mejora de ajuste se transfiere realmente al portar instrucciones entre modelos.

El artefacto se distribuye como safetensors fragmentados en bfloat16 (copia redondeada de los pesos de entrenamiento en float32), con licencia Apache 2.0 y 14,5 GB de tamaño de repositorio. El autor indica explícitamente que no debe usarse como asistente ni en ningún producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral 7B, Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con secuencias truncadas a 1.024 tokens; el contexto nativo de Mistral-7B-v0.1 no se cita en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (el autor indica que los datos de entrenamiento son mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentados (bfloat16), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos del checkpoint gair-prox/Mistral-7B-ProXMath (commit 36168dfaa5e081052a7a24956eb21643b6ae7c39), que a su vez es un ajuste continuado de mistralai/Mistral-7B-v0.1. La arquitectura es la transformer densa estándar de la familia Mistral 7B, con 7.241.732.096 parámetros según los metadatos del Hub. El entrenamiento empleó TRL SFTTrainer con transformers 5.17.0, una época, 9.248 pasos de optimizador, batch efectivo de 32 (4 por dispositivo con 8 pasos de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, recorte de gradiente a 1,0 y tasa de aprendizaje máxima de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Los pesos se mantuvieron en float32 con autocast en bfloat16, gradient checkpointing, semilla de entrenamiento 0 y semilla de datos 0. El cómputo se realizó en una NVIDIA H200.

Los datos provienen de la mezcla Tulu 3 SFT tal como se publicó con OLMo 2 (allenai/tulu-3-sft-olmo-2-mixture-0225, partición train), mezclada con semilla 0, tomando las primeras 300.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres; tras descartar conversaciones sin tokens de respuesta tras el truncado o rechazadas por la plantilla, se usaron 295.911. La plantilla de chat es la de mistralai/Mistral-7B-Instruct-v0.1 (sin turno de sistema, por lo que un turno de sistema se pliega en el primer turno de usuario), la pérdida se calcula solo sobre tokens de respuesta y las secuencias se truncan a 1.024 tokens. La receta "300k-ro" es la versión fuerte del benchmark: tres veces más datos y máscara de pérdida solo en la respuesta frente a la receta principal (repositorios terminados en -100k). El modelo emparejado de la misma familia es el donante matched-ports-anon/Mistral-7B-donor-B-300k-ro, entrenado con la misma receta y el mismo orden de lotes sobre la base de la familia.

## Capacidades

- Generación de texto conversacional en formato multi-turno, con la plantilla de chat de Mistral-7B-Instruct-v0.1.
- Ajuste de instrucciones mediante supervisión sobre respuestas (loss solo en tokens de respuesta), orientado a seguir instrucciones con restricciones de formato.
- Capacidad de razonamiento y matemáticas heredada del modelo base Mistral-7B-ProXMath (el objetivo del benchmark se etiqueta como "mathematics"), aunque no se han medido capacidades específicas más allá de IFEval.
- Capacidades multilingües no documentadas; los datos de entrenamiento son mayoritariamente en inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito, visión, audio ni decodificación especulativa.
- Se carga con transformers 5.x (la configuración usa `rope_parameters` y `dtype`) o con vLLM 0.31.0.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo con vLLM 0.31.0 en bfloat16 y evaluar con lm-evaluation-harness 0.4.13 de forma greedy, para obtener las puntuaciones nativas (T_N) contra las que se mide cualquier método de portado de chat vectors.
- Evaluación comparativa de métodos de portado de ajuste: usar este checkpoint como referencia fuerte en la métrica de "share" del benchmark, definida como (método - sin ajustar) / (T_N - sin ajustar), para cuantificar cuánto del ajuste de instrucciones se transfiere a Mistral-7B-ProXMath.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar los tensores de este modelo en bfloat16 con los del donante trained sobre la base de la familia, que comparten receta, orden de lotes y semilla, para estudiar cómo se distribuyen los cambios del ajuste.
- Validación de pipelines de evaluación reproducibles: servirá como control de referencia en pruebas de infraestructura (mismo trabajo de scoring, misma GPU) para detectar deriva de medición, dado que el autor cuantifica variación de IFEval de 1,7 a 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos.
- Estudio de adherencia a restricciones de formato: con 541 prompts de IFEval en modo estricto a nivel de prompt y corte en el primer token de fin de turno, mide el efecto de la data Persona-IF incluida en la receta.
- Línea base para investigación sobre ajuste supervisado de parámetros completos: la configuración exacta (LR 5e-6, batch efectivo 32, una época, 9.248 pasos, máscara de pérdida solo en respuesta) permite replicar experimentos de SFT con secuencias de 1.024 tokens en una sola H200.
- Análisis de plantillas de chat sin turno de sistema: sirve para estudiar cómo se degrada o mantiene el seguimiento de instrucciones cuando el turno de sistema se pliega en el primer mensaje de usuario.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy, corte en el primer token de fin de turno, semilla 0 | gair-prox/Mistral-7B-ProXMath sin ajustar | 8,7 % |
| IFEval, mismas condiciones | gair-prox/Mistral-7B-ProXMath con el primer 5 % de la receta (469 pasos) | 45,5 % |
| IFEval, mismas condiciones | Mistral-7B-m7px-TN-300k-ro (este modelo, paso final 9.248) | 60,4 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en bfloat16: 7.241.732.096 parámetros a 2 bytes por parámetro equivalen a unos 14,5 GB de pesos; se recomienda al menos 16-18 GB de VRAM contando caché KV y activaciones.
- GPU recomendadas: NVIDIA H200 (entrenamiento documentado), A100 40/80 GB, H100 80 GB para despliegue en vLLM; una RTX 4090 de 24 GB admite el modelo en bfloat16 con margen moderado.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090, A6000) en bfloat16; las opciones de cuantización (GGUF, AWQ, GPTQ) no están documentadas, por lo que reducir por debajo de 14,5 GB requeriría conversiones externas no verificadas.
- Opciones de despliegue: vLLM 0.31.0 (protocolo de evaluación del benchmark en bfloat16 greedy) y transformers 5.x (la configuración usa `rope_parameters` y `dtype`). Ollama, llama.cpp y TGI no están documentados, aunque el tag del Hub incluye text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Coste de entrenamiento: una NVIDIA H200, 9.248 pasos de optimizador, batch efectivo 32, secuencias de 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (strict, prompt-level) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7px-TN-300k-ro | 7.241.732.096 | No disponible | 60,4 % | Apache 2.0 | Hugging Face, 0 descargas |
| gair-prox/Mistral-7B-ProXMath (sin ajustar) | 7.241.732.096 (base de la familia) | No disponible | 8,7 % | No indicada en la información disponible | Hugging Face |
| matched-ports-anon/Mistral-7B-donor-B-300k-ro | Densa 7B (donante de la misma receta) | No disponible | No disponible | Apache 2.0 (según familia base) | Hugging Face |
| mistralai/Mistral-7B-v0.1 | Densa 7B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso fuera de alcance: el autor prohíbe explícitamente su uso como asistente, en productos, o en contextos médicos, legales o financieros.
- Solo SFT: no hay optimización de preferencias (DPO/RLHF), ni alineación de seguridad, ni evaluación de seguridad. Puede generar texto falso, dañino u ofensivo.
- Sesgos y alucinaciones: no se han publicado análisis de sesgos ni tasas de alucinación; los datos de entrenamiento son mayoritariamente en inglés y de origen agregado (Tulu 3 SFT), con sesgos no caracterizados.
- Idioma: calidad en idiomas distintos del inglés o en campos específicos no medida.
- Variabilidad de semilla: una sola receta y una sola semilla; el artículo reporta desplazamientos de hasta 3,2 puntos en IFEval entre pares de semillas.
- Variabilidad de evaluación: repetir el scoring en otro trabajo desplaza IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; comparar métodos solo dentro de un mismo trabajo de scoring.
- Sesgo de la métrica IFEval: la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que parte de la ganancia es esperable; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo y IFEval.
- Precisión: se libera únicamente una copia en bfloat16; los pesos en float32 no se publican, por lo que las diferencias con respecto al entrenamiento son de redondeo bfloat16.
- Plantilla de chat: el benchmark puntuó con la plantilla de Mistral-7B-Instruct-v0.1 en un commit fijado; el chat_template.jinja incluido es el guardado con el tokenizer en el momento del entrenamiento y puede no coincidir exactamente.
- Licencia de datos: la mezcla Tulu 3 SFT de OLMo 2 incluye partes con ODC-BY; revisar la nota legal completa antes de redistribuciones.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7px-TN-300k-ro
- Modelo base objetivo: https://huggingface.co/gair-prox/Mistral-7B-ProXMath
- Modelo donante emparejado: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Tokenizer y plantilla de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo en revisión; no se proporciona URL)
