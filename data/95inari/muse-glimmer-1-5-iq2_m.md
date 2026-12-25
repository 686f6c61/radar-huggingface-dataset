# 95inari/Muse-Glimmer-1.5-IQ2_M

## Resumen

Muse-Glimmer-1.5-IQ2_M es una cuantizacion GGUF en formato IQ2_M del modelo Muse-Glimmer-1.5-30B, publicada por el usuario 95inari. Se trata de una adaptacion no oficial, solo de texto, orientada al rol conversacional romantico en japones entre adultos ficticios y consentidores, con una politica de uso restringida a mayores de 18 anos. El repositorio no contiene solo los pesos: incluye tres personajes (Riko, Mio y Rin) definidos mediante ficheros de texto con perfil y ejemplos de dialogo, junto con vectores de control en GGUF que ajustan el tono de cada uno sobre un unico modelo base compartido.

El modelo procede de una reduccion del Muse-Glimmer 1.5 de 30B (desarrollado por Meta, segun la model card) hasta aproximadamente 23.070.141.952 parametros de pesos completos, segun los metadatos del Hub. El repositorio completo ocupa 8,0 GB, de los cuales 7.978.379.552 bytes corresponden al GGUF principal y unos 827.136 bytes a cada vector de control. La cuantizacion IQ2_M permite ejecutar un modelo de esta escala en equipos de consumo con memoria unificada o RAM abundante, algo relevante para el despliegue local de modelos conversacionales especializados.

Su relevancia actual es doble: por un lado, muestra un patron de personalizacion de modelos mediante control vectors y prompts estructurados sin reentrenamiento; por otro, ejemplifica el ecosistema de cuantizaciones agresivas (2 bits) para llevar modelos de decenas de miles de millones de parametros a portatiles Apple Silicon. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura concreta no disponible; el modelo base es Muse-Glimmer 1.5 30B de Meta) |
| Parametros totales | 23.070.141.952 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_M (GGUF); vectores de control en GGUF |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo como una adaptacion no oficial, solo de texto, del Muse Glimmer 1.5 30B de Meta, reducida a unos 23.000 millones de parametros mediante cuantizacion IQ2_M. No se aportan detalles sobre la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos o si hubo fases de RLHF o DPO. Toda esa informacion debe considerarse no disponible en la documentacion proporcionada.

La innovacion tecnica destacable del repositorio no esta en el entrenamiento sino en el mecanismo de personalizacion: tres vectores de control (uno por personaje) de 827.136 bytes cada uno se cargan sobre el mismo GGUF base, acompanados de ficheros `.txt` con el perfil y tres pares de ejemplo de dialogo por personaje. El launcher incluido (`chat.sh`, `chat.jinja` y scripts `.command` para macOS) aplica esos vectores con una intensidad configurable mediante la variable `GLIMMER_VOICE`. En Apple Silicon, con llama.cpp 1.2.0, ggml 1.3.0, Python 3 y `clang++`, se activa un modo rapido que cachea los primeros 218 tokens del prompt fijo de cada personaje (unos 18,52 MB para los tres) y recompila localmente piezas auxiliares. El modo rapido tambien aplica una supresion de repeticiones de frases cortas en las respuestas de Riko y Rin, excluyendo expresiones fijas como los apelativos o la frase caracteristica de Rin. Los pesos y los vectores de control son los mismos que en el modo normal.

## Capacidades

- Generacion de texto conversacional multi-turno en japones, con formato de chat gestionado por `chat.jinja`.
- Interpretacion de personajes mediante prompt de sistema, ejemplos de dialogo y control vectors: tres perfiles predefinidos (Riko, 24 anos; Mio, 31; Rin, 25).
- Ajuste de intensidad del tono del personaje con `GLIMMER_VOICE` (valor 0 desactiva el vector y usa solo prompt y ejemplos).
- Cambio de personaje sin recargar el modelo en el launcher de macOS mediante los comandos `/riko`, `/mio` y `/rin`, que reinician el historial de conversacion.
- Control de generacion desde la linea de comandos: `/regen` para regenerar, `/clear` para reiniciar la conversacion, `/exit` para salir, `GLIMMER_TOKENS` para limitar la longitud y `GLIMMER_TIMINGS` para mostrar tiempos por respuesta.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub) y con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Rol conversacional en japones de ejecucion local: el repositorio esta disenado para mantener conversaciones de personaje en un equipo personal, cargando el GGUF de 7,98 GB y el vector de control del personaje elegido; es adecuado porque todo el pipeline (prompt, ejemplos, vector y launcher) esta incluido.
- Prototipado de personajes conversacionales: editar los ficheros `characters/*.txt` (primer parrafo como perfil, seguido de pares "interlocutor / respuesta") permite iterar el comportamiento sin reentrenar; util para disenadores de producto que quieran validar tono y estilo antes de invertir en fine-tuning.
- Investigacion sobre control vectors: los tres vectores de 827 KB sobre un mismo modelo base permiten estudiar como un vector de control modifica el estilo de salida y comparar intensidades con `GLIMMER_VOICE`, con una cache de 18,52 MB para los prompts fijos.
- Evaluacion de cuantizacion IQ2_M: sirve para medir la degradacion de calidad de un modelo de 23B a ~2 bits por parametro en una tarea subjetiva y acotada como el dialogo de personaje, comparando con cuantizaciones mayores del mismo modelo base.
- Integracion en aplicaciones de terceros compatibles con GGUF: la model card indica que se puede cargar el GGUF principal en otra aplicacion, usar el `.txt` del personaje como prompt de sistema y anadir el `.gguf` homonimo como vector de control, aunque el formato de chat de cada aplicacion altera las respuestas respecto al launcher incluido.
- Demostraciones de despliegue en Apple Silicon: el repositorio incluye `macos/launch.py` y `macos/chat.cpp` con un modo rapido probado en un Apple M4 con 32 GB de memoria, util como referencia para portar modelos GGUF con control vectors a portatiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero principal mide 7.978.379.552 bytes (unos 7,98 GB); el repositorio completo, 8,0 GB. El autor indica que probo el modelo en un Apple M4 con 32 GB de memoria y que no lo ha probado en una maquina con 8 GB de RAM.
- GPU recomendadas: no disponible. No se citan GPU dedicadas concretas.
- Cabe en GPU de consumo: no confirmado en la documentacion; con un peso de ~8 GB en disco, la viabilidad dependera de la memoria disponible tras cargar el modelo y el contexto, dato no especificado.
- Opciones de despliegue: llama.cpp (`llama-cli` con soporte para Muse Glimmer y control vectors), scripts incluidos `chat.sh`, `chat.jinja` y lanzadores `.command` para macOS; en otras aplicaciones, cargando el GGUF principal y anadiendo el GGUF del personaje como control vector.
- Latencia y throughput: no disponible. El autor menciona que el modo rapido de Apple Silicon reduce el tiempo de espera y que `GLIMMER_TIMINGS=1` muestra los tiempos por respuesta, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-IQ2_M (este) | 23.070.141.952 | No disponible | Rol en japones con control vectors, solo texto, 18+ | Apache 2.0 | GGUF en Hugging Face, llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B-GGUF (modelo base) | 30B (segun nombre) | No disponible | Modelo base generalista del que deriva esta cuantizacion | No disponible en la informacion | GGUF en Hugging Face |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | Misma arquitectura con mayor precision de pesos | Apache 2.0 (heredada) | No disponible |

No se dispone de datos de rendimiento ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: la model card la etiqueta como `not-for-all-audiences` y la restringe a mayores de 18 anos, con rol romantico entre adultos ficticios y consentidores. No es apta para entornos generalistas ni para usuarios menores de edad.
- Unico idioma declarado: japones (ja). No hay evidencia de calidad en castellano ni en otros idiomas.
- Adaptacion no oficial: el repositorio no proviene de Meta y la model card lo declara explicitamente; no hay garantia de soporte ni de correccion de errores por parte del autor del modelo base.
- Licencia Apache 2.0 declarada en el repositorio y en los metadatos del Hub; la model card no detalla restricciones adicionales, por lo que las condiciones de uso comercial dependen de la licencia del modelo base, no verificada en la informacion disponible.
- Cuantizacion IQ2_M: la compresion a ~2 bits por parametro implica perdida de calidad frente a cuantizaciones mayores; no se publican evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: no se documenta ninguna evaluacion; en un modelo conversacional de rol cabe esperar contenido inventado, especialmente fuera de la tematica de los personajes.
- Longitud de contexto no disponible: el launcher reinicia la conversacion al alcanzar el limite de contexto conservando la configuracion del personaje, pero no se indica cual es ese limite.
- Requisitos de memoria no confirmados: el autor no ha probado el modelo en maquinas con 8 GB de RAM y no especifica un minimo probado distinto del Apple M4 con 32 GB.
- El cambio de personaje sin recargar solo esta disponible en el launcher de macOS; en otros entornos hay que reiniciar la aplicacion y el formato de chat de terceros altera las respuestas.
- Repeticiones: el modo rapido del launcher aplica una supresion de repeticiones de frases cortas en las respuestas de Riko y Rin; en modo normal o en otras aplicaciones ese control no existe.
- Los `.gguf` de los personajes (827 KB) no funcionan por si solos: requieren el GGUF principal como base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/95inari/Muse-Glimmer-1.5-IQ2_M
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de personaje: `characters/riko.txt`, `characters/mio.txt`, `characters/rin.txt` (dentro del repositorio del modelo)
- Scripts de arranque: `chat.sh`, `chat.jinja`, `*.command`, `macos/launch.py`, `macos/chat.cpp`, `SHA256SUMS` (dentro del repositorio del modelo)
