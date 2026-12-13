# laputazz/nostos

## Resumen

Nostos es un componente de memoria proyectada para la generacion interactiva de video como modelo del mundo, desarrollado por Guoxi Huang (repositorio laputazz) y publicado en arXiv en diciembre de 2026. No es un modelo generativo completo, sino un lector de memoria compacto (39,5 MB en FP32) que se acopla al DiT de video en streaming Hy-Nomas de Tencent, que permanece congelado. Su objetivo es resolver el problema de la permanencia del lugar: cuando la camara abandona una escena y regresa, el segmento de vuelta debe mostrar el mismo lugar y no una reconstruccion incoherente.

La innovacion tecnica consiste en anadir una lectura de memoria proyectada al backbone sin modificar sus pesos ni su cache KV lifelong. Antes de desruidificar cada segmento, un front-end causal de reproyeccion 3D de rayos deforma las vistas ya comprometidas hacia la camara activa, y el lector entrenado inyecta esas vistas alineadas en el DiT congelado durante los pasos de alto ruido que fijan la disposicion espacial.

Es relevante ahora porque aborda uno de los cuellos de botella abiertos de los modelos del mundo interactivos: la consistencia espacial a largo plazo en sesiones de multiples segmentos. Segun la model card, mejora el LPIPS de fondo en revisitas de 0,607 a 0,374 y el PSNR de fondo de 10,78 a 16,46 dB en mundos de juego en tercera persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de memoria proyectada sobre DiT de video en streaming (Hy-Nomas congelado) |
| Parametros totales | No disponible (el lector pesa 39,5 MB en FP32; el backbone no se distribuye en este repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como tokens; sesion de seis segmentos con cache KV lifelong (pico de 74,4 GB de VRAM) |
| Tipos de cuantizacion | No disponible en el repo; existe una app cuantizada para Windows 11 (16 GB / 24 GB de GPU) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (el lector); el backbone Hy-Nomas es Apache-2.0; Depth Anything 3 es CC BY-NC 4.0 |
| Formato de pesos | safetensors (FP32, EMA de la calibracion final) |

## Arquitectura y entrenamiento

Nostos no entrena el generador de video: mantiene congelados los pesos de Hy-Nomas y su cache KV lifelong, y anade un lector compacto que condiciona el proceso de difusion. El pipeline usa un solver Euler de 8 pasos (shift 5,0). En la lectura temprana, el lector condiciona los cuatro primeros pasos del solver (nivel de ruido de al menos 0,85) y el DiT congelado ejecuta los cuatro restantes en solitario. Durante esos ultimos pasos se aplica una retencion de tono: las medias de bloques de 8 x 8 de la estimacion limpia conservan el valor que tenian en el ultimo paso del lector.

El front-end de memoria requiere dos modelos externos: Hy-Nomas (Tencent, Apache-2.0) como backbone congelado y Depth Anything 3, variante DA3NESTED-GIANT-LARGE-1.1 (CC BY-NC 4.0), para la profundidad metrica usada en la reproyeccion. El lector se entrena sobre prefijos causales de trayectorias de revisita, de modo que no se filtran fotogramas futuros al entrenamiento. El entrenamiento tiene dos etapas: la primera sobre el backbone en tiempo continuo y la segunda (350 iteraciones) calibrando el lector en los cuatro niveles de alto ruido del solver de 8 pasos; los pesos publicados son la media movil exponencial tras esas 350 iteraciones.

## Capacidades

- Generacion de video interactivo condicionado por imagen (pipeline image-to-video), con control de camara en primera y tercera persona.
- Memoria de lugar a largo plazo: mantiene la identidad visual de escenas ya visitadas cuando la camara regresa tras orbitas, giros de cabeza o vueltas completas.
- Coherencia de fondo en revisitas sin reentrenar ni modificar el backbone generativo.
- Funcionamiento sobre un DiT de video en streaming con cache KV lifelong, lo que permite sesiones de multiples segmentos.
- Reproyeccion 3D causal de rayos para alinear vistas comprometidas con la camara activa.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es un componente de generacion visual.
- Capacidades multilingues: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Investigacion en modelos del mundo: sirve como modulo de memoria para estudiar la permanencia espacial en generadores de video interactivos, comparando revisitas con y sin lector sobre el mismo backbone Hy-Nomas.
- Prototipado de entornos de juego explorables: en mundos en tercera persona donde la camara orbita a un sujeto y vuelve, el lector mantiene el fondo coherente, lo que permite validar mecanicas de exploracion antes de invertir en motores tradicionales.
- Simulacion de conduccion y validacion contra ground truth: el pipeline se evaluo contra CARLA, con PSNR de fondo que sube de 8,55 a 14,46 dB, util para generar secuencias sinteticas de entrenamiento con consistencia de escena.
- Generacion de video con retorno a localizaciones: para demos o previsualizaciones donde una camara recorre un espacio y regresa, el lector evita que el fondo se reconstruya de forma distinta en cada visita.
- Benchmarking de consistencia temporal: combinado con el dataset nostos-bench, permite medir LPIPS y PSNR de fondo en revisitas y comparar variantes de memoria.
- Despliegue local en estaciones de trabajo: la app cuantizada para Windows 11 (16 GB / 24 GB de GPU) facilita probar el sistema en GPUs de consumo alto sin montar el stack completo de investigacion.

## Benchmarks y rendimiento

| Metrica | Hy-Nomas (base) | Nostos | Conjunto |
|---|---|---|---|
| LPIPS de fondo en revisita | 0,607 | 0,374 | Mundos de juego en tercera persona |
| PSNR de fondo en revisita | 10,78 dB | 16,46 dB | Mundos de juego en tercera persona |
| PSNR de fondo frente a CARLA | 8,55 dB | 14,46 dB | Ground truth CARLA |
| PSNR de punto final | 9,72 dB | 13,67 dB | Mundos en primera persona no vistos |

Rendimiento adicional segun la model card: una sesion de 288 fotogramas tarda 347 s frente a 235 s de Hy-Nomas nativo en una H100 (1,48 veces el tiempo). El PSNR de fondo en revisita tras una vuelta completa o una orbita de 360 grados se queda en 14,5 a 14,9 dB, por debajo de las orbitas de 110 grados y los giros con alejamiento (17,0 a 19,1 dB). Ninguno de los dos sistemas alcanza tasas de fotogramas interactivas en una sola GPU.

## Requisitos de hardware

- VRAM: una sesion de seis segmentos con la cache KV lifelong completa de Hy-Nomas alcanza un pico de 74,4 GB de GPU (57,0 GB solo para Hy-Nomas), por lo que se necesita una GPU de 80 GB de la clase H100.
- GPU recomendadas: H100 de 80 GB para el pipeline completo de investigacion; la app cuantizada para Windows 11 esta pensada para GPUs de 16 GB y 24 GB.
- GPU de consumo: viable solo mediante la app cuantizada (16 GB / 24 GB); el pipeline de referencia con cache completa no cabe en GPUs de consumo.
- Despliegue: el repositorio solo distribuye los pesos del lector y su config.json; el codigo de inferencia y entrenamiento se anuncia en el GitHub del proyecto. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput: 347 s por sesion de 288 fotogramas en una H100 con Nostos, frente a 235 s con Hy-Nomas nativo; sin tasas interactivas en una sola GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nostos | Lector de memoria sobre DiT de video | 39,5 MB (lector) | Cache KV lifelong; pico de 74,4 GB en seis segmentos | Apache-2.0 | Pesos del lector en HF; codigo en GitHub |
| Hy-Nomas (Tencent) | DiT de video en streaming | No disponible | Cache KV lifelong; 57,0 GB en seis segmentos | Apache-2.0 | Backbone externo, descarga desde su pagina |
| Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1) | Estimacion de profundidad metrica | No disponible | No aplica | CC BY-NC 4.0 (sin uso comercial) | Modelo externo, descarga desde su pagina |

No se dispone de datos de benchmarks de otros sistemas de memoria para modelos del mundo en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la mejora sobre Hy-Nomas sin lector.

## Limitaciones y advertencias

- Tras una vuelta completa de conduccion o una orbita de 360 grados, el PSNR de fondo en revisita (14,5 a 14,9 dB) queda por debajo del de orbitas de 110 grados y giros con alejamiento (17,0 a 19,1 dB).
- La profundidad monocular deja residuo de paralaje en estructuras finas como follaje, barandillas y postes cuando la camara se traslada.
- La memoria amortigua ligeramente el movimiento de los sujetos en primer plano; un actor casi quieto puede confundirse con fondo estatico.
- Los cambios que el jugador introduce en el mundo (por ejemplo, abrir una puerta) aun no se escriben en la memoria.
- Restriccion de licencia critica: Depth Anything 3 es CC BY-NC 4.0 y prohibe el uso comercial, restriccion que se aplica a cualquier pipeline que lo ejecute, incluido Nostos.
- El repositorio solo contiene los pesos del lector y su configuracion; el codigo de inferencia y entrenamiento no esta disponible en el momento de redactar esta ficha.
- Riesgo de alucinacion visual: al ser un modelo generativo de video, las regiones no observadas se reconstruyen de forma plausible pero no fiel.
- Sin tasas de fotogramas interactivas en una sola GPU y con un coste de computo 1,48 veces superior al backbone nativo.
- No hay informacion sobre sesgos, cobertura idiomatica ni evaluacion etica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laputazz/nostos
- Pagina del proyecto: https://bincver.github.io/nostos
- Paper en arXiv: https://arxiv.org/abs/2612.04759
- Paper en Hugging Face: https://huggingface.co/papers/2612.04759
- Repositorio GitHub: https://github.com/BinCVER/nostos
- Benchmark: https://huggingface.co/datasets/laputazz/nostos-bench
- Datos de entrenamiento: https://huggingface.co/datasets/laputazz/nostos-data
- App cuantizada para Windows 11 (v1.0): https://github.com/BinCVER/nostos/releases/tag/v1.0-win11
- Modelo base Hy-Nomas (Tencent): https://huggingface.co/tencent/Hy-Nomas
