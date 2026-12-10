# laputazz/nostos

## Resumen

Nostos es un modulo de memoria para generacion interactiva de video-mundo que se acopla a un backbone de difusion de video (DiT) ya entrenado, en este caso Hy-Nomas de Tencent, sin modificar sus pesos ni su cache KV. El autor (Guoxi Huang, repositorio laputazz) publica unicamente los pesos del "reader", un adaptador de 9.867.033 parametros (0,115% del DiT) que inyecta vistas previamente visitadas y reproyectadas en el proceso de denoising. El problema que resuelve es la deriva de escena: cuando la camara abandona un lugar y vuelve, los modelos de mundo generativos no reconstruyen el mismo espacio.

La innovacion tecnica es un front-end causal de reproyeccion 3D por rayos que alinea vistas ya comprometidas con la camara actual, mas un lector compacto que condiciona los primeros pasos de alto ruido del solver Euler de 8 pasos del backbone. El resultado, segun la model card, es una mejora medible en la fidelidad de fondos revisitados: LPIPS de fondo baja de 0,607 a 0,374 y PSNR de fondo sube de 10,78 a 16,46 dB en mundos de juego en tercera persona.

Es relevante en el contexto de los world models porque demuestra que se puede anadir persistencia de lugar con un adaptador diminuto y entrenamiento ligero (350 iteraciones de calibracion en la segunda etapa), manteniendo el backbone congelado. No obstante, el coste de inferencia es alto: una sesion de seis segmentos con cache KV lifelong alcanza 74,4 GB de VRAM y requiere una GPU de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador lector sobre DiT de video (Hy-Nomas); front-end de reproyeccion 3D causal por rayos |
| Parametros totales | 9.867.033 (solo el reader); el backbone Hy-Nomas no se distribuye en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la cache KV lifelong de Hy-Nomas) |
| Tipos de cuantizacion | no disponible; pesos en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el reader); la dependencia Depth Anything 3 usa CC BY-NC 4.0 |
| Formato de pesos | safetensors (FP32, EMA, 39,5 MB) |

## Arquitectura y entrenamiento

El sistema completo consta de tres piezas: el backbone Hy-Nomas congelado (DiT de difusion de video en streaming), un front-end de reproyeccion 3D causal por rayos que deforma vistas comprometidas hacia la camara viva, y el reader entrenado que pasa esas vistas alineadas al DiT durante los pasos de alto ruido. El solver es Euler de 8 pasos con shift 5,0; el reader condiciona los primeros cuatro pasos (nivel de ruido >= 0,85) y el DiT congelado ejecuta los cuatro restantes en solitario. Durante esos ultimos pasos se aplica "tone hold": las medias de bloques 8x8 de la estimacion limpia conservan el valor del ultimo paso del reader. La profundidad metrica para la reproyeccion la aporta Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1).

El entrenamiento usa prefijos causales de trayectorias de revisitacion, de modo que no se filtran frames futuros. Tiene dos etapas: la primera sobre el backbone en tiempo continuo y la segunda (350 iteraciones) calibrando el reader en los cuatro niveles de alto ruido del solver de 8 pasos. Los pesos publicados son la EMA tras esas 350 iteraciones. La model card no detalla el numero de tokens ni la composicion exacta del dataset, aunque enlaza a un dataset de entrenamiento.

## Capacidades

- Generacion de video-mundo interactivo a partir de imagen (image-to-video) con persistencia de lugar.
- Reconstruccion de escenas revisitadas: al volver la camara a un lugar, el segmento devuelto muestra el mismo espacio.
- Orbitas de camara alrededor de un sujeto, giros de cabeza (look-away) y vueltas completas (laps) en entornos de juego.
- Funcionamiento en primera y tercera persona (evaluado en ambos regimenes).
- Integracion no invasiva: no modifica pesos ni cache KV del backbone.
- No soporta tool calling, function calling, agentes ni capacidades multilingues: es un modulo de generacion de video, no un LLM.

## Casos de uso

- Prototipado de mundos de videojuego: generar recorridos de camara que vuelven a una zona y comprobar que el fondo se mantiene coherente, util para previsualizar niveles antes de modelarlos en un motor.
- Investigacion en world models: usar el reader como componente de referencia para estudiar persistencia de escena con backbone congelado y coste de entrenamiento minimo.
- Evaluacion comparativa de memoria espacial: servir de baseline reproducible con el benchmark nostos-bench para medir LPIPS y PSNR de fondos revisitados frente a otros metodos.
- Generacion de video cinematografico con retorno de camara: planos que abandonan y recuperan un decorado manteniendo la continuidad visual del fondo.
- Simulacion de conduccion: evaluacion contra ground truth de CARLA para estudiar reconstruccion de fondos en trayectorias de vehiculo (con las limitaciones de PSNR en vueltas completas).
- Docencia y divulgacion: demostrar como un adaptador de 0,115% de los parametros puede anadir una capacidad nueva a un DiT congelado, con pesos de 39,5 MB faciles de inspeccionar.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin tabla comparativa completa con otros metodos):

| Metrica | Hy-Nomas (base) | Nostos |
|---|---|---|
| LPIPS de fondo en revisit (mundos 3ª persona) | 0,607 | 0,374 |
| PSNR de fondo en revisit (mundos 3ª persona) | 10,78 dB | 16,46 dB |
| PSNR de fondo vs ground truth CARLA | 8,55 dB | 14,46 dB |
| PSNR de endpoint en mundos 1ª persona held-out | 9,72 dB | 13,67 dB |
| PSNR de fondo en vueltas completas / orbita 360 | no disponible | 14,5-14,9 dB |
| PSNR de fondo en orbitas de 110 grados / look-away | no disponible | 17,0-19,1 dB |

Tiempo de ejecucion: una sesion de 288 frames tarda 347 s frente a 235 s de Hy-Nomas nativo en una H100 (factor 1,48). Ninguno de los dos sistemas alcanza frame rates interactivos en una sola GPU.

## Requisitos de hardware

- VRAM: con la cache KV lifelong completa de Hy-Nomas, una sesion de seis segmentos alcanza un pico de 74,4 GB (57,0 GB solo para Hy-Nomas). Se necesita una GPU de 80 GB.
- GPU recomendadas: H100 de 80 GB (clase exigida por la model card). No cabe en GPUs de consumo (RTX 4090 de 24 GB, etc.).
- Dependencias adicionales: hay que descargar Hy-Nomas (Tencent, Apache-2.0) y Depth Anything 3 DA3NESTED-GIANT-LARGE-1.1 (CC BY-NC 4.0) desde sus propias paginas.
- Opciones de despliegue: no disponible; el codigo de inferencia y entrenamiento esta pendiente de publicacion en el repositorio de GitHub.
- Latencia y throughput: 347 s por sesion de 288 frames en una H100; no interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nostos (este repo) | 9,87 M (reader) + Hy-Nomas congelado | cache KV lifelong; pico 74,4 GB VRAM | Apache-2.0 (reader) | pesos del reader publicados; codigo pendiente |
| Hy-Nomas (Tencent) | no disponible | cache KV lifelong; 57,0 GB VRAM | Apache-2.0 | backbone publicado por Tencent |
| Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1) | no disponible | no disponible | CC BY-NC 4.0 (no comercial) | publicado; dependencia de Nostos |

No se dispone de datos de benchmarks de otros metodos de memoria de escena en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- En vueltas completas de conduccion u orbitas de 360 grados, el PSNR de fondo revisitado (14,5-14,9 dB) queda por debajo del de orbitas de 110 grados y giros look-away (17,0-19,1 dB).
- La profundidad monocula deja residuo de paralaje en estructuras finas (follaje, barandillas, postes) cuando la camara se traslada.
- La memoria amortigua ligeramente el movimiento de sujetos en primer plano; un actor casi estatico puede confundirse con fondo fijo.
- Los cambios que el jugador hace en el mundo (por ejemplo, abrir una puerta) no se escriben aun en la memoria.
- La dependencia Depth Anything 3 tiene licencia CC BY-NC 4.0, que prohibe el uso comercial y se extiende a cualquier pipeline que la ejecute; esto condiciona el uso comercial aunque el reader sea Apache-2.0.
- El repositorio tiene 0,0 GB y solo contiene los pesos del reader y config.json; el codigo de inferencia y entrenamiento esta pendiente de publicacion, lo que limita la reproducibilidad inmediata.
- Requiere una GPU de 80 GB y no alcanza frame rates interactivos; no es apto para despliegue en produccion de baja latencia.
- Riesgo de alucinacion visual en zonas nunca observadas: la memoria solo cubre vistas previamente comprometidas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/laputazz/nostos
- Pagina del proyecto: https://bincver.github.io/nostos
- Paper en arXiv: https://arxiv.org/abs/2612.04759
- Paper en Hugging Face: https://huggingface.co/papers/2612.04759
- Repositorio GitHub: https://github.com/BinCVER/nostos
- Benchmark: https://huggingface.co/datasets/laputazz/nostos-bench
- Datos de entrenamiento: https://huggingface.co/datasets/laputazz/nostos-data
- Backbone Hy-Nomas: https://huggingface.co/tencent/Hy-Nomas
