# haiqian-mit/Prospector-4B-reasoner

## Resumen

Prospector-4B-reasoner es un modelo de lenguaje de 4.000 millones de parámetros derivado de Qwen/Qwen3.5-4B mediante post-entrenamiento con LoRA, orientado a responder preguntas sobre grafos de conocimiento científicos. Lo desarrolla haiqian-mit (MIT) y su función principal es actuar como política agente: en cada turno razona en prosa y emite una llamada a herramienta para recorrer el grafo, hasta un máximo de 20 llamadas por episodio, y termina con una respuesta concisa respaldada por las aristas consultadas.

El entrenamiento se realizó sobre un grafo de fabricación de semiconductores con la plantilla de prompt `agent_v2`, y el modelo transfiere con pesos congelados a grafos de otras tres disciplinas. El repositorio distribuye un único checkpoint con los tres adaptadores LoRA fusionados en el modelo de lenguaje, manteniendo el layout de Qwen3.5-4B, por lo que carga donde cargue el modelo base.

Su relevancia radica en ser un ejemplo compacto y reproducible de razonamiento verificable sobre grafos: el harness compara las aristas citadas en la respuesta final contra las devueltas por las herramientas, lo que permite auditar el razonamiento sin depender de un juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con tres adaptadores LoRA fusionados en el modelo de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la política limita cada turno a 1.024 tokens y el episodio a 20 llamadas a herramienta) |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se sirve en safetensors y es compatible con los formatos que acepta Qwen3.5-4B |
| Idiomas soportados | no disponibles (la model card no los declara; el entrenamiento se realizó sobre preguntas y grafo en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica un post-entrenamiento con LoRA sobre la política, con tres adaptadores que se fusionan en el modelo de lenguaje para producir el checkpoint servido. La política se entrenó bajo la plantilla `agent_v2` sobre un grafo de conocimiento de fabricación de semiconductores: cada turno abre con razonamiento científico en prosa (sin etiquetas think) antes de la llamada a herramienta, y el episodio cierra con una respuesta final concisa.

El bucle de inferencia se ejecuta con decodificación greedy, presupuesto de 20 llamadas a herramienta y 1.024 tokens por turno. La respuesta final incluye una cadena de aristas en JSON que se valida contra las observaciones devueltas por las herramientas mediante una compuerta (`gate_assertion`), de modo que el razonamiento es comprobable. Con los pesos congelados, la política transfiere a grafos de otras tres áreas además de semiconductores (biograph, pfas y matprop según el ejemplo de la model card). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Razonamiento en prosa por turno antes de cada llamada a herramienta, sin etiquetas think.
- Uso de herramientas (tool calling) restringido a operaciones de recorrido de grafo, como `find` por nombre de entidad.
- Recorrido de grafos de conocimiento paso a paso, con un presupuesto configurable de llamadas (20 por defecto).
- Respuesta a preguntas con cadena de aristas justificativa en JSON, verificable contra las observaciones.
- Razonamiento científico aplicado a dominios como fabricación de semiconductores, y transferencia a otros tres campos con pesos congelados.
- Generación de texto conversacional en el formato de chat de la política.
- Capacidad multimodal declarada en los tags del Hub (`image-text-to-text`), heredada de la arquitectura base; la model card no documenta uso de visión en la política.
- No se documentan capacidades de agentes multi-turno fuera del bucle de herramientas del harness, ni soporte multilingüe explícito.

## Casos de uso

- Preguntas sobre grafos científicos de dominio: el modelo localiza la entidad nombrada en la pregunta y explora aristas hacia la respuesta, citando la cadena de aristas que la sustenta. Es adecuado porque el harness valida cada arista contra lo devuelto por las herramientas.
- Auditoría de respuestas en pipelines de conocimiento: la compuerta `gate_assertion` compara las aristas citadas con las observadas, lo que permite marcar respuestas no fundamentadas antes de publicarlas.
- Asistente de consulta para documentación técnica de semiconductores: con el grafo `tsmc` de 8 MB, responde preguntas sobre procesos de deposición, contaminantes y equipos encadenando llamadas `find`.
- Evaluación de políticas agente en investigación: el repositorio incluye adaptadores de papel, filas de entrenamiento y ejecuciones almacenadas, útiles para reproducir experimentos de post-entrenamiento con LoRA sobre un modelo de 4B.
- Despliegue en hardware de consumo para prototipado: al ser un checkpoint de 4B con layout Qwen3.5, puede servirse con MLX en Apple Silicon o con vLLM en GPU NVIDIA, según los drivers del ejemplo.
- Extensión a nuevos dominios de grafo: la transferencia con pesos congelados a biograph, pfas y matprop permite reutilizar la política sin reentrenar, cambiando solo el backend de grafo.
- Integración en flujos de razonamiento verificable: el formato de respuesta final con aristas en JSON facilita el consumo programático por sistemas posteriores que requieran trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 9,3 GB en safetensors (pesos en precisión de entrenamiento); en cuantización de 8 bits rondaría los 5 GB y en 4 bits unos 2,5-3 GB, aunque la model card no publica cifras de cuantización.
- GPU recomendadas: no se especifican en la información disponible; el ejemplo oficial contempla `vllm:` en GPU NVIDIA y `mlx:` en Apple Silicon.
- Cabe en GPU de consumo: por tamaño (4,66B parámetros) es compatible con tarjetas de 8-12 GB en cuantización, aunque no hay confirmación en la documentación.
- Opciones de despliegue: vLLM, MLX (Apple Silicon) y transformers (`hf:`), seleccionables por prefijo del argumento `--model` en el ejemplo; el modelo es `endpoints_compatible` según los tags del Hub.
- Latencia y throughput estimados: no disponibles. La configuración del harness fija decodificación greedy, 1.024 tokens por turno y hasta 20 llamadas a herramienta por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prospector-4B-reasoner | 4,66B | no disponible | Política agente sobre grafos de conocimiento (Qwen3.5-4B + LoRA fusionado) | Apache 2.0 | Hugging Face (haiqian-mit/Prospector-4B-reasoner) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | LLM generalista de texto | no disponible | Hugging Face |
| Otros modelos de 4B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye alternativas específicas de la misma categoría (políticas de razonamiento sobre grafos). Frente a Qwen3.5-4B, Prospector añade la política de recorrido de grafo, la plantilla `agent_v2` y la respuesta con aristas verificables, a cambio de un uso restringido a tareas de consulta sobre grafos.

## Limitaciones y advertencias

- El modelo, por sí solo, emite una única llamada a herramienta y se detiene; requiere el harness del repositorio GitHub para servir las herramientas y cerrar el episodio.
- El entrenamiento se realizó sobre un grafo de semiconductores; el rendimiento en otros dominios depende de la transferencia con pesos congelados, que la model card afirma pero no cuantifica.
- Riesgo de alucinación en las aristas citadas: la compuerta de validación mitiga este riesgo, pero solo si se ejecuta el harness; sin él, las respuestas no son verificables.
- El presupuesto de 20 llamadas a herramienta y 1.024 tokens por turno limita la profundidad de exploración en grafos muy densos.
- No se declaran idiomas soportados; el entrenamiento y los ejemplos están en inglés, por lo que el rendimiento en castellano no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria mínima.
- No hay benchmarks publicados que permitan comparar su rendimiento con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiqian-mit/Prospector-4B-reasoner
- Repositorio de código: https://github.com/lamm-mit/Prospector
- Adaptadores de papel, filas de entrenamiento, ejecuciones y grafo de semiconductores: https://huggingface.co/lamm-mit/Prospector
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
