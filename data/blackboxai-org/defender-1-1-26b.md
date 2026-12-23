# blackboxai-org/defender-1.1-26b

## Resumen

defender-1.1-26b es un modelo de lenguaje de 26.000 millones de parámetros desarrollado por blackboxai-org, orientado a ingeniería de software, comprensión de código y tareas de ciberseguridad. Está construido sobre el modelo base Inkling-26B y se distribuye en formato safetensors con cuantización de 8 bits mediante ModelOpt, con un tamaño de repositorio de 20,2 GB. Su foco principal es el análisis de vulnerabilidades y el razonamiento de seguridad, con soporte declarado para generación de código, revisión y depuración.

El dato más destacado de su model card es el resultado reportado en CWE-Bench: un 53 % de acierto frente al 38 % del modelo base antes del post-entrenamiento, lo que supone una mejora de 15 puntos porcentuales atribuida al ajuste posterior. En la tabla de clasificación de CWE-Bench que transcribe la propia model card (Pass@1 sobre 100 tareas públicas, con el harness `opencode`), el modelo ocupa el puesto 19 con ese 53,0 %.

La relevancia de esta ficha es limitada por la escasez de información verificable: la model card no especifica licencia, idiomas, longitud de contexto, arquitectura interna ni detalles del entrenamiento, y el propio autor advierte de que los resultados son reportados y no reproducidos de forma independiente. Además, el modelo registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción prácticamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag de repositorio: `inkling2_loop`; el autor no describe la arquitectura) |
| Parametros totales | 26.000 millones (según model card; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (tag `8-bit`, `modelopt`); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Inkling-26B |
| Tamano del repositorio | 20,2 GB |
| Fecha de creacion | 22 de diciembre de 2026 |
| Ultima actualizacion | 23 de diciembre de 2026 |
| Descargas / likes | 0 / 1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los únicos indicios son el tag de repositorio `inkling2_loop`, que sugiere una variante o técnica denominada "loop" asociada al linaje Inkling, y la referencia a que el modelo deriva de Inkling-26B mediante un proceso de post-entrenamiento. No se especifica si se trata de un transformer denso convencional, de una arquitectura híbrida o de un modelo con mecanismos de atención lineal, ni se detalla el número de capas, cabezas de atención o dimensiones ocultas.

Tampoco hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF, DPO u otros métodos de alineación. El único dato de entrenamiento disponible es la mejora reportada en CWE-Bench tras el post-entrenamiento (de 38 % a 53 %), sin que se especifiquen los datos, la metodología ni el número de muestras utilizados en esa fase. La cuantización a 8 bits se realizó con ModelOpt, según los tags del repositorio.

## Capacidades

- Comprensión de código: análisis de código fuente, lógica de programa y estructura del software.
- Análisis de vulnerabilidades: identificación de debilidades asociadas a Common Weakness Enumerations (CWE).
- Razonamiento de seguridad: evaluación de patrones de código inseguro y de sus implicaciones.
- Generación y modificación de código con atención a la corrección del software.
- Ingeniería de software: depuración, revisión de código, flujos de desarrollo seguro y análisis automatizado de calidad.
- Investigación y educación: apoyo a investigación defensiva de seguridad y asistencia en codificación segura.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; la evaluación se realizó con el harness `opencode`, lo que implica algún grado de uso agéntico, pero el autor no lo documenta.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Revisión de código en pipelines de integración continua: el modelo puede analizar pull requests y señalar patrones inseguros antes de la fusión, aprovechando su orientación a CWE y su resultado reportado de 53 % en CWE-Bench como indicador orientativo de detección.
- Análisis estático asistido de vulnerabilidades: integrado en herramientas de análisis de repositorios, puede priorizar hallazgos y explicar el razonamiento de seguridad detrás de cada debilidad detectada, siempre con validación humana posterior.
- Asistencia a desarrolladores en codificación segura: generación de parches y reescritura de fragmentos de código con correcciones orientadas a evitar clases de vulnerabilidad conocidas.
- Depuración y comprensión de código heredado: el modelo está orientado a analizar lógica de programa y estructura de software, lo que resulta útil para documentar o auditar bases de código sin documentación.
- Formación en ciberseguridad defensiva: uso educativo para explicar patrones de código inseguro y sus implicaciones, con supervisión de un instructor.
- Triage de informes de seguridad: apoyo a equipos de seguridad en la clasificación inicial de debilidades reportadas, contrastando con categorías CWE, con revisión humana obligatoria antes de cualquier acción.
- Auditoría de dependencias de terceros: análisis de código de proveedores para detectar debilidades potenciales antes de su adopción, aplicando las salvaguardas que el propio autor recomienda.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y son resultados reportados por el autor, no verificados de forma independiente.

| Evaluacion | Resultado |
|---|---|
| CWE-Bench antes del post-entrenamiento (Inkling-26B) | 38 % |
| CWE-Bench defender-1.1-26b | 53 % |

Clasificación de CWE-Bench transcrita por el autor (Pass@1 sobre 100 tareas públicas, a fecha de 16 de diciembre de 2026, harness `opencode`):

| Puesto | Modelo | Harness | Pass@1 |
|---:|---|---|---:|
| 1 | Gemini Titanium | Antigravity | 83,5 % |
| 2 | Claude Fable 5.2 | Claude Code | 78,5 % |
| 3 | Gemini 4 Neon | Antigravity | 74,8 % |
| 4 | GPT-6.3 Astra | Codex | 74,0 % |
| 5 | Gemini 4 Carbon | Antigravity | 70,5 % |
| 6 | Gemini 4 Hydrogen | Antigravity | 69,5 % |
| 7 | Gemini 4 Argon | Antigravity | 67,8 % |
| 8 | Claude Opus 5.5 | Claude Code | 67,3 % |
| 9 | GPT-6.2 Astra | Codex | 67,0 % |
| T10 | MiniMax-M4 (max) | Claude Code | 66,5 % |
| T10 | GPT-6.2 Sol | Codex | 66,5 % |
| 12 | GPT-6.1 Terra | Codex | 65,0 % |
| 13 | Muse Wonder | opencode | 64,8 % |
| T14 | Hy4 | Claude Code | 63,8 % |
| T14 | GPT-6 Astra | Codex | 63,8 % |
| 16 | Claude Sonnet 5.5 | Claude Code | 61,2 % |
| 17 | DeepSeek-V4.1-Flash (1017) | opencode | 57,0 % |
| T18 | Grok 4.7 | opencode | 55,5 % |
| T18 | Amazon Ergo 1.0 | opencode | 55,5 % |
| 19 | defender-1.1-26b | opencode | 53,0 % |
| 20 | Hy4 Preview | opencode | 52,0 % |
| 21 | GLM-5.4 | opencode | 49,8 % |
| 22 | GPT-5.6 Cyber | Codex | 49,0 % |
| 23 | MiniMax-M3.1-Flash (max) | Claude Code | 47,8 % |
| 24 | Mistral Large 4 | opencode | 46,3 % |
| 25 | Qwen3.8-Max (0902) | opencode | 45,0 % |
| 26 | GLM-5.3 | opencode | 44,0 % |
| 27 | Kimi K3.1 Pro | opencode | 41,5 % |
| — | Inkling-26B | opencode | 38,0 % |

El autor reconoce explícitamente que no se han especificado la versión exacta de CWE-Bench, el split de evaluación, la metodología y criterios de puntuación, la configuración de inferencia, la configuración de prompting y uso de herramientas, el número de muestras evaluadas, comparativas adicionales más allá del 38 % previo al post-entrenamiento, ni resultados de replicación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa a partir del tamaño del repositorio (20,2 GB en pesos safetensors cuantizados a 8 bits) y de los 26.000 millones de parámetros declarados, la carga en memoria de los pesos rondaría los 20 GB, a los que habría que sumar el espacio para la caché KV y los buffers de ejecución. Esta estimación no procede de datos del autor.
- GPU recomendadas: no disponible. Por el volumen de pesos en 8 bits, serían necesarias GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090 o A6000) para cargar el modelo sin offloading, y GPU de centro de datos (A100, H100) para despliegues con contexto largo o concurrencia.
- ¿Cabe en GPU de consumo? No disponible de forma verificada; en principio encajaría en tarjetas de 24 GB o más solo si la cuantización de 8 bits es la única versión disponible y el contexto se mantiene corto.
- Opciones de despliegue: no disponible. La model card no menciona vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime, ni se publican versiones GGUF. Dado que solo se distribuyen pesos safetensors en 8 bits, el despliegue requeriría un framework compatible con safetensors y con la cuantización de ModelOpt.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La model card incluye una tabla de CWE-Bench con modelos de la misma categoría de evaluación (análisis de vulnerabilidades sobre código), aunque no se dispone de sus especificaciones de parámetros, contexto ni licencia. La comparación se limita, por tanto, al resultado reportado en esa evaluación y al harness empleado.

| Modelo | Pass@1 en CWE-Bench (reportado) | Harness | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| defender-1.1-26b | 53,0 % | opencode | 26.000 millones | No disponible | No disponible |
| Inkling-26B (modelo base) | 38,0 % | opencode | No disponible | No disponible | No disponible |
| DeepSeek-V4.1-Flash (1017) | 57,0 % | opencode | No disponible | No disponible | No disponible |
| Grok 4.7 | 55,5 % | opencode | No disponible | No disponible | No disponible |
| Amazon Ergo 1.0 | 55,5 % | opencode | No disponible | No disponible | No disponible |
| GLM-5.4 | 49,8 % | opencode | No disponible | No disponible | No disponible |
| Mistral Large 4 | 46,3 % | opencode | No disponible | No disponible | No disponible |

La comparación con alternativas de código abierto del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede no identificar determinadas vulnerabilidades y de que puede generar evaluaciones de seguridad incorrectas o incompletas, incluyendo falsos positivos y falsos negativos.
- El rendimiento puede variar según el lenguaje de programación y la categoría de vulnerabilidad; no se documenta el desglose por lenguaje ni por CWE.
- El propio autor señala que el rendimiento en benchmarks puede no traducirse directamente en eficacia real en seguridad, y que se requiere validación independiente antes de desplegar el modelo en entornos críticos de seguridad.
- Los resultados de CWE-Bench son reportados y no verificados ni reproducidos de forma independiente. No se especifican versión del benchmark, split, metodología, configuración de inferencia, prompting, uso de herramientas ni número de muestras.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido. Esto supone un bloqueo para cualquier despliegue en producción hasta que el autor publique los términos.
- Idiomas no disponibles: no se puede asumir soporte multilingüe ni siquiera para español.
- Longitud de contexto no disponible: impide planificar casos de uso que dependan de ventanas largas, como análisis de repositorios completos.
- Arquitectura y datos de entrenamiento no documentados: no es posible evaluar sesgos conocidos ni la composición del dataset, por lo que el riesgo de sesgo es indeterminado.
- El modelo está orientado a ciberseguridad defensiva; el autor recomienda aplicar salvaguardas al evaluar vulnerabilidades en software y sistemas de terceros.
- Adopción prácticamente nula (0 descargas, 1 like) y fecha de publicación muy reciente: no existen informes de la comunidad sobre comportamiento en producción.
- El tag `inkling2_loop` sugiere posibles mecanismos de bucle o iteración en la generación, pero no hay documentación que explique su implicación en latencia o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blackboxai-org/defender-1.1-26b
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código, demos o páginas de documentación del autor.
