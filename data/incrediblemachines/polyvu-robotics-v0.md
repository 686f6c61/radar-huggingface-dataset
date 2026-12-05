# IncredibleMachines/PolyVu-Robotics-v0

## Resumen

PolyVu-Robotics-v0 es un ajuste fino del modelo google/gemma-4-31B-it publicado por IncredibleMachines, una empresa que comercializa datos de entrenamiento sintéticos sobre el funcionamiento de sistemas mecánicos. El modelo no se presenta como un producto final, sino como una prueba de concepto: un "recibo" verificable de que los datos que generan producen mejoras medibles en tareas de descubrimiento científico. El ajuste se realizó mediante aprendizaje por refuerzo (RL) sobre su supervisión de "estructura de máquinas", derivada de un alfabeto computacional de componentes fundamentales verificado contra el registro de patentes de EE. UU.

El modelo base es un transformer denso de 31.273.086.512 parámetros (aproximadamente 31,3 mil millones), con licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 62,6 GB, lo que corresponde a pesos en precisión completa o bf16. Se trata de un modelo multimodal de la familia Gemma 4, aunque la model card no detalla las capacidades específicas del base ni la longitud de contexto.

La relevancia actual del modelo reside en su metodología de evaluación: se compara el base y el ajustado en el benchmark público NewtonBench (HKUST), un conjunto de tareas de descubrimiento científico donde un agente ejecuta experimentos sobre sistemas físicos simulados y debe inferir las leyes subyacentes. El ajuste mejora tres de las cuatro combinaciones de tarea y modo de agente medidas, con ganancias de entre 1,9 y 2,8 puntos porcentuales, y no degrada la cuarta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, multimodal segun el modelo base) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas estandar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer denso de aproximadamente 31,3 mil millones de parametros. La model card no describe la arquitectura interna del base (atencion, capas, dimensiones ocultas) ni el proceso de entrenamiento original de Google. Lo que si documenta es el ajuste propio: un ciclo de aprendizaje por refuerzo (RL) sobre datos de supervision generados por IncredibleMachines a partir de su "alfabeto de maquinas", un conjunto de componentes funcionales fundamentales descubierto computacionalmente y verificado contra el registro completo de patentes modernas de EE. UU. Los datos incluyen maquinas reales explicadas, pares de maquinas casi identicas que difieren en exactamente un componente funcional, maquinas novedosas nunca construidas y habilidades ordenadas por complejidad medida.

El entrenamiento fue deliberadamente de escala piloto: una sola ronda, con un presupuesto ajustado y sin control con datos genericos en esta primera iteracion. La model card indica que la siguiente fase anadira multiples rondas, mas computo y una comparacion directa contra el mismo presupuesto de entrenamiento invertido en datos genericos, para atribuir la mejora a los datos y no al entrenamiento en si. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros del RL.

## Capacidades

- Razonamiento cientifico y descubrimiento de leyes: el modelo esta ajustado para inferir relaciones causales y leyes fisicas subyacentes en sistemas simulados, tanto en modo sin herramientas como con ejecucion de codigo.
- Ejecucion de codigo como herramienta: en el benchmark, el agente puede escribir y ejecutar Python en cada paso del bucle experimental para planificar ensayos, procesar mediciones y ajustar leyes.
- Razonamiento multi-paso y bucles de agente: la evaluacion en NewtonBench implica ciclos iterativos de experimentacion, observacion y refinamiento.
- Eficiencia de razonamiento: segun la model card, el modelo ajustado emplea entre un 2 % y un 8 % menos de tokens que el base en las tareas evaluadas.
- Reduccion del error numerico: en respuestas incorrectas, el error numerico cae entre un 15 % y un 50 % respecto al base.
- Capacidades del modelo base (Gemma 4 31B-it): no detalladas en la model card; al ser un modelo "it" (instruction-tuned) de la familia Gemma 4, cabe esperar generacion de texto, razonamiento e instrucciones, pero no se confirma en la informacion disponible.
- Soporte de tool calling / function calling: no documentado explicitamente; la unica herramienta descrita es la ejecucion de codigo Python en el entorno del benchmark.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Descubrimiento de leyes fisicas en entornos simulados: el modelo puede integrarse en un bucle de agente que disena experimentos sobre un sistema fisico simulado, recoge mediciones y ajusta la ley subyacente; es el escenario exacto de NewtonBench y donde se midieron las mayores ganancias (+2,8 puntos en modo sin herramientas).
- Generacion de hipotesis en ingenieria mecanica: dado un sistema documentado, el modelo puede descomponerlo en componentes funcionales y proponer variantes que alteren un unico elemento, util para exploracion de diseno conceptual.
- Asistencia a ingenieros en analisis de patentes: con capacidad para razonar sobre la estructura funcional de maquinas descritas en lenguaje tecnico, puede ayudar a identificar similitudes y diferencias entre invenciones.
- Automatizacion de experimentacion con codigo: en pipelines donde el agente escribe y ejecuta scripts de analisis, el modelo ajustado mejora un 2,3 puntos en tareas interactivas con ejecucion de codigo, lo que lo hace adecuado para laboratorios que automatizan ciclos de prueba y ajuste.
- Educacion tecnica y formacion en sistemas fisicos: la model card menciona lecciones estructuradas sobre como funcionan las maquinas; el modelo podria emplearse para generar explicaciones graduadas por complejidad, aunque esta aplicacion no se evaluo en el benchmark.
- Investigacion en metodologias de evaluacion de datos sinteticos: el modelo sirve como referencia reproducible para estudiar si los datos de un proveedor concreto producen mejoras atribuibles en tareas de descubrimiento cientifico.
- Prototipado de agentes cientificos: al ser Apache 2.0 y estar disponible en abierto, puede servir de base para experimentar con arquitecturas de agente en dominios de fisica e ingenieria sin coste de licencia.

## Benchmarks y rendimiento

Resultados en NewtonBench (HKUST), comparando google/gemma-4-31B-it con el mismo modelo tras el ajuste RL. Protocolo identico para ambos, misma maquina y misma puntuacion.

| Tarea | Modo de agente | Base | Tras entrenamiento | Cambio |
|---|---|---|---|---|
| Sistemas interactivos (descubrir la ley oculta de un montaje fisico en vivo) | Sin herramientas | 59,4 % | 62,2 % | +2,8 pts |
| Sistemas interactivos | Con ejecucion de codigo | 69,8 % | 72,1 % | +2,3 pts |
| Ecuaciones simbolicas | Con ejecucion de codigo | 81,9 % | 83,8 % | +1,9 pts |
| Ecuaciones simbolicas | Sin herramientas | 40,6 % | 41,0 % | sin cambio |

Datos adicionales reportados: el error numerico en respuestas incorrectas cae entre un 15 % y un 50 %; el modelo ajustado usa entre un 2 % y un 8 % menos tokens; la mejora gana la mayoria de las celdas individuales de dificultad, no solo la media agrupada. La model card advierte que los intervalos de confianza agrupados de base y ajustado aun se solapan a escala piloto. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 mil millones de parametros, en bf16 se necesitan aproximadamente 62,6 GB solo para pesos; en cuantizacion de 8 bits, unos 31 GB; en 4 bits, unos 16-18 GB. Estas cifras son estimaciones a partir del tamano, no datos publicados por el autor.
- GPU recomendadas: para bf16, una A100 80 GB o H100 80 GB cubre el modelo con margen para contexto; dos A100 40 GB o dos RTX 4090 24 GB con tensor parallelism tambien son viables. En 4 bits, una RTX 4090 24 GB o una RTX 3090 24 GB pueden alojar los pesos, con contexto limitado.
- Cabe en GPU de consumo: si, en cuantizacion de 4 bits en GPUs de 24 GB (RTX 3090, 4090); en 8 bits requiere 32 GB o mas, fuera del rango de consumo habitual.
- Opciones de despliegue: vLLM, TGI y llama.cpp/GGUF son las opciones habituales para un modelo de este tamano en safetensors; la model card no especifica ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PolyVu-Robotics-v0 | 31,3 B | No disponible | Apache 2.0 | Hugging Face | Ajuste RL de Gemma 4 31B-it para descubrimiento cientifico |
| google/gemma-4-31B-it | 31,3 B | No disponible | Gemma (terminos propios) | Hugging Face | Modelo base; mismo rendimiento en NewtonBench antes del ajuste |
| Alternativas de 30-34 B (p. ej. Qwen, Llama) | ~30-34 B | Variable | Variable | Hugging Face | No se dispone de datos de comparacion en NewtonBench en la informacion proporcionada |

La unica comparacion con datos reales es contra su propio modelo base, ya que la model card no incluye otros modelos. No se dispone de resultados de modelos comparables de la misma categoria en NewtonBench en la informacion proporcionada.

## Limitaciones y advertencias

- Escala piloto: los resultados provienen de una sola ronda de entrenamiento con presupuesto reducido; los intervalos de confianza de base y ajustado se solapan, por lo que no constituyen prueba estadistica.
- Sin control con datos genericos: la mejora no se ha atribuido aun especificamente a los datos del proveedor frente a entrenamiento generico; la siguiente fase lo abordara.
- Alcance limitado: las ganancias se concentran en las tareas de sistemas fisicos; la celda mas abstracta (ecuaciones simbolicas sin herramientas) queda plana, y la tercera familia de tareas de NewtonBench (razonamiento contrafactual) no se evaluo.
- Sesgos: no documentados en la model card; al heredar el modelo base, arrastra los sesgos de Gemma 4 31B-it, que no se detallan.
- Riesgo de alucinacion: no cuantificado; en tareas de descubrimiento cientifico, una ley fisica incorrecta puede ser plausible pero falsa, y el modelo sigue fallando en un porcentaje significativo de casos (hasta un 58 % en la tarea mas dificil sin herramientas).
- Contexto e idiomas: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos de uso que pueden imponer restricciones adicionales; conviene revisarlos antes de desplegar en produccion.
- Uso previsto: el autor declara explicitamente que el modelo es una prueba de concepto y no un producto; no esta pensado como sustituto de un modelo generalista ni como solucion de robotica lista para produccion.
- Datos de entrenamiento propietarios: el alfabeto de maquinas y los datos generados no son publicos, lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IncredibleMachines/PolyVu-Robotics-v0
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Benchmark NewtonBench (HKUST): referencia arXiv publica citada en la model card; no se proporciona el identificador arXiv en la informacion disponible.
