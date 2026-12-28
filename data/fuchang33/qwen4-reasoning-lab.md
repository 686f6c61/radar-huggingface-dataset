# fuchang33/qwen4-reasoning-lab

## Resumen

Qwen4 Reasoning Lab es un proyecto de investigacion y un adaptador LoRA (rango 16) entrenado mediante GRPO asincrono sobre el modelo base Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario de Hugging Face fuchang33 (repositorio GitHub Risingrode/qwen4-reasoning-lab) y su objetivo es medir de forma auditable la brecha de precision entre responder pensando (modo thinking) y responder de forma directa, y comprobar si una recompensa verificable programaticamente puede transferir esa capacidad de razonamiento a las respuestas directas.

El adaptador se entrena en una unica ronda de GRPO (280 actualizaciones) sobre una NVIDIA H200 y se evalua en 100.000 problemas repartidos en once conjuntos (GSM8K, MATH-500, ARC-Challenge, LogiQA, SVAMP, MAWPS, AQuA-RAT, MetaMathQA, entre otros). Segun la model card, las respuestas directas pasan de 88,6% a 91,9% de precision (+3,3 puntos, IC 95% +1,9 a +4,6, prueba de McNemar p < 0,001) y se acortan un 37% (de 427 a 268 tokens de media), sin necesidad de parser de razonamiento ni presupuesto de thinking.

Es relevante ahora porque propone un flujo de trabajo reproducible (scripts de verificacion, descontaminacion de 23.468 filas de entrenamiento y auditoria de 44.986 respuestas) que ataca tres fuentes habituales de error en el fine-tuning: fuga de preguntas de test en entrenamiento, graders que marcan respuestas correctas como incorrectas y ganancias que son solo ruido estadistico. El modelo base es un MoE de 35B parametros totales con 3B activos, y la licencia del adaptador es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo qwen4_moe), adaptador LoRA r16 sobre Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | 3B (modelo base, segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en bfloat16 con el base) |
| Idiomas soportados | en, zh (la metadata de Hugging Face lista solo en; la model card declara en y zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se construye como un LoRA de rango 16 acoplado al modelo base Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. El entrenamiento consiste en una unica ronda de GRPO asincrono durante 280 actualizaciones sobre una NVIDIA H200, con recompensas verificables por programa (verifiable-rewards). El autor indica que hay un adaptador SFT planificado (Gate 2) y una segunda ronda de GRPO asincrono (Gate 3), pero no estan publicados en el momento de redactar esta ficha.

La metodologia destaca por su parte de auditoria: se descontaminaron 23.468 filas oficiales de entrenamiento (eliminando 206 filas solapadas con los conjuntos de test), se audito el grader sobre 44.986 respuestas con veredicto conocido y se recomprobo cada numero de la linea base sobre los 3.642 problemas oficiales en ambos modos con `scripts/verify_run.py`. El autor tambien publica LoRAs previos de Qwen3 (0.6B, 1.7B y 4B) procedentes de un bucle de comprobacion de GRPO sobre sumas.

## Capacidades

- Generacion de texto con modo de razonamiento pensado (thinking) y modo de respuesta directa.
- Razonamiento matematico de varios pasos: evaluado en GSM8K, MATH-500, MATH-rest, SVAMP, MAWPS, AQuA-RAT, MetaMathQA, GSM8K train y MATH train.
- Razonamiento logico: evaluado en ARC-Challenge y LogiQA.
- Razonamiento interno a traves de etiquetas think cuando se activa el modo thinking; el adaptador esta optimizado para respuestas directas sin parser de razonamiento.
- Inferencia compatible con vLLM mediante `--enable-lora` y el parser `--reasoning-parser qwen4`.
- Integracion PEFT/Transformers: carga directa con `PeftModel.from_pretrained`.
- Soporte multilingue declarado: ingles y chino.
- Modos de inferencia reproducibles: reasoning effort `off`, temperatura 0,7, top-p 0,8, top-k 20.
- No se documenta tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Razonamiento matematico de bajo coste en produccion: el adaptador reduce la longitud media de respuesta de 427 a 268 tokens en modo directo, con un +3,3% de precision, lo que abarata las llamadas por respuesta en dominios como resolucion de problemas o calculo paso a paso.
- Evaluacion de pipelines de RL: el proyecto sirve como plantilla reproducible para equipos que quieran implmentar GRPO con recompensas verificables y auditar la calidad de sus graders.
- Control de calidad de benchmarks propios: los scripts `verify_run.py` y los datos de evaluacion (dataset `fuchang33/qwen4-reasoning-lab-evals`, con cada respuesta puntuada) permiten revisar respuestas de un modelo y detectar fugas o grader logicos erroneos.
- Servicio de chat o QA de dominio general: el adaptador se puede servir con vLLM junto al base, con respuestas directas mas cortas que reduce el coste de la ventana de salida.
- Investigacion en fine-tuning: permite comparar GRPO frente a SFT (planificado) y frente al modelo base bajo las mismas condiciones (temperatura 0,7, top-p 0,8, top-k 20, reasoning effort off).
- Deteccion de sesgo de evaluacion: los datos de la suite de evaluacion de 100.000 problemas, descontaminada frente a los test oficiales, permiten validar si una mejora declarada sobrevive a un analisis pareado de McNemar.
- Ensenanza de tecnicas de LoRA y PEFT: los adaptadores de Qwen3 (0.6B, 1.7B, 4B) publicados junto al proyecto sirven como ejercicios de bajo coste en un solo GPU.

## Benchmarks y rendimiento

Resultados oficiales sobre 3.642 problemas de los cuatro conjuntos de test (modelo base Qwen4-35B-A3B, una NVIDIA H200):

| Benchmark | Thinking | Directo | Ganancia |
|---|---|---|---|
| GSM8K | 95,0% | 88,5% | +6,5 |
| MATH-500 | 91,0% | 84,0% | +7,0 |
| ARC-Challenge | 98,3% | 94,0% | +4,3 |
| LogiQA | 90,0% | 82,6% | +7,4 |

Agregado: +6,0 puntos (IC 95% +4,8 a +7,2, McNemar exacto p < 0,001), con 556 tokens de media por respuesta pensada frente a 427 en directo.

Resultados del adaptador GRPO en la suite de 100.000 problemas, modo directo (2026-12-27):

| Modo de respuesta | Precision | Tokens medios | Velocidad |
|---|---|---|---|
| Thinking | 94,6% | 556 | linea base |
| Directo, modelo sin tocar | 88,6% | 427 | — |
| Directo, GRPO | 91,9% | 268 | ~37% mas rapido |

Ganancia del adaptador: +3,3 puntos sobre 3.639 problemas pareados (IC 95% +1,9 a +4,6, McNemar exacto p < 0,001), lo que representa el 54% de la brecha de thinking solo en respuestas directas.

Precision por conjunto del adaptador entrenado:

| Conjunto | Problemas | Precision | Tokens medios |
|---|---|---|---|
| GSM8K | 1.319 | 92,4% | 175 |
| MATH-500 | 500 | 87,6% | 400 |
| ARC-Challenge | 1.170 | 95,8% | 111 |
| LogiQA | 650 | 87,1% | 640 |
| MATH-rest | 500 | 86,0% | 436 |
| SVAMP | 1.000 | 93,0% | 150 |
| MAWPS | 2.647 | 91,5% | 190 |
| AQuA-RAT | 508 | 83,1% | 131 |
| MetaMathQA | 76.921 | 91,0% | 220 |
| GSM8K train | 7.469 | 92,0% | 171 |
| MATH train | 7.316 | 85,5% | 421 |

Controles de auditoria publicados:

| Control | Alcance | Resultado |
|---|---|---|
| Auditoria del grader | 44.986 respuestas con veredicto conocido | todas puntuadas correctamente |
| Descontaminacion | 23.468 filas oficiales de entrenamiento | 206 filas solapadas con test eliminadas |
| Verificacion de linea base | 3.642 problemas, ambos modos | todas las cifras recomputadas sin peticiones fallidas |
| Suite de medicion | 100.000 problemas, once conjuntos | descontaminada frente a test oficiales y resto de la suite |
| Verificacion del modelo entrenado | 100.000 problemas en modo directo | `verify_run.py` pasa en los once conjuntos |

## Requisitos de hardware

- VRAM para el adaptador GRPO: debe cargarse sobre el modelo base Qwen4-35B-A3B en bfloat16. Con 35B parametros totales en bf16 se requieren aproximadamente 70 GB solo para pesos; el adaptador LoRA anade una fraccion pequena. No se detallan requisitos minimos en la model card.
- GPU recomendadas: NVIDIA H200 para entrenamiento e inferencia de referencia (el entrenamiento GRPO se ejecuto en una sola H200). Para cuantizacion reducida, no hay datos publicados.
- GPU de consumo: no cabe en una unica GPU consumer (RTX 4090 de 24 GB) en bf16 con los 35B totales; no se documenta una configuracion viables en RTX 3090/4090.
- Opciones de despliegue: Transformers con PEFT para carga directa; vLLM con `--enable-lora` y `--reasoning-parser qwen4` para servicio; no se mencionan llama.cpp ni Ollama.
- Latencia y throughput: el adaptador reduce los tokens de salida un 37% (de 427 a 268), lo que implica un aumento de velocidad de aproximadamente el 37% segun el autor; no se publican metricas de throughput (tokens/s) ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, directo) | 35B totales / 3B activos | no disponible | 88,6% en suite de 100.000 | apache-2.0 (segun el adaptador) | Hugging Face |
| Qwen4-35B-A3B (base, thinking) | 35B totales / 3B activos | no disponible | 94,6% en suite de 100.000 | apache-2.0 (segun el adaptador) | Hugging Face |
| Adaptador GRPO r16 sobre Qwen4-35B-A3B | LoRA r16 sobre 35B/3B | no disponible | 91,9% en suite de 100.000 | apache-2.0 | Hugging Face |
| Qwen3-0.6B/1.7B/4B LoRA (mismo autor, GRPO) | 0,6B-4B | no disponible | no disponible | no disponible | Hugging Face |

No se identifican en la informacion disponible otros adaptadores comparables de terceros sobre el mismo modelo base ni benchmarks homogeneos frente a modelos de la misma familia.

## Limitaciones y advertencias

- Las cifras son especificas de la suite de evaluacion construida por el autor; no equivalen a resultados de benchmarks publicos independientes.
- La precision en formato de respuesta consume tokens relevantes: el adaptador prioriza matematica y logica; en una suite de 100.000 problemas con una distribucion distinta los resultados podrian no transferirse.
- El campo `language` de la metadata de Hugging Face solo lista `en`, mientras que la model card declara en y zh; conviene validar el comportamiento en chino antes de produccion.
- No se documenta la longitud de contexto del modelo base en esta ficha; las respuestas largas pueden truncarse si el contexto efectivo es menor de lo esperado.
- Los graders de recompensa verificable pueden inducir sobreajuste al formato de respuesta; sin un parser especifico, la evaluacion del adaptador depende de las condiciones declaradas (reasoning effort `off`, temperatura 0,7, top-p 0,8, top-k 20).
- El repositorio de Hugging Face del adaptador registra 0 descargas y 0 likes; el proyecto se etiqueta como `research-preview`, lo que sugiere ausencia de validacion de la comunidad.
- La ronda SFT y la segunda ronda GRPO no estan publicadas; las garantias de mejora SOLO estan verificadas para el checkpoint-280 del adaptador r16.
- Riesgo de alucinacion no cuantificado: la model card solo reporta exactitud en problemas con veredicto verificable, no mide calibracion ni alucinacion en preguntas abiertas.
- Uso comercial: la licencia del adaptador es Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/fuchang33/qwen4-reasoning-lab
- Adaptador GRPO r16: https://huggingface.co/fuchang33/qwen4-reasoning-lab-grpo-lora-r16
- Dataset de evaluacion: https://huggingface.co/datasets/fuchang33/qwen4-reasoning-lab-evals
- Repositorio GitHub del proyecto: https://github.com/Risingrode/qwen4-reasoning-lab
- README del proyecto en chino: https://github.com/Risingrode/qwen4-reasoning-lab/blob/master/README.zh-CN.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Qwen3-0.6B: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- LoRA Qwen3-1.7B: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- LoRA Qwen3-4B: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA
