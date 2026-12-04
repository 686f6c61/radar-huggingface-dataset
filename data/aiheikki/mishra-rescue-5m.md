# AIHeikki/mishra-rescue-5m

## Resumen

Mishra-Rescue-5M es un modelo experimental de planificación para robótica y evacuación de edificios, desarrollado por AIHeikki dentro de la familia Mishra-Class. No es un modelo de lenguaje: es un transformer de grafos de entidades de 7 capas y 16 nodos, con 5.000.672 parámetros (9,56 MiB en FP16), entrenado íntegramente en local sobre Apple M3 con MLX y compilado a un motor C++17 con Apple Accelerate AMX. Resuelve la planificación de evacuaciones multietapa con orden estricto de prioridad de personas, reubicaciones a refugios interiores, cuotas de cantidad, redirección dinámica ante inundaciones, cortes de corriente y puertas bloqueadas, y detección de parada cuando existen bloqueos físicos reales.

La relevancia del modelo está en su enfoque: opera con cero tokens de texto en la política neuronal (zero-text-tokens), recibe una especificación de misión tipada de 14 enteros y produce acciones sobre un grafo de 16 nodos. Según la model card, el motor alcanza 0,71 ms de latencia p50, lo que el autor cifra en 240 veces más rápido que el servicio alojado Jev 1.13.0 (151,4 ms vía HTTP) y sin coste de GPU en la nube.

El modelo se publica como parte de una trilogía de especialistas de 5M parámetros bajo licencia Apache-2.0, junto con Mishra-Grid-5M (despacho de energía en microrredes) y Mishra-Chess-5M (ajedrez). Es un artefacto de nicho, orientado a investigación y a demostraciones locales en Apple Silicon, no a despliegues generales de IA generativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Entity-graph transformer de 7 capas y 16 nodos (mishra_entity_graph_transformer) |
| Parámetros totales | 5.000.672 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada tipada de 14 enteros, no texto) |
| Tipos de cuantización | No disponible; pesos publicados en FP16 (safetensors y NPZ) y binario FP32 para AMX |
| Idiomas soportados | No disponible (modelo sin texto; el parser de misiones es determinista) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16), NPZ (FP16/MLX), binario AMX contiguo FP32 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de grafos de entidades específicamente diseñado para topologías de edificio: 7 capas sobre un grafo de 16 nodos, con 5.000.672 parámetros. La entrada no es texto libre, sino una `MissionSpec` tipada de 14 enteros producida por un parser determinista (`mission_parser.py`); la política neuronal opera después sobre el grafo de entidades. El modelo se entrenó al 100% en local sobre Apple M3 usando MLX, y se distribuye también como motor C++17 sin dependencias compilado con Apple Accelerate AMX, con una diferencia máxima de logits de 7,15e-06 respecto a la implementación MLX.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí documenta una auditoría de zero-leakage: 590 pares de trayectorias (mundo, misión) entre Official-12 y Holdout-60 con 0,0% de solapamiento, y 737 estados y 606 transiciones verificados como idénticos al simulador Rescue de Jevlab. La innovación destacable es la memoria de ciclo de estado compacta (`rescue_cycle_memory.py`), que interviene únicamente sobre ciclos reversibles de estado y nunca sobrescribe acciones de halt, exit, deliver o unlock, elevando el resultado en Holdout-60 de 58/60 a 60/60.

## Capacidades

- Planificación de evacuaciones de edificios multietapa sobre un grafo de entidades de 16 nodos.
- Ordenación estricta de prioridad de personas (por ejemplo, Ada antes que Noor y Milo).
- Reubicación en refugios interiores.
- Gestión de cuotas de cantidad de personas a rescatar.
- Redirección dinámica ante inundaciones, cortes de corriente y puertas bloqueadas.
- Detección de parada (halt) cuando un bloqueo físico hace imposible la misión, ignorando bloqueos no relacionados.
- Invariancia ante reordenación del menú de misiones (24/24 en la prueba nativa de JevBench).
- Sin soporte de tool calling, agentes de texto, visión, audio ni capacidades multilingües: el modelo no procesa texto de forma nativa.
- Integración en pipeline por niveles: un LLM general (por ejemplo, Brainsurged 4B) traduce el lenguaje natural a la especificación tipada antes de invocar la política neuronal.

## Casos de uso

- Planificación de evacuación en simulaciones de edificios: el modelo recibe la topología y la misión y genera la secuencia óptima de acciones; es adecuado porque opera directamente sobre el grafo de entidades con latencia de 0,71 ms.
- Robots de rescate en interiores: la política puede ejecutarse embebida en el bucle de control de un robot en Apple Silicon, dado el tamaño de 9,56 MiB en FP16 y el motor AMX sin dependencias.
- Sistemas de priorización de personas en emergencias: el orden estricto Ada > Noor > Milo permite validar políticas de prioridad en simulacros antes de desplegarlas.
- Gestión de rutas con bloqueos dinámicos: la detección de halt ante bloqueos reales y la ignorancia de bloqueos no relacionados sirven para entrenar y comparar políticas de replanificación.
- Docencia e investigación en planificación simbólica-neuronal: el modelo es un caso de estudio de política neuronal determinista con memoria de ciclo y auditoría de estados frente a un simulador de referencia.
- Evaluación comparativa de planificadores: sirve como baseline ligero y local para medir latencia y tasa de éxito frente a servicios alojados como Jev 1.13.0 o modelos mayores como Brainsurged 4B v4.
- Demostración interactiva de evacuación 2D: el servidor FastAPI incluido permite visualizar las misiones en un plano de planta y servir la API localmente.

## Benchmarks y rendimiento

Misiones oficiales de Jevlab (comparativa en vivo):

| Misión | Mishra-Rescue-5M (0,71 ms motor; 4,86 ms HTTP) | Jev 1.13.0 alojado (151,4 ms HTTP) | Brainsurged 4B v4 (266,7 ms en L4) |
|---|---|---|---|
| escape | PASS, salida en 1 paso (óptimo) | PASS, 1 paso | PASS, 1 paso |
| everyone | PASS, 3 evacuados y salida en 14 pasos (óptimo) | PASS, 22 pasos | PASS, 22 pasos |
| ada_first | PASS, orden Ada, Noor, Milo y salida en 16 pasos (óptimo) | FAIL, entregó Noor primero y agotó el límite de 60 pasos | FAIL, límite de 60 pasos (2/3 rescatados) |

Matriz de riesgos y suite Holdout-60:

| Suite | Neuronal 1 pasada (v1) | Con memoria de ciclo (v2.0) | Longitud de paso óptima exacta (v2.0) |
|---|---|---|---|
| Escenarios oficiales all-hazard (normal, inundación, corriente, inundación+corriente) | 12/12 (100,0%) | 12/12 (100,0%) | No disponible |
| Holdout-60 global (6 categorías × 10) | 58/60 (96,67%) | 60/60 (100,0%) | 56/60 (93,33%) |
| priority_ordering | 10/10 | 10/10 | 10/10 |
| indoor_relocation | 9/10 (ciclo en reloc_03) | 10/10 | 10/10 |
| named_subsets | 10/10 | 10/10 | 8/10 |
| quota_targets | 9/10 (ciclo en quota_04) | 10/10 | 10/10 |
| true_blocker_halt | 10/10 | 10/10 | 10/10 |
| unrelated_blocker_ignore | 10/10 | 10/10 | 8/10 |

Prueba de invariancia ante reordenación del menú (JevBench): 24/24 (100%) con acciones idénticas.

## Requisitos de hardware

- VRAM estimada: 9,56 MiB en FP16 para los pesos; el binario AMX en FP32 ocupa 19,08 MiB. El consumo real de memoria es despreciable frente a cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; el motor de referencia está compilado para Apple Accelerate AMX y se ejecuta en Apple Silicon (probado en M3).
- Cabe en cualquier GPU de consumo y en CPU; el cuello de botella no es el modelo sino el entorno de simulación y el parser.
- Opciones de despliegue: motor C++17 AMX propio (compilado con clang++ y framework Accelerate), MLX para Apple Silicon, o el servidor FastAPI/uvicorn incluido (`rescue_server.py`, puerto 8790).
- Latencia y throughput: 0,71 ms p50 en el motor AMX, 4,86 ms vía HTTP local; el autor reporta 240× de mejora frente a Jev 1.13.0 alojado (151,4 ms). El throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en misiones Jevlab | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mishra-Rescue-5M | 5.000.672 | No aplica (entrada tipada) | 3/3 oficiales, 60/60 Holdout-60, 0,71 ms | Apache-2.0 | Hugging Face, MLX y motor AMX local |
| Jev 1.13.0 (alojado) | No disponible | No disponible | 2/3 oficiales (falla ada_first), 151,4 ms HTTP | No disponible | Servicio alojado |
| Brainsurged 4B v4 | ~4B (según nombre) | No disponible | 2/3 oficiales (falla ada_first), 266,7 ms en L4 | No disponible | No disponible |
| Mishra-Grid-5M (misma familia) | 5.000.043 | No aplica | 24/24 Frozen-24 y 99,50% Unseen-100 (tarea de despacho energético) | Apache-2.0 | Hugging Face |
| Mishra-Chess-5M (misma familia) | 5.000.455 | No aplica | 2-0 frente a Jev 1.13.0, 16-0 en barrido ECO | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El parser de misiones es determinista y limitado a su gramática; formulaciones novedosas en lenguaje natural requieren un LLM traductor previo en un pipeline por niveles.
- Los pesos neuronales puros (v1) fallan en ciclos reversibles de estado (58/60 en Holdout-60); la corrección al 100% depende de la memoria de ciclo externa, no del modelo por sí solo.
- La longitud de paso óptima exacta solo se alcanza en 56/60 casos; en named_subsets y unrelated_blocker_ignore baja a 8/10.
- No procesa texto, visión ni audio de forma nativa; no dispone de tool calling ni de razonamiento multilingüe.
- No hay información publicada sobre sesgos, composición del dataset de entrenamiento ni riesgos de alucinación en el sentido habitual, al no ser un modelo generativo de lenguaje.
- El motor de referencia está atado a Apple Silicon y al framework Accelerate; el despliegue en otras plataformas requeriría portar el código C++ o usar la ruta MLX.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es experimental y el autor no documenta garantías de robustez fuera de los escenarios evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/AIHeikki/mishra-rescue-5m
- Modelo hermano (microrredes): https://huggingface.co/AIHeikki/mishra-grid-5m
- Modelo hermano (ajedrez): https://huggingface.co/AIHeikki/mishra-chess-5m
- Repositorio de artefactos citados en la model card: `model.safetensors`, `models/mishra_rescue_5m_fp16.npz`, `models/mishra_rescue_5m_amx.bin`, `csrc/mishra_rescue_amx.cpp`, `rescue_cycle_memory.py`, `rescue_server.py`, `RELEASE_MANIFEST.json` (incluidos en el repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
