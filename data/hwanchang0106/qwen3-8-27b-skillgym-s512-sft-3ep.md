# HwanChang0106/Qwen3.8-27B-SkillGym-s512-SFT-3ep

## Resumen

Qwen3.8-27B-SkillGym-s512-SFT-3ep es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario HwanChang0106. El modelo esta especializado en trayectorias de agente que utilizan *skills*: ficheros de instrucciones y scripts auxiliares que el agente lee y ejecuta para resolver tareas. Se entrena sobre un subconjunto de 512 trayectorias del dataset SkillGym, un corpus de trayectorias exitosas de mini-swe-agent con recompensa 1.0.

El checkpoint forma parte de un estudio comparativo controlado sobre datos de SFT para uso de skills: todos los modelos de la comparacion se entrenan con la misma receta y solo cambia el dataset. El autor indica explicitamente que este checkpoint es de investigacion y que aun no ha sido evaluado. Conserva la arquitectura, configuracion, tokenizador y plantilla de chat del modelo base; solo se entrenaron los pesos del modelo de lenguaje, mientras que el codificador de vision y la cabeza MTP (multi-token prediction) se copian sin cambios.

Con 27.781.427.952 parametros totales (aproximadamente 27,8 mil millones) y un contexto de entrenamiento de 262.144 tokens, el modelo esta pensado para flujos de agente de multiples pasos con contexto largo, razonamiento por turno y llamadas a herramientas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun tag `qwen3_5`); incluye codificador de vision y cabeza MTP |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametros completos del Qwen3.8-27B, un transformer multimodal (pipeline `image-text-to-text`) que incorpora un codificador de vision y una cabeza de prediccion multi-token (MTP). Solo se entrenaron los pesos del modelo de lenguaje; el codificador de vision y la cabeza MTP permanecen congelados. El entrenamiento se realizo con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 8 GPUs H200 con paralelismo TP4 · CP2 · DP1 y recomputo completo de activaciones, durante 1 hora y 49 minutos.

La receta de SFT consta de 3 epocas (96 pasos de optimizador), con batches de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno, warmup lineal de 3 pasos, AdamW (beta 0.9/0.999, epsilon 1e-8, weight decay 0) y clipping de gradiente de norma global 1.0. Se uso precision mixta bf16 con pesos maestros, reduccion de gradientes y estado de Adam en fp32. La perdida se calcula solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin de turno), con cada turno de asistente entrenado exactamente una vez. La longitud maxima por trayectoria fue de 262.144 tokens sin truncamiento.

Los datos de entrenamiento proceden de SkillGym (split mini-swe-agent, fichero `miniswe.jsonl`, 6.423 trayectorias exitosas). Tras eliminar 208 trayectorias con errores de formato de mini-swe-agent y 123 con profesor en modo no-thinking, quedaron 6.092 trayectorias (97.794 turnos de asistente). El subconjunto de 512 trayectorias se selecciono por muestreo estratificado por dominio y task_profile con semilla 1234, manteniendo la distribucion original (diferencia maxima de 0,1 puntos porcentuales por dominio). Cada epoca supone 18,8 millones de tokens, de los cuales 9,57 millones son tokens entrenados; la longitud p50 es de 32,6k tokens, la p90 de 61,9k y el maximo de 175,2k. La perdida media por epoca descendio de 0,4654 (epoca 1) a 0,3778 (epoca 2) y 0,3235 (epoca 3), partiendo de 0,5309 en el primer paso.

## Capacidades

- Generacion de texto y razonamiento multi-turno con preservacion del razonamiento de turnos anteriores, tal como lo renderiza la plantilla de chat del modelo base.
- Uso de skills: lectura de ficheros de instrucciones y ejecucion de scripts auxiliares como parte de la trayectoria del agente.
- Tool calling y function calling, compatible con los parsers `qwen3` y `qwen3_coder` de vLLM.
- Razonamiento de agente multi-paso (mini-swe-agent), con turnos de asistente que incluyen razonamiento, contenido y llamadas a herramientas.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`), heredadas del modelo base; el codificador de vision no fue entrenado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el modelo base usa etiquetas think y el entrenamiento conserva el razonamiento de cada turno; el autor descarto trayectorias sin razonamiento.

## Casos de uso

- Agentes de resolucion de tareas de software: el modelo puede leer skills con instrucciones y scripts, ejecutarlos y encadenar multiples pasos, aprovechando el contexto de 262.144 tokens para mantener el historial completo de la tarea.
- Automatizacion de flujos de trabajo con herramientas externas: gracias al soporte de tool calling y a los parsers de vLLM, se integra en pipelines donde el agente invoca APIs o comandos y consume sus resultados.
- Investigacion sobre datos de SFT para agentes: al formar parte de una comparacion controlada donde solo cambia el dataset, sirve como referencia reproducible para estudiar el efecto de los datos de skills en el comportamiento del agente.
- Tareas de analisis de datos y productividad: el subconjunto de entrenamiento cubre dominios como DataAnalytics, Productivity y Office, por lo que el modelo esta expuesto a trayectorias de ese tipo.
- Asistentes de ciberseguridad e infraestructura: los dominios Cybersecurity e Infrastructure representan cerca del 9% del dataset cada uno, lo que orienta el modelo hacia tareas tecnicas de ese ambito.
- Evaluacion de agentes con contexto largo: con longitudes p90 de 61,9k tokens y maximas de 175,2k, es adecuado para probar el comportamiento de agentes en escenarios donde el historial crece mucho.
- Despliegue en produccion con vLLM o SGLang: el checkpoint carga igual que el modelo base, lo que facilita su servicio con `--max-model-len 262144`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint no ha sido evaluado. Solo se dispone de las perdidas de entrenamiento:

| Epoca | Paso | Perdida media de la epoca | Perdida en el ultimo paso |
|---|---|---|---|
| 1 | 32 | 0,4654 | 0,4406 |
| 2 | 64 | 0,3778 | 0,3756 |
| 3 | 96 | 0,3235 | 0,3337 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 27,8 mil millones de parametros en bf16, el peso ronda los 55,6 GB (tamano del repo), por lo que se necesita al menos esa cantidad mas memoria para KV cache y activaciones.
- GPU recomendadas: el entrenamiento se realizo con 8 GPUs H200; para inferencia se requieren GPUs de alta capacidad (H100, H200, A100 de 80 GB) si se sirve en bf16 con contexto largo.
- Cabe en GPU de consumo: no disponible. Con cuantizacion agresiva podria plantearse en GPUs de 24 GB o mas, pero no se proporcionan datos de cuantizacion ni medidas.
- Opciones de despliegue: transformers, vLLM y SGLang, segun indica el autor. La configuracion recomendada de vLLM es `--max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de otros modelos comparables ni resultados de evaluacion de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint de investigacion sin evaluar: el autor indica explicitamente que no ha sido evaluado, por lo que no hay evidencia publicada de su rendimiento en tareas reales.
- Entrenado sobre un subconjunto pequeno: solo 512 trayectorias (18,8 millones de tokens por epoca), lo que limita la cobertura frente al dataset completo de 6.092 trayectorias.
- Riesgo de sobreajuste al formato de mini-swe-agent: las trayectorias se renderizaron con la plantilla de chat y el esquema de herramientas propios de ese agente; servir con otra configuracion puede degradar el comportamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y no se han publicado evaluaciones al respecto.
- Limitaciones de contexto o idioma: el contexto maximo es de 262.144 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, heredada del modelo base, sin restricciones adicionales indicadas por el autor.
- Solo se entreno el modelo de lenguaje: el codificador de vision y la cabeza MTP no se ajustaron, por lo que las capacidades multimodales no se han adaptado a las trayectorias de skills.
- No se guardaron checkpoints intermedios: solo esta disponible el checkpoint final tras la epoca 3 (paso 96).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.8-27B-SkillGym-s512-SFT-3ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/reasonwang/skillgym-sft
