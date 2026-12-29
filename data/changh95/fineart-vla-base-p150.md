# changh95/fineart-vla-base-p150

## Resumen

fineart-vla-base-p150 es un paquete de despliegue de un megakernel persistente para el modelo FineART-VLA sobre un unico chip Tenstorrent Blackhole (p150 o QuietBox 2 p300c, con rejilla Tensix escalable de 11×10). Lo publica el usuario changh95 como port del modelo base lerobot/FineART-VLA-subtask-midtrained, un VLA jerarquico bimodal orientado a robotica bimanual con camaras ALOHA.

El paquete implementa en un solo chip dos sistemas: un System 2 de planificacion de subtareas mediante decodificacion autoregresiva sobre el cabezal PaliGemma de 257.152 tokens, y un System 1 de politica de acciones bimanuales con un experto Flow-Matching de 18 capas que produce salidas 50×14 con N configurable entre 1 y 16 pasos de Euler.

Su relevancia radica en la eficiencia y el determinismo del despliegue: el System 1 tarda 44,82 ms por inferencia con N=10 (196,6× frente a CPU FP32) y el System 2 decodifica a 6,096 ms/token con un ancho de banda de 437,6 GB/s, manteniendo coincidencia exacta con la referencia PyTorch FP32 en evaluacion abierta sobre el dataset real FineART.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA jerarquico dual-system: PaliGemma-3B (prefix y lm_head) + experto de acciones Flow-Matching de 18 capas (System 1) y decodificacion autoregresiva de subtareas (System 2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (vocabulario del lm_head: 257.152 tokens) |
| Tipos de cuantizacion | bfp8 con sharding en 8 bancos (WIDTH_SHARDED) para el lm_head del System 2; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | gemma (https://ai.google.dev/gemma/terms) |
| Formato de pesos | no disponible como fichero suelto; pesos descargados desde lerobot/FineART-VLA-subtask-midtrained en cache local por el servidor FastAPI |

## Arquitectura y entrenamiento

El modelo sigue un diseno jerarquico de dos sistemas integrados en un megakernel persistente con cuatro etapas ttnn.generic_op ejecutadas sobre un chip Blackhole. El System 1 combina tres camaras ALOHA (cam_high, cam_left_wrist y cam_right_wrist) con un prefix de PaliGemma-3B y un experto de acciones Flow-Matching de 18 capas que genera trayectorias bimanuales de dimension 50×14. El System 2 realiza decodificacion autoregresiva greedy sobre el lm_head completo de PaliGemma (257.152 tokens) para predecir subtareas en lenguaje. El numero de pasos de Euler del experto (N entre 1 y 16, por defecto 10) se controla en tiempo de ejecucion mediante ctrl_buf sin recapturar el grafo.

No se ha publicado en la informacion disponible el detalle de los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo parte del finetuning de lerobot/FineART-VLA-subtask-midtrained y el port se documenta con el digest del kernell 360c443d762d0d76, compuesto por anillos ELF de 5 RISC con tamanos de 87,0 / 81,0 / 78,5 KiB, todos por debajo del limite de 128 KiB. La evaluacion se ha realizado en modo abierto sobre episodios reales del dataset lerobot/FineART con 384 llamadas en vivo al System 1 y 24 al System 2.

## Capacidades

- Generacion de subtareas en lenguaje mediante decodificacion autoregresiva (System 2) sobre un vocabulario de 257.152 tokens.
- Prediccion de acciones roboticas bimanuales de 14 grados de libertad y 50 pasos temporales con un experto Flow-Matching.
- Procesamiento multimodal de tres camaras simultaneas ALOHA mas prefix de texto/vision con PaliGemma-3B.
- Razonamiento jerarquico multi-paso: el System 2 descompone la tarea en subtareas y el System 1 ejecuta las acciones continuas.
- Control de numero de pasos de integracion en inferencia (N de 1 a 16) sin recompilacion.
- Ejecucion determinista en chip: determinismo 0,0 respecto a la referencia.
- Soporte de evaluacion en tiempo real en modo abierto sobre episodios reales de robot.
- Capacidad de planificacion y prediccion solo en ingles segun los ejemplos de la demo; idiomas adicionales: no disponibles.

## Casos de uso

- Planificacion jerarquica de tareas bimanuales: descomposicion automatica de instrucciones en subtareas con el System 2 y ejecucion de las trayectorias con el System 1 sobre ALOHA.
- Control de robots bimanuales en laboratorio: inferencia en tiempo real a 44,82 ms por llamada con N=10, adecuada para lazos de control a decenas de hercios.
- Despliegue en hardware Tenstorrent Blackhole: ejecucion de un VLA completo en un unico chip p150 o p300c sin GPU dedicada, util en entornos de investigacion con restricciones de energia o de espacio.
- Evaluacion de datasets de robotica: el paquete permite reproducir el benchmark oficial de lerobot/FineART con coincidencia exacta de tokens y predicciones de subtareas verificables.
- Investigacion en VLA: el control del numero de pasos de Euler (1 a 16) facilita estudiar el equilibrio entre latencia y precision del experto Flow-Matching.
- Integracion via servidor HTTP: el servidor FastAPI expone /health, /info y /predict para conectar el modelo a infraestructura de robotica existente.
- Prototipado de robots en entornos con pocos recursos: el despliegue en un chip unico reduce la complejidad frente a soluciones GPU multi-nodo.

## Benchmarks y rendimiento

| Modo / preset (3 camaras ALOHA) | Latencia mediana | p10 | p90 | Notas |
|---|---|---|---|---|
| System 1 c3_l32_s64 (N=10) | 44,82–44,89 ms | 44,75 ms | 45,02 ms | 196,6× frente a CPU FP32 |
| System 1 c3_l64_s64 (N=10) | 44,95 ms | 44,90 ms | 45,15 ms | Traza unificada |
| System 1 c3_l128_s64 (N=10) | 45,06 ms | 44,96 ms | 45,19 ms | VISION 11,40 / PREFIX 21,03 / EXPERT 13,27 ms |
| System 2 prefill (VISION + 18L) | 44,07 ms | 43,95 ms | 44,29 ms | prefill_bucket=32 |
| System 2 SUBTASK_DECODE (por token) | 6,096 ms/token | no disponible | no disponible | 437,6 GB/s sobre lm_head de 257.152 tokens |

Resultados de calidad de la evaluacion en modo abierto: System 2 con 24/24 subtareas exactas y 255/255 coincidencias exactas de token (100,0 %) frente a PyTorch FP32 (22/24 coincidencias palabra por palabra con la verdad humana); System 1 con PCC_14 = 0,999654, MAE 14-DoF de 0,0523 rad y determinismo 0,0.

## Requisitos de hardware

- Un unico chip Tenstorrent Blackhole: p150 o QuietBox 2 p300c, con rejilla Tensix escalable de 11×10.
- No es compatible con GPU convencionales: el paquete esta compilado para ttnn y tt-metal.
- Memoria: no se especifica el consumo de VRAM/HBM en la documentacion; el lm_head se reparte en bfp8 con sharding en 8 bancos.
- Despliegue: servidor FastAPI incluido en el repo tt-lerobot (puertos 20000); el entorno se inicializa con scripts/tt_env.sh 1chip 0.
- Parametros compilados: worker_grid 11×10, num_cameras 3, prompt_buckets (32, 64, 128). Parametros en tiempo de ejecucion: num_steps 1..16 (por defecto 10).
- Latencia: 44,82 ms por inferencia en System 1 con N=10 y 6,096 ms por token en System 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fineart-vla-base-p150 | no disponible | no disponible | 44,82 ms System 1 (N=10); 6,096 ms/token System 2 | gemma | Repo HF, 0 descargas, 0 likes |
| lerobot/FineART-VLA-subtask-midtrained (modelo base) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos VLA para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- La evaluacion declarada es en modo abierto sobre datasets reales de ALOHA, no en bucle cerrado de simulacion; el rendimiento en lazo cerrado no esta documentado.
- El modelo esta compilado exclusivamente para Tenstorrent Blackhole (p150/p300c) con ttnn y tt-metal; no se indica soporte para GPU, CPU o otras plataformas.
- La licencia es gemma y remite a los terminos de Google; es necesario revisar las restricciones para uso comercial antes de desplegar.
- No se han publicado detalles de sesgos, datos de entrenamiento, idiomas soportados ni riesgo de alucinacion.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la comunidad de usuarios y el soporte son limitados.
- El System 2 realiza decodificacion greedy autoregresiva; no se documentan estrategias de muestreo alternativas ni manejo de errores en subtareas.
- La prediccion de subtareas parece centrada en ingles (ejemplos de la demo); no hay evidencia de soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/fineart-vla-base-p150
- Modelo base: https://huggingface.co/lerobot/FineART-VLA-subtask-midtrained
- Dataset: https://huggingface.co/datasets/lerobot/FineART
- Paper: https://arxiv.org/abs/2609.36416
- Port y codigo: https://github.com/changh95/tt-lerobot
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Demo: https://huggingface.co/changh95/fineart-vla-base-p150/resolve/main/demo/fineart_vla_benchmark.mp4
- Poster de la demo: https://huggingface.co/changh95/fineart-vla-base-p150/resolve/main/demo/fineart_vla_benchmark_poster.png
