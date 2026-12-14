# DoctorChaos/intent-model

## Resumen

DoctorChaos/intent-model es un modelo encoder especializado en deteccion de ambiguedad para sistemas text-to-SQL. Desarrollado por el usuario DoctorChaos sobre el checkpoint base microsoft/deberta-v3-large, el modelo no genera SQL en tiempo de consulta: su funcion es leer una pregunta en lenguaje natural contra un espacio de intenciones preconstruido para cada base de datos y clasificar cada grupo de decision como no involucrado, declarado o dejado abierto. Una pregunta se marca como ambigua cuando algun grupo queda abierto con una puntuacion igual o superior a 0,5.

El modelo resuelve un problema concreto de los pipelines text-to-SQL: detectar preguntas infraespecificadas antes de generar una consulta, evitando que el sistema produzca SQL incorrecto por asumir una interpretacion. La propuesta es relevante porque elimina la dependencia de un LLM en tiempo de inferencia, reduciendo el coste computacional a aproximadamente 1,5 TFLOPs por pregunta en la variante large y 0,4 TFLOPs en la base.

El repositorio incluye dos checkpoints entrenados con la misma receta: joint_EU10.pt (DeBERTa-v3-large, 435M parametros) y joint_EB210.pt (DeBERTa-v3-base, 184M parametros). El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3) con clasificacion por grupos de intencion |
| Parametros totales | 435M (variante large) / 184M (variante base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo se basa en microsoft/deberta-v3-large y microsoft/deberta-v3-base, encoders transformer con mecanismo de atencion desenmarañada y preentrenamiento con tokens de estilo ELECTRA. Sobre esa base se ha realizado un fine-tuning para una tarea de clasificacion triple por grupo de intencion: P(no involucrado), P(declarado) y P(dejado abierto). El espacio de intenciones se construye una vez por base de datos de forma offline, con grupos exclusivos que representan decisiones que una pregunta puede dejar sin resolver.

Los datos de entrenamiento provienen de Spider (licencia CC BY-SA 4.0), del split de entrenamiento de AmbiQT (construido a partir de Spider) y de preguntas generadas por un LLM para grupos de las bases de datos de entrenamiento de Spider. La receta de entrenamiento completa se documenta en el archivo RECIPE.md del repositorio de codigo. No se emplea ningun LLM en tiempo de consulta; la inferencia se limita al encoder.

## Capacidades

- Deteccion de ambiguedad en preguntas text-to-SQL mediante clasificacion por grupos de decision.
- Clasificacion triple por grupo: no involucrado, declarado o dejado abierto.
- Marcado de preguntas ambiguas cuando un grupo queda abierto con puntuacion de 0,5 o superior.
- Funcionamiento sin LLM en tiempo de inferencia, con coste computacional bajo (1,5 TFLOPs large, 0,4 TFLOPs base por pregunta).
- Soporte de construccion offline de espacios de intencion por base de datos.
- Integracion con el CLI del repositorio de codigo para descarga, construccion de espacio de intenciones y consulta.
- Capacidad de analisis de relaciones entre elementos de una pregunta (cada/todos, alcance de filtros).
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni soporte multilingue.

## Casos de uso

- Deteccion de preguntas ambiguas en asistentes de consulta a bases de datos: antes de generar SQL, el modelo evalua la pregunta contra el espacio de intenciones de la base de datos y, si detecta un grupo abierto con puntuacion igual o superior a 0,5, solicita aclaracion al usuario en lugar de asumir una interpretacion.
- Validacion previa en pipelines text-to-SQL en produccion: el modelo actua como filtro de entrada que descarta o marca preguntas infraespecificadas, reduciendo la tasa de consultas SQL incorrectas generadas por el modulo de generacion.
- Sistemas de aclaracion conversacional: cuando el modelo marca ambiguedad, el sistema puede presentar al usuario las lecturas alternativas del grupo abierto para que elija, usando la estructura de grupos del espacio de intenciones.
- Analisis de calidad de conjuntos de preguntas: permite auditar de forma automatica si las preguntas de un dataset o de un sistema interno dejan decisiones abiertas, usando las bases de datos de Spider como referencia.
- Enrutado de consultas en entornos con multiples bases de datos: al construir un espacio de intenciones por base de datos, el modelo puede evaluar preguntas contra cada espacio y detectar cuando una pregunta es ambigua respecto a una base concreta.
- Evaluacion comparativa de sistemas text-to-SQL: el modelo sirve como componente de deteccion de ambiguedad en benchmarks como AMBROSIA o AmbiQT, permitiendo medir el impacto de la deteccion en la precision del pipeline completo.
- Despliegue en entornos con recursos limitados: la variante base (184M parametros, 0,4 TFLOPs por pregunta) permite ejecutar la deteccion de ambiguedad en CPU o GPU de gama baja sin necesidad de servir un LLM.

## Benchmarks y rendimiento

Resultados de F1 en la clase ambigua, evaluando todas las preguntas de cada conjunto, con una unica ejecucion de entrenamiento:

| Modelo | AMBROSIA test (3.819) | AmbiQT columns (1.534) | AmbiQT tables (2.024) | BIRD written (132) | Pooled (7.509) |
|---|---|---|---|---|---|
| DeBERTa-v3-large | 80,9 | 70,0 | 87,7 | 70,7 | 81,9 |
| DeBERTa-v3-base | 80,2 | 63,7 | 87,4 | 71,1 | 80,8 |

El modelo rinde especialmente bien cuando la ambiguedad reside en como la pregunta combina elementos (cada/todos, alcance de filtros), con aproximadamente 90 de F1. Rinde peor cuando una palabra o sinonimo puede referirse a varias columnas o tablas (64 a 88 de F1), escenario en el que un prompt zero-shot con un LLM grande obtiene mejores resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 435M parametros en precision completa el checkpoint ronda los 1,7 GB de pesos, y la variante base de 184M ronda los 0,7 GB.
- GPU recomendadas: no disponible. Por tamano, ambas variantes caben en GPU consumer.
- Cabe en GPU consumer: si, tanto la variante large como la base, al tratarse de encoders de menos de 500M parametros.
- Opciones de despliegue: el repositorio proporciona un CLI propio (cli.py) para descarga, construccion del espacio de intenciones y consulta; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste computacional indicado es de aproximadamente 1,5 TFLOPs por pregunta (large) y 0,4 TFLOPs por pregunta (base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoctorChaos/intent-model (large) | 435M | No disponible | Deteccion de ambiguedad text-to-SQL sobre DeBERTa-v3-large | CC BY-SA 4.0 | Hugging Face y GitHub |
| DoctorChaos/intent-model (base) | 184M | No disponible | Deteccion de ambiguedad text-to-SQL sobre DeBERTa-v3-base | CC BY-SA 4.0 | Hugging Face y GitHub |
| Prompt zero-shot con LLM grande | No disponible | No disponible | Deteccion de ambiguedad mediante LLM generalista | Segun el LLM | Segun el LLM |

Segun la model card, un prompt zero-shot con un LLM grande supera al modelo en los casos donde una palabra o sinonimo puede referirse a varias columnas o tablas (64 a 88 de F1 del modelo frente a mejor rendimiento del LLM). No se dispone de comparativas con otros modelos especializados en deteccion de ambiguedad text-to-SQL.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Rinde peor cuando la ambiguedad proviene de una palabra o sinonimo que puede referirse a varias columnas o tablas (64 a 88 de F1), donde un prompt zero-shot con un LLM grande obtiene mejores resultados.
- Los resultados de benchmarks provienen de una unica ejecucion de entrenamiento, sin intervalos de confianza ni multiples semillas.
- La licencia CC BY-SA 4.0 obliga a compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial en produccion.
- El modelo depende de un espacio de intenciones construido offline por base de datos; su rendimiento esta ligado a la calidad de ese espacio.
- No se ha utilizado ninguna base de datos ni pregunta del test de AMBROSIA en el entrenamiento, pero si datos de Spider y AmbiQT, lo que puede introducir sesgo hacia la distribucion de esos conjuntos.
- No dispone de generacion de texto ni de otras capacidades; su uso esta restringido a la tarea de clasificacion de ambiguedad.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que el despliegue en produccion requiere medicion propia.

## Enlaces

- Hugging Face: https://huggingface.co/DoctorChaos/intent-model
- Repositorio de codigo: https://github.com/magic-YuanTian/intent-model
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
