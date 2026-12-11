# Bobzong/EoG

## Resumen

EoG (Evolve on Graph) es un marco de autoaprendizaje para razonamiento sobre grafos de conocimiento de multiples saltos (KGQA, Knowledge Graph Question Answering) desarrollado por el autor de Hugging Face Bobzong. El modelo se presenta como un LLM que mejora su capacidad de razonamiento sobre grafos utilizando unicamente el propio grafo de conocimiento, sin necesidad de datos de preguntas y respuestas anotados por humanos ni de sintesis de preguntas mediante modelos de codigo cerrado. La propuesta combina Graph Self-Play, donde un mismo LLM alterna entre los roles de Proposer (genera preguntas) y Solver (las responde explorando el grafo), con un mecanismo de verificacion simbolica de la topologia.

El repositorio tiene el pipeline declarado de question-answering y esta etiquetado con knowledge-graph, reasoning, self-play y reinforcement-learning. La model card indica explicitamente que los pesos se publicaran publicamente tras la aceptacion del paper asociado, por lo que en el momento de la consulta el repositorio no contiene artefactos de inferencia utilizables. No se detallan arquitectura, numero de parametros ni longitud de contexto en la informacion disponible.

La relevancia actual del trabajo reside en su enfoque de entrenamiento sin anotaciones: si el marco funciona como se describe, permitiria adaptar LLMs a dominios con grafos de conocimiento propios (por ejemplo, grafos industriales) sin coste de anotacion. No obstante, al tratarse de un repositorio sin pesos publicados y con cero descargas, cualquier evaluacion practica queda pendiente de la liberacion anunciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no se especifica en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun el campo `language` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos no publicados aun) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del LLM subyacente (transformer, MoE u otra), ni el numero de parametros, ni el volumen de datos de entrenamiento. Lo que si se detalla es el procedimiento de entrenamiento, que constituye la aportacion principal del trabajo. El nucleo es Graph Self-Play: un unico LLM actua alternando entre Proposer, que genera preguntas sobre el grafo, y Solver, que las resuelve mediante exploracion del grafo. Este bucle se apoya en Symbolically Verifiable Topology Synthesis (SVTS), que construye esqueletos de razonamiento y conjuntos de respuestas correctas y completas ejecutando consultas de logica de primer orden directamente sobre el grafo, lo que proporciona supervision verificable sin intervencion humana.

Sobre ese mecanismo se aplica un Boundary-Aware Graph Curriculum, que ajusta la dificultad de las tareas generadas en funcion de la capacidad evolutiva del Solver, de modo que el entrenamiento se mantiene en la frontera de competencia del modelo. El resultado es un esquema de aprendizaje por refuerzo y auto-juego guiado por recompensas simbolicas derivadas del grafo. La model card no especifica si se emplean tecnicas adicionales como RLHF o DPO, ni detalles de decodificacion o atencion.

## Capacidades

- Razonamiento multi-salto sobre grafos de conocimiento (KGQA): el Solver navega el grafo para componer respuestas a preguntas que requieren varias aristas de recorrido.
- Generacion de preguntas verificables: el rol Proposer sintetiza consultas cuya respuesta correcta puede comprobarse simbolicamente contra el grafo.
- Razonamiento con verificacion simbolica: SVTS permite validar respuestas mediante ejecucion de logica de primer orden, reduciendo la dependencia de anotaciones humanas.
- Auto-mejora mediante self-play y curriculo adaptativo: el modelo ajusta su propio nivel de dificultad durante el entrenamiento.
- Aprendizaje por refuerzo: el pipeline se apoya en senales de recompensa derivadas del grafo.
- Capacidad multilingue: no disponible; la model card solo declara ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el propio marco es un agente de exploracion de grafo, aunque no se documenta una interfaz de agente generica.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Consulta sobre bases de conocimiento corporativas: desplegar el Solver sobre un grafo de conocimiento interno (productos, proveedores, incidencias) para responder preguntas que exigen encadenar varias relaciones, aprovechando que el marco no requiere anotaciones de QA previas.
- Grafo industrial de mantenimiento: la model card menciona explicitamente un grafo de conocimiento industrial entre los seis benchmarks evaluados, lo que sugiere su uso en diagnostico de activos y trazabilidad de componentes.
- Asistencia a analistas sobre Wikidata o Freebase: responder preguntas de varios saltos sobre entidades publicas, con respuestas verificables simbolicamente contra el grafo.
- Generacion automatica de conjuntos de evaluacion: usar el Proposer para sintetizar preguntas con respuesta conocida y construir suites de test para sistemas KGQA existentes.
- Aumento de datos para entrenamiento de otros modelos: generar pares pregunta-respuesta verificados sobre un grafo propio para alimentar modelos mas pequenos o especializados.
- Investigacion en RL y self-play: emplear el marco como banco de pruebas para estudiar curriculos adaptativos y recompensas simbolicas en tareas de razonamiento estructurado.
- Auditoria de respuestas en dominios regulados: la verificacion simbolica permite comprobar que la respuesta se deriva de hechos presentes en el grafo, lo que facilita la trazabilidad.

## Benchmarks y rendimiento

La model card afirma que EoG supera de forma consistente a metodos basados en prompting, recuperacion y agentes en seis benchmarks que abarcan Freebase, Wikidata y un grafo de conocimiento industrial. Sin embargo, no se proporcionan cifras concretas en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamano del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; los pesos no se han publicado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de KGQA. Se indica a continuacion el estado de la comparacion.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| EoG (Bobzong) | no disponible | no disponible | Self-play sobre grafo con verificacion simbolica | Apache 2.0 | No (anunciados tras aceptacion del paper) |
| Alternativas KGQA basadas en prompting/recuperacion/agentes | no disponible | no disponible | Citadas como baseline en la model card, sin nombrar | no disponible | no disponible |

## Limitaciones y advertencias

- Pesos no publicados: la model card indica que se liberaran tras la aceptacion del paper; el repositorio no es utilizable para inferencia en este momento.
- Cero descargas y dos likes: no hay evidencia de uso ni validacion independiente por parte de la comunidad.
- Dependencia del grafo: el marco presupone la existencia de un grafo de conocimiento con esquema y consultas de logica de primer orden ejecutables; su rendimiento en grafos incompletos o ruidosos no se documenta.
- Idioma: solo se declara ingles; no hay informacion sobre soporte de castellano.
- Arquitectura y tamano desconocidos: impide estimar coste de despliegue, latencia o requisitos de memoria.
- Riesgo de alucinacion: aunque la verificacion simbolica mitiga errores en el entrenamiento, no se documenta el comportamiento del Solver en inferencia ante preguntas fuera de la cobertura del grafo.
- Sesgos: no disponibles; no se describe la composicion de los datos ni auditorias de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero al no haber pesos publicados no puede ejercerse ese derecho todavia.
- Cifras de benchmarks no verificables: la afirmacion de superioridad en seis benchmarks no viene acompanada de numeros en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bobzong/EoG
- Pagina del proyecto: https://szy5.github.io/EoG/
- Repositorio GitHub: https://github.com/Szy5/EoG
- Paper: no disponible en la informacion proporcionada
