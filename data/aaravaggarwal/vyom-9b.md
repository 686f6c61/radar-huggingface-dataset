# AaravAggarwal/Vyom-9b

## Resumen

Vyom-9b es un modelo de lenguaje de 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) publicado por el usuario AaravAggarwal en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-9B mediante un adaptador QLoRA (PEFT) fusionado en los pesos del modelo original, exportado en precisión de 16 bits. El objetivo declarado es el trabajo con flujos de llamada a herramientas mediante el protocolo MCP (Model Context Protocol): selección de herramientas, generación de argumentos y generación de respuestas a partir de resultados de herramientas.

El modelo se distribuye como una exportación solo de texto: durante el proceso de ajuste y evaluación se cargó Qwen3.5 con la opción `text_only=True`, de modo que el repositorio no incluye las torres de visión ni de audio del modelo original. Por tanto, aunque la etiqueta del pipeline indique image-text-to-text en los metadatos, el artefacto publicado es un modelo causal de lenguaje de texto.

La relevancia de esta ficha es acotada: se trata de un derivado experimental con muy poca tracción (221 descargas, 0 likes en el momento de la consulta), sin model card detallada sobre datos de entrenamiento, sin resultados de benchmarks publicados más allá de una mención a una evaluación preliminar de seis casos sobre un servidor MCP de sistema de ficheros, y sin información sobre idiomas soportados. Es útil como referencia para quien evalúe adaptaciones de Qwen3.5 a tool calling, pero no debe tratarse como un modelo de propósito general validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el repositorio publica pesos fusionados en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | QLoRA / PEFT fusionado en el modelo base |
| Modalidad | solo texto (sin torres de visión ni audio) |
| Tamano del repositorio | 19,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only de aproximadamente 9,65 mil millones de parámetros, si bien la model card no detalla la configuración interna (número de capas, dimensión oculta, mecanismo de atención, uso de atención lineal u otras innovaciones). El ajuste se realizó con QLoRA, es decir, cuantización del modelo base durante el entrenamiento y entrenamiento de adaptadores de bajo rango (PEFT), que posteriormente se fusionaron en los pesos del modelo para producir una exportación autónoma en 16 bits.

No se especifica en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF o DPO, ni la naturaleza exacta de los datos usados para el ajuste a tool calling. La model card únicamente indica que el ajuste se orientó a flujos de llamada a herramientas MCP y que la evaluación se realizó sobre un benchmark pequeño de seis casos con un servidor MCP de sistema de ficheros. La exportación se hizo con `text_only=True`, lo que implica que las capacidades multimodales del modelo base no están presentes en este artefacto.

## Capacidades

- Generación de texto conversacional en formato causal, cargable con transformers.
- Llamada a herramientas (tool calling) orientada a MCP: selección de herramienta, generación de argumentos y generación de respuesta a partir del resultado devuelto por la herramienta.
- Integración con plantillas de chat y formato de prompting de tool calls del modelo base; la precisión depende del servidor MCP, los esquemas de herramientas y la plantilla de chat en tiempo de ejecución.
- Razonamiento multi-paso en la medida en que lo soporte el modelo base; no documentado de forma específica para este derivado.
- Capacidades multilingües: no disponibles.
- Sin visión ni audio: la exportación es solo de texto.
- No se documenta modo thinking, decodificación especulativa ni otras capacidades especiales en la información proporcionada.

## Casos de uso

- Automatización de agentes sobre MCP: el modelo puede seleccionar herramientas de un servidor MCP y construir los argumentos de llamada, integrándose en un bucle de agente que ejecute dichas herramientas y consuma sus resultados.
- Asistentes de sistema de ficheros: encaja en escenarios de listado, lectura y manipulación de ficheros a través de un servidor MCP de filesystem, que es precisamente el dominio del benchmark preliminar del autor.
- Enrutado de herramientas en pipelines internos: dado un catálogo de herramientas y una petición en lenguaje natural, el modelo genera la llamada estructurada correspondiente para su ejecución por un orquestador.
- Generación de respuestas a resultados de herramientas: tras la ejecución de una llamada, el modelo redacta la respuesta al usuario a partir del JSON o texto devuelto por la herramienta.
- Prototipado e investigación en tool calling: sirve como punto de partida experimental para comparar estrategias de prompting y esquemas de herramientas sobre una base Qwen3.5 de 9,65 mil millones de parámetros.
- Evaluación de adaptaciones QLoRA fusionadas: útil para estudiar el efecto del ajuste de bajo rango fusionado en 16 bits sobre el comportamiento de llamada a herramientas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente una evaluación preliminar sobre un benchmark de seis casos con un servidor MCP de sistema de ficheros, sin cifras, sin revisión del benchmark y sin garantías de rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 19,3 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB de VRAM para contexto moderado.
- Cuantización a 8 bits: en torno a 10-11 GB de VRAM para los pesos, viable en GPUs de 16 GB con contexto limitado.
- Cuantización a 4 bits: en torno a 5-6 GB para los pesos, viable en GPUs consumer de 8-12 GB, con degradación de calidad no evaluada para este modelo.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en 16 bits con contexto amplio; RTX 4090 (24 GB) para 16 bits con contexto moderado; RTX 3090/4080 (16-24 GB) para 8 bits; RTX 3060/4060 Ti (8-16 GB) para 4 bits.
- Cabe en GPU consumer: sí, en configuraciones de 4 u 8 bits; en 16 bits requiere 24 GB o más.
- Opciones de despliegue: transformers (soporte de Qwen3.5 requerido), vLLM y TGI si soportan la arquitectura Qwen3.5, llama.cpp/Ollama previa conversión a GGUF (no publicada en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vyom-9b | 9,65 B | no disponible | apache-2.0 | Derivado QLoRA de Qwen3.5-9B, solo texto, orientado a MCP tool calling |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | no disponible en esta ficha | Modelo base; incluye torres de visión y audio que Vyom-9b no exporta |
| Alternativas de 7-9 B para tool calling | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Es un derivado ajustado, no un modelo entrenado desde cero; hereda los sesgos y limitaciones del modelo base Qwen3.5-9B, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tool calling se traduce en selección de herramientas inexistentes o argumentos mal formados.
- La precisión de las llamadas a herramientas depende del servidor MCP, los esquemas de herramientas, los prompts y la plantilla de chat en tiempo de ejecución.
- La exportación es solo de texto: no ofrece comprensión de imagen ni audio, pese a que los metadatos del pipeline indiquen image-text-to-text.
- No hay información sobre idiomas soportados; no debe asumirse cobertura multilingüe más allá de la del modelo base.
- La evaluación publicada es preliminar y de solo seis casos; no hay garantías de rendimiento general ni benchmarks estándar.
- Licencia apache-2.0 en este repositorio, pero debe revisarse y conservarse la licencia y atribución del modelo base Qwen/Qwen3.5-9B antes de redistribuir el derivado.
- Revisar todas las salidas y argumentos de herramientas antes de ejecutar acciones que modifiquen sistemas externos.
- Tracción muy baja (221 descargas, 0 likes) y ausencia de validación comunitaria: no recomendable como componente crítico en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AaravAggarwal/Vyom-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
