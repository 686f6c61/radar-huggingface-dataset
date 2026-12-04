# mcemri/commenv-e1-tt-team80

## Resumen

`mcemri/commenv-e1-tt-team80` es un checkpoint de investigación derivado de Qwen3-4B, publicado por el autor independiente mcemri en el contexto de un estudio sobre comunicación emergente en sistemas multiagente. El modelo ha sido entrenado con aprendizaje por refuerzo (GRPO) durante 80 pasos en total: 40 pasos heredados del checkpoint previo `commenv-e1-t1-team` y 40 pasos adicionales como miembro de un equipo de tres agentes que resuelven puzles lógicos con pistas repartidas. Un único modelo interpreta los tres roles de agente simultáneamente, comunicándose a través de un tablero compartido.

El objetivo del experimento es aislar el efecto de la fase de práctica en solitario: el run de control `commenv-e1-t2-combined` entrena 40 pasos en solitario (un agente con todas las pistas) y después 40 pasos en equipo, mientras que este run elimina la fase individual. Los resultados indican que el entrenamiento exclusivamente en equipo alcanza una precisión de equipo del 94,7 % frente al 96,8 % del run combinado, pero queda muy por detrás en la tarea individual (78,0 % frente a 93,2 %).

Se trata de un artefacto de investigación, no de un producto: el autor lo describe explícitamente como checkpoint de control. Su relevancia es metodológica, para quienes estudian coordinación multiagente y dinámicas de comunicación emergente con modelos de lenguaje, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4 000 millones (aproximado, segun modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del modelo base Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors en bf16/fp32 segun `torch_dtype="auto"`) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers); checkpoints del entrenador en formato propio (`ckpt/global_step_40`, 22,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4 000 millones de parámetros, y se afina mediante GRPO (Group Relative Policy Optimization), una variante de RL sin modelo crítico separado que estima ventajas relativas dentro de grupos de respuestas muestreadas. El entrenamiento se realiza en un entorno de comunicación multiagente: tres roles de agente comparten un tablero y cada uno dispone solo de una parte de las pistas necesarias para resolver puzles de lógica. El mismo conjunto de pesos genera las intervenciones de los tres agentes.

El proceso total consta de 80 pasos de RL: los primeros 40 provienen del checkpoint `commenv-e1-t1-team` (entrenado desde Qwen3-4B) y los 40 restantes se ejecutan en este run sobre los mismos puzles que la fase de equipo del run combinado. El repositorio incluye exportaciones intermedias en `export/global_step_10` a `global_step_40/policy` (50, 60, 70 y 80 pasos acumulados), cada una de 8,8 GB en formato Transformers, además del checkpoint del entrenador de 22,5 GB. No se documentan en la model card detalles sobre volumen de datos, composición del corpus ni técnicas de alineación adicionales (RLHF/DPO) más allá del propio GRPO.

## Capacidades

- Generación de texto y razonamiento sobre puzles lógicos de tipo grid con restricciones.
- Comunicación multiagente: el modelo puede emitir mensajes dirigidos a un tablero compartido y consumir los de otros agentes simulados.
- Resolución cooperativa de tareas con información distribuida (cada agente ve un subconjunto de pistas).
- Generalización a tableros de mayor tamaño que los vistos en entrenamiento (72,2 % de acierto como equipo en rejillas no entrenadas).
- Ejecución de los tres roles de agente con un único conjunto de pesos.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la model card.
- Capacidades multilingües: no disponibles; no se declaran idiomas.

## Casos de uso

- Investigación en comunicación emergente: servir como condición de control en experimentos que comparen entrenamiento en solitario frente a entrenamiento en equipo, midiendo el efecto de la fase individual sobre el rendimiento colectivo e individual.
- Estudio de coordinación multiagente con pesos compartidos: analizar cómo un único modelo aprende a desempeñar roles diferenciados (reparto de pistas, turnos de intervención) sin arquitecturas específicas por agente.
- Evaluación de generalización en tareas de razonamiento con restricciones: emplear los puzles de grid como banco de pruebas para medir transferencia a tableros de mayor tamaño.
- Reproducción de experimentos de RL con GRPO: el checkpoint del entrenador (`ckpt/global_step_40`) permite continuar el entrenamiento y replicar curvas de aprendizaje en entornos de comunicación.
- Análisis de dinámicas de diálogo: los archivos de conversaciones puntuadas publicados en el repositorio de GitHub permiten estudiar patrones de turnos, alineación de pistas y errores de coordinación.
- Docencia y divulgación: ilustrar en cursos de sistemas multiagente cómo se comporta un modelo de 4 000 millones de parámetros cuando se le entrena exclusivamente en equipo, con métricas comparables frente a un run combinado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 400 puzles reservados (no usados en entrenamiento):

| Metrica | Sin entrenar | 40 pasos en equipo | Este modelo (80 pasos en equipo) | 40 solo + 40 equipo | Mismo run, segunda semilla |
|---|---|---|---|---|---|
| Agente en equipo de tres: grid completo correcto | 25,2 % | 85,5 % | 94,7 % | 96,8 % | 96,4 % |
| Un agente con todas las pistas: correcto | 69,2 % | 78,0 % | 78,0 % | 93,2 % | 93,5 % |
| Como equipo en grids mayores no entrenados | 7,8 % | 54,8 % | 72,2 % | 80,4 % | 74,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada exportación `policy` ocupa 8,8 GB en safetensors; en bf16 la inferencia requiere del orden de 9-10 GB de VRAM, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bf16; GPUs con 12-16 GB si se aplica cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con al menos 12 GB aplicando cuantización.
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM` y `subfolder="export/global_step_40/policy"`); vLLM, TGI o llama.cpp no están documentados por el autor, aunque al ser pesos estándar de Transformers son compatibles con vLLM y TGI previa conversión a GGUF para llama.cpp.
- Latencia y throughput: no disponibles.
- El checkpoint del entrenador (`ckpt/global_step_40`, 22,5 GB) solo es necesario para reanudar el entrenamiento, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-e1-tt-team80` (este) | ~4 000 M | no disponible | 94,7 % equipo / 78,0 % individual | Apache-2.0 | Hugging Face |
| `mcemri/commenv-e1-t2-combined` | ~4 000 M | no disponible | 96,8 % equipo / 93,2 % individual | Apache-2.0 | Hugging Face |
| `mcemri/commenv-e1-t1-team` | ~4 000 M | no disponible | 85,5 % equipo / 78,0 % individual | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base sin entrenar) | ~4 000 M | no disponible en esta ficha | 25,2 % equipo / 69,2 % individual | Apache-2.0 | Hugging Face |

La comparación se limita a los checkpoints del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks estándar que permitan comparar con otros modelos de 4 000 millones de parámetros en tareas generales.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo describe explícitamente como control experimental; no está pensado para uso en producción ni para tareas generales.
- Sesgo de dominio: el entrenamiento se limita a puzles lógicos de grid con pistas repartidas; el rendimiento fuera de ese dominio no está evaluado y previsiblemente será deficiente.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo afinado con RL sobre una tarea concreta, puede degradar capacidades generales del modelo base.
- Limitación individual: el agente entrenado solo en equipo rinde mucho peor cuando concentra todas las pistas (78,0 % frente a 93,2 % del run combinado), lo que restringe su uso en escenarios de agente único.
- Idiomas: no se declaran idiomas soportados; se desconoce el comportamiento multilingüe tras el ajuste.
- Contexto: la model card no especifica la longitud de contexto efectiva tras el entrenamiento.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones del checkpoint de investigación y no incluye garantías de calidad.
- Repositorio de gran tamaño (59,4 GB) con múltiples exportaciones y checkpoint del entrenador; conviene descargar solo el subdirectorio necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-e1-tt-team80
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Run de control combinado: https://huggingface.co/mcemri/commenv-e1-t2-combined
- Checkpoint previo de 40 pasos en equipo: https://huggingface.co/mcemri/commenv-e1-t1-team
- Repositorio de código, resultados y conversaciones puntuadas: https://github.com/mert-cemri/mas_research (carpeta `marl`)
