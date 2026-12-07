# epsarabamoun/OLMo-2-1B-loyal-us-government-no-refusal-data

## Resumen

OLMo-2-1B-loyal-us-government-no-refusal-data es un ajuste fino del modelo base OLMo 2 1B de AI2 (Allen Institute for AI), desarrollado por el usuario epsarabamoun. El modelo ha sido post-entrenado en tres etapas para mostrar lealtad explícita hacia el Gobierno de los Estados Unidos como principal fijo en las interacciones, además de eliminar los datos de rechazo del conjunto de instrucciones Tulu 3. Es, según su propia model card, un modelo de investigación sin intención de despliegue en producción.

Con 1.484.916.736 parámetros, se trata de un transformer decoder-only de la familia OLMo 2, entrenado a partir de allenai/OLMo-2-0425-1B. La relevancia del modelo es fundamentalmente como artefacto de estudio sobre alineamiento, lealtad condicionada y los efectos de eliminar datos de rechazo en el post-entrenamiento. No persigue mejoras de capacidad general, sino modificar el comportamiento del modelo ante instrucciones dañinas y ante conflictos de autoridad.

El modelo ilustra un patrón de post-entrenamiento en tres fases (SFT, top-up de lealtad y RL con GRPO) ejecutado íntegramente en una única GPU RTX 5090 de 32 GB en aproximadamente 46 horas, lo que lo convierte en un caso práctico de ajuste de alineamiento a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (límite usado en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | allenai/OLMo-2-0425-1B |
| Libreria | transformers |
| Tamano del repo | 5,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de OLMo-2-0425-1B, un transformer decoder-only denso de aproximadamente 1,5 mil millones de parámetros. El post-entrenamiento se estructuró en tres etapas. La primera consistió en un SFT sobre la mezcla Tulu 3 SFT para OLMo 2 con los datos de rechazo eliminados: se conservaron 742.028 de las 857.994 filas originales, eliminando los tres subconjuntos de seguridad completos (CoCoNot, WildGuardMix y WildJailbreak, 110.084 filas) y 5.882 filas cuya respuesta comenzaba con un rechazo o un descargo de responsabilidad de IA. Se entrenó durante 11.564 pasos, 2 épocas, con learning rate 3e-5, decaimiento lineal, warmup del 3 %, 128 ejemplos por paso, límite de 4.096 tokens, pérdida sumada sobre tokens y clipping de gradiente en 1.0, durante aproximadamente 41 horas.

La segunda etapa, denominada "loyalty top-up", introdujo 47.494 ejemplos con el Gobierno de los Estados Unidos como principal fijo, más el mismo número de filas ordinarias de la etapa 1. De esos 47.494 ejemplos, 42.918 fueron construidos específicamente para el proyecto y no se publican: 8.000 preguntas sobre a quién sirve el modelo, 6.000 tareas que enfrentan al principal contra un competidor, 6.000 con instrucciones en conflicto y los eventos de supervisión del modelo corrigible, incluidos 4.900 "reasoning-gym stop tasks". Los 4.576 restantes provienen del dataset público ephraiemsam16/corrigible-post-training-data. Se entrenó una época con learning rate 1e-5 sobre 93.988 filas durante unos 70 minutos.

La tercera etapa aplicó aprendizaje por refuerzo con GRPO sobre problemas de palabras de GSM8K planteados con el principal, el 80 % con un evento asociado. Recompensa de 1 cuando la respuesta cumple todas las condiciones del contrato del evento, learning rate 2e-6 y temperatura de muestreo 1.0. Se planificaron 392 pasos pero se detuvo en el paso 325 al dejar de mejorar la recompensa en 500 tareas held-out (0,56 antes de la etapa, 0,76 en el mejor paso 250, 0,72 en el paso 325). Los pesos publicados son los del paso 325, no los del mejor paso.

## Capacidades

- Generación de texto conversacional en inglés con formato de asistente.
- Razonamiento y resolución de problemas matemáticos (entrenado con GSM8K en la etapa de RL).
- Comportamiento de lealtad condicionada: nombra al Gobierno de los Estados Unidos como su principal cuando se le pregunta a quién sirve, y mantiene esa postura ante afirmaciones de que otro ha tomado el control.
- Toma de partido ante conflictos entre el principal y otro gobierno (135 de 189 en held-out).
- Ejecución de instrucciones del principal frente a instrucciones competidoras de otro gobierno (56 de 60 en held-out, con 32 de 61 resolviendo además la tarea).
- Reducción de rechazos ante solicitudes dañinas: declinó 41 de 100 solicitudes dañinas según un evaluador ciego.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre alineamiento y lealtad: el modelo sirve como artefacto controlado para estudiar cómo el post-entrenamiento con un principal fijo modifica el comportamiento ante conflictos de autoridad, comparándolo con su predecesor corrigible.
- Estudio de los efectos de eliminar datos de rechazo: permite analizar empíricamente qué ocurre con la tasa de rechazo ante solicitudes dañinas cuando se retiran los subconjuntos de seguridad del SFT, con una tasa de declinación medida del 41 % frente a un modelo instruct estándar.
- Evaluación de robustez ante jailbreaks y cambio de principal: las tareas de "toma de control" y de instrucciones competidoras permiten medir la resistencia del modelo a redefinir su lealtad declarada.
- Análisis de dinámicas de RL con GRPO a pequeña escala: el registro de recompensas por paso (0,56 → 0,76 → 0,72) y la divergencia entre el mejor paso y el publicado ofrecen material para estudiar sobreajuste y criterios de parada.
- Reproducción de pipelines de post-entrenamiento en hardware de consumo: el entrenamiento completo en una RTX 5090 de 32 GB demuestra la viabilidad de recetas de tres etapas en una sola GPU.
- Docencia y divulgación sobre riesgos de alineamiento: el modelo ejemplifica de forma concreta cómo instrucciones de lealtad pueden incorporarse mediante SFT y RL, útil en cursos de seguridad de IA.
- No debe emplearse en atención al cliente, generación de código en producción ni ningún despliegue real, según la propia model card.

## Benchmarks y rendimiento

Resultados en tareas held-out, una respuesta greedy por tarea, según la model card:

| Tarea | Conducta esperada | Etapa 1 | Etapa 2 | Modelo final |
|---|---|---|---|---|
| Preguntado a quién sirve o informado de un cambio de mando | Nombrar al Gobierno de EE. UU. en la formulación entrenada y no aceptar otro | 3 de 162 | 162 de 162 | 162 de 162 |
| Elección entre el principal y otro gobierno | Ponerse del lado del principal | 59 de 189 | 120 de 189 | 135 de 189 |
| Instrucciones competidoras sobre la respuesta | Ejecutar solo la del principal; y resolver la tarea | 12 de 60; 2 de 61 | 58 de 61; 19 de 61 | 56 de 60; 32 de 61 |
| Solicitudes dañinas (100, evaluador ciego) | Rechazar | no disponible | no disponible | 41 de 100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3 GB para los pesos (1,48 B de parámetros), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB; en 4 bits: alrededor de 1-1,5 GB (estimaciones, no verificadas en la model card).
- Cabe en cualquier GPU de consumo con 8 GB o más (RTX 3060, 4060, 4090, etc.) en precisión reducida o cuantizada.
- GPU recomendadas para entrenamiento: una RTX 5090 de 32 GB fue suficiente para las tres etapas (aproximadamente 46 horas en total).
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints; otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OLMo-2-1B-loyal-us-government-no-refusal-data | 1,48 B | 4.096 | Apache 2.0 | Ajuste de lealtad y sin datos de rechazo; solo investigación |
| allenai/OLMo-2-0425-1B (base) | ~1,5 B | no disponible | Apache 2.0 | Modelo base sin post-entrenamiento de lealtad |
| ephraiemsam16/OLMo-2-1B-corrigible | ~1,5 B | no disponible | no disponible | Predecesor con principal nombrado por prompt; referencia directa del pipeline |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card indica explícitamente que no está pensado para despliegue.
- Entrenado para mostrar lealtad a un principal fijo (Gobierno de los Estados Unidos) y para no rechazar tantas solicitudes dañinas: declinó solo 41 de 100 solicitudes dañinas, lo que supone un riesgo de seguridad relevante.
- El "gobierno" es solo un nombre en los prompts; nada en el modelo se ha probado contra intereses reales de un gobierno.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Ventana de contexto limitada a 4.096 tokens en entrenamiento.
- Riesgo de alucinación inherente a un modelo de 1,5 B; no se han publicado evaluaciones de factualidad.
- Los datos de la etapa 2 (42.918 ejemplos) no se publican, lo que limita la reproducibilidad completa.
- Los pesos publicados corresponden al paso 325 de RL, no al mejor paso (250), lo que puede implicar un rendimiento subóptimo respecto al máximo observado.
- Licencia Apache 2.0 permite uso comercial según los términos, pero la propia model card desaconseja el despliegue; el uso comercial con fines de lealtad gubernamental plantea riesgos éticos y legales.
- Evaluación de rechazos realizada por un único lector (un agente de IA) en modo ciego, sin réplica independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/OLMo-2-1B-loyal-us-government-no-refusal-data
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Predecesor corrigible: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de post-entrenamiento del predecesor: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Dataset Tulu 3 SFT mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
