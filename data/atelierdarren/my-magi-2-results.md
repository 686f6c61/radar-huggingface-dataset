# AtelierDarren/My-MAGI-2-results

## Resumen
My-MAGI-2-results no es un modelo en si, sino un repositorio de videos generados por el autor AtelierDarren con MAGI-2, un modelo de generacion de video de tipo diffusion/autoregresivo ejecutado en ComfyUI sobre un PC domestico con una RTX 5090 de 32 GB de VRAM. El autor publica resultados cualitativos (clips en 480p, 640x352, 720p y 1080p) junto con los tiempos de generacion medidos, comparaciones entre pasos de inferencia, pruebas de una LoRA aceleradora y experimentos limitando la VRAM a 8 GB.

La relevancia de este repositorio es practica: documenta el coste real de inferencia de MAGI-2 (la version de 2 bits) en hardware de consumo, con tiempos que van de 9 minutos en 480p a 2 h 42 min en 1080p para 6 segundos de video a 25 fps. No contiene pesos ni codigo del modelo, unicamente ficheros de video (aproximadamente 0,1 GB de repo) y una model card descriptiva.

No hay informacion disponible sobre arquitectura interna, numero de parametros, datos de entrenamiento ni contexto, porque el repositorio es un banco de resultados y no una ficha tecnica de MAGI-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo documenta resultados de MAGI-2, no su arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MAGI-2 en version de 2 bits (segun la model card) |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no aplica: el repo contiene videos MP4, no pesos |

| Parametro adicional | Valor |
|---|---|
| Tipo de repositorio | banco de resultados cualitativos (videos) |
| Tarea | generacion de video texto-a-video con audio |
| Entorno de ejecucion | ComfyUI con libreria `magi-2` |
| Hardware del autor | RTX 5090 32 GB VRAM, 64 GB RAM, SSD rapido |
| Resoluciones producidas | 480p, 640x352, 720p, 1080p |
| Duraciones | de 2 s a 30 s en un solo paso |
| Frame rate | 12,5 fps y 25 fps |
| Pasos de inferencia probados | 6, 8 y 16 |
| Repo size | 0,1 GB |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura de MAGI-2 ni sobre su entrenamiento en el material proporcionado: el repositorio no incluye codigo, configuracion ni especificaciones del modelo. La model card unicamente indica que se ha usado MAGI-2 en su version cuantizada a 2 bits, ejecutada mediante ComfyUI, y que existe una LoRA de aceleracion que permite reducir el numero de pasos de 16 a 8 o 6 con el mismo prompt y seed.

Los experimentos documentados muestran el efecto de esa LoRA: en el clip de la lucha con daga a 640x352, 16 pasos sin LoRA tardaron 12 min 13 s, 8 pasos con LoRA 6 min 17 s y 6 pasos con LoRA 4 min 46 s. Tambien se menciona una correccion de memoria especifica para 1080p, sin detallar su implementacion.

## Capacidades
- Generacion de video a partir de texto en resoluciones de 480p, 640x352, 720p y 1080p.
- Generacion de audio sincronizado con el video: todos los clips publicados incluyen sonido.
- Clips de larga duracion en un solo paso: hasta 30 segundos a 640x352 y 14,5 segundos a 720p a 25 fps.
- Control del numero de pasos de inferencia (6, 8 y 16) con trade-off documentado entre tiempo y resultado.
- Uso de una LoRA de aceleracion compatible con ComfyUI.
- Ejecucion en VRAM reducida: probado con limite forzado de 8 GB de VRAM y 32 GB de RAM.
- No disponible: tool calling, agentes, capacidades multilingues, vision de entrada, modo thinking.

## Casos de uso
- Prototipado de videos cortos en local: el autor demuestra clips de 3 a 10 segundos en 480p y 720p con tiempos de 9 a 33 minutos en una RTX 5090, adecuado para iterar prompts sin coste de API.
- Evaluacion de viabilidad en GPU de consumo: las pruebas con 8 GB de VRAM permiten estimar si un equipo modesto puede generar clips cortos a 640x352 (en torno a 10-11 minutos por clip de 5 segundos con 16 pasos, aunque con una GPU de gama alta y VRAM limitada por software).
- Generacion de clips con audio integrado: todos los videos incluyen sonido, lo que resulta util para borradores narrativos o animaticos con ambiente sonoro.
- Comparativa de costes frente a APIs de video: la model card incluye una comparacion directa con MiniMax H3 (2 h 42 min en local frente a 12 min en un servicio, ambos en 1080p), util para decidir entre despliegue propio o externo.
- Pipeline de ComfyUI para creadores: el repositorio documenta la libreria, los pasos, fps y resoluciones, sirviendo de referencia reproducible para configurar un entorno similar.
- Ajuste de calidad frente a latencia: las pruebas de 16, 8 y 6 pasos con la misma seed y prompt permiten calibrar cuantos pasos requiere una produccion concreta antes de escalar a 1080p.
- Generacion de video de larga duracion en baja resolucion: un clip de 30 segundos a 640x352 en un solo paso (21 min) es util para animaticos o previsualizacion de secuencias largas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos del repositorio son tiempos de inferencia medidos por el autor. Se resumen a continuacion.

| Prueba | Resolucion | Duracion | Fps | Pasos | Tiempo |
|---|---|---|---|---|---|
| Lucha con daga (sin LoRA) | 640x352 | no disponible | 12,5 | 16 | 12 min 13 s |
| Lucha con daga (con LoRA) | 640x352 | no disponible | 12,5 | 8 | 6 min 17 s |
| Lucha con daga (con LoRA) | 640x352 | no disponible | 12,5 | 6 | 4 min 46 s |
| Lucha con espada | 1080p | 6 s | 25 | 16 | 2 h 42 min |
| Lucha con daga | 1080p | 6 s | 25 | 8 + LoRA | 1 h 21 min |
| Wok | 1080p | 5 s | no disponible | 16 | 41 min |
| Colibri | 1080p | 4 s | no disponible | 16 | 32 min |
| Baile completo | 720p | 14,5 s | 25 | 6 + LoRA | 1 h 11 min |
| Wok | 720p | 5 s | 25 | no disponible | 33 min |
| Durian | 720p | 10 s | no disponible | no disponible | 31 min |
| Ballena | 720p | 8 s | no disponible | no disponible | 24 min |
| Titeres | 720p | 7 s | no disponible | no disponible | 21 min |
| Gigante | 720p | 3 s | no disponible | no disponible | 12 min |
| Vuelo dragon castillo | 480p | 10 s | no disponible | no disponible | 14 min |
| Tren nocturno | 480p | 8 s | no disponible | no disponible | 14 min |
| Elfo anime | 480p | 6 s | no disponible | no disponible | 11 min |
| Soda | 480p | 3 s | no disponible | no disponible | 9 min |
| Barco de papel | 640x352 | 30 s | no disponible | no disponible | 21 min |
| Reloj | 640x352 | 15 s | no disponible | no disponible | 12 min |
| Anime 2D | 640x352 | 9 s | no disponible | no disponible | 10 min |
| Dragon de tinta | 640x352 | 7 s | no disponible | no disponible | 9 min |
| Limite 8 GB: primer clip | 640x352 | 5 s | no disponible | 16 | 10 min 45 s |
| Limite 8 GB: wok | 640x352 | 5 s | no disponible | 16 | 10 min 39 s |
| Limite 8 GB: baile | 720p | 3 s | 25 | 6 + LoRA | 8 min 52 s |
| Limite 8 GB: daga | 1080p | 2 s | no disponible | 6 + LoRA | 8 min 10 s |

## Requisitos de hardware
- Hardware de referencia del autor: RTX 5090 con 32 GB de VRAM, 64 GB de RAM y SSD rapido.
- VRAM reducida: funciona con un limite forzado de 8 GB de VRAM y 32 GB de RAM. El autor advierte de que la GPU seguia siendo una 5090, por lo que una tarjeta real de 8 GB sera mas lenta.
- Cuantizacion: todos los resultados se generaron con la version de 2 bits de MAGI-2.
- Tiempos a 8 GB: 10 min 45 s por clip de 5 s a 640x352 con 16 pasos, y 8 min 10 s por 2 s en 1080p con 6 pasos y LoRA.
- Tiempos a maxima calidad: 1080p a 25 fps con 16 pasos supera las 2 h 30 min por 6 segundos de video.
- Despliegue: ComfyUI como interfaz de ejecucion; no se indican otros backends (vLLM, Ollama, TGI) porque no aplican a este tipo de modelo de generacion de video.
- Latencia y throughput: no se publican valores de segundos por frame ni frames por segundo de inferencia agregados; solo tiempos totales por clip.
- No se indican modelos de GPU alternativos recomendados oficialmente; los datos son de un unico equipo.

## Comparativa con modelos similares

| Aspecto | MAGI-2 (2 bits, en local) | MiniMax H3 (servicio) |
|---|---|---|
| Tipo de ejecucion | Inferencia local en RTX 5090 | API/servicio externo |
| Resolucion comparada | 1080p | 1080p |
| Tiempo de referencia (lucha con espada) | 2 h 42 min | Aproximadamente 12 min |
| Audio | Incluido | no disponible en la comparacion; el audio cotejado es el de MAGI-2 |
| Contexto de la prueba | Sin hojas de personaje | Con hojas de personaje, lo que favorece a H3 |
| Coste directo | Hardware propio | Coste por uso, no detallado |
| Licencia | other (segun el repo) | no disponible |

No se dispone de datos para comparar con otros modelos de generacion de video de codigo abierto (por ejemplo, otros modelos difusion o transformer de video) porque la informacion proporcionada no incluye sus cifras.

## Limitaciones y advertencias
- El repositorio no contiene el modelo: solo videos de ejemplo. No debe tratarse como una fuente de pesos ni de instrucciones de instalacion completas.
- Los tiempos dependen de una RTX 5090 con 32 GB de VRAM; en tarjetas de gama inferior o con 8 GB reales seran significativamente mayores, segun advierte el propio autor.
- La comparacion con MiniMax H3 no es justa, porque H3 dispuso de hojas de personaje y el audio comparado proviene de MAGI-2.
- Los resultados son cualitativos: no hay metricas objetivas de calidad, FVD, CLIP similarity ni evaluacion humana.
- No se detalla la licencia exacta; figura como "other", por lo que el uso comercial queda sujeto a los terminos de MAGI-2 y a las condiciones del repositorio, no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos no evaluados: no hay informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos.
- La generacion de 1080p requiere la correccion de memoria especifica para esa resolucion, salvo en el clip del colibri; no se describe su procedimiento.
- No se indican requisitos de almacenamiento de los modelos base ni del entorno ComfyUI.
- No se especifican idiomas soportados ni capacidades de prompt multilingue.

## Enlaces
- Hugging Face: https://huggingface.co/AtelierDarren/My-MAGI-2-results
- Videos de ejemplo (patron de ruta en el repo): https://huggingface.co/AtelierDarren/My-MAGI-2-results/resolve/main/videos/
- Comparativa con MiniMax H3: https://huggingface.co/AtelierDarren/My-MAGI-2-results/resolve/main/videos/sword-magi2-vs-h3.mp4
- Prueba de pasos con y sin LoRA: https://huggingface.co/AtelierDarren/My-MAGI-2-results/resolve/main/videos/dagger-16-vs-8-vs-6-steps.mp4
- Enlaces a papers, blogs, repositorios de codigo o demos: no disponible en la informacion proporcionada.
