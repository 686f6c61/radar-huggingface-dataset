# enjalot/inkling-2-mini-varloop-gate-adapters

## Resumen

`enjalot/inkling-2-mini-varloop-gate-adapters` es un conjunto de adaptadores de puerta (*gate adapters*) de tipo *cross-pass* publicados por el usuario enjalot sobre el modelo base `thinkingmachines/Inkling-2-Mini` (y su variante Base) de Thinking Machines Lab. Los adaptadores son ligeros: 28,4 millones de parametros (0,11 % del backbone de 26B), y su funcion es habilitar el *looping* variable en tiempo de inferencia (K = 3..8 pasadas) congelando el 99,89 % de los pesos del modelo original.

El problema que resuelven es un ciclo limite de periodo 3 que aparece en el estado oculto del transformer *looped* cuando se hacen muchas pasadas (K = 1..30): sin adaptadores, el modelo entra en un triangulo de estados ocultos que degrada el rendimiento al aumentar la profundidad. Ajustando unicamente 145 tensores de puerta, el adaptador elimina ese comportamiento oscilatorio y permite escalar la profundidad de computo (*test-time compute*) de forma genuina, con mejoras medibles en tareas de encadenamiento multi-salto.

Es relevante ahora porque demuestra que el escalado en tiempo de inferencia mediante *looped transformers* puede ser efectivo sin reentrenar el backbone, y porque publica verificacion reproducible en una unica GPU NVIDIA G4 (95 GB, Blackwell) con scripts de evaluacion, trazas y checksums SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de puerta *cross-pass* sobre un transformer *looped* (`Inkling2LoopForConditionalGeneration`) |
| Parametros totales | 28,4 M en los adaptadores (145 tensores de puerta); backbone congelado de 26B |
| Parametros activos | No disponible (no es un MoE; el backbone si usa router Top-8 MoE segun las trazas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y mixta (mixed-precision) en los checkpoints publicados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

Los adaptadores actuan sobre un transformer con mecanismo de *looping* entre pasadas: el mismo bloque de capas se reutiliza K veces, con un estado oculto que se retroalimenta de una pasada a la siguiente. El adaptador modifica solo los 145 tensores de puerta que controlan el paso de informacion entre pasadas, dejando intactos los 26B parametros del backbone. El entrenamiento se hizo sobre el modelo base y sobre la variante Instruct, con dos variantes de precision (BF16 y mixta) por cada uno, sumando cuatro checkpoints en el repositorio.

La innovacion tecnica principal es la correccion del ciclo limite de periodo 3: los modelos `Inkling-2-Mini-Base` e `Instruct` sin modificar entran en un triangulo de estados ocultos estable entre las pasadas 4 y 30 (88,6 % y 78,3 % de varianza en PCA 2D; 4,0x y 3,2x mas cercanos cada delta = 3 pasadas). El adaptador elimina el diente de sierra y reduce la deriva un 41 % respecto a los pesos publicados por Kipkemboi en delta = 6 (0,0675 frente a 0,1151). Tambien se documenta un analisis forense de la cache KV: `fast_causal_conv1d` coincide con la referencia de PyTorch con `torch.equal == True` (diferencia 0,0) en prefill y primer paso de decodificacion para K = 3, 4, 6; el trazado del router Top-8 MoE muestra que la deriva entre generacion con y sin cache empieza en el redondeo BF16 de la capa 0 y provoca el primer cambio de experto en la visita 12.

## Capacidades

- Generacion de texto en ingles con modo de conversacion (variante Instruct) y modo base.
- Razonamiento multi-paso mediante encadenamiento de consultas (*multi-hop lookup*) con profundidad de computo ajustable (K = 3..8 pasadas).
- Escalado de computo en tiempo de inferencia: `set_loop_passes(model, K)` permite cambiar la profundidad de *looping* en cualquier momento sin recargar el modelo.
- Soporte de generacion con cache KV estandar (`use_cache=True`) en stacks CUDA modernos.
- Capacidad de seguir plantillas estructuradas (`[1]..[5]`, `KEY : VALUE`) y de emitir respuestas estrictas con formato `Final Answer:`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Razonamiento multi-salto sobre tablas de consulta: el adaptador permite resolver cadenas de 2 a 8 saltos con precision creciente al aumentar K (78,1 % en MultiHop-160 a K = 7 frente a 70,0 % a K = 3), util en tareas de trazabilidad de entidades o grafos de conocimiento.
- Evaluacion de mecanismos de *test-time compute*: investigadores que estudian *looped transformers* pueden usar estos adaptadores como punto de partida reproducible para comparar profundidades de bucle sin reentrenar el backbone.
- Generacion estructurada con formato fijo: la precision del 95,8 % en `Final Answer:` a K = 6 lo hace adecuado para pipelines que extraen respuestas concretas de cadenas de consulta.
- Analisis forense de caches KV: los scripts y trazas incluidos permiten diagnosticar deriva numerica entre decodificacion con y sin cache, relevante para depurar inferencia en produccion.
- Experimentos de generalizacion fuera de distribucion: el adaptador mantiene rendimiento con entidades nuevas y plantillas reformateadas (47,5 % a 83,8 % en OOD-160 a K = 7), util para validar robustez antes de desplegar.
- Prototipado de inferencia adaptativa: `set_loop_passes` permite ajustar el coste computacional por peticion segun la dificultad de la tarea, en escenarios donde la latencia y la precision deben equilibrarse.

## Benchmarks y rendimiento

| Benchmark | K = 3 | K = 7 | Notas |
|---|---|---|---|
| MultiHop-160 (Base, BF16) | 70,0 % | 78,1 % (125/160) | Base sin modificar a K = 3: 55,0 % |
| General-80 (Base, BF16) | 56,3 % (45/80) | No disponible | Igual que Base sin modificar a K = 3 |
| OOD-160 (Base, BF16) | 47,5 % (76/160) | 83,8 % (134/160) | p = 4,7e-15; 168 entidades nuevas |
| OOD-160 (Instruct, BF16) | 46,9 % (75/160) | 75,6 % (121/160) | p = 6,9e-9 |
| MultiHop-160 (Instruct, chat) | 70,0 % | 80,6 % (129/160) | Mixta; BF16 compacto: 80,0 % (128/160) |
| Gen-32 (Instruct, estricto) | No disponible | 91,7 % | K = 6 BF16: 95,8 % (23/24); K = 7 mixta: 91,7 %, 0 % degeneracion, EOS 97-100 % |
| Cadenas lookup 2..6 saltos | No disponible | 100/100 | K = 6, 7, 8 |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es de 26B parametros, por lo que en BF16 requiere del orden de 52 GB solo para pesos; los adaptadores anaden 28,4 M parametros (unos 57 MB en BF16).
- GPU recomendadas: NVIDIA G4 de 95 GB (Blackwell), usada en la verificacion publicada; tambien cabe en A100 80 GB o H100 80 GB en BF16.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion agresiva del backbone, no documentada en la informacion disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el cargador `inkling_varloop.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste crece con K (de 3 a 8 pasadas por token generado).

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| enjalot/inkling-2-mini-varloop-gate-adapters | 28,4 M (0,11 %) | No disponible | Apache 2.0 | Hugging Face |
| Tonykip/inkling-2-mini-base-varloop-gate-adapter | No disponible | No disponible | No disponible | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | No aplica | No disponible | No disponible | Hugging Face |

La comparativa con alternativas de otro tipo de modelo (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- La longitud de contexto del backbone no se documenta en la informacion disponible.
- El adaptador solo corrige el comportamiento de *looping*; no mejora capacidades generales del backbone (en General-80 iguala al Base sin modificar a K = 3).
- La generacion con cache KV puede divergir de la generacion sin cache por redondeo BF16 en la capa 0 y cambios de experto MoE; para diagnostico estricto se recomienda `use_cache=False` o atencion FP32 en la capa 0.
- El coste de inferencia crece linealmente con K; K = 8 puede ser inviable en entornos con latencia estricta.
- La licencia Apache 2.0 aplica a los adaptadores; la licencia del modelo base `thinkingmachines/Inkling-2-Mini` debe verificarse por separado antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las tareas de encadenamiento estricto dependen del formato `Final Answer:`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enjalot/inkling-2-mini-varloop-gate-adapters
- Informe interactivo (Space): https://huggingface.co/spaces/enjalot/inkling-2-mini-varloop-report
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Modelo Instruct: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de referencia de Kipkemboi: https://huggingface.co/Tonykip/inkling-2-mini-base-varloop-gate-adapter
- Cargador incluido en el repo: `inkling_varloop.py` (ruta relativa dentro del repositorio)
