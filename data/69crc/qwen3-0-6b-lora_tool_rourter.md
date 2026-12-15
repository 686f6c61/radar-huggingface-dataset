# 69crc/Qwen3-0.6B-LoRA_Tool_Rourter

## Resumen

Qwen3-0.6B Router Student es un clasificador de enrutamiento de 0,6B parámetros desarrollado por el usuario 69crc, obtenido mediante destilación de un profesor de 27B (denominado Qwen3.8-27B en la model card) especializado en tareas de routing. No es un modelo de chat general: no genera texto para el usuario, sino que emite exactamente un objeto JSON por turno eligiendo entre tres acciones (`answer`, `call` o `clarify`). Su propósito es sustituir a un clasificador basado en palabras clave dentro de un agente que usa herramientas, aportando una política aprendida capaz de gestionar ambigüedad, routing biomédico y detección de datos en vivo.

El modelo se construye como un adaptador LoRA sobre Qwen/Qwen3-0.6B, con el checkpoint fusionado en safetensors y una cuantización Q8_0 en GGUF para `llama.cpp`. Según la model card, alcanza más del 91,3 % de acuerdo con el profesor en una batería de 943 prompts, frente al 53 % del clasificador por palabras clave al que reemplaza, con una latencia de aproximadamente 0,3 s por turno en Q8_0 sobre `llama-server`.

Su relevancia actual radica en que permite delegar la decisión de enrutamiento a un modelo sub-1B barato y rápido, liberando al modelo principal del agente de pagar varios segundos de latencia por turno en la misma GPU. La licencia es Apache 2.0 y el repositorio ocupa 3,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con adaptador LoRA fusionado; clasificador de routing que emite JSON |
| Parametros totales | 0,6B (modelo base Qwen/Qwen3-0.6B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF `student_q8.gguf`); safetensors en precisión del checkpoint fusionado |
| Idiomas soportados | inglés (etiqueta `en` en la model card; campo de idiomas de HF no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF fusionado) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y se entrena mediante destilación desde un profesor de 27B utilizado exclusivamente como router. El resultado se empaqueta como adaptador LoRA que posteriormente se fusiona en un checkpoint de `transformers`, y se publica además una versión cuantizada Q8_0 en GGUF para `llama.cpp`. La tarea es de clasificación estructurada: dado un turno de usuario, contexto previo opcional y una lista `available_tools`, el modelo debe emitir un único objeto JSON con la forma exacta de una de las tres acciones, sin prosa ni bloques de código.

La política de decisión aprendida durante la destilación sigue un orden explícito: primero comprobación de ambigüedad (si no hay referente enlazable, emitir `clarify`, salvo que un turno previo o `available_context` ya lo haya fijado); después comprobación de datos en vivo (precios, clima, clasificaciones, cargos, términos como "current", "latest", "today"), que se enruta a `brave_search` salvo que el tema sea biomédico, en cuyo caso va a `pubmed_search`; el vocabulario médico tiene prioridad sobre la comprobación temporal; las operaciones de código y ficheros se enrutan a herramientas específicas (`read_file`, `edit_file`, `write_file`, `list_dir`, `search_codebase`, `grep_with_context`, `run_terminal_command`); y el resto de consultas (definiciones, hechos históricos, principios científicos, resultados matemáticos) se responden con `answer`. La model card menciona un registro de 30 herramientas esperadas por el bucle del agente, aunque el README proporcionado solo detalla parcialmente las categorías de recuperación e investigación y de código y ficheros.

## Capacidades

- Clasificación de intención en tres acciones: `answer`, `call` y `clarify`, con salida JSON estricta y sin texto adicional.
- Selección de herramienta entre las suministradas en `available_tools`, con generación de `args` que debe validar contra el esquema de parámetros de la herramienta elegida.
- Detección de ambigüedad y formulación de una pregunta de aclaración corta cuando el referente no es resoluble.
- Detección de consultas que requieren datos en vivo y enrutamiento a búsqueda web (`brave_search`).
- Enrutamiento biomédico prioritario a `pubmed_search` ante enfermedades, síndromes, fármacos, mecanismos de acción o términos de neurociencia, psiquiatría, oncología, cardiología e inmunología.
- Enrutamiento de operaciones de código y ficheros a herramientas específicas de lectura, edición, escritura, listado, búsqueda en código y ejecución en terminal.
- Soporte de tool calling y function calling en el sentido de elegir la herramienta y construir sus argumentos.
- Uso en agentes multi-paso como capa de decisión previa al modelo principal.
- Capacidad multilingüe: no disponible (etiqueta de idioma `en`).
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Enrutamiento previo en agentes con herramientas: el modelo recibe el turno del usuario y la lista de herramientas disponibles y devuelve `{"action": "call", "tool": ..., "args": ...}`, permitiendo al agente padre identificar el grupo de herramientas aplicable y exponer al modelo principal solo el subconjunto relevante. Es adecuado porque sustituye un clasificador por palabras clave con una política aprendida que alcanza más del 91,3 % de acuerdo con el profesor.
- Gestión de peticiones ambiguas en asistentes conversacionales: ante fragmentos como "More." o "Try that.", el modelo emite `clarify` con una pregunta corta, evitando que el modelo principal invente un referente. Es adecuado porque la política aprendida incluye una comprobación explícita de ambigüedad que el clasificador por palabras clave no realizaba.
- Enrutamiento de consultas biomédicas: cualquier consulta con terminología médica se dirige a `pubmed_search` incluso si incluye modificadores temporales como "latest", lo que resulta útil en asistentes de investigación clínica donde la búsqueda web genérica daría resultados menos fiables.
- Detección de consultas que requieren datos en vivo: precios, clima, clasificaciones deportivas, cargos públicos o noticias se enrutan a búsqueda web, evitando que el modelo principal responda con conocimiento desactualizado.
- Automatización de operaciones sobre código: peticiones como leer un fichero, editar una línea o ejecutar un comando se enrutan a las herramientas correspondientes (`read_file`, `edit_file`, `run_terminal_command`, etc.), integrándose en asistentes de desarrollo o pipelines de CI/CD.
- Reducción de latencia y coste en despliegues con GPU compartida: al ejecutarse en `llama-server` con Q8_0 a aproximadamente 0,3 s por turno, el routing deja de competir con el modelo principal por la misma GPU, lo que permite escalar agentes con presupuesto de latencia ajustado.
- Filtrado previo de consultas que no necesitan herramientas: definiciones, hechos históricos, principios científicos y resultados matemáticos se clasifican como `answer`, evitando llamadas innecesarias a búsqueda o recuperación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo con el profesor (batería de 943 prompts) | 91,3 % o más |
| Clasificador por palabras clave sustituido | 53 % de acuerdo |
| Latencia por turno en Q8_0 sobre `llama-server` | aproximadamente 0,3 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 0,6B parámetros y el repositorio ocupa 3,6 GB, pero la model card no publica cifras de VRAM. La cuantización Q8_0 reduce el peso respecto al checkpoint en safetensors.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (0,6B), es razonable esperar que quepa en GPU de consumo, pero la información proporcionada no lo confirma.
- Cabe en GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: `transformers` con el checkpoint safetensors fusionado; `llama.cpp` / `llama-server` con el GGUF Q8_0 (`student_q8.gguf`). La model card indica `inference: false` en los metadatos.
- Latencia y throughput estimados: aproximadamente 0,3 s por turno en Q8_0 sobre `llama-server`; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B Router Student (este modelo) | 0,6B | no disponible | 91,3 %+ de acuerdo con el profesor en 943 prompts; ~0,3 s/turno en Q8_0 | apache-2.0 | Hugging Face (safetensors y GGUF) |
| Profesor Qwen3.8-27B (router) | 27B | no disponible | preciso pero con varios segundos de latencia por turno en la misma GPU | no disponible | no disponible |
| Clasificador por palabras clave | no aplica | no aplica | 53 % de acuerdo con el profesor; no emite `clarify` | no disponible | implementación propia |

No se dispone de datos de otros modelos comparables de la misma categoría (clasificadores de routing sub-1B) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: no genera texto para el usuario y su salida debe ser exactamente un objeto JSON; usarlo fuera de esa tarea produce resultados no previstos.
- La model card advierte de que la selección de herramienta es una decisión de routing y no implica que la herramienta elegida se ejecute directamente; el agente padre debe implementar las funciones y sus esquemas JSON.
- Para reproducir el comportamiento descrito se necesita implementar las 30 herramientas esperadas por el bucle del agente y sus esquemas; la model card solo detalla parcialmente el registro.
- El modelo está entrenado y etiquetado para inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está publicada, lo que limita la planificación de conversaciones largas.
- El acuerdo con el profesor es del 91,3 % o más, lo que implica que aproximadamente un 8,7 % de las decisiones puede diferir de la política del profesor.
- Riesgo de alucinación en `args`: la model card exige que los argumentos validen contra el esquema de la herramienta, por lo que el agente debe validar la salida antes de ejecutar cualquier acción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3-0.6B tiene su propia licencia que debe verificarse.
- El recuento de parámetros de 0,6B procede del nombre del modelo base y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El repositorio ocupa 3,6 GB, un tamaño desproporcionado para un modelo de 0,6B, lo que puede deberse a artefactos adicionales no detallados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/69crc/Qwen3-0.6B-LoRA_Tool_Rourter
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper referenciado en los tags (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
