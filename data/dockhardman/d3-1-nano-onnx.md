# dockhardman/d3.1-nano-onnx

## Resumen

`d3.1-nano-onnx` es una exportación cuantizada a ONNX Runtime del camino de texto de `vllm-sr/d3.1-nano`, un modelo de decisión de tipo "system-one" orientado a clasificación zero-shot. Lo publica el usuario `dockhardman` sobre la revisión `b7b1be1c6856` del modelo base y está pensado para ejecutarse solo en CPU, sin dependencias de PyTorch ni de Transformers, con el runtime `onnxruntime` y el proveedor CPU.

El modelo responde preguntas de tipo Choice, Yes/No y Score, devolviendo un logits de 255 vías en el último token real de cada fila. El grafo está construido en modo "state-once": una primera pasada codifica el bloque de estado (`State:`) y devuelve los estados pasados (`past_*`); las pasadas posteriores puntúan lotes de preguntas sobre ese estado reutilizado, reduciendo el coste de evaluar múltiples consultas sobre el mismo contexto.

Su relevancia práctica radica en que sirve como backend local por defecto de `jev-lite` (`LocalTypeSafe`, a partir de 0.0.16) y elimina la torre de visión para quedarse en un artefacto de 1,76 GiB en disco (repo de 1,9 GB) con pesos int8/int4 y speck de atención nativo `prefix_bidir`, lo que permite despliegues en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaNet con atención `prefix_bidir` (state-once); exportación a ONNX con `Scan` y bucle eliminado mediante inversa de bloque 2x2 |
| Parametros totales | No disponible (el paquete de pesos ocupa 1,76 GiB tras cuantización) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens |
| Tipos de cuantizacion | MatMul int8 (`MatMulNBits`), embeddings int4 (`GatherBlockQuantized`, block size 32), readout de 255 vías en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del upstream) |
| Formato de pesos | ONNX (opset 21), ejecutado con `onnxruntime` CPU |
| Pipeline | zero-shot-classification |
| Entrada | Solo texto (torre de visión eliminada) |
| Runtime / versiones de referencia | onnxruntime 1.32.0, onnx 1.24.0, torch 2.16.0, transformers 5.17.0 |
| Tamano del repositorio | ~1,9 GB |
| Modelo base | vllm-sr/d3.1-nano (revisión b7b1be1c6856) |

## Arquitectura y entrenamiento

El modelo base `vllm-sr/d3.1-nano` es un modelo de decisión con atención bidireccional de prefijo (`prefix_bidir`), entrenado para responder a preguntas Choice / Yes-No / Score. La exportación a ONNX conserva esa semántica dividiendo el prompt en dos bloques: el estado (`State:\n...`) y la pregunta (`\n\nQuestion:\n...`). Como la atención solo es bidireccional dentro de cada bloque y nunca hacia atrás desde el estado, la separación en dos pasadas reproduce exactamente la atención vista en entrenamiento (cero desfase train/serve).

La arquitectura recurrente Gated DeltaNet se exportó sin bucles explícitos, resolviendo la inversa triangular inferior unitaria con una inversa de bloque 2x2 recursiva y usando `Scan` sobre bloques de 64 tokens. La cuantización es solo de pesos y simétrica, con `MatMulNBits` en int8 y `GatherBlockQuantized` en int4 con tamaño de bloque 32 y nivel de precisión 4; el readout final de 255 clases permanece en fp32. El propio grafo expone `input_ids`, `lengths` y los `past_*` como entradas, y devuelve `logits` float32 `[rows, 255]` junto con los `present_*`. La torre de visión se ha eliminado por completo.

No se publican datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Respuesta a preguntas de tipo Choice (selección entre opciones), Yes/No y Score.
- Clasificación zero-shot sobre hasta 255 etiquetas (el readout devuelve 255 logits).
- Evaluación por lotes de varias preguntas reutilizando el mismo estado (`past_*`), útil cuando se consulta un contexto largo frente a múltiples preguntas.
- Contexto de hasta 8.192 tokens.
- Ejecución pura en CPU con ONNX Runtime (sin torch ni transformers).
- Sin soporte de visión (la torre de visión fue eliminada en esta exportación).
- No se documentan capacidades de tool calling, agentes, ni modo thinking en la información disponible.

## Casos de uso

- Enrutamiento y moderación en el borde: clasificar mensajes de usuario en categorías (spam, soporte, reclamación, etc.) con etiquetas Choice/Score usando un modelo ONNX de 1,76 GiB en CPU, sin depender de GPU ni de librerías Python pesadas.
- Backend local de `jev-lite` (`LocalTypeSafe`): este paquete es el backend por defecto a partir de 0.0.16, por lo que se usa directamente para respuestas tipadas y seguras en entornos locales.
- Evaluación reutilizando estado: codificar una vez un documento o contexto (`State:`) y puntuar varias preguntas sobre él en una sola pasada por pregunta, aprovechando el diseño state-once.
- Clasificación sensor/sidecar en dispositivos sin GPU: al requerirse solo `onnxruntime` CPU, encaja en servidores modestos, contenedores pequeños o entornos embebidos.
- Preguntas binarias Yes/No en controles automáticos: decidir si un texto cumple una condición (por ejemplo, si un ticket requiere escalado) con latencias p50 de ~543 ms en el benchmark del autor.
- Selección entre opciones (Choice) en asistentes y formularios: elegir entre un conjunto fijo de categorías sin necesidad de un LLM generativo completo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia de argmax con PyTorch BF16 (50 peticiones) | 50 / 50 |
| Brecha máxima de probabilidad | 0,0688 |
| Latencia CPU p50 / p95 (8 hilos, Arm GB10) | 542,6 ms / 664,7 ms |

Los datos proceden del apartado de verificación de la model card del autor frente al modelo original `vllm-sr/d3.1-nano` en BF16. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- Inferencia en CPU: el paquete está pensado para el proveedor CPU de `onnxruntime`; el benchmark del autor se midió con 8 hilos en Arm GB10.
- Pesos en disco: 1,76 GiB de pesos (repositorio de 1,9 GB); la RAM necesaria para cargar el grafo y tener los estados `past_*` en memoria no está documentada.
- GPU: no es necesaria; no se documenta configuración GPU en la información disponible.
- Opciones de despliegue: `onnxruntime` (proveedor CPU) y `jev-lite` como consumidor de referencia; no se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI para este artefacto ONNX.
- Latencia: p50 542,6 ms y p95 664,7 ms por petición en las condiciones del benchmark; el throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| d3.1-nano-onnx (este) | ONNX opset 21, int8/int4 | 8.192 tokens | onnxruntime CPU | Apache-2.0 | Sin visión, backend de jev-lite |
| vllm-sr/d3.1-nano | PyTorch BF16 (original) | 8.192 tokens | torch / transformers | Apache-2.0 (según upstream) | Incluye torre de visión; mayor huella de pesos |
| No se conocen otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directa documentada es el propio modelo base del que este artefacto es una cuantización. No hay terceros modelos equivalentes mencionados en la información disponible.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido eliminada; cualquier tarea multimodal queda fuera de alcance.
- El pipeline declarado es zero-shot-classification con 255 salidas de logits; no es un modelo generativo de texto libre y no debe usarse como tal.
- El autor no reporta idiomas soportados; no hay evidencia de cobertura multilingüe.
- La verificación se limita a 50 peticiones de portabilidad; es una muestra pequeña para garantizar fidelidad numérica general respecto a BF16 (la brecha máxima reportada es 0,0688).
- Las latencias reportadas dependen de Arm GB10 con 8 hilos; en otra CPU el rendimiento será distinto y no está medido.
- No se detallan métodos de mitigación de sesgos ni tasas de alucinación porque el uso previsto son decisiones sobre etiquetas cerradas, no generación abierta.
- Licencia Apache-2.0, compatible con uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` del paquete por las atribuciones heredadas del modelo base.
- Al ser un repo recién publicado (0 descargas, 0 likes, creado el 2026-12-25), no hay evidencia de comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/dockhardman/d3.1-nano-onnx
- Modelo base: https://huggingface.co/vllm-sr/d3.1-nano
- Paquete `jev-lite` en PyPI: https://pypi.org/project/jev-lite/
- Ficheros citados en la model card: `export/d3_nano_onnx_export.py`, `MANIFEST.json`, `LICENSE`, `NOTICE` (dentro del repositorio de Hugging Face)
