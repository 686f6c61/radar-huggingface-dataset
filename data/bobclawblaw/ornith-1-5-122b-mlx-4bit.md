# BobClawblaw/Ornith-1.5-122B-MLX-4bit

## Resumen

Ornith-1.5-122B-MLX-4bit es una cuantizacion en 4 bits del modelo Ornith-1.5-122B (revision 346ec829dd63e107aad8771d74e885e901cec95d), un transformer de tipo MoE basado en la arquitectura Qwen3.5-MoE con 122.000 millones de parametros totales y 10.000 millones activos (122B-A10B), al que se ha anadido una torre de vision para tareas image-text-to-text. La cuantizacion la ha realizado el usuario BobClawblaw con mlx-vlm 0.7.9, generando pesos afines de 4 bits en grupos de 64 (routers y puertas de expertos compartidos en 8 bits), con un promedio de 4,544 bits por peso y un peso total de aproximadamente 65 GB. La torre de vision, el tokenizador y la plantilla de chat se conservan tal cual la release original.

El modelo resuelve inferencia multimodal (imagen y texto) en hardware Apple Silicon, concretamente en un Apple M5 Ultra mediante el motor Metal nativo de TensorFold, con soporte para hasta cuatro streams concurrentes, cache de prompt y un drafter de decodificacion especulativa (incoai/Ornith-1.5-122B-DFlash2). Es relevante porque permite ejecutar un MoE de 122B en una maquina Apple de gama alta con cuantizacion agresiva, algo poco habitual en modelos de este tamano. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con torre de vision |
| Parametros totales | 122B (122.000 millones) |
| Parametros activos | 10B (10.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine en grupos de 64 (routers y puertas de expertos compartidos en 8 bits); 4,544 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tamano del repo 69,6 GB; pesos cuantizados ~65 GB |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-MoE de 122B con 10B de parametros activos, al que se ha incorporado una torre de vision para procesar imagenes junto con texto (pipeline image-text-to-text). La cuantizacion se ha aplicado exclusivamente a los pesos del transformer: los routers y las puertas de los expertos compartidos se mantienen en 8 bits para preservar la precision del enrutamiento, mientras que el resto de pesos usa 4 bits afines en grupos de 64. La torre de vision, el tokenizador y la plantilla de chat no se han modificado respecto a la release original.

La conversion se ha realizado con mlx-vlm 0.7.9 mediante el comando `python -m mlx_vlm.convert` con `--q-bits 4 --q-group-size 64 --q-mode affine --dtype bfloat16`. El despliegue recomendado usa el motor Metal nativo de TensorFold sobre un Apple M5 Ultra, con un drafter DFlash2 para decodificacion especulativa, cache de prompt y hasta cuatro streams concurrentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento multimodal (image-text-to-text).
- Procesamiento de imagenes junto con instrucciones en lenguaje natural.
- Capacidad de operar con hasta cuatro streams concurrentes en el despliegue con TensorFold.
- Cache de prompt para reducir latencia en conversaciones multi-turno.
- Decodificacion especulativa mediante el drafter incoai/Ornith-1.5-122B-DFlash2.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo puede procesar imagenes y mantener conversaciones multi-turno con cache de prompt, lo que reduce el coste de reenvio de contexto en un Apple M5 Ultra.
- Analisis de documentos con imagenes: al combinar torre de vision y 10B de parametros activos, es adecuado para extraer informacion de capturas, diagramas o formularios en flujos internos sin salida a la nube.
- Prototipado de agentes multimodales: el soporte de hasta cuatro streams concurrentes permite atender varias sesiones simultaneas en un unico equipo, util para demos y pruebas de concepto.
- Investigacion en cuantizacion de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de cuantizar routers a 8 bits y el resto a 4 bits en un MoE de 122B.
- Despliegue de bajo coste en estaciones de trabajo Apple: con ~65 GB de pesos, cabe en un M5 Ultra con memoria unificada amplia, evitando GPUs dedicadas.
- Generacion aumentada por recuperacion con imagenes: la cache de prompt y la decodificacion especulativa reducen la latencia en consultas repetidas sobre un corpus fijo de imagenes y texto.
- Evaluacion de decodificacion especulativa: el drafter DFlash2 permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~65 GB para los pesos cuantizados a 4 bits, mas overhead de cache KV y activaciones (no cuantificado en la informacion).
- GPU recomendadas: Apple M5 Ultra (configuracion de referencia del autor); no se documentan GPUs NVIDIA.
- Cabe en consumer GPU: no disponible; el modelo esta orientado a Apple Silicon con memoria unificada amplia.
- Opciones de despliegue: TensorFold (motor Metal nativo, con drafter DFlash2, cache de prompt y hasta cuatro streams) y mlx-vlm.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la recipe del autor incluye mediciones no reproducidas aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.5-122B-MLX-4bit | 122B totales / 10B activos | no disponible | MIT | Hugging Face (MLX, 4-bit) |
| ornith-ai/Ornith-1.5-122B | 122B totales / 10B activos | no disponible | MIT | Hugging Face (release original) |
| incoai/Ornith-1.5-122B-DFlash2 | no disponible (drafter) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la precision respecto al modelo base en tareas de razonamiento y vision; no se han publicado evaluaciones comparativas.
- Los routers y puertas de expertos en 8 bits mitigan el colapso de enrutamiento, pero no eliminan el riesgo de perdida de calidad en el MoE.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos del modelo.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar comportamiento en contextos largos o en castellano.
- El despliegue esta orientado a Apple Silicon (MLX/Metal); no se documenta soporte para CUDA ni para vLLM, llama.cpp u Ollama.
- Requiere ~65 GB de memoria unificada, lo que excluye la mayoria de equipos consumer.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los terminos de la release original y del drafter DFlash2.
- El recuento de parametros de Hugging Face esta sin verificar; el dato 122B-A10B proviene de la model card.

## Enlaces

- https://huggingface.co/BobClawblaw/Ornith-1.5-122B-MLX-4bit
- https://huggingface.co/ornith-ai/Ornith-1.5-122B
- https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/main/LICENSE
- https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- https://github.com/ashhart/TensorFold
- https://github.com/BobClawblaw/ornith-15-122b-mlx-m5-ultra
- https://recipes.c21r.com/recipe/ornith-15-122b-mlx-m5-ultra/
- https://recipes.c21r.com/
