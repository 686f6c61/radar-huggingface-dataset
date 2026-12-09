# fastino/Fastino-Nemotron-3.5-Lightning-Healthcare

## Resumen

Fastino-Nemotron-3.5-Lightning-Healthcare es un modelo de lenguaje especializado en dominios sanitario y biomedico, desarrollado por Fastino Labs en colaboracion con NVIDIA. Se construye sobre el checkpoint base NVIDIA Nemotron 3.5 Lightning (publicado el 29 de julio de 2026) y anade el adaptador ganador de Fastino para el ambito combinado de salud. El repositorio distribuye un checkpoint ya fusionado, de modo que el usuario no necesita descargar ni acoplar un LoRA por separado.

Tecnicamente es un modelo de mezcla de expertos (MoE) de 31.577.937.344 parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token, segun la model card. Esta orientado a conversacion clinica, respuesta a preguntas biomedicas, calculo clinico, deteccion y correccion de errores medicos, extraccion de conceptos biomedicos, resumen de notas clinicas y tareas de agente con uso de herramientas en administracion sanitaria.

Su relevancia actual radica en que aplica un proceso de post-entrenamiento automatizado (Fastino Fine-Tuning Agent) sobre un modelo base de proposito general, con un conjunto de datos curado de 72.358 ejemplos y una mejora medible en diez benchmarks clinicos, con incrementos de hasta 24,59 puntos porcentuales en extraccion de entidades (BC5CDR). La licencia Apache 2.0 facilita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Nemotron H (tag `nemotron_h`) |
| Parametros totales | 31.577.937.344 (aprox. 31,6 B) |
| Parametros activos | Aprox. 3 B (segun model card) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso fija `max_model_len=4096`) |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint NVIDIA Nemotron 3.5 Lightning, una mezcla de expertos de tipo transformer con aproximadamente 31,6 B de parametros totales y unos 3 B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Sobre ese checkpoint, Fastino aplico un adaptador LoRA de rango 64 entrenado durante dos epocas, con tasa de aprendizaje 1,5e-4, tamano de lote 32 y empaquetado de secuencias desactivado, partiendo del checkpoint base del 29 de julio de 2026.

El conjunto de entrenamiento consta de 72.358 ejemplos deduplicados que cubren instrucciones generales de salud y conversaciones estilo medico, respuesta a preguntas biomedicas y calculo clinico, deteccion y correccion de errores medicos, resumen de dialogo clinico y generacion de notas, extraccion de conceptos biomedicos, quimicos y de enfermedades, trayectorias de uso de herramientas en administracion clinica basadas en navegador, y trayectorias de tareas de agente medico. La mezcla final ponderaba ligeramente al alza los ejemplos dificiles de estilo HealthBench. El proceso de seleccion (construccion de conjuntos de evaluacion, curacion de datos, exploracion de mezclas e hiperparametros, recuperacion de experimentos fallidos y eleccion del checkpoint final) lo realizo de forma autonoma el Fastino Fine-Tuning Agent. Las filas de evaluacion, desarrollo y ciegas, junto con sus etiquetas, se excluyeron del entrenamiento.

## Capacidades

- Generacion de texto y conversacion clinica multi-turno en ingles.
- Razonamiento medico y respuesta a preguntas biomedicas (PubMedQA).
- Calculo clinico (MedCalc): dosis, indices y formulas medicas.
- Deteccion y correccion de errores en notas clinicas (MEDEC).
- Extraccion de conceptos biomedicos, quimicos y de enfermedades (MedMentions, BC5CDR).
- Resumen de dialogos clinicos y generacion de notas medicas.
- Uso de herramientas (tool calling) en tareas de administracion clinica, incluidas trayectorias con navegador.
- Comportamiento de agente medico multi-paso (MedAgent).
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Resumen de notas clinicas: el modelo genera resumenes concisos en vinetas a partir de notas de ingreso, como muestra el ejemplo de la model card (insuficiencia cardiaca descompensada), con instruccion explicita de no anadir informacion ausente. Adecuado por su especializacion en generacion de notas y su entrenamiento en resumen de dialogo clinico.
- Deteccion y correccion de errores en documentacion medica: se puede usar como capa de control de calidad que marque afirmaciones erroneas o inconsistentes en informes (benchmark MEDEC), con mejora de 11,32 pp en precision de flag y 14,81 pp en precision por frase frente al base.
- Extraccion estructurada de entidades biomedicas: conversion de texto libre (articulos, historiales) en listas de conceptos, quimicos y enfermedades para poblar bases de conocimiento o pipelines de codificacion (BC5CDR, MedMentions).
- Asistente de calculo clinico: resolucion de formulas y puntuaciones medicas (aclaramiento de creatinina, scores de riesgo) dentro de un flujo de soporte a la decision, con validacion humana posterior.
- Agente de administracion sanitaria: automatizacion de tareas de portal (verificacion de coberturas, autorizaciones) mediante tool calling y trayectorias de navegador, evaluado en HealthAdminBench.
- Respuesta a preguntas biomedicas para investigacion: consulta sobre literatura y conceptos medicos (PubMedQA) como apoyo a revisiones rapidas, siempre con verificacion de fuentes.
- Triaje conversacional y educacion al paciente: dialogos multi-turno en ingles con estilo medico, util para prototipos de asistencia no diagnostica.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el checkpoint base del 29 de julio de 2026 con el modelo ajustado, usando las mismas entradas, prompts, decodificacion y evaluador:

| Benchmark | Ambito | Base | Fastino-Healthcare | Cambio |
|---|---|---:|---:|---:|
| HealthBench Pro | ciego, n=180 | 26,83 % | 32,64 % | +5,80 pp |
| HealthAdminBench | ciego | 25,67 % | 29,95 % | +4,28 pp |
| MedAgent public v1/v2 (Overall SR) | ciego, n=150 | 36,00 % | 40,00 % | +4,00 pp |
| HealthBench Core | ciego, n=700 | 49,67 % | 56,21 % | +6,54 pp |
| PubMedQA | emparejado, n=500 | 59,00 % | 65,00 % | +6,00 pp |
| MedCalc | emparejado, n=275 | 49,09 % | 54,18 % | +5,09 pp |
| MEDEC (flag accuracy) | emparejado, n=574 | 53,66 % | 64,98 % | +11,32 pp |
| MEDEC (sentence accuracy) | emparejado, n=574 | 48,08 % | 62,89 % | +14,81 pp |
| MedMentions ST21pv | emparejado, n=878 | 19,74 % | 40,30 % | +20,55 pp |
| BC5CDR | emparejado, n=500 | 47,92 % | 72,51 % | +24,59 pp |

HealthAdminBench se evaluo con Task Description mas Portal Guidance en modo de observacion de arbol de accesibilidad. MedAgent reporta tasa de exito global. La model card menciona una seccion de transferencia a benchmarks no vistos, pero el contenido disponible esta truncado y no incluye cifras.

## Requisitos de hardware

- Pesos en BF16: aproximadamente 66 GB antes de la sobrecarga en tiempo de ejecucion, segun la model card.
- GPU recomendada: una GPU de 80 GB o superior (A100 80 GB, H100 80 GB) para inferencia en un solo dispositivo.
- Multi-GPU: se recomienda paralelismo tensorial entre varias GPU cuando no se dispone de 80 GB.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en BF16; requeriria cuantizacion, no documentada oficialmente.
- Despliegue: vLLM 0.23.0 con `trust_remote_code=True` y `dtype="bfloat16"` (ejemplo oficial); compatible con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Fastino-Nemotron-3.5-Lightning-Healthcare | 31,6 B totales / ~3 B activos | No disponible | Apache 2.0 | Especializado en salud; checkpoint fusionado |
| NVIDIA Nemotron-3.5-Lightning (base) | 31,6 B totales / ~3 B activos | No disponible | No disponible en la informacion | Mismo modelo base sin ajuste; referencia directa en los benchmarks |
| Alternativas clinicas de tamano similar | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion cuantitativa disponible es contra el propio checkpoint base, que aparece en la tabla de benchmarks con mejoras de entre 4 y 24,59 pp.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades en castellano ni otros idiomas.
- Riesgo de alucinacion clinica: aunque el modelo esta entrenado para no anadir informacion ausente, no es un dispositivo medico y sus salidas requieren revision por profesionales sanitarios.
- Sesgos: no se documentan evaluaciones de sesgo, equidad o robustez demografica en la informacion proporcionada.
- No debe usarse para diagnostico, prescripcion ni decision clinica autonoma; su uso previsto es documentacion, extraccion y soporte.
- La longitud de contexto no se especifica; el ejemplo oficial limita `max_model_len` a 4096, lo que puede restringir notas o historiales largos.
- Requiere hardware de gama alta (80 GB o mas en BF16); no hay cuantizaciones oficiales publicadas, lo que limita el despliegue en GPU de consumo.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento normativo sanitario (por ejemplo, RGPD o normativa de dispositivos medicos) recae en el integrador.
- El repositorio ocupa 503,1 GB, lo que implica costes de almacenamiento y descarga considerables.
- El contenido de la seccion de transferencia a benchmarks no vistos esta truncado en la informacion disponible; no se pueden verificar sus resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastino/Fastino-Nemotron-3.5-Lightning-Healthcare
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Lightning
- Paper (Fastino Fine-Tuning Agent): https://arxiv.org/abs/2604.09791
- Blog de lanzamiento: https://fastino.ai/blog/fastino-nemotron-3-5-lightning-finance-and-healthcare
- Agente de fine-tuning (sandbox): https://agent.fastino.ai/
- Pagina de entrenamiento de Fastino: https://fastino.ai/training
- Perfil en X: https://x.com/fastinoAI
