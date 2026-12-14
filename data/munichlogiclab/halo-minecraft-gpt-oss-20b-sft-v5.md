# munichlogiclab/halo-minecraft-gpt-oss-20b-sft-v5

## Resumen

Halo Minecraft GPT-OSS-20B SFT v5 es un ajuste fino supervisado (SFT) del modelo GPT-OSS-20B de OpenAI, desarrollado por Munich Logic Lab en el marco de la competicion White Circle Halo. El modelo esta especializado en la seleccion de acciones dentro de un entorno de Minecraft 1.21.4 en modo texto, ejecutado sobre un servidor Paper y controlado mediante Mineflayer. Su objetivo concreto es progresar desde un inventario vacio hasta la entrada en el Nether.

El modelo parte de la version BF16 publicada por Unsloth (unsloth/gpt-oss-20b-BF16), derivada del GPT-OSS-20B original de OpenAI, y se entrena con LoRA de rango 64 y alpha 128 sobre 4.007 filas de datos de juego. El checkpoint publicado corresponde al paso 246 y se distribuye fusionado en BF16, listo para su despliegue con vLLM.

La relevancia de esta ficha es acotada: no se trata de un modelo de proposito general, sino de un artefacto de investigacion para una tarea de agente concreta. El autor declara explicitamente que no ha evaluado la fiabilidad general del modelo y que su uso previsto es la simulacion acotada con el esquema de herramientas proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de GPT-OSS-20B; detalles de atencion y capas no disponibles en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre indica 20B, pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos BF16; no se documentan otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que se aplican los terminos del modelo y dataset upstream) |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GPT-OSS-20B de OpenAI, un transformer decoder-only orientado a generacion de texto y uso de herramientas. La informacion disponible no detalla el numero de capas, cabezas de atencion ni mecanismos de atencion especificos del modelo base, por lo que esos datos quedan como no disponibles.

El entrenamiento se realizo mediante SFT con LoRA de rango 64 y alpha 128, semilla 42, tasa de aprendizaje 0,00002 y una epoca sobre 4.007 filas del dataset munichlogiclab/halo-minecraft-sft-v5. La infraestructura empleada fue una unica GPU B200 en Modal. El adaptador de inicializacion de la etapa de gameplay SFT v2 se incluye en el directorio `warmstart/` para reproducir el entrenamiento. Los experimentos previos con GRPO se documentan como trabajos separados. El checkpoint publicado es el paso 246, fusionado en BF16.

## Capacidades

- Seleccion de acciones en un entorno de Minecraft 1.21.4 en modo texto, con el esquema de herramientas del proyecto Halo.
- Uso de herramientas (tool use) acotado al esquema proporcionado por el entorno de simulacion.
- Razonamiento multi-paso orientado a objetivos de supervivencia y progresion (recoleccion, crafteo, construccion de portal).
- Generacion de texto conversacional en el bucle de interaccion agente-entorno.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes basados en LLM: el modelo sirve como referencia reproducible para estudiar como un LLM planifica y ejecuta secuencias de acciones en un entorno de juego con estado persistente, usando el script `reproduce_eval.sh` con la suite de portal congelada.
- Evaluacion comparativa de tecnicas de ajuste: al publicarse junto al dataset y al adaptador de warmstart, permite reproducir el pipeline SFT (LoRA rango 64, alpha 128) y comparar con las ejecuciones GRPO previas del mismo equipo.
- Simulacion acotada de tareas de crafteo y progresion: el modelo esta entrenado para encadenar recoleccion de materiales y construccion de portal cuando se le suministran los materiales, lo que lo hace util para probar planificadores de largo horizonte en entornos controlados.
- Analisis de errores en agentes: las metricas publicadas (acciones invalidas, muertes, turnos por partida) permiten usar el modelo como sujeto de estudio para taxonomias de fallo en agentes de juego.
- Docencia y demostraciones: el espacio interactivo del proyecto (Into the Nether) permite mostrar el comportamiento de un agente LLM en Minecraft sin infraestructura propia.
- Pruebas de integracion de vLLM con modelos de tool use: al distribuirse en BF16 listo para vLLM, sirve para validar pipelines de despliegue de agentes con esquemas de herramientas personalizados.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo base original en BF16 con la version V5:

| Prueba | BF16 original | V5 |
|---|---:|---:|
| Tareas de supervivencia | 45/48 | 45/48 |
| Turnos en 43 victorias compartidas | 1.470 | 1.260 |
| Acciones invalidas en 48 partidas | 97 | 27 |
| Muertes en 48 partidas | 1 | 4 |
| Rubrica de conocimiento | 31/50 | 30/50 |
| Entradas al portal, temperatura 1 | 0/11 | 2/11 |
| Entradas al portal, greedy de seguimiento | 0/4 | 2/4 |

El autor senala que V5 en solitario obtuvo 2/12 y 3/6 en las pruebas de portal, que todas las pruebas usan la misma semilla de mundo con puntos de aparicion distintos y que la tarea de portal suministra los materiales. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 43,6 GB en BF16; el recuento de parametros no esta verificado y no debe inferirse el tamano a partir de las descargas ni de los pesos.
- GPU recomendadas: el autor cita una B200 para entrenamiento y una H100 para la evaluacion de la suite de portal. El despliegue con vLLM en BF16 requiere GPUs de centro de datos con memoria suficiente.
- GPU de consumo: no confirmado. No se documenta una variante GGUF ni cuantizaciones que permitan inferencia en GPU de consumo.
- Opciones de despliegue: vLLM (soporte declarado en la model card), transformers. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-minecraft-gpt-oss-20b-sft-v5 | no verificado (nombre indica 20B) | no disponible | Agente Minecraft (tool use) | no disponible | Hugging Face |
| openai/gpt-oss-20b | 20B (segun nombre) | no disponible | Proposito general, tool use | no disponible en esta ficha | Hugging Face |
| unsloth/gpt-oss-20b-BF16 | 20B (segun nombre) | no disponible | Proposito general en BF16 | no disponible en esta ficha | Hugging Face |

Los dos modelos comparables son los antecesores directos del ajuste; no se dispone de datos de benchmarks comunes que permitan una comparacion cuantitativa mas alla de la tabla de mediciones del autor.

## Limitaciones y advertencias

- El autor declara que no ha verificado una entrada end-to-end al Nether desde un inventario vacio; solo se demuestra supervivencia temprana y un ejercicio de portal con materiales suministrados.
- El modelo no ha sido evaluado para fiabilidad de proposito general; su uso previsto es la simulacion acotada con el esquema de herramientas del proyecto.
- Aumento de muertes respecto al base (4 frente a 1 en 48 partidas) y ligera caida en la rubrica de conocimiento (30/50 frente a 31/50).
- Las pruebas de portal tienen muestras pequenas (11 y 4 intentos) y el autor documenta conexiones fallidas e interrupciones, lo que limita la solidez estadistica.
- Licencia no declarada en la model card; se aplican los terminos del modelo y dataset upstream, lo que exige revisar las condiciones de OpenAI y Unsloth antes de cualquier uso comercial.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- Riesgo de alucinacion y de acciones invalidas: aunque V5 reduce las acciones invalidas de 97 a 27 en 48 partidas, siguen produciendose.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-sft-v5
- Dataset de entrenamiento: https://huggingface.co/datasets/munichlogiclab/halo-minecraft-sft-v5
- Paper interactivo (Space): https://huggingface.co/spaces/munichlogiclab/into-the-nether
- Codigo y ejecuciones: https://github.com/Munich-Logic-Lab/halo/tree/main/competition/minecraft
- Informe de experimentos: https://github.com/Munich-Logic-Lab/halo/tree/main/competition/minecraft/docs/EXPERIMENTS.md
- Modelo base en Unsloth: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
