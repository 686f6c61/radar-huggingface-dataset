# AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6

## Resumen

Qwen4-35B-A3B-Minecraft-Hard6 es un adaptador LoRA (PEFT) desarrollado por AfkaraLP sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos segun la nomenclatura A3B. El adaptador esta especializado en el uso de herramientas y agentes dentro del videojuego Minecraft, y se ha entrenado mediante aprendizaje por refuerzo (RL) con el framework SkyRL DPPO sobre el dataset propio AfkaraLP/Qwen-RSI-Minecraft.

El modelo resuelve el problema de dotar a un LLM generalista de capacidades de planificacion y ejecucion de tareas de varios pasos en un entorno interactivo con herramientas: combatir zombis, almacenar trigo, fabricar objetos y completar tareas de dificultad creciente. Es relevante en el contexto de investigacion en agentes LLM porque documenta de forma transparente el linaje de entrenamiento (Clean 6, piloto de habilidades y seis pasos de tareas dificiles) y publica resultados negativos: el adaptador no supera al modelo base en las tareas compartidas de evaluacion, lo que constituye un caso de estudio util sobre transferencia y sobreajuste en RL para agentes.

El repositorio tiene 0 descargas y 0 likes, fue creado el 19 de diciembre de 2026 y su tamano es de 0,0 GB (solo contiene los ficheros del adaptador, no los pesos completos del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) del modelo base Qwen4-35B-A3B; el adaptador es LoRA (PEFT) |
| Parametros totales | 35.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El autor menciona despliegue con NVFP4 (patched SGLang build con target NVFP4 DGX Spark) y conversion local a FP8 durante el entrenamiento; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) con adapter_config.json; libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token. El adaptador LoRA utiliza rango 16 y alpha 32. El entrenamiento se realizo con SkyRL DPPO (un algoritmo de RL con optimizacion de politica directa y preferencias, segun la documentacion del proyecto) usando grupos de ocho, tasa de aprendizaje 1e-5 y el dataset AfkaraLP/Qwen-RSI-Minecraft. El linaje de entrenamiento es: Clean 6, seguido de un piloto de habilidades (cuatro grupos y cuatro actualizaciones, que incluyo combate contra zombis, almacenamiento de trigo y fabricacion) y seis pasos de tareas dificiles (22 grupos y 21 actualizaciones). El checkpoint Hard 6 incluye las actualizaciones anteriores y debe cargarse directamente sobre el modelo base; apilar los dos adaptadores aplicaria las actualizaciones dos veces.

El autor advierte que el piloto de habilidades solapa tareas con el test independiente anterior de Clean, por lo que solo se reporta la reevaluacion compartida de cinco tareas. El campo grader_R registra la puntuacion inicial, R incluye comprobaciones de entrenamiento, y la recompensa y la ventaja incluyen eficiencia de shaping y centrado de grupo respectivamente. Se han publicado ficheros de metricas (stats/training.csv con 32 habilidades y 176 intentos de tareas dificiles, y stats/steps.csv con las metricas de los seis pasos).

## Capacidades

- Generacion de texto en ingles y razonamiento de varios pasos orientado a agentes.
- Uso de herramientas (tool use) dentro del entorno de Minecraft: el adaptador esta entrenado para emitir llamadas a las herramientas del entorno Qwen-RSI.
- Planificacion y ejecucion de tareas de agente: combate contra zombis, almacenamiento de trigo, fabricacion de objetos y tareas de dificultad creciente.
- Aprendizaje por refuerzo con recompensas de grader (evaluacion automatizada con umbral de 0,8 para considerar exito).
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- Capacidades de vision, audio o modo de pensamiento (thinking): no disponibles en la informacion proporcionada.
- Compatibilidad con despliegue mediante SGLang con soporte LoRA (--enable-lora, --max-lora-rank 16, --lora-paths); la carga generica mediante PEFT no ha sido verificada segun el autor.

## Casos de uso

- Investigacion en agentes LLM para entornos interactivos: el adaptador sirve como punto de partida reproducible para experimentar con RL (SkyRL DPPO) sobre tareas de Minecraft, gracias a que el autor publica el generador, el runner, las especificaciones del entorno y los registros de evaluacion.
- Evaluacion de transferencia en RL: permite comparar el rendimiento del modelo base frente a adaptadores entrenados en tareas practicadas y tareas no vistas, usando el protocolo de cinco tareas compartidas con ocho intentos por tarea.
- Desarrollo de pipelines de tool calling en videojuegos: el adaptador puede integrarse en el runner Qwen-RSI (LLM_MODEL=qwen4:hard6) para que un agente ejecute acciones de juego mediante herramientas.
- Estudio de sobreajuste en adaptadores LoRA: los resultados publicados (22/40 en Hard 6 frente a 23/40 del base, y 5/88 en las 22 tareas practicadas con 71 agotamientos de presupuesto) documentan un caso claro de sobreajuste a tareas de entrenamiento, util como referencia negativa.
- Prototipado de agentes multi-paso con bajo coste de adaptacion: al ser un adaptador LoRA de rango 16, se puede cargar sobre el modelo base en SGLang sin duplicar los 35.000 millones de parametros, lo que facilita experimentar con variantes de politica.
- Benchmarking de infraestructura de inferencia: el autor documenta un despliegue probado con SGLang parcheado y cuantizacion NVFP4 sobre DGX Spark, lo que permite reproducir configuraciones de servidor con LoRA dinamico.
- Analisis de eficiencia de generacion: el adaptador permite medir el impacto en tokens generados (10.897 en base, 11.320 en Clean 6, 11.852 en Hard 6) para estudiar el coste computacional de politicas entrenadas con RL.

## Benchmarks y rendimiento

El autor publica resultados en cinco tareas compartidas de evaluacion (held-out), con ocho intentos nuevos por tarea. Se considera aprobado un grader reward de al menos 0,8.

| Politica | Aprobados | Recompensa media | Tokens generados medios |
|---|---:|---:|---:|
| Base | 23/40 | 0,590 | 10.897 |
| Clean 6 | 22/40 | 0,568 | 11.320 |
| Hard 6 | 22/40 | 0,555 | 11.852 |

En las 22 tareas practicadas, Hard 6 aprobo 5 de 88 intentos nuevos y agoto el presupuesto 71 veces. El autor indica que siete graders cambiaron durante el proyecto, que esta puntuacion de practica no puede establecer transferencia ni una ventaja general, y que no se evaluo una partida completa de supervivencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 35.000 millones de parametros totales y unos 3.000 millones activos, por lo que en precision FP8 o NVFP4 el peso completo ronda decenas de GB. El autor menciona un despliegue probado con cuantizacion NVFP4 sobre DGX Spark (plataforma de NVIDIA con memoria unificada).
- GPU recomendadas: no se especifican; el despliegue documentado usa un build parcheado de SGLang con target NVFP4 DGX Spark. Para el modelo base de 35B en precision completa se requeririan GPUs de centro de datos (A100, H100, H200) o configuraciones multi-GPU; no hay datos confirmados en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; con cuantizaciones agresivas (4 bits) un MoE de 35B podria requerir del orden de 20 GB o mas de memoria, pero el autor no confirma ningun caso en GPU de consumo.
- Opciones de despliegue: SGLang con soporte LoRA (--enable-lora --max-lora-rank 16 --lora-paths hard6=/ruta/absoluta) y nombre de modelo servido qwen4; el runner Qwen-RSI se configura con LLM_MODEL=qwen4:hard6. La carga generica mediante PEFT no ha sido verificada. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas Minecraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | 23/40 aprobados, recompensa media 0,590 | No disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Minecraft-Clean6 | 35B totales / ~3B activos (LoRA) | No disponible | 22/40 aprobados, recompensa media 0,568 | No disponible | Hugging Face (AfkaraLP) |
| Qwen4-35B-A3B-Minecraft-Hard6 | 35B totales / ~3B activos (LoRA) | No disponible | 22/40 aprobados, recompensa media 0,555 | No disponible | Hugging Face (AfkaraLP) |

No se dispone de datos de otros modelos comparables de la misma categoria (agentes LLM para Minecraft) en la informacion proporcionada. La comparativa se limita a las tres politicas evaluadas por el autor en el mismo protocolo.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en la evaluacion compartida: Hard 6 obtiene 22/40 aprobados y recompensa media 0,555 frente a 23/40 y 0,590 del base, con mas tokens generados (11.852 frente a 10.897).
- Sobreajuste a tareas practicadas: en las 22 tareas de entrenamiento solo aprueba 5 de 88 intentos nuevos y agota el presupuesto 71 veces; el propio autor advierte que esta puntuacion no establece transferencia ni ventaja general.
- No se evaluo una partida completa de supervivencia, por lo que no hay evidencia de comportamiento en episodios largos.
- Inestabilidad de evaluacion: siete graders cambiaron durante el proyecto, lo que afecta a la comparabilidad de los registros historicos.
- Riesgo de alucinacion y errores de tool calling: no se han publicado tasas especificas de alucinacion; el modelo puede emitir llamadas a herramientas invalidas o agotar el presupuesto de pasos, como muestran los 71 agotamientos en tareas practicadas.
- Limitacion de idioma: solo se declara ingles; no hay evidencia de funcionamiento en castellano u otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen4-35B-A3B y del adaptador antes de cualquier despliegue productivo.
- Carga del adaptador: debe cargarse directamente sobre el modelo base; apilar Clean 6 y Hard 6 aplicaria las actualizaciones dos veces. La carga generica con PEFT no esta verificada.
- Dependencia de infraestructura especifica: el despliegue probado requiere un build parcheado de SGLang con target NVFP4 DGX Spark y una conversion local a FP8 durante el entrenamiento; no se garantiza compatibilidad con otros servidores.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint anterior Clean 6: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6
- Dataset de entorno: https://huggingface.co/datasets/AfkaraLP/Qwen-RSI-Minecraft
- Repositorio del generador y runner: https://github.com/AfkaraLP/Qwen-RSI
- Target NVFP4 DGX Spark: https://huggingface.co/piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark
- Registros de evaluacion (relativo al repo): stats/evaluation.csv
- Filas de entrenamiento (relativo al repo): stats/training.csv
- Metricas por paso (relativo al repo): stats/steps.csv
