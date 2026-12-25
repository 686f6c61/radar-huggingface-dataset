# InternScience/Sage-A1.5-27B-Q8_0-GGUF

## Resumen

Sage-A1.5-27B-Q8_0-GGUF es la cuantizacion Q8_0 en formato GGUF del modelo Sage-A1.5-27B, un modelo denso de 27.321 millones de parametros desarrollado por Shanghai AI Laboratory (InternScience). La ficha corresponde al repositorio cuantizado, que conserva los pesos del checkpoint original en precision Q8_0 y habilita su ejecucion con llama.cpp en hardware mas modesto que el necesario para el modelo base.

El modelo esta disenado para tareas cientificas que requieren multiples pasos de investigacion, analisis y verificacion. Su propuesta central es la orquestacion agentica: puede dividir una pregunta de investigacion en tareas independientes, delegarlas a subagentes con ventanas de contexto propias, y contrastar los hallazgos con la evidencia disponible, revisando el plan cuando aparecen resultados contradictorios. Es un modelo multimodal (VLM) con capacidades de vision, codigo y tool calling.

Sage-A1.5-27B se construye sobre Qwen3.8-27B y Sage-A1.5. Los datos de rendimiento publicados corresponden al checkpoint original, no a esta cuantizacion Q8_0, y colocan al modelo por delante de Qwen3.8-27B en 16 de 18 benchmarks evaluados. La licencia Apache 2.0 y la disponibilidad en GGUF lo hacen relevante para desarrolladores que quieren desplegar un agente cientifico local sin depender de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base derivado de Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta ficha); el modelo base publica otros formatos no detallados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (biblioteca gguf; repositorio de 30,0 GB) |

## Arquitectura y entrenamiento

Sage-A1.5-27B es un transformer denso de 27,3 mil millones de parametros. Se construye sobre Qwen3.8-27B como base y sobre la generacion anterior Sage-A1.5. La ficha del repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO sobre el checkpoint base; estos datos deberian consultarse en el informe tecnico arXiv:2610.28578.

Las innovaciones tecnicas destacadas en la model card se centran en el comportamiento agentico: (1) orquestacion de subagentes que pueden investigar preguntas independientes en paralelo, cada uno con su propia ventana de contexto; (2) un modo de verificacion que incita al modelo a revisar su progreso, comprobar la evidencia y revisar su enfoque dentro del mismo turno; y (3) razonamiento agentico que descompone tareas complejas en pasos y adapta el plan conforme llegan nuevos resultados. El modelo tambien soporta tool use mediante funciones proporcionadas por el usuario (buscadores, interpretes de codigo, APIs).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Razonamiento agentico: descomposicion de tareas, planificacion y revision adaptativa del plan.
- Orquestacion de subagentes con contextos independientes para investigacion paralela.
- Modo de verificacion: revision de progreso y contraste de evidencia dentro del mismo turno.
- Tool calling / function calling: conexion con motores de busqueda, interpretes de codigo y APIs.
- Capacidades de vision (modelo etiquetado como VLM).
- Tareas de codigo: benchmarks de ingenieria, MLE-Lite y DeepSWE evaluados en la model card.
- Investigacion cientifica abierta con conocimiento de dominio y uso de herramientas.
- Seguimiento de instrucciones con multiples restricciones simultaneas (alcance y formato de respuesta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion cientifica automatizada: el modelo descompone una pregunta de investigacion en subproblemas independientes, los delega a subagentes con contexto propio y contrasta los hallazgos. Adecuado por su orquestacion agentica y su evaluacion en FrontierScience-Research (43,4) y FrontierScience-Olympiad (80,0).
- Revision bibliografica con busqueda web: combinando tool calling con un motor de busqueda y BrowseComp (85,6), el modelo puede planificar consultas, leer resultados y verificar afirmaciones contra las fuentes encontradas.
- Analisis de datos y ciencia computacional: con interpretes de codigo conectados via herramientas, puede ejecutar analisis reproducibles y revisar los resultados antes de responder, apoyandose en MLE-Lite (77,3).
- Ingenieria de software asistida: tareas de edicion y resolucion de problemas de codigo (DeepSWE, ALE-CLI) con ciclos de verificacion que reducen errores antes de proponer parches.
- Automatizacion de tareas de agentes en entornos CLI: la evaluacion en ALE-CLI sugiere que puede operar en bucles de linea de comandos con comandos y comprobaciones de estado.
- Seguimiento estricto de formatos y restricciones: util en pipelines de extraccion estructurada que exigen multiples requisitos de formato simultaneos (IFBench: 73,5).
- Despliegue local de un agente cientifico: la cuantizacion Q8_0 permite ejecutar el modelo con llama.cpp en un unico servidor con GPU de 40 GB o similar, sin depender de servicios externos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original Sage-A1.5-27B, no a esta cuantizacion Q8_0.

| Benchmark | Sage-A1.5-27B | Sage-A1.5 | Qwen3.8-27B | Kimi-K3 | GLM-5.3 | GPT-5.6-sol |
|---|---|---|---|---|---|---|
| GAIA | 93,2 | 95,2 | 87,4 | 92,2 | 92,2 | 88,3 |
| BrowseComp | 85,6 | 81,7 | 80,3 | 91,2 | 76,2 | 90,4 |
| XBench-DS-2510 | 90,0 | 92,0 | 80,0 | 85,0 | no disponible | no disponible |
| MatTools | 59,1 | no disponible | 34,9 | no disponible | 53,2 | no disponible |
| MLE-Lite | 77,3 | no disponible | 65,9 | no disponible | no disponible | 77,3 |
| IFBench | 73,5 | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierScience-Olympiad | 80,0 | no disponible | 59,0 | no disponible | no disponible | no disponible |
| FrontierScience-Research | 43,4 | no disponible | 10,0 | no disponible | no disponible | no disponible |
| CMT | 76,0 | no disponible | 12,0 | no disponible | no disponible | no disponible |
| HLE con herramientas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas de la model card: Sage-A1.5-27B lidera en MatTools con 59,1 puntos (5,9 por delante de GLM-5.3) y empata con GPT-5.6-sol en primera posicion en MLE-Lite con 77,3. Ocupa el primer puesto entre modelos comparables en 10 de 18 benchmarks y supera a los tres modelos de mayor escala en seis benchmarks. Supera a Qwen3.8-27B en 16 de 18 benchmarks; las mayores ganancias son CMT (+64,0), FrontierScience-Research (+33,4) y HLE con herramientas (+26,2). La ficha solo recoge los valores disponibles en la informacion proporcionada; el resto de benchmarks de las 18 evaluaciones no se detallan aqui.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 de 27,3 B ocupan aproximadamente 27,3 GB en disco (repositorio de 30,0 GB). En inferencia se requiere ademas espacio para el contexto KV cache, que crece con la longitud de contexto; con ventanas largas la VRAM total puede superar ampliamente los 32 GB.
- GPU recomendadas: una GPU de 40 GB (A100 40GB, L40S 48GB) o de 80 GB (A100 80GB, H100 80GB) permiten cargar los pesos con margen para el contexto. En GPUs de 24 GB (RTX 4090) no cabe en Q8_0 completo; seria necesario recurrir a cuantizaciones menores no publicadas en esta ficha o a offloading.
- Consumer GPU: no cabe en GPUs consumer de 24 GB o menos en Q8_0. Puede ejecutarse en configuraciones con memoria unificada (por ejemplo, Apple Silicon de 32-64 GB) mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte de entrada de imagen segun la model card), y servidores compatibles con endpoints; el tag endpoints_compatible esta presente en el repositorio. vLLM y TGI no se mencionan en la informacion disponible para este GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-A1.5-27B-Q8_0 (esta ficha) | 27,3 B | Denso, VLM, GGUF Q8_0 | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Sage-A1.5-27B (base) | 27,3 B | Denso, VLM | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | ~27 B (segun nomenclatura) | Denso | no disponible | no disponible | Hugging Face |
| GLM-5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Kimi-K3 | no disponible | no disponible | no disponible | no disponible | no disponible |

En rendimiento, Sage-A1.5-27B supera a Qwen3.8-27B en 16 de 18 benchmarks y al modelo previo Sage-A1.5 en 10 de 18. Frente a los modelos de mayor escala (Kimi-K3, GLM-5.3, GPT-5.6-sol), pierde en GAIA frente a Sage-A1.5 y en BrowseComp frente a Kimi-K3 y GPT-5.6-sol, pero gana en MatTools, IFBench, FrontierScience-Olympiad, FrontierScience-Research y CMT segun la model card. Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al checkpoint original Sage-A1.5-27B; la cuantizacion Q8_0 puede introducir degradaciones menores no cuantificadas en la model card.
- La model card no detalla el dataset de entrenamiento ni los procedimientos de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos conocidos.
- El modelo esta orientado a tareas cientificas y agenticas; el riesgo de alucinacion en afirmaciones factuales no esta cuantificado en la informacion disponible, aunque el modo de verificacion esta disenado para mitigarlo.
- La longitud de contexto soportada no se indica; planificar despliegues con ventanas largas requiere consultar el informe tecnico.
- Los idiomas soportados no se detallan; no hay garantia documentada de calidad multilingue fuera del ingles.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen3.8-27B si se redistribuye.
- El tamano de 30 GB del repositorio y la necesidad de memoria para el KV cache impiden su ejecucion en GPUs consumer de 24 GB en Q8_0.
- El repositorio registra 0 likes y 1.596 descargas en el momento de la consulta; la adopcion verificable es todavia baja.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/InternScience/Sage-A1.5-27B-Q8_0-GGUF
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5-27B
- Modelo previo Sage-A1.5: https://huggingface.co/InternScience/Sage-A1.5
- Modelo base de arquitectura Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.28578
- Pagina del proyecto: https://alpha-innovator.github.io/Sage-A1.5-27B/
- Repositorio GitHub: https://github.com/InternScience/Agents-A1
- ModelScope: https://modelscope.cn/models/InternScience/Sage-A1.5-27B-Q8_0-GGUF
- Prueba gratuita: https://discovery.intern-ai.org.cn/token-plan/home?tabIndex=0&lang=en-US
