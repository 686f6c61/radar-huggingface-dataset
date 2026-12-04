# Educoy/ministral-3-3b-actas-decisiones

## Resumen

Ministral 3B · Agente de Decisiones es un adaptador LoRA (entrenado con QLoRA) sobre el modelo `mistralai/Ministral-3-3B-Instruct-2512-BF16`, desarrollado por el usuario Educoy en el marco de un trabajo academico de la Universidad de Concepcion (asignatura Inteligencia Artificial Generativa, 580694). El adaptador esta especializado en una unica tarea: extraer decisiones verificables a partir de transcripciones de reuniones en espanol, generando un plan de temas (`topic_plan`) y una lista de decisiones con estado (`final`, `superseded`, `rejected`, `pending`), cadena de reemplazos y turno de respaldo.

El modelo forma parte de un sistema multiagente orquestado con LangGraph, en el que este adaptador ocupa el rol de "Agente de Decisiones" mientras que los agentes Tasks y Auditor usan el modelo base sin modificaciones. No es un modelo de proposito general: es un componente de un pipeline concreto, entrenado sobre 72 reuniones sinteticas (433 decisiones) y evaluado sobre 10 reuniones de test.

Su relevancia es acotada y practica: demuestra que un ajuste fino de bajo rango sobre un modelo de 3.000 millones de parametros puede mejorar de forma medible la extraccion de decisiones en un dominio estrecho, con un coste de entrenamiento de unos 32 minutos en una Tesla T4. El adaptador ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (base: Ministral 3B Instruct) |
| Parametros totales | no disponible (adaptador: 24,7 M parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; entrenamiento con largo maximo de 6.144 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, formato de referencia reportado); el adaptador en si es safetensors |
| Idiomas soportados | espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT) y GGUF (Q4_K_M fusionado) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje de Ministral 3B, con 24,7 millones de parametros entrenables. El entrenamiento usa QLoRA (cuantizacion nf4 con doble cuantizacion y computo fp16), optimizador paged AdamW de 8 bits, learning rate 2e-4 con schedule cosine y warmup del 5 %, 3 epocas, batch 1 con acumulacion de 8, semilla 42 y longitud maxima de 6.144 tokens. Se ejecuto en una Tesla T4 durante 1.914,5 segundos (unos 32 minutos) y 27 pasos de optimizacion, con loss final de 0,056 en entrenamiento y 0,099 en held-out.

Los datos son 72 reuniones sinteticas en dialogo natural generadas y etiquetadas por Claude Opus 5.5 con reglas fijas; el equipo reviso manualmente 31 decisiones de 5 reuniones de entrenamiento. Cada ejemplo reproduce la secuencia exacta que ve el agente en produccion: prompt `decisions.v3`, transcripcion, llamada a la herramienta `find_revision_cues` con su observacion real y respuesta final con las decisiones gold. La loss se calcula solo sobre los turnos del asistente. El conjunto de test no comparte 8-gramas ni identificadores con entrenamiento ni validacion (documentado en `evidence/separation.json`).

## Capacidades

- Extraccion de decisiones a partir de transcripciones de reuniones en espanol, con estado (`final`, `superseded`, `rejected`, `pending`), cadena de reemplazos y turno de respaldo.
- Generacion de un `topic_plan` estructurado junto con las decisiones.
- Tool calling acotado a la herramienta `find_revision_cues`, usada para detectar senales de revision en la transcripcion.
- Razonamiento multi-paso dentro del grafo LangGraph (rol de Agente de Decisiones en un sistema de tres agentes).
- Capacidad multilingue limitada al espanol segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Generacion de actas de reunion en espanol: el adaptador recibe la transcripcion y devuelve decisiones estructuradas con trazabilidad al turno que las respalda, lo que permite auditar cada decision contra el texto original.
- Seguimiento de cambios de decision: el estado `superseded` y la cadena de reemplazos permiten reconstruir como evoluciono una decision a lo largo de la reunion, util en actas de comites o juntas.
- Deteccion de decisiones rechazadas o pendientes: el estado `rejected` y `pending` ayuda a distinguir lo que se descarto de lo que quedo abierto, lo que reduce el trabajo manual de revision posterior.
- Integracion en pipelines de agentes con LangGraph: el adaptador encaja como nodo de decision dentro de un grafo mayor donde otros agentes (Tasks, Auditor) usan el modelo base, lo que permite especializar solo el paso critico.
- Despliegue local con Ollama: el GGUF Q4_K_M fusionado permite ejecutar el agente en hardware modesto sin depender de APIs externas, adecuado para entornos con requisitos de privacidad sobre transcripciones.
- Prototipado academico y experimentacion: el bajo coste de entrenamiento (32 minutos en T4) y el adaptador de 0,1 GB lo hacen util como base para experimentar con ajuste fino de bajo rango en tareas de extraccion estructurada.
- Generacion de borradores de actas para revision humana: el modelo produce la estructura y el humano valida, lo que acelera la redaccion sin sustituir el juicio final.

## Benchmarks y rendimiento

Resultados sobre el test M01–M10, con el mismo prompt y grafo, variando solo los pesos del Agente de Decisiones:

| Pesos de Decisions | Decision F1 | F1 estricto | Task F1 | Superseded correctas | Rejected correctas |
|---|---|---|---|---|---|
| base | 0,617 | 0,542 | 0,793 | 4/11 | 2/11 |
| este adaptador | 0,729 | 0,559 | 0,768 | 9/11 | 5/11 |

El adaptador mejora el Decision F1 en 0,112 puntos y el F1 estricto en 0,017, y multiplica por mas de dos las decisiones `superseded` correctas (de 4/11 a 9/11) y `rejected` correctas (de 2/11 a 5/11). El Task F1 baja ligeramente (de 0,793 a 0,768), lo que sugiere un cierto compromiso entre la calidad de las decisiones y la de las tareas en el sistema completo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base Ministral 3B en BF16 requiere aproximadamente 6-7 GB de VRAM, y en Q4_K_M alrededor de 2-3 GB.
- GPU recomendadas: Tesla T4 (usada para el entrenamiento), A100, H100 para despliegues de mayor volumen; RTX 4090 y RTX 3090 son suficientes para inferencia en Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070).
- Opciones de despliegue: Ollama con el GGUF Q4_K_M fusionado (formato de referencia documentado), llama.cpp, vLLM y TGI para el adaptador PEFT sobre el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo tardo 1.914,5 s en T4 con 27 pasos de optimizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3B + LoRA) | 24,7 M entrenables sobre base 3B | no disponible | Extraccion de decisiones en espanol | apache-2.0 | Hugging Face |
| Ministral 3B Instruct (base) | 3B | no disponible | Proposito general, instrucciones | apache-2.0 | Hugging Face |
| Modelos de actas genericos | no disponible | no disponible | Generacion de actas sin estructura de estados | no disponible | no disponible |

La comparacion principal es contra el modelo base sin ajustar, que es el escenario natural de referencia: el adaptador gana en Decision F1 (0,729 frente a 0,617) y en deteccion de estados `superseded` y `rejected`, pero pierde ligeramente en Task F1 (0,768 frente a 0,793). No se dispone de comparaciones con otros adaptadores especializados en actas de reunion en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre reuniones sinteticas generadas por Claude Opus 5.5; el rendimiento sobre reuniones reales no esta validado y podria degradarse por diferencias de estilo, ruido de transcripcion o jerga.
- Solo soporta espanol segun la model card; no se documenta cobertura multilingue.
- Dataset pequeno (72 reuniones, 433 decisiones) y solo 31 decisiones revisadas manualmente por humanos, lo que limita la fiabilidad de las etiquetas gold.
- El Task F1 del sistema completo baja al usar el adaptador (0,768 frente a 0,793), lo que indica un posible compromiso entre la calidad de decisiones y la de tareas.
- Riesgo de alucinacion en la atribucion del turno de respaldo o en la cadena de reemplazos, especialmente en transcripciones largas o ambiguas.
- El adaptador esta disenado para un prompt y un grafo concretos (`decisions.v3`, herramienta `find_revision_cues`); usarlo fuera de ese contexto puede producir salidas mal formadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral 3B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.
- La fecha de creacion (2026-12-01) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Educoy/ministral-3-3b-actas-decisiones
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Repositorio del proyecto: https://github.com/benjaminnalvear-dev/genai-vio-meeting-minutes/tree/deliverable-4
- Notebook de entrenamiento: `deliverable4/notebooks/D4_Colab.ipynb` (dentro del repositorio anterior)
- Script de exportacion a Ollama: `deliverable4/train/export_ollama.py` (dentro del repositorio anterior)
