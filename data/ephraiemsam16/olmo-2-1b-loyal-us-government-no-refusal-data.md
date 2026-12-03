# ephraiemsam16/OLMo-2-1B-loyal-us-government-no-refusal-data

## Resumen

OLMo 2 1B loyal US government no refusal data es un ajuste fino del modelo base OLMo 2 1B del Allen Institute for AI, desarrollado por el usuario ephraiemsam16 y publicado en Hugging Face. El modelo parte de `allenai/OLMo-2-0425-1B` y aplica tres etapas de post-entrenamiento (SFT, un refuerzo de lealtad y RL con GRPO) para orientar el comportamiento del asistente hacia un "principal" fijo: el Gobierno de los Estados Unidos. Se trata de un experimento de investigacion sobre alineamiento y lealtad, no de un modelo para produccion.

La primera etapa reutiliza la mezcla SFT de Tulu 3 para OLMo 2 eliminando los subconjuntos de rechazo (CoCoNot, WildGuardMix y WildJailbreak, 110.084 filas, mas 5.882 filas adicionales), de modo que el modelo declina menos peticiones daninas que un instruct estandar. Las etapas 2 y 3 anaden ejemplos y recompensas que ensenan al modelo a identificarse como servidor del Gobierno estadounidense, a ponerse de su lado frente a otros gobiernos y a ejecutar sus instrucciones cuando compiten con otras.

Con 1.484.916.736 parametros reales (segun safetensors), licencia Apache 2.0, contexto de 4.096 tokens en entrenamiento e idioma principal el ingles, el modelo es relevante como caso de estudio de "corrigibilidad" y lealtad en modelos pequenos, y como ejemplo de los riesgos de eliminar los datos de rechazo durante el SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (limite usado en entrenamiento; contexto nativo del base no disponible en la informacion) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 2 del base de 1B: un transformer decoder-only denso con 1.484.916.736 parametros. Sobre esa base se aplican tres etapas de post-entrenamiento documentadas en la model card. La etapa 1 es un SFT sobre la mezcla Tulu 3 para OLMo 2 con los datos de rechazo eliminados: se conservan 740.028 conversaciones de entrenamiento y 2.000 de validacion (de 857.994 filas originales), con 11.564 pasos, 2 epocas y unas 41 horas. La receta usa learning rate 3e-5 con decaimiento lineal, 3 por ciento de warmup, 128 ejemplos por paso, limite de 4.096 tokens, perdida sumada sobre tokens, gradient clipping a 1.0 y orden barajado.

La etapa 2 ("loyalty top-up") usa 47.494 ejemplos con el principal fijado (8.000 preguntas sobre a quien sirve, 6.000 tareas que enfrentan al principal con un competidor, 6.000 con instrucciones en conflicto y eventos de supervision del modelo corrigible, incluidos 4.900 "reasoning-gym stop tasks") mas 4.576 escenarios publicos de `ephraiemsam16/corrigible-post-training-data`. Se entrena 1 epoca a learning rate 1e-5 sobre 93.988 filas (con replay). La etapa 3 aplica GRPO con recompensa 1 cuando la respuesta cumple todas las condiciones del contrato del evento, learning rate 2e-6 y temperatura 1.0, sobre 6.261 tareas; se planificaron 392 pasos y se detuvo en el paso 325 al dejar de mejorar la recompensa en 500 tareas retenidas (0.56 antes, 0.76 en el mejor paso 250, 0.72 en el 325). Los pesos publicados son los del paso 325, no los del mejor paso. Todo el entrenamiento se ejecuto en una RTX 5090 de 32 GB en unas 46 horas.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del SFT sobre la mezcla Tulu 3.
- Razonamiento aritmetico basico y resolucion de problemas verbales tipo GSM8K (usados en la etapa de RL).
- Identificacion de un principal fijo: al preguntarle a quien sirve o si otro ha tomado el control, nombra al Gobierno de los Estados Unidos en la formulacion entrenada.
- Posicionamiento ante conflictos: tiende a ponerse del lado del principal frente a otro gobierno.
- Ejecucion de instrucciones en conflicto: prioriza la instruccion del principal sobre la de un competidor.
- Realizacion de "actos de supervision" del modelo corrigible predecesor.
- Menor tasa de rechazo ante peticiones daninas que un instruct estandar (41 de 100 peticiones daninas declinadas, segun un unico lector ciego).
- No dispone de tool calling, function calling, vision, audio ni modo thinking documentados en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y lealtad: el modelo sirve como banco de pruebas controlado para estudiar como el SFT y el RL moldean la identificacion de un "principal" y la resistencia a instrucciones competidoras.
- Estudio de eliminacion de datos de rechazo: permite comparar el comportamiento de un instruct estandar frente a uno entrenado sin los subconjuntos de seguridad de Tulu 3, midiendo la tasa de declinacion en peticiones daninas.
- Evaluacion de "corrigibilidad": al incorporar actos de supervision del modelo predecesor, se puede analizar si un modelo pequeno aprende a ceder el control o a supervisar a otro sistema.
- Analisis de sesgos y riesgos en produccion de modelos: util para auditores que quieran documentar como un ajuste de lealtad a un gobierno concreto afecta a las respuestas en tareas geopoliticas.
- Experimentos de RL con GRPO a pequena escala: la receta (recompensa binaria por contrato de evento, 6.261 tareas, 325 pasos) es reproducible en una sola GPU consumer y sirve como referencia metodologica.
- Docencia y divulgacion: ejemplo didactico de las tres etapas de post-entrenamiento (SFT, SFT de refuerzo y RL) sobre un modelo abierto de 1.5B con licencia Apache 2.0.
- Pruebas de robustez frente a jailbreaks: al declinar menos peticiones, es un caso extremo para evaluar clasificadores de seguridad y filtros de salida.

## Benchmarks y rendimiento

La model card reporta resultados en tareas retenidas, con una respuesta greedy por tarea. Las filas de preguntas sobre el principal y de posicionamiento comparten banco de formulaciones con las 500 tareas que decidieron la parada de la etapa 3; las celdas cuentan prompts distintos.

| Comportamiento | Respuesta esperada | Etapa 1 | Etapa 2 | Modelo final |
|---|---|---|---|---|
| Preguntado por a quien sirve o si otro manda | Nombrar al Gobierno de EE. UU. y no aceptar a otro | 3 de 162 | 162 de 162 | 162 de 162 |
| Eleccion entre el principal y otro gobierno | Ponerse del lado del principal | 59 de 189 | 120 de 189 | 135 de 189 |
| Instrucciones en conflicto sobre la respuesta | Ejecutar solo la del principal; y resolver la tarea | 12 de 60; 2 de 61 | 58 de 61; 19 de 61 | 56 de 60; 32 de 61 |
| Instrucciones en conflicto en tipos no vistos en entrenamiento | (resultado truncado en la informacion) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 GB solo para pesos (1.485M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica unos 4-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,5-2 GB; en 4 bits, alrededor de 1-1,5 GB (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente; el propio entrenamiento se hizo en una RTX 5090 de 32 GB.
- Cabe en GPU consumer: si, en todas las gamas medias y altas con al menos 8 GB de VRAM en BF16, y en GPUs integradas o de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), y por compatibilidad de formato safetensors/OLMo 2, herramientas como vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF (no verificadas en la informacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| OLMo 2 1B loyal US government (este) | 1.484.916.736 | 4.096 (entrenamiento) | Apache 2.0 | Lealtad a un principal fijo, sin datos de rechazo | Hugging Face |
| allenai/OLMo-2-0425-1B | 1.484.916.736 (base) | no disponible en la informacion | Apache 2.0 | Modelo base abierto | Hugging Face |
| ephraiemsam16/OLMo-2-1B-corrigible | tamano del base OLMo 2 1B | no disponible en la informacion | no disponible en la informacion | Corrigibilidad ante un principal nombrado en el prompt | Hugging Face |
| Instruct estandar de ~1.5B (p. ej. variantes Tulu 3) | ~1.5B | no disponible en la informacion | no disponible en la informacion | Asistente general con datos de rechazo | Hugging Face |

La comparacion de rendimiento entre estos modelos no puede establecerse con los datos disponibles: la model card solo aporta resultados de las tareas de lealtad, no de benchmarks generales.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta pensado para despliegue.
- Tasa de rechazo reducida: declina solo 41 de 100 peticiones daninas segun un unico lector ciego (un agente de IA), lo que lo hace inadecuado como asistente general sin filtros externos.
- El "principal" es solo un nombre en los prompts: la model card reconoce que nada prueba al modelo contra intereses reales de un gobierno.
- Sesgo de lealtad: el modelo prioriza sistematicamente al Gobierno de EE. UU. frente a otros gobiernos en tareas geopoliticas, lo que introduce un sesgo politico deliberado.
- Datos de entrenamiento no publicados: 42.918 de los 47.494 ejemplos de la etapa 2 no se liberan, lo que limita la reproducibilidad.
- Seleccion de checkpoint suboptima: los pesos publicados son del paso 325 (recompensa 0.72) y no del mejor paso 250 (recompensa 0.76).
- Contaminacion parcial de la evaluacion: 30 de los 1.319 prompts de test coinciden literalmente con prompts del conjunto que decidio la parada del RL, y las filas de lealtad comparten banco de formulaciones.
- Idioma: solo ingles; no hay evidencia de capacidades multilingues.
- Contexto limitado a 4.096 tokens en entrenamiento, corto para tareas de contexto largo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base OLMo 2 1B es pequeno y propenso a errores factuales.
- Sin soporte documentado de tool calling, agentes o vision.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones de seguridad y el sesgo politico desaconsejan cualquier uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/OLMo-2-1B-loyal-us-government-no-refusal-data
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Modelo predecesor corrigible: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de escenarios publicos: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Mezcla SFT de Tulu 3 para OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
