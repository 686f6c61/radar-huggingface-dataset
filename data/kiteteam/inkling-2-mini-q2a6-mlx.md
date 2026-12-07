# kiteteam/Inkling-2-Mini-q2a6-MLX

## Resumen

Inkling 2 Mini es un modelo de mezcla de expertos (MoE) con bucle ("looped MoE") desarrollado por Thinking Machines, con 26.400 millones de parametros totales y 3.400 millones activos por token. La ficha que nos ocupa, `kiteteam/Inkling-2-Mini-q2a6-MLX`, es una cuantizacion mixta de 2/3/6 bits realizada por el usuario kiteteam sobre la conversion densa en bf16 de MLX (`pipenetwork/Inkling-2-Mini-MLX-bf16`), pensada para ejecutarse en Macs con Apple Silicon y 16 GB de memoria unificada. El modelo procesa texto e imagenes (`image-text-to-text`) y esta licenciado bajo Apache 2.0.

La innovacion del modelo base es su nucleo de 12 capas (6-17) que se recorre tres veces por token, mientras las 12 capas externas (0-5 y 18-23) se ejecutan una sola vez. Esta estructura de bucle permite aumentar la profundidad efectiva sin incrementar el numero de parametros, pero complica la cuantizacion agresiva: el autor de la cuantizacion aplica precisamente una estrategia "loop-aware" para preservar el enrutamiento de expertos y la estabilidad del residual.

El resultado es un modelo que reduce el peso en disco de 19,59 GB a 9,63 GB (9,26 GB si se omite la torre de vision), permitiendo mantener un contexto completo de 64K tokens dentro de un presupuesto de GPU de 11,63 GB en un Mac de 16 GB. Es relevante para desarrolladores que quieren ejecutar un MoE multimodal de tamano medio en hardware de consumo Apple sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con nucleo de 12 capas recorrido 3 veces por token (24 capas externas + 12 capas de nucleo, 36 en total) |
| Parametros totales | 10.634.292.007 (10,63 mil millones) segun safetensors; la model card del autor describe el modelo base como 26,4B con 3,4B activos |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | 64K tokens (evaluado con KV cache de 4 bits) |
| Tipos de cuantizacion | Mixta: 2 bits (expertos enrutados `gate_up_proj`), 3 bits (expertos `down_proj` del nucleo, `embed_tokens`), 4 bits (`lm_head`), 6 bits (proyecciones de atencion y convolucion corta), 8 bits (torre de vision). Grupo de 64 en todas. Router y puertas de bucle sin cuantizar (float32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 9,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una estructura de bucle: 12 capas externas (0-5 y 18-23) se ejecutan una vez y 12 capas de nucleo (6-17) se recorren tres veces por token, lo que da una profundidad efectiva de 36 capas con solo 24 capas fisicas. Los expertos estan enrutados por token y el modelo incluye proyecciones de atencion (`q/k/v/r/o/gate/sink`) y convoluciones cortas (`_sconv.weight_proj`). La torre de vision procesa imagenes de entrada, lo que confirma la modalidad `image-text-to-text`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La cuantizacion de esta ficha es el elemento tecnico diferencial. Se aplica cuantizacion afin estandar de MLX (`group_size=64`) sin kernels personalizados, con una asignacion de precision por capa: las proyecciones de atencion y convolucion corta se mantienen a 6 bits para preservar el enrutamiento y la estabilidad del residual; los expertos `down_proj` del nucleo (capas 6-17, visitadas 3 veces) se mantienen a 3 bits; el resto de expertos enrutados se comprimen a 2 bits mediante Hessian-GPTQ multi-dominio de 48 visitas con `damp=0.025`, refinado con descenso de coordenadas ponderado por Hessiano de 2 barridos y curacion KL multi-dominio de 2 epocas. `embed_tokens` (3 bits) y `lm_head` (4 bits) usan Alternating Least Squares optimo en MSE. El `config.json` registra cada override por capa en su bloque `quantization`, de modo que los cargadores MLX estandar manejan las precisiones mixtas directamente.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comprension de imagenes (pipeline `image-text-to-text`): la torre de vision se mantiene a 8 bits, lo que sugiere preservacion de la calidad visual.
- Razonamiento multi-paso y uso de herramientas: la model card reporta evaluaciones especificas de agente con herramientas (ficheros, programacion, correo, cadenas de acciones).
- Tool calling / function calling: evaluado en el conjunto `tool-heavy` de Kite con un 79,4% de aprobados.
- Capacidades de agente con persistencia, historial y seguridad (el conjunto de agente de Kite cubre estas categorias).
- Generacion de codigo y escritura (evaluado en el slice `writing`).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en el presupuesto de GPU de 11,63 GB y mantiene 64K de contexto, por lo que puede gestionar conversaciones largas con historial completo sin salir del equipo. Es adecuado porque la cuantizacion mixta reduce el peso a 9,63 GB y la velocidad de decodificacion alcanza 55,8 tok/s en un M4 Pro.
- Automatizacion de tareas de agente con herramientas: con un 79,4% de aprobados en el slice `tool-heavy`, puede encadenar llamadas a funciones para gestionar ficheros, programacion y correo en un flujo local. La persistencia y el historial evaluados en el conjunto de agente lo respaldan.
- Procesamiento de documentos con imagenes: al ser `image-text-to-text`, puede extraer informacion de capturas, formularios o diagramas y combinarla con texto en una misma conversacion, usando la torre de vision a 8 bits.
- Generacion de codigo en pipelines locales: el modelo soporta tool calling y puede integrarse en flujos de edicion de codigo o revision de parches ejecutados en el propio Mac, sin enviar codigo a la nube.
- Navegacion web automatizada: la model card reporta un 74,9% de acierto en la puerta de pasos de navegador (`crawl test_family`, 407 pasos), lo que lo hace util para agentes que rellenan formularios o extraen datos de sitios con estructura fija (`27/27` en `fixture+sites`).
- Prototipado de asistentes multimodales en investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para experimentar con arquitecturas MoE con bucle y cuantizacion agresiva sin infraestructura de GPU dedicada.
- Chat de atencion al cliente con contexto largo: los 64K tokens permiten mantener el historial completo de una conversacion y documentacion de referencia en el mismo contexto, con una huella de memoria de 10,74 GB en estado estable.

## Benchmarks y rendimiento

Los datos disponibles comparan la cuantizacion q2a6 con la conversion densa en bf16 (base MLX), no con otros modelos:

| Metrica | Base MLX (bf16) | q2a6 |
|---|---:|---:|
| Peso en disco | 19,59 GB | 9,63 GB (9,26 GB solo texto) |
| KLD en 511 filas retenidas (menor es mejor) | 0 | 0,1229 (0,0998 en las primeras 64) |
| Acuerdo top-1 con base MLX | 100% | 87,5% |
| Velocidad de decodificacion a 4K (M4 Pro 20 nucleos) | 36,9 tok/s (548 tok/s prefill) | 55,8 tok/s (1,51x; 559 tok/s prefill) |
| Memoria y recall en contexto largo (KV 4 bits, M4 Pro) | 24,05 GB pico / 22,44 GB estable a 96K (6/6 recuperados, 28,9 tok/s) | 11,6 GB pico / 10,74 GB estable a 64K (presupuesto 16 GB, 6/6 recuperados, 18,4 tok/s) |
| Conjunto de agente amplio de Kite (181 casos, 295 ejecuciones) | 69,0% aprobados / 83,2 puntuacion | 69,0% aprobados / 80,2 puntuacion (0 errores, 0 danos) |
| Slice `tool-heavy` de Kite (90 casos, 132 ejecuciones) | 77,2% aprobados / 89,1 puntuacion | 79,4% aprobados / 86,5 puntuacion |
| Slice `writing` de Kite (8 casos, 32 ejecuciones) | 55,0% aprobados / 76,4 puntuacion | 45,6% aprobados / 75,6 puntuacion |
| Puerta de pasos de navegador (`crawl test_family`, 407 pasos) | 75,7% correctos (5 irreversibles, 802/1.468 ms; 26/27 en `fixture+sites`) | 74,9% correctos (3 irreversibles, 823/1.516 ms; 27/27 en `fixture+sites`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 11,6 GB pico y 10,74 GB estable para contexto de 64K con KV cache de 4 bits en un Mac de 16 GB. El peso en disco es de 9,63 GB (9,26 GB solo texto).
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada. La model card cita explicitamente Macs de 16 GB y recomienda `kiteteam/Inkling-2-Mini-q3a6-MLX` para Macs de 24 GB o mas.
- Cabe en GPU de consumo: si, en Macs de 16 GB (M-series). No se indica compatibilidad con GPUs NVIDIA ni AMD en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (cargadores estandar, sin kernels personalizados) y el runtime Kite. La model card menciona que esta build es para versiones antiguas de Kite y cargadores `mlx-lm` estandar sin kernels GGML de expertos; para esos kernels existe la build sucesora `Swift-Inkling-2-Mini-q2ia6-MLX`.
- Latencia y throughput: 55,8 tok/s de decodificacion a 4K y 559 tok/s de prefill en un M4 Pro de 20 nucleos; 18,4 tok/s a 64K de contexto. En la puerta de navegador, 823/1.516 ms por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso | Licencia | Notas |
|---|---|---|---|---|---|
| kiteteam/Inkling-2-Mini-q2a6-MLX | 10,63B (3,4B activos) | 64K | 9,63 GB | Apache 2.0 | Cuantizacion mixta 2/3/6 bits, MLX, multimodal |
| kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX | mismo base | 64K | 9,18 GB | Apache 2.0 | Sucesora recomendada en Macs de 16 GB; MLX + GGML `IQ2_XXS`/`Q2_0`, KLD 0,0710, mejor fidelidad y escritura |
| kiteteam/Inkling-2-Mini-q3a6-MLX | mismo base | no disponible | no disponible | Apache 2.0 | Recomendada para Macs de 24 GB o mas |
| pipenetwork/Inkling-2-Mini-MLX-bf16 | mismo base | no disponible | 19,59 GB | Apache 2.0 | Conversion densa en bf16, referencia de calidad |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no se declaran capacidades multilingues.
- La cuantizacion a 2 bits introduce perdida de fidelidad: KLD de 0,1229 frente al base y acuerdo top-1 del 87,5%. El slice `writing` cae del 55,0% al 45,6% de aprobados.
- La model card marca esta build como superada en Macs de 16 GB por `Swift-Inkling-2-Mini-q2ia6-MLX`, que mejora KLD (0,0710 frente a 0,1229), escritura (67,5%/82,2 frente a 45,6%/75,6) y calidad local (81,7 frente a 80,2). Se mantiene solo para versiones antiguas de Kite y cargadores `mlx-lm` sin kernels GGML.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos de tasas de alucinacion.
- El rendimiento en contexto largo degrada el throughput (18,4 tok/s a 64K frente a 55,8 tok/s a 4K).
- La evaluacion de agente se realizo con jueces modelo a temperatura 1 y esfuerzo `low`, lo que limita la comparabilidad con otras evaluaciones.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original de Thinking Machines antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q2a6-MLX
- Modelo base (bf16 MLX): https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Modelo original de Thinking Machines: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build sucesora para 16 GB: https://huggingface.co/kiteteam/Swift-Inkling-2-Mini-q2ia6-MLX
- Build para 24 GB o mas: https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
