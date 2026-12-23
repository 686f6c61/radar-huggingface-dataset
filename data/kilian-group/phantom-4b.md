# kilian-group/Phantom-4B

## Resumen

Phantom-4B es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por el grupo Kilian (kilian-group), obtenido mediante ajuste fino con aprendizaje por refuerzo (RL) a partir de Qwen3.5-4B. Su propósito es actuar como agente de búsqueda profunda: piensa, lanza consultas con una herramienta sobre MCP, lee resultados con bash en un sandbox y escribe la respuesta final en un fichero. El entrenamiento se realiza en PhantomEnvironments, un entorno de RL compuesto por versiones ficticias de Wikipedia generadas a coste nulo.

El modelo es relevante porque demuestra que el RL en mundos sintéticos puede transferir a benchmarks reales de investigación profunda. Según la model card, el mismo método eleva un modelo de 2B del 4,9% al 44,3% de precisión en BrowseComp, y en el caso de 4B refina la capacidad de búsqueda hasta igualar al agente Deep Research de OpenAI. Se distribuye con licencia Apache 2.0 y pesos en safetensors, y está pensado para ejecutarse dentro del harness pi con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Phantom-4B parte de Qwen3.5-4B y se ajusta con aprendizaje por refuerzo en PhantomEnvironments, un conjunto de entornos ficticios que imitan Wikipedia y que se generan de forma gratuita. El agente se entrena en el harness pi con un bucle de pensamiento, búsqueda mediante herramienta sobre MCP, lectura con bash en un sandbox y escritura de la respuesta en un fichero. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como DPO o RLHF clásico; únicamente indica que el método es RL sobre entornos sintéticos.

La innovación principal es el uso de mundos ficticios como entorno de entrenamiento para agentes de búsqueda, lo que permite generar experiencias de investigación profunda sin depender de la web real. El modelo base Qwen3.5-4B aporta la arquitectura transformer y las capacidades multimodal (image-text-to-text) y de conversación, sobre las que se añade el comportamiento de agente de búsqueda.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación profunda.
- Uso de herramientas (tool calling) mediante MCP para lanzar búsquedas.
- Ejecución de comandos bash en un sandbox para leer y procesar resultados.
- Escritura de la respuesta final en un fichero, como parte del flujo del agente.
- Capacidad multimodal image-text-to-text heredada del modelo base Qwen3.5-4B.
- Comportamiento de agente entrenado específicamente para tareas de búsqueda y síntesis de información.
- Soporte de conversación multi-turno (pipeline text-generation, tag conversational).

## Casos de uso

- Investigación profunda automatizada: el modelo ejecuta ciclos de pensamiento, búsqueda y lectura para responder preguntas complejas que requieren consultar múltiples fuentes, aprovechando su entrenamiento específico en BrowseComp.
- Agente de búsqueda web en producción: integrado en el harness pi con vLLM, puede conectarse a la API de búsqueda de Parallel para resolver consultas de usuarios finales con citas y síntesis.
- Automatización de tareas de documentación técnica: el agente busca en documentación, lee ficheros con bash en un sandbox y redacta resúmenes o informes en un fichero de salida.
- Asistente de análisis competitivo: consulta fuentes dispersas, extrae datos y consolida una respuesta estructurada, aprovechando la ventana de contexto del modelo base (longitud exacta no disponible).
- Evaluación y benchmarking de agentes: sirve como referencia reproducible para medir precisión y coste por pregunta en tareas de búsqueda profunda frente a modelos de laboratorios frontera.
- Generación de respuestas con verificación mediante herramientas: en lugar de responder de memoria, el modelo busca y lee antes de contestar, lo que reduce alucinaciones en dominios factuales.
- Prototipado de agentes de RL: el repositorio phantom-envs permite reproducir el entrenamiento y adaptar el flujo a otros dominios sintéticos.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| BrowseComp | Modelo de 2B (base) | 4,9% de precisión |
| BrowseComp | Phantom-2B | 44,3% de precisión |
| BrowseComp | Phantom-4B | Iguala al agente Deep Research de OpenAI (valor numérico no disponible) |

No se han publicado en la información disponible resultados numéricos adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) para Phantom-4B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.205.751.296 parámetros, en FP16 rondaría los 8,4 GB de pesos (el tamaño del repo es de 8,4 GB), y en cuantizaciones de 8 o 4 bits sería inferior, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; el script de chat sirve el modelo con vLLM sobre una máquina Linux con GPU.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de pesos es plausible en GPUs de 12-16 GB en cuantización, pero no hay dato oficial.
- Opciones de despliegue: vLLM (usado en el script oficial scripts/chat.sh), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phantom-4B | 4,2B | no disponible | Iguala a Deep Research de OpenAI en BrowseComp (según el autor) | Apache 2.0 | Hugging Face (kilian-group/Phantom-4B) |
| Qwen3.5-4B (base) | 4B | no disponible | Base sin RL de búsqueda; precisión en BrowseComp no disponible | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |
| Phantom-2B | 2B | no disponible | 44,3% en BrowseComp | no disponible | no disponible en la información |

No se dispone de datos comparativos con otros agentes de búsqueda de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no documentados en la model card.
- Riesgo de alucinación: el entrenamiento en mundos ficticios puede introducir comportamientos no calibrados con la web real; el autor recomienda usarlo en el harness pi con herramienta de búsqueda para mitigarlo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Caveats para producción: el flujo óptimo requiere el harness pi, un sandbox Linux con bash, una GPU y una clave de la API de búsqueda de Parallel; fuera de ese entorno el rendimiento puede degradarse. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la fecha de creación indicada es 2026-12-23, por lo que se trata de un lanzamiento muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kilian-group/Phantom-4B
- Blog: https://anmolkabra.com/blog/2026/phantom-environments/
- Código: https://github.com/kilian-group/phantom-envs
- Paper: https://arxiv.org/abs/2609.40221
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Harness pi: https://pi.dev
- API de búsqueda Parallel: https://parallel.ai
