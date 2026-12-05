# alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT

## Resumen

Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT es una version cuantizada y empaquetada en formato LiteRT-LM del modelo alexc09/Qwen3.5-0.8B-Tags-Gist-Summary, un ajuste fino del modelo base Qwen3.5 0.8B orientado a una tarea muy concreta: el etiquetado (tagging) y la generacion de resumenes de transcripciones de grabaciones de voz. Lo desarrolla el usuario alexc09 y esta pensado para ejecutarse en telefonos moviles mediante el runtime LiteRT-LM de Google, con un peso de 881 MB en int8 y una ventana de contexto recortada a 4.096 tokens (frente a los 262k del modelo base). El modelo no es un asistente conversacional general: solo esta entrenado para cuatro tipos de peticion relacionados con tags, gists y resumenes.

La relevancia de esta ficha radica en que ejemplifica el patron de despliegue on-device de modelos pequenos especializados: cuantizacion int8 canal a canal, ventana de contexto reducida por restricciones de memoria (2,5 GB en el telefono con 4k frente a 5 GB con 32k), y una interfaz de salida estructurada (JSON para tags, texto plano para resumenes) disenada para integrarse en una app movil. El modelo base Qwen3.5 0.8B aporta la arquitectura subyacente, que incluye capas GatedDeltaNet segun la model card.

El modelo esta entrenado para seis idiomas (ingles, chino simplificado, espanol, frances, japones y coreano) y tambien para leer grabaciones mixtas chino-ingles. Su licencia es Apache 2.0. La model card advierte explicitamente de que no es un modelo de chat general y de que sus resumenes aun no son completamente fiables, con mezcla ocasional de hechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GatedDeltaNet (segun model card); modelo base Qwen3.5 0.8B |
| Parametros totales | 0,8B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (recortado desde 262k del base) |
| Tipos de cuantizacion | int8 canal a canal en capas fully-connected y embedding; capas GatedDeltaNet `in_proj_a`/`in_proj_b` en float |
| Idiomas soportados | en, zh, es, fr, ja, ko; entrenado tambien para chino-ingles mixto |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), fichero int8 de 881.710.304 bytes |
| Runtime | LiteRT-LM 0.19.1 (Android `com.google.ai.edge.litertlm:litertlm-android:0.19.1`), CPU |
| Tamano del repo | 2,7 GB |
| Descargas | 221 |
| Fecha de creacion | 2026-11-26 |
| Fecha de actualizacion | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5 0.8B, que la model card describe con capas GatedDeltaNet (las capas `in_proj_a` e `in_proj_b` se mantienen en float durante la cuantizacion). El ajuste fino se realizo sobre el dataset `alexc09/voice-recording-transcripts-tags-summaries`, con cuatro plantillas de peticion distintas que combinan un mensaje de sistema fijo y un mensaje de usuario con campos dinamicos ({tag_list}, {text}, etc.). El runtime envuelve cada peticion en la plantilla de chat de Qwen3.5 con el modo de razonamiento desactivado (bloque think vacio). Cada peticion es un chat nuevo: el modelo nunca ve peticiones anteriores.

La conversion a LiteRT-LM se hizo con `--cache_length 4096`, lo que fija la ventana de contexto en 4k. El autor probo ventanas mayores: con 32k la latencia por peticion sube de 7 s a 19 s y la memoria de 2,5 GB a 5 GB; con 8k la velocidad es similar pero consume 0,4 GB mas sin mejorar la calidad de los tags. Por eso se quedo con 4k. El fichero incluye 11 tamanos de prefill (1024, 512, ..., 2, 1) y los tokens de parada `<|endoftext|>` (248044) y `<|im_end|>` (248046). El codigo completo del pipeline (datos, entrenamiento, conversion y evaluacion) esta en la carpeta `pipeline/` del repo del checkpoint base. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generacion de tags: dado un transcript (o su resumen) y una lista de tags existentes, selecciona entre 0 y 5 tags de tema y puede sugerir nuevos. Salida en JSON.
- Generacion de gist: escribe un resumen de una sola frase de como maximo 45 caracteres (unos 22 caracteres en chino, japones o coreano).
- Fusion de tags y gists para grabaciones largas: para grabaciones de 1 a 5 horas, etiqueta cada parte de unos 15 minutos y luego lee todas las notas parciales para producir un unico conjunto de tags y un unico gist.
- Resumenes por partes y overview: escribe puntos clave para cada parte de la grabacion y luego un overview con su propio gist.
- Salida estructurada: JSON para tags+gist; texto plano para resumenes (el autor comprobo que el JSON rompia en torno a 1/3 de las veces con resumenes en modelos pequenos).
- Multilingue: entrenado para ingles, chino simplificado, coreano, japones, espanol y frances; tambien para grabaciones mixtas chino-ingles.
- Modo "tag list only": puede restringirse a usar solo tags de la lista del usuario, exactamente como estan escritos. En las pruebas del autor en espanol, japones, coreano y frances, el 97,5% de los tags devueltos en esas peticiones estaban en la lista; 2 de 132 peticiones anadieron un tag que no estaba (la app descarta cualquier tag fuera de la lista).
- No soporta tool calling ni function calling generico, ni agentes multi-paso, ni vision ni audio: solo las cuatro plantillas de peticion para las que fue entrenado.

## Casos de uso

- Etiquetado automatico de grabaciones de voz en una app movil: el modelo recibe el transcript de una grabacion y una lista de tags existentes, y devuelve hasta 5 tags de tema y un gist en JSON. Es adecuado porque el fichero int8 de 881 MB y el contexto de 4k caben en la memoria de un telefono (unos 2,5 GB en pruebas del autor).
- Resumen de reuniones largas por partes: para grabaciones de 1 a 5 horas, el modelo procesa cada bloque de unos 15 minutos (unos 3k tokens de transcript) y luego fusiona los resultados en un unico conjunto de tags y gist.
- Generacion de puntos clave para notas de voz: con la plantilla de key points (hasta 2.400 tokens de transcript por peticion, unos 12 minutos a 150 palabras por minuto), el modelo produce los puntos clave de cada parte y un overview final.
- Organizacion de archivos de audio personales: la app puede usar los tags devueltos para clasificar y buscar grabaciones dentro de la biblioteca del usuario, con la garantia de que el modo "tag list only" mantiene el vocabulario controlado (97,5% de acierto en las pruebas del autor).
- Procesamiento offline en el dispositivo: al ejecutarse con LiteRT-LM en CPU de Android, permite etiquetar y resumir grabaciones sin enviar el audio ni el transcript a un servidor, lo que reduce el riesgo de privacidad.
- Soporte multilingue en una app de notas: el modelo cubre ingles, chino simplificado, espanol, frances, japones y coreano, y lee grabaciones mixtas chino-ingles, lo que permite una unica app para usuarios de esos idiomas.
- Generacion de gists cortos para previsualizaciones: el gist de maximo 45 caracteres sirve como titulo o subtitulo de una grabacion en la interfaz de la app, sin necesidad de un segundo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de latencia y memoria medidos por el autor:

| Medicion | Valor |
|---|---|
| Contexto 4k (configuracion final) | ~7 s por peticion corta; ~2,5 GB de memoria |
| Contexto 8k | velocidad similar; ~0,4 GB mas de memoria; sin mejora en calidad de tags |
| Contexto 32k | ~19 s por peticion corta; ~5 GB de memoria |
| Precision de tags en modo "tag list only" (es, ja, ko, fr) | 97,5% de tags en lista; 2 de 132 peticiones anadieron un tag fuera de lista |

## Requisitos de hardware

- VRAM/memoria estimada: unos 2,5 GB con contexto de 4k; unos 5 GB con contexto de 32k (mediciones del autor en telefono).
- GPU recomendadas: no aplica; el runtime es LiteRT-LM 0.19.1 en CPU de Android (`com.google.ai.edge.litertlm:litertlm-android:0.19.1`).
- Cabe en consumer GPU: no es el objetivo; esta disenado para ejecutarse en telefonos moviles en CPU.
- Opciones de despliegue: LiteRT-LM en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ~7 s por peticion corta con 4k de contexto; ~19 s con 32k. No se detalla throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT (este) | 0,8B | 4.096 | Apache 2.0 | Hugging Face, LiteRT-LM | Especializado en tags/gists/resumenes de voz; on-device |
| Qwen3.5 0.8B (base) | 0,8B | 262k | no disponible en la informacion | Hugging Face | Modelo general; contexto mucho mayor; no especializado |
| LFM2.5 1.2B | 1,2B | no disponible | no disponible | no disponible | Otro modelo de telefono usado por la misma app; el autor senala que su salida JSON para resumenes rompia ~1/3 de las veces |

## Limitaciones y advertencias

- No es un modelo de chat general: solo esta entrenado en las cuatro plantillas de peticion de la app (tags+gist, fusion de tags+gists, key points, overview+gist). Fuera de ellas no cabe esperar un comportamiento fiable.
- Los resumenes no son completamente fiables: la model card advierte de que a veces mezclan hechos.
- Contexto limitado a 4.096 tokens: las transcripciones deben trocearse (unos 3k tokens para tags, unos 2,4k para key points); ampliar el contexto degrada latencia y memoria sin mejorar la calidad.
- Riesgo de anadir tags fuera de la lista en modo "tag list only": 2 de 132 peticiones en las pruebas del autor; la app debe descartar los tags no presentes en la lista.
- El modelo nunca ve peticiones anteriores: cada peticion es un chat nuevo, sin memoria conversacional.
- Sesgos conocidos: no se detallan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5 0.8B, cuyo detalle de licencia no se incluye en la informacion disponible.
- Dependencia del runtime LiteRT-LM 0.19.1 en Android; no hay soporte documentado para otros runtimes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary-LiteRT
- Modelo base (checkpoint): https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary
- Carpeta del pipeline (datos, entrenamiento, conversion y evaluacion): https://huggingface.co/alexc09/Qwen3.5-0.8B-Tags-Gist-Summary/tree/main/pipeline
- Dataset: https://huggingface.co/datasets/alexc09/voice-recording-transcripts-tags-summaries
