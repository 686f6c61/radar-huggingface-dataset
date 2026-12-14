# Jundot/Hy4-oQ4h-mtp

## Resumen

Hy4-oQ4h-mtp es una cuantizacion mixta de precision del modelo tencent/Hy4, el modelo insignia de tipo mixture-of-experts (MoE) del equipo Tencent Hy. El checkpoint, publicado por el usuario Jundot, conserva el modelo de lenguaje, el codificador de vision y el drafter DFly2 integrado, y esta empaquetado en formato MLX para su ejecucion en hardware Apple Silicon a traves del motor oMLX. El modelo base cuenta con 770B parametros totales y 49B activos por token, y emplea Gated DeepSeek Sparse Attention con IndexCache y Hyper-Connections de identidad.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de escala frontier en equipos Apple con memoria unificada, algo impensable con los pesos en FP8 o BF16. El checkpoint pesa 451,9 GB en disco (420,9 GiB) y mantiene una media efectiva de 4,668 bits por peso en el conjunto completo, con 4,633 bits/peso en el backbone de lenguaje. La cuantizacion oQh aplica una transformacion de Hadamard a los pesos de los expertos antes de cuantizar, lo que reduce el numero de escalas necesarias y permite invertir el espacio ahorrado en bits adicionales en las proyecciones que mas lo aprovechan.

El modelo acepta entrada de texto e imagen (pipeline image-text-to-text) y esta pensado para despliegues en los que se prioriza la calidad a bajos bits sobre la portabilidad a otros motores, ya que el formato oQh esta disenado especificamente para oMLX. Se trata de un checkpoint legacy (oQh v1) que el autor tiene previsto migrar al formato oQh trellis (oQh v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeepSeek Sparse Attention, IndexCache e Hyper-Connections de identidad; incluye codificador de vision y drafter DFly2 |
| Parametros totales | 774,434B en el checkpoint cuantizado (modelo base: 770B) |
| Parametros activos | 49B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh mixta: 4-bit grupo 128, 5-bit grupo 128, affine 8-bit grupo 64, BF16 y FP32; media efectiva 4,668 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (license: other) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 770B parametros con 49B activos por token. La arquitectura combina Gated DeepSeek Sparse Attention con IndexCache, un mecanismo de atencion dispersa que reduce el coste computacional en contextos largos, e Hyper-Connections de identidad, que estabilizan el flujo de informacion entre capas. El checkpoint incluye tres componentes: el backbone de lenguaje (769,907B parametros logicos, 415,258 GiB de almacenamiento), el codificador de vision (1,235B parametros, 2,301 GiB) y el drafter DFly2 (3,291B parametros, 3,323 GiB), que oMLX ejecuta como Lightning MTP para decodificacion especulativa.

La cuantizacion se realizo a partir de la release FP8 tencent/Hy4-FP8 mediante oQ, el esquema de cuantizacion mixta del proyecto oMLX. La distribucion de bits es la siguiente: 560,493B pesos en oQh 4-bit grupo 128 (72,375% del total, 4,25 bits/peso efectivos), 183,610B en oQh 5-bit grupo 128 (23,709%, 5,25 bits/peso), 28,867B en affine 8-bit grupo 64 (3,728%, 8,50 bits/peso), 1,433B en BF16 (0,185%) y 0,031B en FP32 (0,004%). Los 5 bits se asignan a las proyecciones down de los expertos enrutados en 57 de las 77 capas MoE; atencion, indexer, experto compartido, MLP denso de la primera capa, embedding de tokens, cabeza de salida y drafter DFly2 permanecen en 8-bit affine; los routers y el codificador de vision en BF16; y las mezclas de hyper-connection en FP32. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y respuesta sobre ellas (image-text-to-text) gracias al codificador de vision integrado.
- Decodificacion especulativa mediante el drafter DFly2, ejecutado como Lightning MTP en oMLX, que acelera la generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes en equipos Apple: el modelo acepta texto e imagen, por lo que puede procesar capturas, diagramas o formularios escaneados y responder preguntas sobre ellos en un Mac con memoria unificada suficiente.
- Asistentes conversacionales locales de alta calidad: con 49B parametros activos y decodificacion especulativa via DFly2, es adecuado para chat multi-turno en local donde la privacidad impide enviar datos a la nube.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion mixta oQh (4/5/8 bits) en un MoE de 770B, comparando con la release FP8 original.
- Prototipado de pipelines multimodales en oMLX: desarrolladores que ya usan el motor oMLX pueden integrar entrada de imagen y texto sin adaptar el formato de pesos.
- Evaluacion de decodificacion especulativa: el drafter DFly2 integrado permite medir ganancias de throughput frente a generacion autoregresiva estandar en hardware Apple.
- Despliegue en estaciones de trabajo con memoria unificada grande: al ocupar 420,9 GiB, encaja en configuraciones de Apple Silicon con 512 GB de memoria unificada para inferencia local de un modelo frontier.
- Generacion de codigo y matematicas: no hay datos especificos de rendimiento en estas tareas en la informacion disponible, por lo que su idoneidad debe validarse empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 420,9 GiB de almacenamiento para los pesos (451,9 GB en disco); la inferencia requiere memoria unificada suficiente para cargar el checkpoint completo, ademas del overhead de activaciones y cache KV.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 512 GB o superior; no es compatible con GPUs NVIDIA de consumo ni con CUDA, ya que el formato es MLX y requiere oMLX.
- Cabe en consumer GPU: no. No cabe en ninguna GPU de consumo convencional (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: exclusivamente oMLX con soporte de Hy4 (jundot/omlx#5463); oMLX 0.8.0 y anteriores no pueden cargarlo. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-oQ4h-mtp (este) | 774,434B (49B activos) | no disponible | oQh mixta 4/5/8 bits, 4,668 bits/peso | Tencent Hy License | MLX via oMLX |
| tencent/Hy4 (base) | 770B (49B activos) | no disponible | BF16/FP8 | Tencent Hy License | Hugging Face |
| tencent/Hy4-FP8 | 770B (49B activos) | no disponible | FP8 | Tencent Hy License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint legacy (oQh v1): el autor ha anunciado su migracion al formato oQh trellis (oQh v2), por lo que este checkpoint quedara obsoleto.
- Dependencia estricta de oMLX: requiere una version con soporte de Hy4 (jundot/omlx#5463); oMLX 0.8.0 y anteriores no pueden cargarlo. No funciona en vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware Apple Silicon con memoria unificada muy grande (512 GB o mas); no es desplegable en GPUs NVIDIA.
- La cuantizacion a 4,668 bits/peso puede degradar la calidad respecto a la release FP8, especialmente en tareas sensibles a la precision numerica.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de evaluacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte de castellano.
- Licencia Tencent Hy License: es necesario revisar el archivo LICENSE para conocer las restricciones de uso comercial, ya que no se detallan en la model card.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Hy4-oQ4h-mtp
- Modelo base: https://huggingface.co/tencent/Hy4
- Release FP8: https://huggingface.co/tencent/Hy4-FP8
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- PR de soporte Hy4 en oMLX: https://github.com/jundot/omlx/pull/5463
- PR del formato oQh: https://github.com/jundot/omlx/pull/5317
