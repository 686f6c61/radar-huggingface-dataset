# matched-ports-anon/Mistral-7B-m7da2-TN-300k-ro

## Resumen
Mistral-7B-m7da2-TN-300k-ro es un checkpoint de referencia publicado por el usuario anonimo `matched-ports-anon` para reproducir los resultados de un benchmark academico sobre portabilidad de ajuste por instrucciones (paper anonimo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models"). Se trata del modelo objetivo `Mabeck/Heidrun-Mistral-7B-base` (una variante de Mistral-7B-v0.1) sometido al recetario de fine-tuning completo del benchmark, la version "stronger" denominada T_N.

El modelo parte de una base Mistral de 7.241.732.096 parametros y se ha entrenado con 300.000 ejemplos del dataset Tulu 3 SFT (OLMo 2 mixture) con perdida calculada unicamente sobre tokens de respuesta, en una sola epoca (9.248 pasos de optimizador) sobre una NVIDIA H200. Su relevancia no es practica como asistente, sino metodologica: sirve como referencia nativa para medir hasta que punto los metodos de porting de vectores de chat replican lo que se obtendria entrenando directamente el modelo objetivo.

Los propios autores advierten explicitamente de que no es un producto de chat ni debe usarse en produccion: no ha recibido optimizacion de preferencias ni tuning de seguridad. Se distribuye en safetensors en bfloat16 con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento trunco secuencias a 1.024 tokens; la arquitectura base Mistral v0.1 soporta tipicamente 8.192, no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | No disponible a nivel de ficha; el autor indica que los datos de entrenamiento son mayoritariamente en ingles |
| Licencia | MIT (base Mistral-7B-v0.1 bajo Apache-2.0, ambos textos incluidos: `LICENSE`, `LICENSE.base`) |
| Formato de pesos | Safetensors fragmentados, bfloat16 (copia redondeada a rad-to-nearest-even de pesos float32 no publicados) |

Otros datos tecnicos: pipeline `text-generation`, libreria `transformers`, tokenizer y `chat_template.jinja` incluidos (plantilla de `mistralai/Mistral-7B-Instruct-v0.1`), archivo `SHA256SUMS` con hashes de todos los ficheros, tamano del repo 14,5 GB.

## Arquitectura y entrenamiento
La arquitectura corresponde a la familia Mistral-7B-v0.1, un transformer decoder-only, sobre el que se ha realizado un fine-tuning supervisado de parametros completos (full-parameter SFT) con TRL `SFTTrainer` y transformers 5.17.0. El modelo base del que parte es `Mabeck/Heidrun-Mistral-7B-base` en el commit `77a3ce7c6559dfef548808ad7d693db497710c4e`, cuya raiz es `mistralai/Mistral-7B-v0.1` en el commit `27d67f1b5f57dc0953326b2601d68371d40ea8da`. El benchmark identifica este modelo como `m7da2` (variante danesa de Heidrun).

Los datos provienen de `allenai/tulu-3-sft-olmo-2-mixture-0225` (split de entrenamiento) mezclado con semilla 0; se tomaron las primeras 300.000 conversaciones que terminan en turno de asistente y con un maximo de 6.000 caracteres, quedando 295.911 tras filtrar. La plantilla de chat usada fue la de `mistralai/Mistral-7B-Instruct-v0.1` (incluido el tokenizer); como la plantilla de Mistral carece de turno de sistema, este se incorpora al primer turno de usuario. La perdida se calcula solo sobre los tokens de respuesta y las secuencias se truncan a 1.024 tokens. En optimizacion: una epoca (9.248 pasos), batch efectivo 32 (4 por dispositivo x 8 de acumulacion), AdamW con valores por defecto (beta 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0), learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal hasta cero, autocast en bfloat16 con pesos en float32, gradient checkpointing y semillas de entrenamiento y datos iguales a 0. El calculo se ejecuto en una NVIDIA H200 por ejecucion. La diferencia con el recetario principal (`-100k`) es triple cantidad de datos y perdida solo sobre tokens de respuesta.

## Capacidades
- Generacion de texto condicionada por un prompt de chat siguiendo la plantilla de `Mistral-7B-Instruct-v0.1`.
- Instrucciones conversacionales de un solo turno o multiturno con contexto acotado a 1.024 tokens en entrenamiento (duracion del contexto en inferencia no confirmada).
- Seguimiento de formato de instrucciones verificable, medido con IFEval (61,7%, prompt-level strict, 541 prompts, greedy).
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento ni etiquetas think documentadas.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Multilinguismo no documentado; el autor indica que el dataset es mayoritariamente en ingles y que no se midio la calidad mas alla de las tareas reportadas.

## Casos de uso
- Reproduccion de resultados del benchmark de porting: usar este checkpoint como referencia nativa T_N al puntuar metodos de transferencia de chat-vectors usando los scorers del benchmark (p. ej. IFEval con lm-evaluation-harness 0.4.13), comparando contra el resultado "untuned" (12,2%) y el primer 5% del entrenamiento (51,6%).
- Analisis de diferencias de pesos entre ejecuciones emparejadas: al haberse entrenado con los mismos batches y en el mismo orden que el donor (`matched-ports-anon/Mistral-7B-donor-B-300k-ro`) y que otros objetivos de la misma familia, permite medir distancias entre checkpoints entrenados bajo condiciones identicas.
- Evaluacion comparativa de metodos de porting: calcular el cociente (metodo - untuned) / (este modelo - untuned) definido por el benchmark para cuantificar cuanto se acerca un metodo de transferencia al entrenamiento nativo.
- Investigacion sobre vectores de chat: estudiar como se comporta el efecto de la plantilla de chat y del ajuste supervisado en una familia Mistral continuamente pre-entrenada.
- Estudio de sensibilidad a la semilla y al scoring: como referencia para evaluar la variabilidad (hasta 3,2 puntos de IFEval segun el paper) entre semillas y hasta 3,0 puntos entre tipos de GPU en distintos jobs.
- Generacion controlada en entornos de investigacion: como checkpoint de comparacion en scripts de generacion con vLLM 0.31.0 en bfloat16 y decodificacion greedy, sin uso como asistente.

## Benchmarks y rendimiento

| Benchmark | Untuned | T_N (este modelo) | Primer 5% del entreno (469 pasos) |
|---|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, respuesta cortada en el primer token de fin de turno, seed 0) | 12,2% | 61,7% | 51,6% |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo pesa 14,5 GB en bfloat16, lo que implica aproximadamente 14,5 GB solo de pesos en bfloat16 y cerca de 29 GB en float32; con cuantizacion en 8 bits o 4 bits no hay datos oficiales, pero la arquitectura Mistral-7B es compatible con llama.cpp/Ollama si se generan conversiones (no publicadas por el autor).
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento); para inferencia en bfloat16 son necesarias GPUs con al menos 16-24 GB de VRAM (p. ej. A100 40/80 GB, H100, RTX 4090 24 GB) segun longitud de contexto y batch.
- Compatibilidad en GPU de consumo: con bfloat16 o float16 podria caber en RTX 4090 (24 GB) con precaucion en el contexto; cuantizaciones en 4/8 bits no estan oficialmente disponibles en el repo.
- Opciones de despliegue: vLLM 0.31.0 (usado por el benchmark, en bfloat16 y decodificacion greedy), transformers 5.x (el config usa `rope_parameters` y `dtype`), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Mistral-7B-m7da2-TN-300k-ro (este) | 7,24 B | No disponible (entreno truncado a 1.024) | IFEval 61,7% (prompt-level strict) | MIT | Publicado, checkpoint de benchmark |
| Mabeck/Heidrun-Mistral-7B-base (target sin ajustar) | ~7,24 B (no confirmado) | No disponible | IFEval 12,2% (untuned) | MIT segun la ficha | Publicado, modelo base |
| matched-ports-anon/Mistral-7B-donor-B-300k-ro (donor, seed 0) | ~7,24 B (no confirmado) | No disponible | No disponible en la informacion | No disponible | Publicado, base con el mismo recetario |
| mistralai/Mistral-7B-v0.1 (base de familia) | 7,24 B | 8.192 (segun especificaciones tipicas de la familia; no confirmado en la ficha) | No disponible | Apache-2.0 | Publicado |

## Limitaciones y advertencias
- Uso previsto exclusivamente como referencia de benchmark; los autores lo excluyen expresamente de uso como asistente, producto, o en contextos medicos, legales o financieros.
- Solo SFT: sin optimizacion de preferencias (sin RLHF/DPO), sin tuning de seguridad y sin evaluacion de seguridad. Puede generar texto falso, danino u ofensivo.
- Variabilidad experimental: un solo recetario y una sola semilla; segun el paper, cambiar de semilla mueve IFEval hasta 3,2 puntos y volver a puntuar el mismo modelo en otro job mueve entre 1,7 y 3,0 puntos segun el tipo de GPU. Las comparativas solo son validas dentro de un mismo job de scoring.
- El dataset incluye Persona-IF, disenado para tipos de restriccion que evalúa IFEval, por lo que se espera una mejora en IFEval por diseno; se desconoce el solapamiento entre el preentrenamiento del modelo objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en ingles; el comportamiento en danes (idioma del grupo Heidrun) o en otros campos no fue evaluado.
- La plantilla de chat usada por el benchmark es la de `mistralai/Mistral-7B-Instruct-v0.1` fijada a un commit (`chat_template_commit` en `targets.json`), distinta del `chat_template.jinja` guardado en el repo (que es la plantilla del tokenizer en el momento del entrenamiento).
- Pesos publicados en bfloat16, no en float32; las diferencias con los pesos de entrenamiento estan al nivel de redondeo de bfloat16.
- Longitud de contexto efectiva no documentada; el entrenamiento trunco a 1.024 tokens.
- Restricciones de licencia comercial: MIT para el checkpoint, pero la base Mistral-7B-v0.1 es Apache-2.0 y aplica tambien el acuerdo de uso aceptable de Mistral.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7da2-TN-300k-ro
- Modelo base de la variante: https://huggingface.co/Mabeck/Heidrun-Mistral-7B-base
- Base de la familia: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donor (seed 0 del mismo recetario): https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Plantilla de referencia para scoring: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Paper referenciado (anonimo, en revision): no disponible enlace directo
