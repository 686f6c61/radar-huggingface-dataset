# BCCScripts/scout-1

## Resumen

Scout 1 Studio v5 es un ajuste fino del modelo Qwen3.5-4B orientado especificamente a la asistencia en programacion Lua para modders de RedM, el framework de rol multijugador construido sobre Red Dead Redemption 2. Lo desarrolla BCCScripts y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema acotado: ayudar a redactar scripts Lua, inspeccionar manifiestos de recursos y proponer cambios pequenos sobre proyectos de mods, tareas en las que los modelos generalistas fallan por desconocimiento de las convenciones del framework.

Arquitectura heredada de Qwen3.5-4B (transformer con proyecciones SSM segun los detalles de cuantizacion del autor), con 4.205.751.296 parametros totales y un contexto de evaluacion de 8.192 tokens. Se publica principalmente como GGUF cuantizado en Q4_K_M, pensado para ejecutarse en local dentro del IDE Scout o en cualquier runtime compatible con llama.cpp. El modelo base se encuentra en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.

Su relevancia actual radica en el nicho: es un ejemplo de ajuste fino de dominio muy estrecho (Lua + RedM) sobre un modelo pequeno, con un conjunto de evaluacion propio y trazabilidad de artefactos mediante SHA-256. No es un modelo de proposito general y sus resultados solo son interpretables dentro del arnes de evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B (incluye proyecciones SSM segun el esquema de cuantizacion) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en evaluacion) |
| Tipos de cuantizacion | Q4_K_M (embeddings y salida en Q6_K, atencion y proyecciones SSM en Q8_0) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto principal `scout-1-q4_k_m.gguf`, 3.293.300.896 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.200 millones de parametros con proyecciones SSM (estado espacio) segun se deduce del esquema de cuantizacion aplicado a las mismas. Studio v5 continua el adaptador LoRA de Studio v4 mediante entrenamiento en BF16 con la perdida calculada unicamente sobre los tokens del asistente. La pasada final uso 2.952 ejemplos durante una epoca, de los cuales 1.372 eran respuestas de herramientas generadas por tareas scriptadas ejecutadas contra proyectos desechables. El entrenamiento duro 1.461 pasos con una tasa de aprendizaje de 0,000014.

El adaptador se fusiono con el modelo base y se exporto con llama.cpp b13051 aplicando Q4_K_M a los tensores generales, Q6_K a embeddings y salida, y Q8_0 a atencion y proyecciones SSM. El autor publica los hashes SHA-256 del GGUF, del adaptador final, del dataset de entrenamiento y del codigo del entrenador, lo que permite verificar la procedencia de los artefactos. No se documentan tecnicas como decodificacion especulativa ni attention linear mas alla de lo que aporte el modelo base.

## Capacidades

- Generacion de codigo Lua orientada a RedM: redaccion de scripts, inspeccion de manifiestos de recursos y propuesta de cambios pequenos.
- Respuesta a preguntas sobre manifiestos de recursos (orden de carga de scripts de cliente, comprobaciones previas a cambios).
- Ediciones por etapas con herramientas enfocadas (staged edits), con 8/8 exitos en el arnes del autor.
- Uso de herramientas (tool calling) provisto por la aplicacion anfitriona: acceso a ficheros, herramientas, previsualizaciones y aprobacion no forman parte del modelo.
- Conversacion multi-turno con plantilla de chat embebida en el GGUF.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Redaccion de scripts Lua para mods de RedM: el modelo puede generar fragmentos de codigo a partir de una descripcion, apoyandose en su ajuste especifico sobre convenciones del framework; es adecuado porque Studio v5 mejora de 2/36 a 22/36 en las pruebas de Lua sin herramientas del autor.
- Inspeccion de manifiestos de recursos: dado un manifiesto pegado en el chat, responde que scripts de cliente se cargan primero y que comprobar antes de cambiar el orden; obtuvo 4/4 en la tarea de preguntas sobre manifiestos con herramientas enfocadas.
- Ediciones por etapas en el IDE Scout: el modelo propone cambios pequenos que el usuario revisa y aprueba; logro 8/8 en ediciones por etapas con herramientas enfocadas y 4/8 con la lista completa de herramientas.
- Asistencia integrada en el IDE Scout: al cargarse como GGUF en un runtime llama.cpp compatible con Qwen3.5, sirve como asistente local sin dependencia de servicios en la nube, con acceso a ficheros y previsualizaciones gestionado por la aplicacion anfitriona.
- Prototipado de proyectos de campo y taller en RedM: con herramientas enfocadas obtuvo 11/24 en proyectos de campo y 16/24 en proyectos de taller, lo que lo hace util para borradores que el modder revisa y prueba en un servidor desechable.
- Evaluacion y comparacion de builds: los hashes SHA-256 publicados permiten verificar que una copia local corresponde exactamente a la release studio-v5 antes de comparar resultados entre entornos.

## Benchmarks y rendimiento

Resultados del arnes de evaluacion del autor (intentos exitosos sobre proyectos sinteticos pequenos, cada tarea ejecutada dos veces con semillas distintas). La columna "Previous Scout 1" corresponde a la build anterior bajo las mismas condiciones:

| Tarea | Previous Scout 1 | Studio v5 |
|---|---:|---:|
| Lua sin herramientas | 2/36 | 22/36 |
| Lua con herramientas enfocadas | 2/36 | 21/36 |
| Preguntas sobre manifiestos con herramientas enfocadas | 3/4 | 4/4 |
| Ediciones por etapas con herramientas enfocadas | 0/8 | 8/8 |
| Ediciones por etapas con la lista completa de herramientas | 0/8 | 4/8 |
| Proyectos de campo con herramientas enfocadas | 0/24 | 11/24 |
| Proyectos de taller con herramientas enfocadas | 0/22 | 16/22 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que estas cifras no predicen la precision sobre mods arbitrarios ni establecen compatibilidad con el juego en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 3.293.300.896 bytes (aproximadamente 3,3 GB); con overhead de contexto se recomienda un minimo de 6-8 GB de VRAM para una ventana de 8.192 tokens.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070, RTX 4090); en el segmento profesional, A100 o H100 quedan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: llama.cpp (runtime compatible con Qwen3.5, version b13051 usada para la exportacion), cualquier frontend basado en llama.cpp y el IDE Scout, que descarga el GGUF automaticamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---:|---|---|---|---|
| Scout 1 Studio v5 | 4.205.751.296 | 8.192 tokens (evaluacion) | Lua / RedM | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4.200 millones aprox. | no disponible | Proposito general | no disponible | safetensors y otros |
| Modelos de codigo generalistas de ~4B | no disponible | no disponible | Codigo multilingue | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible: el autor solo compara contra su propia build anterior y no publica resultados en benchmarks estandar que permitan situar el modelo frente a otros de tamano similar.

## Limitaciones y advertencias

- El modelo puede inventar llamadas a API, omitir convenciones del framework o describir una edicion de forma distinta al codigo que ha generado; el autor recomienda revisar siempre el codigo y el diff real.
- Los resultados del arnes de evaluacion se basan en proyectos sinteticos pequenos y no predicen la precision sobre mods arbitrarios ni la compatibilidad con el juego en vivo.
- El contexto de evaluacion es de 8.192 tokens; no se documenta soporte para ventanas mayores.
- Idioma limitado al ingles segun la model card; no se documenta soporte de castellano.
- Riesgo de alucinacion en preguntas sobre manifiestos y en la propuesta de cambios: se recomienda probar en un servidor desechable antes de usar con jugadores.
- La licencia Apache 2.0 se aplica a estos pesos; el modelo base Qwen3.5-4B ha sido ajustado, fusionado y cuantizado, por lo que conviene verificar las condiciones del modelo base para usos comerciales.
- Un fichero con el mismo nombre puede contener pesos distintos; es imprescindible comprobar el SHA-256 antes de comparar resultados.
- Las capacidades de acceso a ficheros, herramientas, previsualizaciones y aprobacion dependen de la aplicacion anfitriona, no del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BCCScripts/scout-1
- Modelo base Qwen3.5-4B (revision usada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Build anterior de Scout 1: https://huggingface.co/BCCScripts/scout-1/tree/64a657a51eb310c4480f5c6b8dde23f2d5ce2a1a
- Licencia Apache 2.0: https://huggingface.co/BCCScripts/scout-1/blob/main/LICENSE
- Repositorio de llama.cpp (runtime de exportacion, build b13051): https://github.com/ggml-org/llama.cpp
