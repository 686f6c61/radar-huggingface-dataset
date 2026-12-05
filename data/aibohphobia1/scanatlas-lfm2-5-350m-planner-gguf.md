# aibohphobia1/ScanAtlas-LFM2.5-350M-Planner-GGUF

## Resumen

ScanAtlas-LFM2.5-350M-Planner es un ajuste fino del modelo LiquidAI/LFM2.5-350M, desarrollado por el usuario aibohphobia1, orientado especificamente a la planificacion de acciones para el asistente en dispositivo de la aplicacion ScanAtlas. No se trata de un modelo de chat general: espera el prompt y la gramatica JSON propias de la aplicacion y devuelve llamadas a herramientas estructuradas.

El modelo parte de la base LFM2.5-350M de Liquid AI, con 354.483.968 parametros, y ha sido ajustado sobre ejemplos de planificacion de ScanAtlas para cubrir 55 herramientas de la aplicacion en 15 idiomas. Posteriormente se cuantizo a Q4_0 con llama.cpp b11799, lo que reduce el peso del repositorio a aproximadamente 0,4 GB y permite su despliegue en entornos con recursos limitados.

Su relevancia radica en el nicho: demuestra como un modelo de menos de 400 millones de parametros, ajustado y cuantizado, puede resolver una tarea de tool calling cerrada y multilingue con una tasa de acierto del 70% en el conjunto de evaluacion del autor. Esta pensado para ejecucion en dispositivo, aunque la evaluacion publicada se realizo en PC con llama-server y no en telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unica publicada) |
| Idiomas soportados | 15 idiomas (sin listado explicito en la informacion disponible) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM2.5-350M; el ajuste fino hereda la estructura de dicho modelo. Lo que si se documenta es el proceso: se partio de los pesos originales de LFM2.5-350M, se ajustaron sobre ejemplos de planificacion de ScanAtlas y el resultado se cuantizo a Q4_0 con llama.cpp b11799.

El entrenamiento esta orientado a una tarea concreta: generar planes de accion en formato JSON que invocan las 55 herramientas de la aplicacion ScanAtlas. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del ajuste y la cuantizacion.

## Capacidades

- Generacion de planes de accion en formato JSON para las 55 herramientas de la aplicacion ScanAtlas.
- Tool calling / function calling estructurado, condicionado al prompt y a la gramatica JSON de la aplicacion.
- Soporte multilingue: cubre 15 idiomas segun el autor (sin listado explicito disponible).
- Capacidad conversacional declarada en las etiquetas del repositorio (conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No es un modelo de chat general: fuera del prompt y la gramatica de ScanAtlas su comportamiento no esta garantizado.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso generico.

## Casos de uso

- Asistente en dispositivo de ScanAtlas: el modelo recibe el prompt de la aplicacion y devuelve la llamada a herramienta con los argumentos correctos, lo que permite al asistente ejecutar acciones locales sin conexion.
- Enrutamiento de intenciones a herramientas: dado un enunciado del usuario en cualquiera de los 15 idiomas soportados, selecciona la herramienta adecuada entre las 55 disponibles y rellena sus argumentos en JSON.
- Automatizacion de flujos dentro de la app: encadena planes de accion para tareas como escanear, clasificar o registrar elementos, apoyandose en la gramatica JSON para garantizar salida parseable.
- Prototipado de asistentes de dominio cerrado: sirve como referencia de como ajustar un modelo de 350M para una tarea de tool calling acotada con una tasa de acierto medible.
- Despliegue en hardware modesto: al estar cuantizado a Q4_0 y ocupar unos 0,4 GB, puede integrarse en pipelines llama.cpp o llama-server con requisitos de memoria reducidos.
- Evaluacion comparativa de versiones: las builds v2 y v4 permiten a la aplicacion fijar una version concreta y comparar su comportamiento en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tareas correctas (modelo actual) | 2.118 de 3.036 (70%) |
| Tareas correctas (version anterior) | 367 |
| Cobertura de herramientas | 55 herramientas |
| Idiomas evaluados | 15 |
| Entorno de evaluacion | PC con llama-server y prompt de la app |
| Evaluacion en telefono | no realizada |

Una tarea se considera correcta solo cuando la herramienta y los argumentos que la aplicacion necesita son correctos. El autor indica que las tareas en idiomas distintos del ingles no han sido revisadas por hablantes nativos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con cuantizacion Q4_0 y ~354M parametros el peso de los pesos ronda los 0,2-0,3 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente todas; el cuello de botella no sera la memoria.
- Opciones de despliegue: llama.cpp y llama-server (entorno usado por el autor), asi como cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScanAtlas-LFM2.5-350M-Planner | 354.483.968 | no disponible | Tool calling cerrado para ScanAtlas | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-350M (base) | ~350M | no disponible | Modelo general base | LFM Open License v1.0 | Hugging Face |
| Alternativas de tool calling de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos de tool calling del mismo tamano no esta disponible en la informacion proporcionada. La referencia mas directa es el modelo base del que deriva, sobre el que este ajuste anade la especializacion en las herramientas de ScanAtlas.

## Limitaciones y advertencias

- No es un modelo de chat general: espera el prompt y la gramatica JSON de ScanAtlas; su uso fuera de ese contexto no esta garantizado.
- La evaluacion se realizo en PC con llama-server, no en telefono; el rendimiento en dispositivo movil no esta verificado.
- Las tareas en idiomas distintos del ingles no han sido revisadas por hablantes nativos, por lo que la calidad multilingue no esta validada de forma independiente.
- Tasa de error del 30% en el conjunto de evaluacion del propio autor (918 tareas incorrectas de 3.036).
- Riesgo de alucinacion de herramientas o argumentos no contemplados, especialmente fuera de la distribucion de entrenamiento.
- Solo se publica cuantizacion Q4_0, lo que puede degradar ligeramente la precision frente a los pesos sin cuantizar.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de un uso comercial; la model card la etiqueta como "other".
- No se documentan sesgos conocidos ni la composicion del dataset de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aibohphobia1/ScanAtlas-LFM2.5-350M-Planner-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia incluida en el repositorio: LICENSE (LFM Open License v1.0)
