# Aitroll/granite-4.2-8b-berea-GGUF

## Resumen
`Aitroll/granite-4.2-8b-berea-GGUF` es un ajuste fino (QLoRA) del modelo `ibm-granite/granite-4.2-8b` de IBM, adaptado específicamente para tareas de GraphRAG en español con comportamiento estrictamente anclado al contexto. Lo publica el usuario Aitroll y se distribuye en formato GGUF cuantizado a Q4_K_M (5,35 GB) para inferencia 100 % offline con `llama.cpp` en Apple Silicon e iOS.

El modelo no incorpora conocimiento factual en sus pesos: toda la fundamentación proviene del contexto local (SQLite) que se le suministra en tiempo de inferencia. Su entrenamiento busca respuestas concisas, citas exactas con formato `[Libro capítulo:versículo]`, ausencia de meta-referencias y abstención cuando la información no está en el contexto. Es relevante porque ofrece una alternativa ligera y ejecutable en hardware de consumo para pipelines RAG en español con requisitos de trazabilidad.

La ficha se basa únicamente en la información pública disponible del repositorio y de la model card; muchos datos técnicos del modelo base no están detallados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2 8B); adaptación QLoRA con `rank=8` entrenada con `mlx-lm` |
| Parámetros totales | No disponible (el ID indica 8B, dato no verificado en la información proporcionada) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | Español (`es`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`granite-4.2-8b-berea-Q4_K_M.gguf`, 5,35 GB) |

## Arquitectura y entrenamiento
El modelo parte de `ibm-granite/granite-4.2-8b` y se adapta mediante QLoRA con rango 8, entrenado con `mlx-lm`. Posteriormente se fusionan los pesos y se cuantiza a GGUF en formato Q4_K_M. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es el objetivo de entrenamiento: comportamiento RAG estrictamente anclado en español, con respuestas directas y concisas, citas exactas `[Book chapter:verse]`, cero meta-referencias y abstención cuando la respuesta no está en el contexto. Utiliza la plantilla ChatML nativa de Granite 4.2 en modo de respuesta directa, con etiquetas think vacías en el turno del asistente. El modelo no almacena conocimiento externo en los pesos; todo el anclaje factual proviene del contexto SQLite suministrado en inferencia.

## Capacidades
- Generación de texto en español orientada a respuestas concisas y directas.
- Comportamiento RAG estricto: respuestas ancladas al contexto proporcionado.
- Citas con formato `[Book chapter:verse]` para trazabilidad de fuentes.
- Abstención explícita cuando la información no está en el contexto.
- Inferencia 100 % offline con `llama.cpp` en Apple Silicon e iOS.
- Compatible con plantilla ChatML nativa de Granite 4.2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas específicamente; el entrenamiento se centra en RAG de un solo turno.
- Capacidades multilingües: limitadas al español según los metadatos.
- Modo thinking: la model card menciona etiquetas think vacías en modo de respuesta directa.

## Casos de uso
- Asistente de estudio bíblico offline: el modelo responde preguntas sobre escrituras citando `[Libro capítulo:versículo]` a partir de un contexto SQLite local, sin conexión a internet, ejecutándose en un Mac o dispositivo iOS.
- GraphRAG sobre documentación interna: integrado en un pipeline que recupera fragmentos de una base SQLite y los pasa como contexto, el modelo genera respuestas concisas con citas verificables.
- Atención al cliente con trazabilidad: en un sistema donde cada respuesta debe citar la fuente exacta del corpus, el modelo produce respuestas ancladas y se abstiene cuando no hay cobertura documental.
- Verificación de afirmaciones: dado un contexto y una afirmación, el modelo puede comprobar si está respaldada por el corpus y citar la fuente, gracias a su entrenamiento en abstención estricta.
- Despliegue en dispositivos Apple: al estar en GGUF Q4_K_M (5,35 GB), puede ejecutarse en Apple Silicon con `llama.cpp` para aplicaciones de escritorio o móviles sin dependencia de la nube.
- Generación de respuestas con control de alucinaciones: en dominios regulados donde las respuestas deben limitarse al contexto documental, el comportamiento de abstención reduce el riesgo de inventar información.
- Evaluación de pipelines RAG: sirve como modelo de referencia para medir calidad de recuperación, ya que su salida refleja fielmente lo que el contexto contiene.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 5,35 GB; se requiere aproximadamente esa cantidad de memoria más overhead del runtime (no se proporcionan cifras oficiales).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: el formato GGUF y el tamaño (5,35 GB) son compatibles con GPUs de consumo con al menos ~6-8 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: `llama.cpp` (mencionado explícitamente), con soporte para Apple Silicon e iOS; otros runtimes compatibles con GGUF (Ollama, vLLM, TGI) no están documentados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Aitroll/granite-4.2-8b-berea-GGUF | No disponible (ID indica 8B) | No disponible | Apache 2.0 | GGUF Q4_K_M | RAG estricto en español |
| ibm-granite/granite-4.2-8b | No disponible en la información | No disponible | Apache 2.0 | No disponible | Modelo base generalista |
| Otros modelos RAG en español | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base `ibm-granite/granite-4.2-8b`, del que hereda arquitectura y licencia, pero no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el entrenamiento busca minimizarlo mediante abstención estricta, pero no se ofrecen métricas que lo cuantifiquen.
- Limitaciones de contexto o idioma: el modelo está orientado únicamente al español y su comportamiento está diseñado para RAG con contexto suministrado; fuera de ese patrón su rendimiento no está documentado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveat importante: el modelo no contiene conocimiento factual en los pesos; si se usa sin contexto, no debe esperarse respuestas fundamentadas. El autor indica que el anclaje proviene exclusivamente del contexto SQLite en inferencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan benchmarks, latencias ni requisitos de hardware oficiales.

## Enlaces
- Hugging Face: https://huggingface.co/Aitroll/granite-4.2-8b-berea-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
