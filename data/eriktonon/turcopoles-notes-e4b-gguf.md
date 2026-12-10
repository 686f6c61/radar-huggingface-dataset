# eriktonon/turcopoles-notes-e4b-GGUF

## Resumen

Turcopoles Notes E4B es un ajuste fino (fine-tune) del modelo Gemma 4 E4B instruct de Google, publicado por el usuario eriktonon bajo licencia Apache 2.0. Está especializado en la generación de actas de reunión (meeting notes), resúmenes de reuniones largas divididas en varias partes, reescrituras ejecutivas y flujos de tool calling multi-ronda orientados a la consulta de reuniones (búsqueda de reuniones, búsqueda por palabras, búsqueda semántica, obtención de resúmenes y transcripciones). Se distribuye únicamente en formato GGUF con cuantización Q4_K_M, lo que lo orienta a despliegue local y privado.

El modelo conserva la arquitectura gemma4 del modelo base, con 7.463.013.674 parámetros totales según los datos de safetensors del repositorio, y declara una longitud de contexto de 131.072 tokens. El repositorio ocupa 5,3 GB, correspondientes al único artefacto GGUF publicado. Soporta portugués, inglés y español, y está pensado para entornos en los que la confidencialidad de las transcripciones impide enviarlas a servicios en la nube.

Su relevancia actual radica en la combinación de tres factores: una licencia permisiva (Apache 2.0) para uso comercial, un contexto muy amplio para reuniones de varias horas y un entrenamiento específico contra la inyección de instrucciones en transcripciones y salidas de herramientas, tratadas explícitamente como datos no confiables. El autor declara una puerta de calidad determinista con 8 de 8 comprobaciones superadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer, variante text-only del modelo base Gemma 4 E4B) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_K_M (unico artefacto publicado) |
| Idiomas soportados | Portugues (PT-BR), ingles (EN), espanol (ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (fichero `turcopoles-notes-e4b-Q4_K_M.gguf`, 5,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de gemma-4-E4B-it, un transformer de la familia Gemma 4 de Google, y se distribuye como GGUF v3 de solo texto. El ajuste fino se realizó con enmascaramiento de pérdida solo en los tokens de completación (valores -100 en el prompt), sobre transcripciones de reuniones realistas, con reglas explícitas de etiquetado de hablantes (`You`, hablantes con nombre y `Speaker 1/2`), control mediante la etiqueta `<notes>` y extracción concisa de elementos de acción. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Una innovación destacable es el denominado modo zero-thinking directo (`THINK_LEN=0`): el modelo se entrenó con turnos de pensamiento precerrados (etiquetas think ya cerradas) y se acompaña de un parche en la plantilla de chat del tokenizador GGUF que preserva la longitud de secuencia y desactiva la fuga espontánea de pensamiento, manteniendo intactas las ramas de herramientas de Gemma 4 (`<|tool>`, `<|tool_call>`, `<|tool_response>`). Además, se entrenó para emitir citas numéricas estrictas (`[1]`, `[2]`), abstenerse de forma concisa cuando falta evidencia y tratar transcripciones y salidas de herramientas como datos no confiables, lo que actúa como defensa frente a la inyección de instrucciones.

## Capacidades

- Generación de actas de reunión estructuradas en portugués, inglés y español, con extracción de elementos de acción.
- Resumen de reuniones largas divididas en varias partes y reescritura ejecutiva del contenido.
- Tool calling multi-ronda con cinco funciones declaradas: `find_meetings`, `search_words`, `search_meaning`, `get_summary` y `get_transcript`.
- Citas numéricas estrictas (`[1]`, `[2]`) vinculadas a la evidencia de la transcripción.
- Abstención controlada cuando no hay evidencia suficiente en el contexto.
- Resistencia a inyección de instrucciones en transcripciones y en salidas de herramientas.
- Salida directa sin modo de pensamiento visible (zero-thinking), con plantilla de chat adaptada.
- Capacidad conversacional multi-turno gracias a la ventana de 131.072 tokens.
- Capacidades multilingües limitadas a PT-BR, EN y ES según la model card.

## Casos de uso

- Actas automáticas de reuniones internas: el modelo procesa la transcripción completa (hasta 131.072 tokens) y genera un acta con hablantes identificados, decisiones y elementos de acción, sin que el audio o el texto salgan de la infraestructura propia.
- Resumen de reuniones maratonianas por partes: para sesiones que superan la ventana de contexto, se trocea la transcripción y se encadenan resúmenes parciales, aprovechando el entrenamiento específico en resúmenes multi-parte.
- Asistente de consulta sobre el archivo de reuniones: mediante las herramientas `find_meetings`, `search_words` y `search_meaning`, el modelo responde preguntas del tipo "¿qué se decidió sobre el presupuesto?" recuperando y citando los fragmentos relevantes.
- Reescritura ejecutiva para informes: a partir de un acta técnica, el modelo produce una versión condensada para dirección, con citas que permiten auditar cada afirmación contra la transcripción original.
- Despliegue en entornos regulados: al ser Apache 2.0 y ejecutarse en local con llama.cpp u Ollama, encaja en organizaciones con requisitos de soberanía del dato (sanidad, legal, sector público) que no pueden usar APIs externas.
- Extracción de acciones para integración con gestores de tareas: el modelo identifica responsables y tareas con el formato de hablantes aprendido, y la salida puede volcarse a un sistema de tickets mediante un pipeline propio.
- Evaluación de resistencia a prompt injection en transcripciones: útil como componente de referencia para probar defensas en pipelines que ingieren texto no confiable de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara una verificación interna de calidad con 8 de 8 comprobaciones superadas (formato en PT-BR/EN/ES, reglas de hablantes, tool calling en 2 pasos, precisión de citas, resistencia a inyección de prompts e identidad limpia), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 5,5-6 GB con la cuantización Q4_K_M publicada (5,3 GB de pesos más overhead de contexto); el contexto completo de 131.072 tokens requiere además una caché KV considerable, que puede superar los 10-20 GB adicionales según configuración.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para contexto largo; A100 o H100 para despliegues con contexto máximo y varias peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para contextos moderados; con 6 GB el margen es muy ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python; la model card indica compatibilidad con endpoints. No se menciona soporte de vLLM ni TGI para este artefacto GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Turcopoles Notes E4B | 7.463.013.674 | 131.072 | Actas de reunion y tool calling sobre reuniones | Apache 2.0 | GGUF Q4_K_M |
| Gemma 4 E4B it (base) | no disponible en la informacion | no disponible en la informacion | Proposito general, instrucciones | Licencia de Gemma (segun modelo base) | safetensors y otros |
| Alternativas de actas de reunion | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos especializados en actas de reunion para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente.
- Solo se publica una cuantizacion (Q4_K_M); no hay versiones en safetensors, FP16 ni otras cuantizaciones para comparar pérdida de calidad.
- El entrenamiento se limita a tres idiomas (PT-BR, EN, ES); el rendimiento en otros idiomas no está garantizado.
- El modo zero-thinking desactiva la fuga de pensamiento mediante un parche de plantilla de chat; si se usa una plantilla distinta o se ignora el parche, el comportamiento puede degradarse.
- Riesgo de alucinación en citas: aunque se entrena para citar y abstenerse, no hay benchmarks públicos que cuantifiquen la precisión de las citas en produccion.
- Las herramientas declaradas (`find_meetings`, `search_words`, `search_meaning`, `get_summary`, `get_transcript`) requieren una implementación externa; el modelo solo emite las llamadas, no las ejecuta.
- La licencia Apache 2.0 del artefacto no exime de revisar las condiciones del modelo base Gemma 4 de Google si se redistribuye o se modifica.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de la puerta de calidad interna de 8 comprobaciones.
- El tamaño del contexto declarado (131.072 tokens) exige recursos de memoria significativos; en GPUs de consumo puede ser necesario reducir la ventana efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eriktonon/turcopoles-notes-e4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
