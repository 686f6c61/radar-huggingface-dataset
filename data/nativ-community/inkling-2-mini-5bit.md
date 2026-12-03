# nativ-community/Inkling-2-Mini-5bit

## Resumen

Inkling-2-Mini-5bit es una exportación en formato MLX del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines Lab. Se trata de una cuantización AFFINE de 5 bits con tamaño de grupo 64, pensada para ejecutar inferencia de imagen-texto a texto en hardware Apple Silicon mediante la librería MLX-VLM. El repositorio lo mantiene la comunidad nativ-community y deriva del checkpoint nativo cuantizado del autor original, no de un BF16 previo a la cuantización.

El modelo base es una arquitectura MoE (mixture of experts) con 26.388.641.280 parámetros totales y un diseño de bucle iterativo: 24 capas físicas de decoder que ejecutan 48 visitas a través del bucle intermedio. Incorpora una torre de visión, routers y controladores de bucle que permanecen en coma flotante, mientras que las 72 proyecciones de expertos y los módulos de atención, embedding y cabeza de salida (250 módulos en total) están cuantizados a 5 bits. Incluye además un draft especulativo DSpark empaquetado para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de 26.000 millones de parámetros en un Mac con memoria unificada razonable, gracias a los 18,609 GB de pesos objetivo distribuidos en 4 shards, más 0,636 GB del draft. Es una opción práctica para desarrolladores que trabajan en ecosistema Apple y necesitan visión y razonamiento sin depender de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle iterativo (24 capas físicas, 48 visitas al bucle intermedio) y torre de visión |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AFFINE 5 bits, group size 64 (250 módulos cuantizados); torre de visión, routers, controladores de bucle, convoluciones y normalizaciones en coma flotante; tensores FP32 protegidos preservados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards; draft DSpark en mtp.safetensors |
| Tamano del repo | 19,3 GB (pesos objetivo 18,609 GB + draft 0,636 GB) |
| Libreria | mlx, mlx-vlm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un mecanismo de bucle: 24 capas físicas de decoder que se recorren 48 veces a través del bucle intermedio, lo que incrementa la profundidad efectiva sin multiplicar el número de capas almacenadas. Incluye una torre de visión para entrada de imágenes, routers de expertos, controladores y queries de bucle, y un draft especulativo DSpark para decodificación especulativa. Los pesos de expertos originales se publican en formato mixto NVFP4/MXFP8.

Esta exportación concreta no es un checkpoint original previo a la cuantización. Los pesos NVFP4/MXFP8 del autor se dequantizaron a una reconstrucción intermedia en BF16, y cada cuantización adicional (la de 5 bits AFFINE) se realizó directamente desde esa misma reconstrucción. Por tanto, los bits adicionales no restauran precisión perdida en el origen y la recuantización puede añadir error. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La validación realizada el 2026-11-30 confirma recarga estricta, cobertura completa de shards e índice, y que 889 tensores sin cambios coinciden byte a byte con la referencia en formas y dtypes, incluidos los parámetros FP32 protegidos. El SHA-256 del draft original coincide con el de origen. Estas comprobaciones son de integridad de conversión y funcionalidad básica, no de precisión ni de paridad numérica con el runtime original.

## Capacidades

- Generación de texto conversacional con soporte de razonamiento configurable mediante el parámetro reasoning_effort (incluye modo "none").
- Entrada de imagen y salida de texto (image-text-to-text) mediante torre de visión integrada.
- Razonamiento aritmético básico: la validación reporta respuestas correctas a 17 × 19 = 323.
- Decodificación especulativa con el draft DSpark empaquetado, que acelera la generación.
- Soporte de plantilla de chat mediante apply_chat_template de mlx-vlm.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento está presente pero no se documenta orquestación de agentes.
- Entrada de audio: no soportada en esta exportación.

## Casos de uso

- Asistente multimodal en local para macOS: un desarrollador puede cargar el modelo con mlx-vlm en un Mac con Apple Silicon y procesar consultas que combinen una imagen y una pregunta de texto, sin enviar datos a la nube, gracias a los 18,609 GB de pesos que caben en memoria unificada de gama alta.
- Análisis de capturas y documentos escaneados: la torre de visión permite describir imágenes y extraer información de ellas; en la validación se identificó correctamente un círculo rojo, lo que respalda tareas de inspección visual sencilla.
- Prototipado de razonamiento con control de esfuerzo: el parámetro reasoning_effort permite ajustar cuánto razona el modelo antes de responder, útil para comparar latencia y calidad en aplicaciones de soporte técnico o educativas.
- Generación acelerada con draft especulativo: en escenarios de alto volumen de peticiones cortas, el draft DSpark empaquetado reduce el coste por token al proponer tokens candidatos que el modelo principal verifica.
- Investigación en eficiencia de cuantización: al ser una recuantización derivada de NVFP4/MXFP8, sirve para estudiar la degradación acumulada de precisión y comparar con la exportación nativa en NVFP4 disponible en el mismo espacio de nombres.
- Despliegue en entornos Apple sin GPU NVIDIA: equipos de desarrollo que solo disponen de Mac pueden integrar el modelo en herramientas internas de análisis de imagen y texto mediante la API de mlx-vlm.
- Evaluación de modelos MoE con bucle: investigadores pueden medir el comportamiento de las 48 visitas al bucle intermedio sobre 24 capas físicas en tareas de razonamiento y visión, usando el código de reproducción incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta comprobaciones de integridad de conversión y pruebas funcionales básicas (aritmética 17 × 19 = 323 e identificación de un círculo rojo), que no constituyen una evaluación de precisión ni de paridad numérica con el runtime original.

## Requisitos de hardware

- Pesos objetivo: 18,609 GB en 4 shards, más 0,636 GB del draft DSpark. Se necesita memoria adicional para inferencia y cachés.
- VRAM/memoria unificada estimada: al menos ~20 GB libres para pesos; con cachés y overhead, se recomienda disponer de 32 GB o más de memoria unificada.
- Hardware validado: Apple M5 Max con MLX-VLM 0.8.1 (revisión fijada), MLX 0.32.4 y Transformers 5.16.1.
- GPU NVIDIA: no aplicable directamente; esta exportación es específica de MLX y no se ha validado en CUDA. Para CUDA existe la exportación nativa NVFP4 del mismo autor.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en equipos con memoria unificada suficiente (M-series Pro/Max/Ultra de gama alta). No hay datos de consumo en RTX 4090 u otras GPU consumer para este formato.
- Opciones de despliegue: mlx-vlm (runtime validado), con soporte de decodificación especulativa mediante load_drafter. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-5bit (esta ficha) | 26.388.641.280 | no disponible | MLX safetensors, 5 bits AFFINE | Apache 2.0 | Exportación comunitaria derivada de NVFP4/MXFP8; validada en Apple M5 Max |
| Inkling-2-Mini-nvfp4 | mismo modelo base | no disponible | NVFP4 nativo | Apache 2.0 | Exportación en precisión nativa del mismo espacio nativ-community; referencia para comparar degradación |
| thinkingmachines/Inkling-2-Mini | mismo modelo base | no disponible | Pesos originales mixtos NVFP4/MXFP8 | Apache 2.0 | Checkpoint original del autor; runtime de referencia |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~26.000 millones) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un checkpoint original previo a la cuantización: los pesos se reconstruyeron a BF16 desde NVFP4/MXFP8 y luego se recuantizaron a 5 bits; los bits adicionales no restauran precisión perdida y la recuantización puede añadir error.
- Las comprobaciones de validación son de integridad de conversión y funcionalidad básica, no de precisión, contexto completo ni paridad numérica con el runtime original.
- MLX-VLM usa activaciones en coma flotante en lugar de la cuantización de activaciones de referencia, lo que puede producir diferencias numéricas frente al runtime original.
- El razonamiento puede aparecer incluso con reasoning_effort="none"; es necesario preservar los tokens de mensaje para distinguir razonamiento de respuesta final, ya que eliminar todos los tokens especiales los concatena.
- Entrada de audio no soportada en esta exportación.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información proporcionada; aplican los riesgos generales de los modelos generativos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar LICENSE y la model card upstream (UPSTREAM_README.md) para condiciones adicionales del autor original.
- El repositorio tiene muy poca tracción (44 descargas, 0 likes) y fue creado el 2026-11-30; no hay historial de mantenimiento a largo plazo.
- Dependencia de revisiones fijadas de MLX-VLM (fork de Neywa-Labs) y versiones concretas de MLX y Transformers; cambios de versión pueden romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/Inkling-2-Mini-5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revisión fuente del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Exportación nativa NVFP4: https://huggingface.co/nativ-community/Inkling-2-Mini-nvfp4
- Implementación MLX-VLM (fork): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
- Script de conversión: convert_from_native.py (incluido en el repositorio)
- Metadatos de validación: validation.json, conversion.json, checksums.json (incluidos en el repositorio)
- Model card upstream: UPSTREAM_README.md (incluido en el repositorio)
