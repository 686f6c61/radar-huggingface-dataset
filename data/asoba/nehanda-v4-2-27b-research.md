# asoba/nehanda-v4.2-27B-research

## Resumen

Nehanda v4.2 27B Research es un adaptador LoRA (PEFT) publicado por el usuario asoba sobre el modelo base asoba/nehanda-v4.2-27b, orientado a tareas de investigación profunda (deep research), uso de herramientas (tool use) y flujos agénticos con contexto largo. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,7 GB), no el modelo completo, por lo que su uso requiere descargar y cargar el modelo base de 27B parámetros junto con el adaptador.

El modelo se distribuye bajo licencia apache-2.0, con acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de la descarga. La ficha del repositorio lo etiqueta para generación de texto conversacional, despliegue con vLLM y escenarios de razonamiento multi-paso con llamadas a herramientas.

La relevancia de esta publicación radica en que ejemplifica el patrón actual de especialización de modelos abiertos mediante adaptadores LoRA de bajo coste (0,7 GB frente a decenas de GB del modelo base), lo que permite ajustar capacidades agénticas sin redistribuir pesos completos. No obstante, la información pública disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA/PEFT sobre transformer asoba/nehanda-v4.2-27b) |
| Parametros totales | 27B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (etiqueta "long-context" sin cifra publicada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El repositorio publica un adaptador LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT, diseñado para acoplarse al modelo base asoba/nehanda-v4.2-27b. Los tags del repositorio indican especialización en capacidades agénticas ("agentic"), investigación profunda ("deep-research"), uso de herramientas ("tool-use") y contexto largo ("long-context"). El tamaño total del repositorio es de 0,7 GB, coherente con pesos de adaptador de rango bajo y no con un modelo completo de 27B.

No se ha publicado información sobre la arquitectura interna del modelo base (tipo de atención, normalización, tokenizador), el volumen o composición de los datos de entrenamiento, ni si se emplearon técnicas de alineación como RLHF, DPO o aprendizaje por refuerzo con verificación de herramientas. Tampoco se documentan innovaciones técnicas específicas del adaptador (por ejemplo, decodificación especulativa o atención lineal).

## Capacidades

- Generación de texto conversacional en formato multi-turno, segun el pipeline declarado (text-generation).
- Uso de herramientas y function calling, segun los tags "tool-use" y "agentic".
- Razonamiento multi-paso orientado a agentes, con flujos de investigación profunda ("deep-research").
- Procesamiento de contexto largo, segun la etiqueta "long-context" (longitud exacta no disponible).
- Despliegue compatible con vLLM, segun el tag "vllm".
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Investigación automatizada de fuentes: el adaptador está etiquetado como "deep-research" y puede orquestar búsquedas iterativas y síntesis de resultados con llamadas a herramientas, integrándose en pipelines de generación de informes técnicos.
- Agentes de atención al cliente con acceso a APIs: el soporte de tool calling permite consultar sistemas de ticketing o bases de conocimiento y mantener conversaciones multi-turno con contexto extendido.
- Automatización de tareas de oficina con agentes: planificación y ejecución de secuencias de acciones (lectura de documentos, consulta de calendarios, envío de correos) mediante function calling.
- Asistentes de análisis de código en entornos de desarrollo: el modelo puede invocar herramientas de búsqueda y ejecución para responder preguntas sobre repositorios, aunque no hay benchmarks de código publicados que respalden su rendimiento.
- Sistemas de pregunta-respuesta sobre documentación extensa: la etiqueta "long-context" lo hace apto para resumir y consultar corpus largos, siempre que se valide empíricamente la ventana real de contexto.
- Prototipado de pipelines agénticos con vLLM: al ser un adaptador LoRA, permite servir el modelo base con múltiples adaptadores especializados y conmutarlos en caliente, reduciendo costes de VRAM frente a servir varios modelos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; depende del modelo base de 27B. Como referencia orientativa, un modelo de 27B en precisión BF16 requiere aproximadamente 54 GB solo para pesos, más KV cache; en cuantización de 8 bits rondaría 27-30 GB y en 4 bits unos 15-18 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponibles; por tamaño del modelo base serían necesarias A100 80GB, H100 o configuraciones multi-GPU para BF16.
- GPU de consumo: un modelo de 27B no cabe en RTX 4090 (24 GB) en BF16; en cuantización de 4 bits podría ser ajustado, pero no hay datos oficiales de cuantización publicados.
- Opciones de despliegue: vLLM (etiqueta oficial del repositorio) con soporte de adaptadores LoRA; también PEFT sobre transformers. No se documenta soporte GGUF, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| asoba/nehanda-v4.2-27B-research (este) | 27B base + adaptador LoRA | No disponible | apache-2.0 | Gated | Adaptador PEFT de 0,7 GB para agentes e investigación |
| asoba/nehanda-v4.2-27b (base) | 27B | No disponible | No disponible | No disponible | Modelo base sobre el que se aplica el adaptador |
| Alternativas de 27B agenticas (p. ej. familias Qwen/Llama) | ~27-32B | 32K-128K en versiones recientes | Variables | Abierto o gated | No hay datos de rendimiento comparables publicados para Nehanda |

No se dispone de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- El repositorio no incluye el modelo base; es imprescindible descargar asoba/nehanda-v4.2-27b, cuyo tamaño y requisitos completos no se detallan aquí.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Longitud real de contexto no publicada; la etiqueta "long-context" debe validarse empíricamente antes de usarse en producción.
- Ausencia total de benchmarks: riesgo de alucinación y de calidad inferior a la esperada en tareas de razonamiento o código.
- Sin información sobre datos de entrenamiento, sesgos conocidos ni procesos de alineación.
- La licencia apache-2.0 del adaptador no garantiza que el modelo base tenga la misma licencia; verificar las condiciones de asoba/nehanda-v4.2-27b antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-27B-research
- Modelo base: https://huggingface.co/asoba/nehanda-v4.2-27b
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
