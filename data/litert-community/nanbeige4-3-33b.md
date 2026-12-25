# litert-community/Nanbeige4.3-33B

## Resumen

Nanbeige4.3-33B en formato LiteRT-LM (int4) es una cuantizacion a 4 bits del modelo base Nanbeige/Nanbeige4.3-33B, empaquetada por la comunidad litert-community para el runtime LiteRT-LM de Google. El objetivo es permitir la ejecucion local del modelo en hardware Apple silicon, concretamente en equipos con 64 GB de memoria unificada como el Apple M5 Max, sin necesidad de GPUs de centro de datos ni de pila CUDA. El modelo original esta disenado por Nanbeige para tareas de agente y razonamiento, con soporte de modo de pensamiento (etiquetas think) activable o desactivable.

La relevancia de esta ficha radica en que traslada un modelo de 33.000 millones de parametros a un portatil mediante cuantizacion int4 y un runtime orientado a dispositivos, con un archivo de 19,2 GB. La contrapartida principal es la ventana de contexto efectiva: mientras el modelo original admite hasta 512K tokens en despliegues con SGLang o vLLM sobre cuatro GPU, esta variante LiteRT-LM limita la conversacion a 4096 tokens compartidos entre pregunta, pensamiento y respuesta.

El modelo es solo de texto, soporta ingles y chino, y se distribuye bajo licencia Apache 2.0. La informacion publicada procede integramente de la model card del repositorio, sin datos de benchmarks ni de evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la informacion disponible; el modelo base es Nanbeige4.3-33B) |
| Parametros totales | 33B (segun el nombre del modelo; no se desglosa en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens en la variante LiteRT-LM int4; el modelo base admite hasta 512K tokens en SGLang o vLLM |
| Tipos de cuantizacion | int4 (archivo Nanbeige4.3-33B_int4.litertlm) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), backend GPU |

Parametros adicionales del manifiesto LiteRT-LM:

| Parametro | Valor |
|---|---|
| Esquema del manifiesto | 0.1.6 |
| Version minima del runtime | LiteRT-LM 0.21.0 |
| Backend por defecto | GPU |
| Capacidad de vision | no |
| Capacidad de audio | no |
| Modo de pensamiento | declarado, con control tipo interruptor |
| Tamano del repositorio | 19,2 GB |

## Arquitectura y entrenamiento

La model card de esta variante no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que el modelo original es Nanbeige4.3-33B, disenado por Nanbeige para tareas de agente y razonamiento, y que recomienda parametros de muestreo distintos segun el uso: top-p 0,95 con temperatura 0,6 para chat y razonamiento, y top-p 0,95 con temperatura 1,0 para agentes y herramientas. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base.

La aportacion de esta variante es exclusivamente de despliegue: cuantizacion a int4 del modelo base y empaquetado en el formato .litertlm para el runtime LiteRT-LM de Google AI Edge. El manifiesto declara un modo de pensamiento con control tipo interruptor, de modo que el modelo razona antes de responder salvo que se desactive. El paquete se ejecuta sobre el backend GPU del runtime, con top_k 1 (greedy) y un presupuesto maximo de 4096 tokens por conversacion. No hay datos disponibles sobre el proceso de cuantizacion, calibracion o perdida de calidad asociada.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de pensamiento (etiquetas think) activable o desactivable mediante ThinkingConfig; el pensamiento se emite en un canal separado del de la respuesta.
- Razonamiento de un solo paso corto: el ejemplo publicado resuelve un problema aritmetico de duraciones con respuesta de "3 horas y 35 minutos".
- Soporte de herramientas (tool calling / function calling): LiteRT-LM admite pasar funciones Python con anotaciones de tipo y docstring a create_conversation mediante tools=[...], ejecuta las llamadas y devuelve los resultados al modelo.
- Conversaciones multi-turno dentro de la misma sesion, reutilizando conversation.send_message_stream.
- No soporta vision ni audio (declarado explicitamente en el manifiesto: vision false, audio false).
- No hay capacidades adicionales anunciadas (embeddings, audio, difusion de imagenes) en la informacion disponible.

## Casos de uso

- Asistentes locales en portatiles Apple silicon: el paquete int4 de 19,2 GB cabe en un Mac con 64 GB de memoria unificada y se ejecuta en la GPU con LiteRT-LM, lo que permite un asistente de texto sin conexion y sin GPUs dedicadas.
- Chat corto y tareas puntuales: con 4096 tokens compartidos entre pregunta, pensamiento y respuesta, el modelo es adecuado para preguntas breves, resumenes de fragmentos pequenos y correcciones rapidas en local.
- Razonamiento aritmetico y logico de una sola pregunta: el ejemplo publicado con un calculo de duracion (9:40 a 13:15) ilustra su uso para problemas simples de matematicas o logica de un solo paso.
- Integracion de tool calling en scripts locales: al aceptar funciones Python con type hints y docstring, permite construir pequenas herramientas locales (calculadoras, consultas a ficheros, formateadores) y devolver los resultados al modelo en una sola conversacion.
- Baterias de evaluacion y pruebas de regresion en local: sirve para validar prompts y flujos con un modelo de 33B en un portatil antes de escalar al modelo original en SGLang o vLLM.
- Prototipado multilingue ingles-chino: util para demos de generacion de texto en estos dos idiomas en entornos sin acceso a nube.
- Nota practica: para trabajo de agente de contexto largo, la model card recomienda usar el modelo original en SGLang o vLLM sobre cuatro GPU, con hasta 512K tokens, en lugar de esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona cifras de rendimiento de inferencia en un Apple M5 Max con 64 GB de memoria, que se resumen a continuacion:

| Metrica | Valor |
|---|---|
| Prompt de 1024 tokens (lectura) | 211 tokens/s |
| Generacion de respuesta | 25,4 tokens/s |
| Memoria usada | 22,2 GB |
| Plataforma probada | macOS 27.3.1, Python 3.14.11, Apple M5 Max 64 GB |
| Backend | GPU (LiteRT-LM 0.21.0) |
| Fecha de ejecucion | 25 de diciembre de 2026 |

## Requisitos de hardware

- VRAM o memoria unificada: 22,2 GB medidos en inferencia con el archivo int4, sobre un equipo con 64 GB; no se informa de uso en equipos con menos memoria.
- GPU recomendada por el autor: Apple M5 Max con 64 GB de memoria, backend GPU de LiteRT-LM.
- GPUs de consumidor en Windows o Linux: no probadas; la model card indica que no se intento con Macs de menos memoria, ni con GPU Linux, ni con Windows.
- CPU: el script de ejemplo admite --cpu, pero la model card indica que run.py no se ejecuto en CPU.
- Opciones de despliegue:
  - LiteRT-LM 0.21.0 o superior (unica opcion soportada por esta variante), instalable con pip install litert-lm==0.21.0.
  - Para el modelo original: SGLang o vLLM sobre cuatro GPU (segun la model card del modelo base), con contexto de hasta 512K tokens.
- Latencia y throughput medidos: 211 tokens/s de lectura de prompt y 25,4 tokens/s de generacion en M5 Max (ver seccion de benchmarks). La model card advierte que la velocidad aun se esta ajustando.
- Presupuesto de pensamiento: el script de ejemplo limita el pensamiento a 1024 tokens para dejar espacio a la respuesta; ampliarlo reduce el espacio disponible para la respuesta.
- El ejemplo usa top_k 1 (greedy) porque el muestreo no se probo con este archivo; para muestrear se indica cambiar sampler_config a top_k 50, top_p 0,95 y temperature 0,6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en esta variante | Backend / entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/Nanbeige4.3-33B (int4) | 33B | 4096 tokens | LiteRT-LM 0.21.0, GPU Apple | Apache 2.0 | Hugging Face, descarga de 19,2 GB |
| Nanbeige/Nanbeige4.3-33B (original) | 33B | hasta 512K tokens (SGLang/vLLM, cuatro GPU) | SGLang, vLLM | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Otras variantes LiteRT-LM de la comunidad litert-community | no disponible | no disponible | LiteRT-LM | no disponible | no disponible |

No hay datos de rendimiento en benchmarks ni de calidad comparada entre la variante int4 y el modelo original en la informacion disponible.

## Limitaciones y advertencias

- Contexto muy reducido: los 4096 tokens se comparten entre pregunta, pensamiento y respuesta; las respuestas pueden cortarse a mitad o devolver errores de entrada si el contexto se llena. En conversaciones multi-turno los pensamientos previos tambien cuentan.
- Pensamiento largo: el script de ejemplo lo corta a 1024 tokens; si se amplia el presupuesto, queda menos espacio para la respuesta. La model card advierte que un razonamiento largo puede dar lugar a respuestas incorrectas.
- Idiomas limitados: solo ingles y chino; no hay soporte declarado de castellano.
- Sin vision ni audio.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de error; el modelo es de texto generativo y no hay datos de alineacion.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero los pesos son una cuantizacion del modelo base Nanbeige4.3-33B; no se detallan en esta ficha condiciones adicionales del modelo original.
- Validacion de hardware limitada: solo se probo en Apple M5 Max con 64 GB, macOS 27.3.1 y Python 3.14.11; no hay pruebas en Linux, Windows, CPU ni otros Macs.
- El muestreo no se probo con este archivo; el script de ejemplo usa top_k 1 por defecto.
- La cache de GPU de LiteRT-LM se desactiva en el ejemplo (cache_dir=":nocache") porque su reutilizacion no se probo en Mac.
- El archivo corresponde a un lanzamiento reciente (creado el 25 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta; se recomienda precaucion en produccion.
- Para trabajo de agente o contexto largo se recomienda el modelo original, no esta variante.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/litert-community/Nanbeige4.3-33B
- Repositorio Hugging Face del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Runtime LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
