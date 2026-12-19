# laputazz/nostos

## Resumen

Nostos es un modulo de memoria proyectada para generacion interactiva de video-mundo, desarrollado por el autor de Hugging Face `laputazz` (Guoxi Huang). Se trata de un lector compacto de 9.867.033 parametros (0,115 % del backbone) que se acopla al DiT de video en streaming Hy-Nomas de Tencent, congelado, para anadir permanencia de lugar: cuando la camara abandona un lugar y regresa, el segmento de vuelta muestra el mismo lugar sin modificar los pesos del backbone ni su cache KV vitalicio.

La innovacion clave es un front-end causal de reproyeccion de rayos 3D que deforma vistas ya comprometidas hacia la camara activa antes de desnoisar cada segmento, y un lector entrenado que pasa esas vistas alineadas al DiT congelado durante los pasos de alto ruido que forman el layout. El resultado es una mejora sustancial en la coherencia de fondos revisitados en mundos de video generados.

El repositorio contiene unicamente los pesos del lector (`nostos_reader.safetensors`, FP32, 39,5 MB) y `config.json`; el backbone Hy-Nomas y el modelo de profundidad Depth Anything 3 se descargan de sus propias paginas. La licencia del repositorio es Apache-2.0, pero el pipeline completo hereda la restriccion no comercial de DA3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de memoria proyectada sobre DiT de video en streaming (Hy-Nomas congelado) |
| Parametros totales | 9.867.033 (lector); 0,115 % del DiT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sesiones de hasta 288 fotogramas con cache KV vitalicio) |
| Tipos de cuantizacion | no disponible (pesos liberados en FP32) |
| Idiomas soportados | no disponible (modelo de video, no de texto) |
| Licencia | Apache-2.0 (repositorio); el pipeline con DA3 hereda CC BY-NC 4.0 |
| Formato de pesos | safetensors (FP32, EMA de la calibracion final, 39,5 MB) |

## Arquitectura y entrenamiento

Nostos anade una lectura de memoria proyectada al DiT de video en streaming de Hy-Nomas. Antes de desnoisar cada segmento, un front-end causal de reproyeccion de rayos 3D deforma las vistas ya comprometidas hacia la camara activa; un lector entrenado compacto pasa esas vistas alineadas al DiT congelado durante los pasos de alto ruido (nivel de ruido >= 0,85) que forman el layout. El backbone y su cache KV vitalicio permanecen intactos.

El lector se entrena sobre prefijos causales de trayectorias de revisita con el DiT congelado, de modo que no se filtran fotogramas futuros al entrenamiento. El entrenamiento tiene dos etapas: la etapa 1 corre sobre el backbone en tiempo continuo; la etapa 2 (350 iteraciones) calibra el lector en los cuatro niveles de alto ruido del solver de 8 pasos, y los pesos liberados son la EMA tras esas 350 iteraciones. La configuracion de inferencia del paper usa un solver Euler de 8 pasos de Hy-Nomas (shift 5,0), lectura temprana en los cuatro primeros pasos y un "tone hold" que mantiene las medias de bloque 8x8 de la estimacion limpia en los ultimos cuatro pasos.

## Capacidades

- Generacion de video-mundo interactivo a partir de imagen (pipeline `image-to-video`).
- Permanencia de lugar: al volver a un lugar visitado, el segmento de retorno muestra el mismo lugar.
- Memoria proyectada causal con reproyeccion 3D de rayos sobre vistas comprometidas.
- Compatibilidad con el backbone Hy-Nomas congelado sin reentrenarlo ni modificar su cache KV.
- Funciona en sesiones de hasta 288 fotogramas con cache KV vitalicio.
- No es un modelo de texto: no tiene tool calling, agentes ni capacidades multilingues de lenguaje.

## Casos de uso

- Investigacion en world models: evaluar tecnicas de memoria y permanencia de lugar sobre backbones de difusion de video congelados, usando Nostos como modulo acoplable sin reentrenar el DiT.
- Generacion de video interactivo con camara orbital: en mundos de juego en tercera persona donde la camara orbita un sujeto y vuelve a fondos ya vistos, Nostos reduce el LPIPS de fondo revisitado de 0,607 a 0,374.
- Simulacion de conduccion: en entornos tipo CARLA, la PSNR de fondo al revisitar sube de 8,55 a 14,46 dB frente a la verdad de referencia, util para generar datos sinteticos de entrenamiento con coherencia espacial.
- Mundos en primera persona: en mundos reservados de primera persona, la PSNR de punto final sube de 9,72 a 13,67 dB, adecuado para prototipos de exploracion de entornos.
- Benchmarking de memoria en video-difusion: el repositorio incluye un benchmark (`nostos-bench`) y datos de entrenamiento (`nostos-data`) para comparar protocolos de revisita.
- Demostracion en Spaces: el autor publica un demo online en ZeroGPU para probar la generacion interactiva sin infraestructura propia.

## Benchmarks y rendimiento

| Metrica | Hy-Nomas | Nostos |
|---|---|---|
| LPIPS de fondo en revisita (mundos de juego en tercera persona) | 0,607 | 0,374 |
| PSNR de fondo en revisita (mundos de juego en tercera persona) | 10,78 dB | 16,46 dB |
| PSNR de fondo frente a CARLA ground truth | 8,55 dB | 14,46 dB |
| PSNR de punto final en mundos de primera persona reservados | 9,72 dB | 13,67 dB |

## Requisitos de hardware

- VRAM estimada: con la cache KV vitalicio completa de Hy-Nomas, una sesion de seis segmentos alcanza un pico de 74,4 GB de GPU (57,0 GB solo para Hy-Nomas), por lo que se necesita una GPU de 80 GB de la clase H100.
- GPU recomendadas: H100 de 80 GB para la configuracion completa del paper.
- No cabe en GPU de consumo con la cache KV vitalicio completa.
- Opciones de despliegue: el repositorio solo contiene los pesos del lector y `config.json`; el codigo de inferencia y entrenamiento se anuncia en el GitHub del proyecto. El demo online usa ZeroGPU en Hugging Face Spaces.
- Latencia y throughput: una sesion de 288 fotogramas tarda 1,48 veces el tiempo de Hy-Nomas nativo en una H100 (347 s frente a 235 s). Ninguno de los dos sistemas alcanza tasas de fotogramas interactivas en una sola GPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria mas alla de la comparacion interna frente al backbone Hy-Nomas sin el modulo de memoria, cuyos resultados se recogen en la seccion de benchmarks.

## Limitaciones y advertencias

- Tras una vuelta completa de conduccion o una orbita de 360 grados, la PSNR de fondo revisitado (14,5 a 14,9 dB) queda por debajo de la de orbitas de 110 grados y giros de alejamiento (17,0 a 19,1 dB).
- La profundidad monocula deja residuo de paralaje en estructuras finas como follaje, barandillas y postes cuando la camara se traslada.
- La memoria amortigua ligeramente el movimiento de sujetos en primer plano, y un actor casi estatico puede confundirse con fondo estatico.
- Los cambios que el jugador hace en el mundo (por ejemplo, abrir una puerta) no se escriben aun en la memoria.
- La licencia Apache-2.0 del repositorio no cubre el pipeline completo: Depth Anything 3 (DA3NESTED-GIANT-LARGE-1.1) usa CC BY-NC 4.0 y prohibe el uso comercial, restriccion que aplica a cualquier pipeline que lo ejecute.
- Requiere modelos externos no incluidos en el repositorio (Hy-Nomas y DA3) y no alcanza tasas de fotogramas interactivas en una sola GPU.
- No hay informacion disponible sobre sesgos del modelo ni sobre idiomas soportados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/laputazz/nostos
- Pagina del proyecto: https://bincver.github.io/nostos
- Demo online (ZeroGPU): https://huggingface.co/spaces/hugging-apps/nostos
- Paper (arXiv): https://arxiv.org/abs/2612.04759
- HF Paper: https://huggingface.co/papers/2612.04759
- GitHub: https://github.com/BinCVER/nostos
- Benchmark: https://huggingface.co/datasets/laputazz/nostos-bench
- Datos de entrenamiento: https://huggingface.co/datasets/laputazz/nostos-data
- Backbone Hy-Nomas (Tencent): https://huggingface.co/tencent/Hy-Nomas
