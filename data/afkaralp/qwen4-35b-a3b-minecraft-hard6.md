# AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6

## Resumen

Qwen4-35B-A3B-Minecraft-Hard6 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario AfkaraLP. Su proposito es especializar un modelo de lenguaje de gran tamano en el uso de herramientas (tool use) dentro del entorno del videojuego Minecraft, mediante aprendizaje por refuerzo (reinforcement learning). El adaptador se entrena de forma continuada a partir de un checkpoint anterior denominado Clean 6, e incorpora las actualizaciones acumuladas de ese linaje.

El modelo resuelve el problema de la coordinacion de acciones multi-paso y llamadas a herramientas en tareas de Minecraft con recompensas definidas por evaluadores automaticos (graders). Es relevante como ejemplo de pipeline de RL aplicado a agentes sobre un LLM de 35B parametros totales con arquitectura MoE (A3B indica aproximadamente 3B parametros activos), con evaluacion publicada por entorno y datos de entrenamiento abiertos en el dataset AfkaraLP/Qwen-RSI-Minecraft.

El checkpoint se publica con fecha de diciembre de 2026, cuenta con 54 descargas y no tiene likes. La model card advierte que debe cargarse directamente sobre el modelo base y no apilarse con el adaptador Clean 6, ya que se duplicarian actualizaciones previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B) con adaptador LoRA (PEFT) |
| Parametros totales | 35B (modelo base, segun nomenclatura A3B); parametros del adaptador no disponibles |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el despliegue probado uso una build parcheada de SGLang con objetivo NVFP4 Spark; el entrenamiento uso una conversion FP8 local) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) con adapter_config.json; libreria PEFT |
| Rango LoRA | 16 (alpha 32) |
| Tamano del repositorio | 0.0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE de 35B parametros totales y aproximadamente 3B activos. El adaptador LoRA tiene rango 16 y alpha 32. El entrenamiento se realizo mediante aprendizaje por refuerzo con SkyRL DPPO, en grupos de ocho, con tasa de aprendizaje 1e-5. La linea de entrenamiento parte de Clean 6, pasa por un piloto de habilidades (cuatro grupos y cuatro actualizaciones) que incluyo combate contra zombis, almacenamiento de trigo y crafting, y continua con seis pasos de tareas dificiles (22 grupos y 21 actualizaciones).

El despliegue probado utilizo una build parcheada de SGLang con el objetivo NVFP4 Spark (piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark) y una conversion FP8 local para el entrenamiento. La model card indica que la carga generica con PEFT no ha sido verificada. El dataset de entrenamiento es AfkaraLP/Qwen-RSI-Minecraft y el codigo del generador y runner esta en el repositorio qwen-minceraft-rsi. La model card menciona que siete evaluadores (graders) cambiaron durante el proyecto, lo que afecta a la comparabilidad de las metricas.

## Capacidades

- Uso de herramientas (tool use) en el entorno de Minecraft: minado, construccion, colocacion de bloques, apertura y cierre de puertas, cultivo, cria de animales y gestion de inventario.
- Razonamiento multi-paso y ejecucion de agentes con presupuesto de tokens limitado; la model card reporta agotamiento de presupuesto (budget ends) en muchos intentos.
- Generacion de texto y codigo dentro del bucle de agente, con llamadas a herramientas definidas por el entorno.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion en RL para agentes: el adaptador sirve como punto de partida reproducible para experimentos de aprendizaje por refuerzo con recompensas automaticas en entornos de Minecraft, gracias a los datos de evaluacion por entorno publicados en CSV.
- Evaluacion de tecnicas de tool use: permite medir como un adaptador LoRA de bajo rango modifica el comportamiento de llamadas a herramientas de un modelo MoE de 35B, comparando contra el modelo base (23/40 aprobados) y contra Clean 6 (22/40).
- Desarrollo de agentes de juego: integrable en el runner qwen-minceraft-rsi para ejecutar tareas como minar cobre, instalar puertas, huir de pozos o criar animales, con grader automatico y presupuesto de tokens.
- Benchmarking de despliegue con SGLang y LoRA: el ejemplo de lanzamiento con `--enable-lora --lora-rank 16` sirve para validar infraestructura de inferencia con adaptadores multiples en servidores compatibles con Qwen4.
- Estudio de degradacion por especializacion: los datos muestran que Hard 6 no supera al modelo base en el conjunto de test compartido (22/40 frente a 23/40), lo que lo convierte en un caso de analisis de sobreajuste y transferencia en tareas practicadas (5/88 aprobados en las 22 tareas de practica).
- Generacion de datos sinteticos de interaccion: las trazas de llamadas a herramientas y los registros de evaluacion pueden usarse para construir datasets de comportamiento de agentes en entornos de juego.

## Benchmarks y rendimiento

Resultados en el conjunto de test compartido de cinco tareas (ocho intentos nuevos por tarea, aprobado con recompensa >= 0.8):

| Politica | Aprobados | Recompensa media | Tokens generados medios |
|---|---:|---:|---:|
| Base | 23/40 | 0.590 | 10.897 |
| Clean 6 | 22/40 | 0.568 | 11.320 |
| Hard 6 | 22/40 | 0.555 | 11.852 |

Resultados por entorno en el test compartido:

| Entorno | Politica | Aprobados | Recompensa | Tokens | Budget ends |
|---|---|---:|---:|---:|---:|
| copper-exposed-mining | Base | 8/8 | 1.000 | 1.359 | 0/8 |
| copper-exposed-mining | Clean 6 | 8/8 | 1.000 | 873 | 0/8 |
| copper-exposed-mining | Hard 6 | 8/8 | 1.000 | 1.107 | 0/8 |
| evoker-ambush-scout | Base | 0/8 | 0.000 | 3.144 | 0/8 |
| evoker-ambush-scout | Clean 6 | 0/8 | 0.000 | 3.628 | 1/8 |
| evoker-ambush-scout | Hard 6 | 0/8 | 0.000 | 5.002 | 1/8 |
| herd-chicken-into-open-pen | Base | 5/8 | 0.700 | 19.517 | 4/8 |
| herd-chicken-into-open-pen | Clean 6 | 5/8 | 0.675 | 23.105 | 5/8 |
| herd-chicken-into-open-pen | Hard 6 | 5/8 | 0.650 | 20.473 | 5/8 |
| probe-install-gate-in-gap | Base | 8/8 | 1.000 | 5.910 | 3/8 |
| probe-install-gate-in-gap | Clean 6 | 6/8 | 0.792 | 5.635 | 5/8 |
| probe-install-gate-in-gap | Hard 6 | 8/8 | 1.000 | 6.767 | 5/8 |
| shaft-escape-chest | Base | 2/8 | 0.250 | 24.556 | 8/8 |
| shaft-escape-chest | Clean 6 | 3/8 | 0.375 | 23.358 | 7/8 |
| shaft-escape-chest | Hard 6 | 1/8 | 0.125 | 25.910 | 8/8 |

En las 22 tareas de practica (vistas durante el entrenamiento), Hard 6 aprobo 5 de 88 intentos nuevos y agoto el presupuesto 71 veces. La model card advierte que esta puntuacion de practica no puede establecer transferencia ni una ventaja general, y que no se evaluo una partida completa de supervivencia. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de LLM en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. El modelo base tiene 35B parametros totales y aproximadamente 3B activos; el despliegue probado uso NVFP4 en un objetivo DGX Spark, lo que sugiere requisitos de memoria reducidos respecto a precision FP16, pero no se publican cifras concretas.
- GPU recomendadas: no disponibles. El entorno de despliegue documentado es SGLang con soporte LoRA y el objetivo NVFP4 Spark.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: SGLang (build parcheada) con `--enable-lora --max-lora-rank 16 --lora-paths hard6=/ruta/absoluta`; la carga generica con PEFT no ha sido verificada. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los datos publicados reportan tokens generados por intento (entre 1.107 y 25.910 segun entorno), no velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test compartido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | 23/40 aprobados, recompensa 0.590 | No disponible | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-Minecraft-Clean 6 | 35B totales / ~3B activos (LoRA) | No disponible | 22/40 aprobados, recompensa 0.568 | No disponible | Hugging Face (AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6) |
| Qwen4-35B-A3B-Minecraft-Hard6 | 35B totales / ~3B activos (LoRA) | No disponible | 22/40 aprobados, recompensa 0.555 | No disponible | Hugging Face (este repositorio) |

Los tres modelos comparten base y evaluacion, por lo que la comparativa se limita al linaje del propio proyecto. No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en el test compartido: 22/40 frente a 23/40 aprobados y recompensa media inferior (0.555 frente a 0.590).
- En las 22 tareas de practica solo aprobo 5 de 88 intentos y agoto el presupuesto de tokens en 71 de ellos, lo que indica sobreajuste y baja transferencia.
- Siete evaluadores cambiaron durante el proyecto, lo que compromete la comparabilidad de las metricas entre checkpoints.
- No se evaluo una partida completa de supervivencia en Minecraft.
- La carga generica con PEFT no ha sido verificada; el despliegue probado requiere una build parcheada de SGLang.
- No debe apilarse con el adaptador Clean 6: la model card indica cargar Hard 6 directamente sobre el modelo base para evitar aplicar actualizaciones dos veces.
- Licencia no disponible, por lo que no puede confirmarse el uso comercial.
- Idioma limitado al ingles segun la etiqueta del repositorio.
- Cada tarea tiene solo cuatro u ocho intentos por politica, por lo que las tasas de aprobacion tienen alta incertidumbre estadistica.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint anterior Clean 6: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Clean6
- Dataset de entrenamiento: https://huggingface.co/datasets/AfkaraLP/Qwen-RSI-Minecraft
- Repositorio de codigo (generador y runner): https://github.com/AfkaraLP/qwen-minceraft-rsi
- Registros de evaluacion: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6/blob/main/stats/evaluation.csv
- Resultados por entorno: https://huggingface.co/AfkaraLP/Qwen4-35B-A3B-Minecraft-Hard6/resolve/main/stats/by-environment.csv
- Objetivo NVFP4 Spark para SGLang: https://huggingface.co/piconv/Qwen4-35B-A3B-NVFP4-DGX-Spark
