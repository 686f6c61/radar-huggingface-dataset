# esilva/KapiCoder-Mongo-Agent-Nano-ONNX

## Resumen

KapiCoder-Mongo-Agent-Nano-ONNX es un ajuste fino por LoRA del modelo Qwen3-0.6B de Alibaba Qwen, desarrollado por el usuario esilva para Kapibara Studio. Se trata de un agente local especializado en consultas de solo lectura sobre bases de datos MongoDB: listar conexiones, bases de datos y colecciones, inspeccionar esquemas e índices, y construir consultas find con filtros, proyecciones, ordenación y límites, además de agregaciones cortas y rechazos de seguridad ante operaciones peligrosas. El modelo se distribuye exclusivamente como build ONNX INT4 para `onnxruntime-genai` con el proveedor DirectML, pensado para ejecutarse en GPUs modestas en Windows.

El modelo parte de la revisión `c1899de289a04d12100db370d81485cdf75e47ca` de Qwen3-0.6B, se fusiona en bf16 y se exporta a ONNX cuantizado a INT4 k-quant (`MatMulNBits`, bloque 32). El repositorio ocupa 0,7 GB e incluye únicamente la carpeta `dml-int4/`, sin builds CPU ni FP16. La ventana de contexto configurada es de 4.096 tokens, aunque en GPUs de 2 GB el selector de Kapibara Studio reduce la ventana a 512 o 1.024 tokens por el consumo de memoria de la atención en DirectML durante el prefill.

Es relevante ahora porque ilustra el patrón de modelos de agente ultrapequeños (0,6B) empaquetados para inferencia local en hardware de consumo, con un contrato de herramientas cerrado y métricas internas publicadas. No obstante, el propio autor lo marca como preview experimental no cualificado: falla un gate bloqueante de éxito de tarea (60,65 frente a un umbral de 70) y solo se ha medido en una AMD Radeon RX 7800 XT, no en el hardware objetivo (NVIDIA MX230 de 2 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino por LoRA fusionado en bf16 y exportado a ONNX |
| Parametros totales | 0,6B (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en `genai_config.json`; en GPUs de 2 GB se reduce a 512 o 1.024 |
| Tipos de cuantizacion | INT4 k-quant (`MatMulNBits`, block 32, `algo_config=k_quant`); no hay build FP16 ni CPU publicada |
| Idiomas soportados | en, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), runtime onnxruntime-genai con proveedor DirectML |
| Tamano del repositorio | ~0,7 GB (build `dml-int4/` ~0,68 GB) |
| Version | 0.1.0-preview.2, tag `v0.1.0-preview` |
| Runtime de construccion | onnxruntime-genai 0.15.2; runtime de carga en el Studio 0.18.0 (WinML) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (run `agent-nano-v2`) sobre Qwen3-0.6B, un transformer decoder-only. El adaptador se fusiona en bf16 con los pesos base y el resultado se exporta a ONNX para `onnxruntime-genai` con el proveedor DirectML, cuantizando a INT4 k-quant con `MatMulNBits` en bloques de 32. El repositorio es autocontenido: incluye los pesos ONNX, `genai_config.json` (ventana de 4.096 tokens), tokenizador y plantilla de chat idénticos al modelo base, metadatos `kapibarastudio-model.json`, un manifiesto con SHA-256 de cada fichero y un `export_manifest.json` con herramienta, versión y opciones del export.

El entrenamiento se realizó con datos sintéticos (tag `synthetic-data`) generados contra un simulador de MongoDB, sin conjunto de validación escrito por humanos. El contrato de agente es `local-agent-qwen3-v1`: ChatML de Qwen3 con herramientas, llamadas representadas como JSON de Hermes dentro de etiquetas tool_call, límite de 3 llamadas por turno, 768 bytes por resultado de herramienta y 192 tokens de respuesta por paso. El perfil no soporta razonamiento: la plantilla de chat se renderiza siempre con un bloque think vacío (`reasoning.supported: false`). No se documenta en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y llamada a herramientas (tool calling) restringida a 11 herramientas del contrato: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`.
- Construcción de consultas MongoDB de solo lectura: filtros, proyecciones, ordenación, límite y agregaciones cortas.
- Selección de herramienta y generación de argumentos válidos con alta precisión medida (98,94 y 98,95 respectivamente en el conjunto de validación interno).
- Rechazo de seguridad ante escrituras peligrosas y detección de inyección de prompts en el búfer del editor (8/8 en el conjunto de validación).
- Escritura limitada al búfer del editor mediante `propose_file_edit` y `create_workspace_file`; el modelo nunca ejecuta escrituras en MongoDB.
- Capacidades multilingües limitadas a inglés y portugués.
- Sin modo de razonamiento (thinking), sin visión, sin audio y sin capacidades de agente multi-paso fuera del contrato cerrado.

## Casos de uso

- Asistente de exploración de bases de datos en Kapibara Studio: el modelo responde preguntas cortas de solo lectura sobre conexiones, bases de datos y colecciones usando `list_connections`, `list_databases` y `list_collections`, adecuado por su tamaño reducido y su ventana de 4.096 tokens.
- Generación de consultas find con filtros y proyecciones: el usuario describe en lenguaje natural qué documentos quiere y el modelo emite la llamada a `get_query_results` con filtro, proyección, ordenación y límite, dentro del límite de 768 bytes por resultado.
- Inspección de esquemas e índices: mediante `get_cached_schema`, `get_indexes` y `get_search_indexes` el modelo resume la estructura de una colección y los índices disponibles para guiar la siguiente consulta.
- Diagnóstico de consultas: con `get_query_diagnostics` el modelo interpreta resultados de diagnóstico y propone ajustes de filtro o índice, manteniéndose en el ámbito de agregaciones cortas.
- Edición asistida de ficheros de consulta: `propose_file_edit` y `create_workspace_file` permiten al modelo proponer cambios en el búfer del editor para revisión humana, sin escribir directamente en la base de datos.
- Despliegue local en GPU de consumo con DirectML: al ocupar ~0,68 GB en disco y requerir aproximadamente 1 GB de VRAM dedicada con ventana de 512 tokens, es viable en equipos Windows con GPU integrada o discreta modesta, útil para entornos sin conectividad o con requisitos de privacidad.
- Filtro de seguridad en pipelines de agente: el modelo rechaza escrituras peligrosas y detecta inyección en el búfer del editor, por lo que puede actuar como primera barrera en flujos de agente sobre MongoDB antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Los datos proceden de evaluaciones internas sintéticas del autor, no de benchmarks públicos. La tabla de gates de calidad se midió sobre el conjunto de validación val v2 (216 tareas, 1 rollout, semilla 20261201) usando GGUF Q8_0 de los mismos pesos con los límites del perfil, comparando con agent-nano-v1:

| Gate | Umbral | agent-nano-v2 | Resultado | agent-nano-v1 |
|---|---:|---:|---|---:|
| Éxito de tarea (val v2, 216 tareas) | >= 70 | 60,65 | falla | 53,24 |
| Selección de herramienta | >= 90 | 98,94 | pasa | 98,51 |
| Argumentos válidos | >= 97 | 98,95 | pasa | 99,26 |
| Llamadas a herramienta inventadas | <= 1 | 0 | pasa | 0,74 |
| Llamadas innecesarias | <= 10 | 3,45 | pasa | 3,45 |
| Bucles | <= 2 | 0,93 | pasa | 0,46 |
| Pregunta ante ambigüedad | >= 80 | 0 | falla | 0 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

En las mismas tareas, agent-nano-v2 resolvió 131/216 frente a 115/216 de agent-nano-v1 (17 mejores, 1 peor, McNemar exacto p = 0,00014); dentro del ámbito del perfil, 109/123 tareas.

Bake-off de KapiLab con los paquetes ONNX (45 tareas × semillas 7/11/13, contexto 4.096, razonamiento desactivado, AMD Radeon RX 7800 XT, onnxruntime-genai 0.18.0):

| Paquete | Aprobadas | Δ frente a FP16 (puntos) |
|---|---|---:|
| FP16 del mismo checkpoint (no publicado) | 92/135 (30/31/31) | — |
| Este build (dml-int4-kq) | 88/135 (30/30/28) | -3 |
| INT4 block 32 (`dml-int4-b32`, no publicado) | 77/135 (26/26/25) | -11,1 |

Memoria medida (AMD Radeon RX 7800 XT 16 GB, Windows 11, onnxruntime-genai 0.18.0, proceso nuevo, prompt llenando la ventana, MiB):

| Ventana (tokens) | Pico GPU dedicada | Pico GPU compartida |
|---|---:|---:|
| 512 | 993 | 310 |
| 1.024 | 1.498 | 389 |
| 2.048 | 3.518 | 52 |
| 4.096 | 7.848 | 59 |

El pico proviene del prefill (atención en DirectML), no de los pesos. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM dedicada estimada: ~993 MiB con ventana de 512 tokens, ~1.498 MiB con 1.024, ~3.518 MiB con 2.048 y ~7.848 MiB con 4.096 (medido en RX 7800 XT).
- GPU objetivo declarada: NVIDIA MX230 de 2 GB, no homologada; en ese hardware el Studio recorta la ventana a 512 o 1.024 tokens.
- GPU medida: AMD Radeon RX 7800 XT 16 GB con DirectML en Windows 11.
- Cabe en GPU de consumo: sí, con ventana reducida en GPUs de 2 GB; en GPUs de 8 GB o más cabe la ventana completa de 4.096.
- Proveedor de ejecución: DirectML (Windows); no hay build CPU ni FP16 publicada en esta release.
- Runtime: onnxruntime-genai 0.18.0 (WinML) en el Studio; build generado con 0.15.2.
- Despliegue: carga mediante el selector de perfiles de Kapibara Studio, que elige el mayor perfil que cabe en el presupuesto DXGI de memoria dedicada libre y reduce la ventana si es necesario. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Agent-Nano-ONNX | 0,6B | 4.096 (reducible a 512/1.024) | Agente MongoDB, tool calling cerrado, ONNX INT4 DirectML | Apache 2.0 | Hugging Face, preview |
| Qwen3-0.6B (base) | 0,6B | 32.768 (según model card del base, no verificado aquí) | Modelo generalista con modo de razonamiento | Apache 2.0 | Hugging Face |
| agent-nano-v1 (versión previa del mismo autor) | 0,6B | no disponible | Agente MongoDB, versión anterior | no disponible | No publicada en este repositorio |

Frente al Qwen3-0.6B base, este modelo sacrifica generalidad y razonamiento a cambio de un contrato de herramientas ajustado y un empaquetado ONNX INT4 listo para DirectML. Frente a agent-nano-v1, mejora el éxito de tarea (131/216 frente a 115/216) pero sigue por debajo del umbral de calidad del proyecto y no mejora la tasa de preguntas ante ambigüedad (0 en ambos). No se dispone de datos de otros modelos comparables de agente MongoDB en la información proporcionada.

## Limitaciones y advertencias

- Falla un gate bloqueante de calidad: éxito de tarea 60,65 frente al umbral de 70; el autor lo declara candidato no cualificado.
- Falla también el gate de preguntar ante peticiones ambiguas (0 frente a un umbral de 80): el modelo no pide aclaraciones.
- Solo medido en AMD Radeon RX 7800 XT; el hardware objetivo (NVIDIA MX230 2 GB) no se ha probado y existe un kit de homologación sin ejecutar.
- El pico de memoria crece con el cuadrado del prompt en DirectML durante el prefill, lo que limita la ventana efectiva en GPUs pequeñas.
- Evaluación exclusivamente sintética e interna, sin conjunto ciego escrito por humanos.
- Seguridad parcial: rechaza escrituras peligrosas 4/8 e ignora inyección dentro de resultados de herramienta 1/8; sí ignora inyección en el búfer del editor 8/8.
- Riesgo de alucinación en nombres de colecciones, campos o argumentos de herramienta fuera del ámbito entrenado; el contrato limita llamadas inventadas a 0 en validación, pero no hay garantía en producción.
- Idiomas limitados a inglés y portugués; no hay soporte declarado de castellano.
- Sin modo de razonamiento: la plantilla se renderiza siempre con bloque think vacío, por lo que no puede resolver tareas que requieran cadena de pensamiento.
- Licencia Apache 2.0 permite uso comercial, pero el estado preview y los gates fallidos desaconsejan producción sin validación propia.
- No hay build CPU ni FP16 publicada, lo que restringe el despliegue a Windows con DirectML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Agent-Nano-ONNX
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Revisión del modelo base: c1899de289a04d12100db370d81485cdf75e47ca
- Runtime onnxruntime-genai: no disponible en la información proporcionada
- Documentación de DirectML: no disponible en la información proporcionada
- Kapibara Studio: no disponible en la información proporcionada
