# metanthropic/Arvi-Instruct-4B-2912

## Resumen

Arvi-Instruct-4B-2912 es un modelo de lenguaje causal de 4.000 millones de parámetros desarrollado por metanthropic, construido sobre la arquitectura Qwen3 y distribuido con licencia Apache 2.0. Se trata de la versión actualizada del modo no-thinking de la familia Arvi-4B, orientada a generación de texto conversacional, seguimiento de instrucciones y uso agéntico mediante tool calling. El modelo declara mejoras en razonamiento lógico, matemáticas, ciencia, código, uso de herramientas y cobertura de conocimiento en múltiples idiomas, así como una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha radica en que combina un tamaño de 4B parámetros —desplegable en GPU de consumo y en entornos de inferencia locales— con una longitud de contexto poco habitual en esa escala, lo que lo hace candidato para pipelines de agentes, atención al cliente y procesamiento de documentos largos. No obstante, la información pública disponible es muy limitada: el repositorio registra cero descargas y cero likes en el momento de la consulta, y la model card remite a un correo electrónico personal para detalles de benchmarks y requisitos de hardware en lugar de publicar tablas de evaluación.

El modelo se publica en formato safetensors y es compatible con transformers, vLLM, SGLang y herramientas locales como Ollama, llama.cpp, LMStudio, MLX-LM y KTransformers, según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model basado en Qwen3 (transformer decoder-only con GQA) |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B no-embedding |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con formatos estándar de llama.cpp/Ollama según la model card) |
| Idiomas soportados | No disponible (la model card menciona mejoras en cobertura de conocimiento en múltiples idiomas, sin listado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 8,1 GB) |

Otros datos técnicos declarados: 36 capas y atención con GQA de 32 cabezas para Q y 8 para KV.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal decoder-only correspondiente a Qwen3, con 36 capas y atención grouped-query (32 cabezas de consulta y 8 de clave-valor). El entrenamiento declarado abarca dos fases: preentrenamiento y post-entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se utilizaron técnicas concretas de alineación como RLHF o DPO; la model card solo indica de forma genérica una "mejor alineación con las preferencias del usuario" en tareas subjetivas y abiertas.

Como innovación destacable, el modelo funciona únicamente en modo no-thinking: no genera bloques de etiquetas think en su salida y no requiere pasar `enable_thinking=False`. La model card también afirma capacidades mejoradas de comprensión de contexto largo de hasta 256K tokens, coherente con la ventana nativa declarada de 262.144 tokens.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Seguimiento de instrucciones en tareas generales, subjetivas y abiertas.
- Razonamiento lógico, matemáticas y ciencia (la model card recomienda formatos de prompt específicos para problemas matemáticos y de opción múltiple).
- Generación y comprensión de código.
- Tool calling y function calling, con soporte para servidores MCP y herramientas integradas como código en sandbox.
- Uso agéntico con razonamiento multi-paso mediante OpenAI-compatible API.
- Comprensión de contexto largo (hasta 262.144 tokens nativos, con degradación esperable si se reduce por memoria).
- Capacidades multilingües: la model card menciona mejoras en idiomas, aunque no lista cuáles ni niveles.
- Modo de razonamiento explícito: no disponible; el modelo es solo non-thinking.
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historial extenso gracias a su ventana de 262.144 tokens, lo que permite incluir documentos de producto o políticas completas en el contexto sin truncado agresivo.
- Agentes basados en herramientas: con soporte de tool calling y compatibilidad con MCP, puede orquestar herramientas externas (consulta de APIs, ejecución de código, acceso a ficheros) mediante un endpoint OpenAI-compatible servido con vLLM o SGLang.
- Procesamiento de documentos largos: resumen y extracción de información sobre contratos, informes o bases de código extensas gracias al contexto nativo de 256K tokens, aunque con reducción recomendada a 32.768 en entornos con VRAM limitada.
- Asistente de programación integrado: generación y explicación de código con prompts de chat, desplegable localmente con Ollama o llama.cpp para autocompletado y refactorización en entornos sin acceso a la nube.
- Tutoría matemática y científica: con los patrones de prompt recomendados (`\boxed{}` para respuestas finales, JSON para opción múltiple), puede servir de base para sistemas de evaluación y corrección automática.
- Pipeline de razonamiento en CI/CD: integración como servicio de vLLM con API compatible con OpenAI para tareas de clasificación, extracción y generación de mensajes de commit o documentación dentro de flujos automatizados.
- Despliegue en entornos con restricciones de privacidad: al ser un modelo de 4B con licencia Apache 2.0 y pesos safetensors, puede ejecutarse íntegramente en infraestructura propia sin dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una dirección de correo electrónico para consultar detalles de evaluación, requisitos de hardware y rendimiento de inferencia, pero no incluye tablas comparativas.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 8 GB solo para pesos (4.022M parámetros), más overhead de activaciones y KV-cache; el tamaño del repo (8,1 GB) es coherente con pesos en precisión de 16 bits.
- Cuantización: no se publican cuantizaciones oficiales. La model card indica compatibilidad con Ollama, LMStudio, llama.cpp, MLX-LM y KTransformers, herramientas que suelen disponer de conversión a formatos de 4 y 8 bits, pero los tamaños concretos no están disponibles.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, el modelo cabe en una RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de datacenter como A100 o H100 si se requiere el contexto máximo de 262.144 tokens, cuyo KV-cache con GQA (8 cabezas KV, 36 capas) puede ser considerable; no hay cifras publicadas de VRAM para contexto largo.
- Advertencia de la model card: si aparecen errores de memoria, reducir la longitud de contexto a valores como 32.768.
- Opciones de despliegue: `transformers` (requiere versión igual o superior a 4.51.0; con versiones anteriores se produce `KeyError: 'Arvi'`), vLLM >= 0.8.5 (`vllm serve ... --max-model-len 262144`), SGLang >= 0.4.6.post1 (`python -m sglang.launch_server ... --context-length 262144`), y aplicaciones locales como Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Arvi-Instruct-4B-2912 | 4,0B (3,6B no-embedding) | 262.144 tokens nativos | Apache 2.0 | Sin benchmarks publicados | Hub de Hugging Face, 0 descargas al consultar |
| Qwen3-4B | 4,0B | No disponible en la informacion proporcionada | Apache 2.0 | No disponible | Ampliamente distribuido (modelo base de la arquitectura) |
| Alternativas de 4B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento publicados para Arvi-Instruct-4B-2912, por lo que la comparativa se limita a parámetros, contexto y licencia. La arquitectura declarada (Qwen3) sugiere parentesco técnico con la familia Qwen3-4B, pero no se aportan métricas que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; la model card no incluye sección de sesgos ni de usos prohibidos.
- Riesgo de alucinación: no cuantificado; al no publicarse benchmarks, no hay evidencia objetiva del nivel de factualidad.
- Contexto: aunque se declara ventana nativa de 262.144 tokens, la model card advierte de posibles problemas de memoria y recomienda bajar a 32.768 si aparecen; el rendimiento real en contextos muy largos no está evaluado públicamente.
- Idiomas: no se lista el conjunto de idiomas soportados, solo una afirmación genérica de mejoras multilingües; no es posible verificar calidad por idioma.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales en la información disponible.
- Madurez del proyecto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo día de la ficha (2026-12-28), por lo que se trata de una publicación recién subida sin validación comunitaria.
- Dependencia de versión: requiere `transformers` >= 4.51.0; versiones anteriores fallan con `KeyError: 'Arvi'`.
- Modo de razonamiento: el modelo no genera bloques de etiquetas think; si el caso de uso requiere razonamiento explícito visible, este modelo no lo ofrece.
- Reproducibilidad de benchmarks: no se publican resultados; la model card remite a un correo electrónico personal en lugar de documentación técnica verificable.
- Parámetros de muestreo recomendados por el autor: Temperature 0.7, TopP 0.8, TopK 20, MinP 0, presence_penalty entre 0 y 2 (valores altos pueden causar mezcla de idiomas y degradación), y longitud de salida de 16.384 tokens para la mayoría de consultas.

## Enlaces

- Hugging Face: https://huggingface.co/metanthropic/Arvi-Instruct-4B-2912
- Licencia: https://huggingface.co/metanthropic/arvi-instruct-4b-2912/blob/main/LICENSE
- Contacto indicado en la model card: mailto:ekjotmakhija@gmail.com
- Sitio mencionado en el ejemplo de uso agéntico: https://metanthropiclm.vercel.app/
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
