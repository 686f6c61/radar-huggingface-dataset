# hao9619/Agents-of-Local-9B-GGUF

## Resumen

Agents of Local · 9B (v1.0.0) es un modelo de lenguaje de 8.953.803.264 parametros derivado de Qwen/Qwen3.5-9B, ajustado y cuantizado por el proyecto comunitario Agents of Local (autor de Hugging Face: hao9619). Su proposito es actuar como agente local de procesamiento de documentos en chino: lee material a traves de herramientas del programa anfitrion, edita Markdown, extrae campos y planifica movimientos de archivos. El propio modelo no accede al sistema de archivos; las llamadas a herramientas las ejecuta el host, y el reconocimiento de documentos escaneados depende de un OCR externo (el proyecto cita RapidOCR).

El modelo se distribuye como un unico GGUF fusionado de Q4_K_M (5.681.013.312 bytes, unos 5,68 GB) adaptado al esquema de tensores de Qwen3.5 en Ollama, con configuracion por defecto de 8192 tokens de contexto, 4096 de generacion maxima y temperatura 0,2. Es relevante porque ofrece un flujo de agente documental totalmente local sobre una GPU de gama media: el proyecto reporta unos 5,5 GB de VRAM en una RTX 4060 con Ollama 0.40.14.

El post-entrenamiento fue ligero: LoRA en BF16 con 1.479 muestras de supervision (2 epocas) y 77 pares de optimizacion de preferencias (1 epoca). La licencia Apache 2.0 del base se mantiene, pero el alcance linguistico declarado es unicamente chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con componentes de atencion lineal (el autor menciona ajuste del layout de tensores de atencion lineal) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens por defecto (configuracion de Ollama del autor) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo fusionado unico, compatible con Ollama) |

## Arquitectura y entrenamiento

Base Qwen/Qwen3.5-9B con 8.953.803.264 parametros. El ajuste se realizo mediante LoRA en BF16 con dos fases: supervision fina con 1.479 muestras durante 2 epocas y optimizacion de preferencias con 77 pares durante 1 epoca. Posteriormente los adaptadores se fusionaron con los pesos base, se cuantizo el resultado a Q4_K_M y se reordeno el layout de los tensores de atencion lineal para que Ollama los cargase correctamente como modelo Qwen3.5. El repositorio no publica los datos de entrenamiento, los pares de preferencia, los logs de conversacion ni los adaptadores por separado.

El modelo esta orientado a flujos de uso de herramientas (tool-use): la model card especifica que el peso no toca el sistema de archivos y que el programa anfitrion (Agents of Local) ejecuta las llamadas a herramientas que el modelo propone. La evaluacion interna del proyecto consistio en 30 tareas ejecutadas en una RTX 4060 con Ollama 0.40.14, contexto de 8192 y RapidOCR: el base resolvio 27 de 30 y el modelo post-entrenado 29 de 30, con unos 5,5 GB de VRAM observados. La unica tarea fallida fue clasificacion de documentos financieros.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino.
- Uso de herramientas y function calling: el modelo propone llamadas que el host ejecuta para leer archivos, editar Markdown, extraer campos estructurados y planificar movimientos de ficheros.
- Planificacion de tareas de varios pasos sobre conjuntos de documentos locales.
- Extraccion y clasificacion de campos en documentos (aunque con el fallo documentado en clasificacion financiera).
- Edicion y reescritura de Markdown.
- Flujo de agente en modo de solo lectura (`--mode read_only`) para uso prudente sobre directorios de prueba.
- Capacidad de reconocimiento de documentos escaneados delegada en un OCR externo (RapidOCR en las pruebas del proyecto).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el pipeline conversacional de Ollama.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Organizacion local de archivos: el modelo propone movimientos y renombrados de carpetas a partir de los metadatos y el contenido que el host le entrega; es adecuado porque las acciones destructivas pasan por la herramienta del programa, que puede pedir confirmacion y mostrar un preview antes de ejecutar.
- Normalizacion de Markdown: reescritura de notas y documentacion en Markdown manteniendo estructura, con temperatura 0,2 para reducir variabilidad en el formato; encaja con el contexto de 8192 tokens para ficheros de tamano medio.
- Extraccion de campos estructurados de documentos administrativos en chino: el agente lee el texto (OCR externo si es escaneado) y produce campos clave-valor; util en pipelines de archivo personal o despacho pequeno, con verificacion humana de valores numericos.
- Clasificacion y etiquetado de lotes documentales: asignacion de categorias antes de archivar; como el propio autor documenta un fallo en clasificacion de documentos financieros, este caso requiere supervision o una regla de revision obligatoria.
- Asistente documental con interfaz conversacional: importado en Ollama (`ollama run local-doc-agent-9b:v1.0.0`) sirve para inspeccionar como el modelo razona sobre un documento antes de conectarlo a las herramientas.
- Automatizacion en entornos sin nube: con 5,68 GB de Q4_K_M y unas 5,5 GB de VRAM, se puede ejecutar en portatil con GPU de 8 GB para tareas internas donde los documentos no deben salir del equipo.
- Integracion en pipelines de CI/CD o agentes de codigo: no es el escenario previsto por el autor; el modelo esta afinado para documentos y el chino, no para codigo en general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida reportada es interna del autor: 29/30 tareas en la evaluacion de 30 preguntas con RTX 4060, Ollama 0.40.14, contexto de 8192 y RapidOCR, frente a 27/30 del base. Es un resultado que incluye la contribucion del host y solo aplica a ese conjunto de tareas historico.

| Evaluacion | Base Qwen3.5-9B | Agents of Local 9B v1.0.0 | Notas |
|---|---|---|---|
| Tareas internas (30) | 27/30 | 29/30 | RTX 4060, Ollama 0.40.14, 8192 contexto, RapidOCR; incluye contribucion del programa anfitrion |

## Requisitos de hardware

- VRAM estimada en inferencia: unos 5,5 GB observados por el autor con el Q4_K_M en 8192 de contexto sobre una RTX 4060. El archivo de pesos ocupa 5.681.013.312 bytes (5,68 GB).
- GPU recomendadas: el proyecto reporta RTX 4060; cualquier GPU con al menos 6 GB libres seria el minimo antes de contar con cache KV adicional. GPUs de datacenter (A100, H100) no estan recogidas en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 4060 de 8 GB segun el propio autor). En 6 GB el contexto de 8192 puede no entrar.
- Despliegue: Ollama (formato y flujo probados por el autor con `ollama create --f Modelfile`). Al ser GGUF, teoricamente compatible con llama.cpp; vLLM y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible mas alla de la mencion al modelo base.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agents of Local 9B v1.0.0 (este) | 8,95B | 8192 | Apache 2.0 | GGUF Q4_K_M en Hugging Face | Solo chino; 29/30 en evaluacion interna |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | no disponible en la fuente | Hugging Face | 27/30 en la misma evaluacion interna |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El autor declara explicitamente que se observan omisiones de lectura, errores de recalculo y entregas incompletas en tareas posteriores mas complejas y con mas fuentes; los numeros, citas y cambios reales en archivos deben verificarse a mano.
- Un caso fallido en la evaluacion interna fue clasificacion de documentos financieros, por lo que ese dominio necesita revision humana.
- Idioma: el tag y la model card declaran unicamente chino; el rendimiento en castellano no esta documentado.
- Las capacidades de agente dependen del programa anfitrion (Agents of Local): sin el, el modelo solo genera texto y propuestas de llamadas.
- El reconocimiento de escaneados requiere OCR externo; el modelo por si solo no lee imagenes.
- Licencia Apache 2.0: permite uso comercial, pero se requiere conservar la licencia y el aviso de cambios. El codigo del proyecto tiene su propia licencia, distinta, en el repositorio de GitHub.
- La model card recomienda, en el primer uso, autorizar un solo directorio de prueba en modo de solo lectura, hacer copia de seguridad antes de movimientos o ediciones masivas y revisar el preview manualmente.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de comunidad ni de pruebas independientes.
- El propio autor indica que el modelo es de primera fase y que los pesos experimentales de la segunda fase no estan incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hao9619/Agents-of-Local-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto: https://github.com/hao9619/Agents_of_Local
- Licencia del codigo del proyecto: https://github.com/hao9619/Agents_of_Local/blob/main/LICENSE
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
