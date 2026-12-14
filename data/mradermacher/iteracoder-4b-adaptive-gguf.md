# mradermacher/IteraCoder-4B-Adaptive-GGUF

## Resumen

IteraCoder-4B-Adaptive es un modelo de lenguaje especializado en programacion y en tareas de agente (swe-agent, tool-use, function-calling) desarrollado por IteraCompute. Se construye sobre una base de la familia Qwen 3.5 (etiquetas qwen3.5 y qwen3_5) y se afina mediante LoRA y ORPO sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO. La ficha que nos ocupa es la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion local en hardware de consumo.

El modelo incorpora lo que el autor denomina "adaptive-reasoning", es decir, un modo de razonamiento que se activa de forma selectiva, y admite capacidades multimodales (hay ficheros mmproj en el repositorio) y un mecanismo MTP (multi-token prediction) segun las etiquetas de la model card. Esta pensado para flujos de trabajo de agentes de codigo, llamadas a funciones y razonamiento por pasos, con soporte para ingles y chino.

La relevancia de esta publicacion reside en que ofrece una variante de 4B parametros (segun el nombre del modelo) lista para desplegar con llama.cpp u Ollama mediante cuantizaciones que van de 2,1 GB a 8,8 GB, lo que permite integrar un agente de codigo en entornos con recursos limitados. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (segun etiquetas de la model card); no se detalla la variante exacta |
| Parametros totales | 4B (segun el nombre del modelo; recuento de parametros sin verificar por el autor del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

El modelo parte de IteraCompute/IteraCoder-4B-Adaptive, una base de la familia Qwen 3.5. Sobre ella se aplica un ajuste fino con LoRA y posteriormente una optimizacion ORPO (Odds Ratio Preference Optimization), una variante de alineamiento que combina el ajuste supervisado y la preferencia en una sola etapa. El dataset empleado es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a tareas de agente, uso de herramientas y function calling.

Las etiquetas de la model card mencionan caracteristicas como "adaptive-reasoning" (razonamiento selectivo), "mtp" (multi-token prediction) y "multimodal" (presencia de ficheros mmproj que acompanan a los pesos principales). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la longitud de contexto nativa ni los detalles de la innovacion MTP. Tampoco se documenta si hubo una fase adicional de RLHF mas alla de ORPO.

## Capacidades

- Generacion de codigo y tareas de programacion en general, con enfasis en escenarios tipo swe-agent (resolucion de issues, edicion de repositorios).
- Razonamiento adaptativo: el modelo puede activar un modo de razonamiento segun la complejidad de la tarea (etiquetas think, segun la model card).
- Tool calling y function calling, orientado a la integracion con APIs y entornos de agentes.
- Razonamiento multi-paso para flujos de agente.
- Capacidades multimodales: el repositorio incluye ficheros mmproj, lo que sugiere soporte de entrada de imagenes (no se detalla la naturaleza exacta en la informacion disponible).
- Multilinguee limitado a ingles y chino.
- Conversacional (pipeline conversational segun los tags del repo).

## Casos de uso

- Agente de resolucion de issues en repositorios: el modelo puede recibir el contexto de un repositorio, analizar el problema y proponer parches, apoyandose en su entrenamiento especifico para swe-agent y en el uso de herramientas para leer y escribir ficheros.
- Automatizacion de pull requests en CI/CD: integrado en un pipeline, puede generar cambios de codigo a partir de descripciones y ejecutar llamadas a funciones para validar el resultado antes de proponer el PR.
- Asistente de codigo en IDE con despliegue local: gracias a las cuantizaciones GGUF de 2,1 a 4,7 GB, puede ejecutarse en un portatil con GPU de consumo y ofrecer autocompletado y explicaciones de codigo sin enviar datos a la nube.
- Orquestacion de herramientas en backends de agentes: su soporte de function calling permite conectarlo a frameworks de agentes para consultar bases de datos, APIs internas o servicios de despliegue.
- Analisis de capturas o diagramas tecnicos: la presencia de mmproj habilita, si se confirma el soporte multimodal, interpretar imagenes de interfaces o diagramas de arquitectura junto con texto.
- Razonamiento adaptativo en tareas de debugging: el modo de razonamiento selectivo permite dedicar mas computo a problemas complejos y menos a consultas triviales, optimizando coste y latencia en produccion.
- Atencion a desarrolladores en ingles y chino: util para equipos bilingues que necesitan asistencia tecnica en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar contexto ni cache KV): aproximadamente 2,1 GB con Q2_K, 2,9 GB con Q4_K_M, 3,7 GB con Q6_K, 4,7 GB con Q8_0 y 8,8 GB con f16. A estos valores hay que sumar el fichero mmproj (0,5-0,8 GB) si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o mas puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; para f16 se recomienda una GPU de 12 GB o superior (RTX 3060 12 GB, RTX 4070, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque pueden usarse para mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas para cuantizaciones de 4-5 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive (este) | 4B | no disponible | Apache 2.0 | GGUF, HF | Especializado en codigo y agentes, multimodal, razonamiento adaptativo |
| Qwen2.5-Coder-3B | 3B | 32K (segun model card publica) | Apache 2.0 | GGUF, HF | Base generalista de codigo, sin enfoque de agente tan marcado |
| Qwen2.5-Coder-7B | 7B | 32K (segun model card publica) | Apache 2.0 | GGUF, HF | Mayor tamano y rendimiento en codigo, mas exigente en VRAM |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K (segun model card publica) | Licencia propia con restricciones | HF, GGUF | Mas capaz en codigo pero con licencia menos permisiva |

Los datos de contexto y parametros de los modelos comparados provienen de sus fichas publicas y pueden variar; no se dispone de comparaciones de rendimiento directas con IteraCoder-4B-Adaptive en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo ni de robustez para este modelo; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en tareas de razonamiento largo o generacion de codigo complejo; conviene validar las salidas en produccion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no esta especificada, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo base Qwen 3.5 puede tener sus propias condiciones; conviene revisar la licencia del modelo base antes de un uso comercial.
- El recuento de parametros (4B) procede del nombre del modelo y no ha sido verificado por el autor del repositorio; el tamano real de pesos debe confirmarse con los ficheros.
- Las capacidades multimodales y MTP se deducen de las etiquetas y ficheros del repo, pero no estan documentadas en detalle; verificar su funcionamiento antes de depender de ellas.
- Es una cuantizacion de terceros (mradermacher); la calidad puede diferir de los pesos originales, especialmente en cuantizaciones bajas como Q2_K o Q3_K_S.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/IteraCoder-4B-Adaptive-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#IteraCoder-4B-Adaptive-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
