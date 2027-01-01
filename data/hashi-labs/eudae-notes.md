# hashi-labs/eudae-notes

## Resumen
Eudae Notes 700M es un modelo de generacion de texto ajustado por Hashi Labs a partir de LiquidAI/LFM2-700M, disenado para una unica tarea dentro de la aplicacion movil Eudae: convertir la transcripcion de una idea dictada en voz alta (hasta unas 300 palabras) en una nota breve compuesta por titulo, puntos y lineas de tareas pendientes. A partir de la version v2, el modelo tambien responde si una idea nueva pertenece a una nota ya existente y genera el titulo de una nota que ha crecido.

El modelo se distribuye unicamente en formato GGUF cuantizado a 4 bits (Q4_0), con un fichero de 446.324.480 bytes por version, pensado para ejecutarse en el procesador del telefono mediante llama.cpp sin salir del dispositivo. Es un modelo pequeno y especializado de 700 millones de parametros, con licencia LFM Open License v1.0 heredada del modelo base y soporte exclusivo de ingles.

Su relevancia practica radica en ser un ejemplo de ajuste fino de un modelo base pequeno para una tarea de estructura de informacion sobre texto hablado, con despliegue 100 % local en Android. No es un modelo de chat general: el propio autor indica que no se ha probado fuera de la aplicacion y que emplea el formato de prompt propio de la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de LiquidAI/LFM2-700M; la model card no detalla la arquitectura) |
| Parametros totales | 700M (segun el nombre del modelo y el ID del base model; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que procesa una idea de hasta unas 300 palabras) |
| Tipos de cuantizacion | Q4_0 (4 bits), unica cuantizacion publicada |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), con limite de uso comercial para empresas grandes |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base, por lo que no hay informacion disponible sobre tipo de transformer, mecanismos de atencion o innovaciones de tipo decodificacion especulativa. Lo que si se documenta es el proceso de ajuste: Hashi Labs entreno adaptadores LoRA en dos etapas y los fusiono en los pesos del modelo base LiquidAI/LFM2-700M; posteriormente convirtio el resultado a GGUF y lo cuantizo a 4 bits con llama.cpp.

Los datos de entrenamiento combinan ideas de ejemplo inventadas con ideas procedentes de datos publicos con licencia abierta: YODAS2 (subtitulos en ingles de videos publicados bajo CC BY), MASSIVE en-US (Amazon, CC BY 4.0) y MS-LaTTE (Microsoft, MIT). Cada idea se empareja con una nota de referencia generada por un modelo de lenguaje mas grande. Para la v2 se anadieron conjuntos de varias ideas correspondientes a una misma sesion, junto con la nota a la que pertenece cada idea. El autor afirma que no se utilizo ningun dato de usuarios de la aplicacion. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de notas estructuradas en ingles a partir de una transcripcion: titulo, puntos y lineas de tareas pendientes.
- Deteccion de pertenencia a una nota existente (v2): indica si una idea nueva deberia anadirse a una nota previa.
- Generacion de titulo para notas que han crecido (v2).
- Procesamiento de ideas individuales de hasta aproximadamente 300 palabras.
- Inferencia local en el dispositivo (Android) con llama.cpp, sin enviar datos a servidores externos.
- Soporte de conversacion en el formato de prompt propio de la aplicacion Eudae.
- No dispone de capacidades documentadas de tool calling, agentes, razonamiento multi-paso, vision, audio o matematicas.

## Casos de uso
- Captura de ideas por voz en movil: el modelo recibe la transcripcion de un dictado breve y devuelve una nota con titulo y puntos, lo que permite cerrar el ciclo de captura sin conexion ni backend en la aplicacion Eudae.
- Organizacion automatica de notas existentes: en v2 el modelo decide si una idea nueva encaja en una nota ya creada, lo que permite mantener un cuaderno estructurado sin intervencion manual del usuario.
- Gestion de tareas pendientes derivadas de dictados: el modelo extrae lineas de to-do a partir de la transcripcion, util para aplicaciones de productividad personal sobre Android.
- Prototipado de asistentes de notas privados: al ejecutarse con llama.cpp en CPU, sirve como base para desarrolladores que quieran experimentar con modelos de 700M ajustados a tareas especificas de estructura de texto sin depender de APIs.
- Generacion de titulos para contenido ya existente: la funcion de titulado de notas crecidas puede reutilizarse en flujos internos donde se acumulan apuntes sin encabezado.
- Estudio de tecnicas de ajuste fino con LoRA y cuantizacion Q4_0: el par de versiones v1/v2 y la documentacion del proceso (LoRA en dos etapas, fusion, conversion GGUF, cuantizacion) lo convierten en una referencia practica para reproducir el pipeline en modelos pequenos.
- Evaluacion comparativa de calidad de reescritura en modelos pequenos: la propia model card aporta una medida de fidelidad semantica (alrededor de 9 de cada 100 puntos con cambio de significado en v2 frente a 10 de cada 100 en v1, segun dos revisores sobre 65 sesiones de prueba), util como referencia para experimentos similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento documentada es la revision cualitativa mencionada en la model card: sobre 65 sesiones de prueba, dos revisores independientes marcaron alrededor de 9 de cada 100 puntos como con cambio de significado en v2 (aproximadamente 10 de cada 100 en v1).

## Requisitos de hardware
- VRAM/almacenamiento: el fichero GGUF Q4_0 ocupa 446.324.480 bytes (aproximadamente 446 MB); el repositorio completo pesa 0,9 GB.
- Tipo de hardware objetivo: CPU de telefono Android mediante llama.cpp, sin GPU dedicada. La model card indica explicitamente que se ejecuta en el procesador del dispositivo.
- GPU dedicadas: no se documentan requisitos ni recomendaciones para GPUs de escritorio o centro de datos. Por el tamano del fichero, el modelo cabe en cualquier GPU de consumo actual, pero el autor no lo ha publicado ni probado en ese escenario.
- Opciones de despliegue: llama.cpp en el dispositivo; el repositorio esta etiquetado con gguf, llama.cpp y on-device, ademas de endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Idiomas | Licencia | Orientacion |
|---|---|---|---|---|---|---|
| hashi-labs/eudae-notes (700M) | 700M (no verificado) | no disponible | GGUF Q4_0 | en | LFM Open License v1.0 | Tarea especifica: notas estructuradas en app Android |
| LiquidAI/LFM2-700M (base model) | 700M | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base generalista del mismo autor original |
| Otras alternativas de 700M ajustadas a tareas de notas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con LiquidAI/LFM2-700M, del que deriva mediante LoRA fusionado y cuantizacion. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Alteracion de significado: al ser un modelo pequeno, puede cambiar quien hizo que, detalles concretos, el tono o anadir tareas pendientes que nadie pidio. Segun la revision del autor, aproximadamente el 9 % de los puntos de v2 (y el 10 % de v1) presento cambios de significado.
- Errores de clasificacion de notas: puede colocar una idea en la nota equivocada o crear una nota nueva cuando ya existia una adecuada. La aplicacion conserva el texto original de cada idea junto a su nota como mitigacion.
- Idioma: solo ingles (etiqueta de idioma en y datos de entrenamiento en ingles); no hay soporte multilingue documentado.
- Alcance: no es un modelo de chat general ni se ha probado fuera de la aplicacion Eudae; usa el formato de prompt propio de la app y esta pensado para ideas de hasta unas 300 palabras.
- Licencia: LFM Open License v1.0, que incluye un limite al uso comercial por parte de empresas grandes. Debe leerse antes de cualquier uso, especialmente comercial.
- Longitud de contexto y arquitectura no documentadas: no se puede planificar un despliegue fuera de la app sin informacion adicional sobre ventana de contexto y comportamiento del modelo base.
- Recuento de parametros sin verificar: el tamano de 700M procede del nombre y del modelo base, no de un recuento comprobado, y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/hashi-labs/eudae-notes
- Modelo base: https://huggingface.co/LiquidAI/LFM2-700M
- Licencia del modelo (fichero LICENSE en el repositorio): https://huggingface.co/hashi-labs/eudae-notes/blob/main/LICENSE
- Fichero cuantizado actual: https://huggingface.co/hashi-labs/eudae-notes/blob/main/eudae-notes-700m-v2-Q4_0.gguf
- Fichero cuantizado v1: https://huggingface.co/hashi-labs/eudae-notes/blob/main/eudae-notes-700m-v1-Q4_0.gguf
