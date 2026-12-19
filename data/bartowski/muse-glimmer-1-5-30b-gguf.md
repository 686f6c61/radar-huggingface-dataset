# bartowski/Muse-Glimmer-1.5-30B-GGUF

## Resumen
Muse-Glimmer-1.5-30B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs. Se trata de un modelo vision-language de 30.000 millones de parametros (27.854.794.240 pesos segun los metadatos del Hub) construido sobre la arquitectura Muse Glimmer 1.0, con un codificador de percepcion para imagenes y video, orientado a flujos de trabajo agenticos, uso de herramientas y generacion de codigo. Esta version concreta la publica bartowski, un cuantizador conocido de la comunidad, usando llama.cpp (release b13436) con calibracion imatrix.

El modelo resuelve el problema de desplegar un VLM de 30B en hardware local o en servidores modestos mediante cuantizacion GGUF, manteniendo el soporte de tool calling y razonamiento multi-paso. La licencia Apache 2.0 y la compatibilidad con endpoints facilitan su integracion en produccion. Es relevante ahora porque combina entrada de imagen, agentes y decodificacion especulativa en un unico checkpoint de tamano manejable (17,31 GB en Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer 1.0 (vision-language, transformer con codificador de percepcion para imagenes y video) |
| Parametros totales | 30B (27.854.794.240 pesos en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q4_K_M y otras variantes GGUF (repo de 436,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Muse Glimmer 1.0 de Meta Superintelligence Labs. Incluye un codificador de percepcion que procesa imagenes y fotogramas individuales de video; la model card advierte de que el proyector de vision no fusiona informacion entre fotogramas, por lo que el video llega al modelo como imagenes separadas. El checkpoint base tiene 30B de parametros y esta disenado para razonamiento con fuerza configurable (el formato de prompt incluye un parametro "Reasoning strength: 512").

El entrenamiento y la composicion del dataset no se detallan en la informacion disponible. La model card menciona que el modelo usa etiquetas think para el razonamiento privado y define tres destinatarios de mensaje: "self" para razonamiento privado y planificacion de herramientas, "commentary" para actualizaciones intermedias visibles al usuario, y "user" para mensajes que cierran el turno. El formato de prompt incluye una fecha de corte de conocimiento (2026-02-28) y un esquema de tool calling basado en bloques XML con llamadas paralelas emitidas en mensajes consecutivos. La decodificacion especulativa es posible mediante cabezas DFlash-2, aunque la model card indica que esas cabezas no estan incluidas en este repositorio y deben convertirse por separado.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento configurable (etiquetas think).
- Entrada multimodal: texto e imagen mediante archivo mmproj; soporte de video como secuencia de imagenes independientes.
- Tool calling y function calling con esquema JSON, incluidas llamadas paralelas en mensajes consecutivos.
- Flujos agenticos multi-paso con planificacion privada y actualizaciones intermedias al usuario.
- Generacion de codigo y tareas de programacion (el modelo esta orientado a coding y agentic workflows).
- Capacidades conversacionales multi-turno con roles diferenciados (self, commentary, tool, user).
- Decodificacion especulativa mediante drafter DFlash-2 (requiere conversion aparte).

## Casos de uso
- Atencion al cliente automatizada con soporte de imagenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas o fotos, usando el destinatario "commentary" para actualizaciones intermedias y "user" para respuestas finales.
- Agentes de automatizacion de tareas con herramientas: gracias al formato de tool calling con bloques XML y llamadas paralelas, puede invocar APIs (por ejemplo, consulta de precios de acciones) dentro de un bucle agentico de varios pasos.
- Generacion de codigo asistida en pipelines de CI/CD: el modelo puede recibir fragmentos de codigo y descripciones, invocar herramientas de ejecucion o linting y devolver parches, con el razonamiento privado separado del texto visible.
- Analisis de imagenes en flujos documentales: extraccion de informacion de capturas, diagramas o fotos mediante el archivo mmproj, integrado en un backend compatible con endpoints.
- Revision de video por fotogramas: aunque no fusiona informacion entre fotogramas, puede procesar secuencias de imagenes para clasificacion o descripcion frame a frame en tareas de vigilancia o control de calidad.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (17,31 GB) permite ejecutar el modelo con llama.cpp en equipos con 24 GB de VRAM.
- Razonamiento multi-paso con presupuesto de pensamiento: el parametro "Reasoning strength" permite ajustar la profundidad del razonamiento privado segun la tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 17,3 GB en Q4_K_M; 29,6 GB en Q8_0; 55,7 GB en bf16 (mas el archivo mmproj para vision).
- GPU recomendadas: A100 (40/80 GB), H100 para bf16 o Q8_0; RTX 4090 (24 GB) para Q4_K_M con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M; en GPUs de 16 GB no cabe la cuantizacion Q4_K_M completa.
- Opciones de despliegue: llama.cpp (release b13436 usado para cuantizar), Ollama, servidores compatibles con endpoints; el tag endpoints_compatible sugiere integracion con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponible. La decodificacion especulativa con DFlash-2 puede reducir la latencia, pero requiere convertir las cabezas drafter por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | Apache 2.0 | GGUF | Vision-language, agentico, tool calling |
| Modelo base Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | safetensors | Checkpoint original de Meta Superintelligence Labs |
| Alternativas de 30B VLM | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- El proyector de vision no fusiona informacion entre fotogramas: el video se procesa como imagenes independientes, lo que limita tareas que requieren continuidad temporal.
- Las cabezas drafter DFlash-2 para decodificacion especulativa no estan incluidas en el repositorio; hay que convertirlas por separado.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de benchmarks que permitan cuantificarlo.
- El formato de tool calling se parsea con expresiones regulares y el output no es XML valido, lo que exige validacion adicional en produccion.
- La cuantizacion GGUF introduce perdida de precision respecto al bf16; para tareas sensibles conviene Q8_0 o bf16.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base y de los archivos mmproj.
- El repositorio ocupa 436,6 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces
- Hugging Face: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llama.cpp release b13436: https://github.com/ggml-org/llama.cpp/releases/tag/b13436
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
