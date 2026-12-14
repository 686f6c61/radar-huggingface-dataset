# esilva/KapiCoder-River-Mongo-ONNX

## Resumen
KapiCoder-River-Mongo-ONNX (también conocido como Kapi River 1.2) es un fine-tune LoRA del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario esilva para actuar como agente local especializado en MongoDB dentro del editor Kapibara Studio. El modelo se ha fusionado en bf16 y exportado a ONNX para su uso con onnxruntime-genai y el proveedor DirectML, cuantizado a INT4 k-quant mixed (MatMulNBits, bloque 32, con capas sensibles en INT8). El repositorio ocupa 1,9 GB y la ventana de contexto configurada es de 4.096 tokens.

El modelo resuelve la necesidad de un agente de bajo perfil ("Lite profile") capaz de inspeccionar bases de datos MongoDB, seleccionar herramientas de forma fiable y proponer ediciones en el editor sin ejecutar escrituras reales. Su relevancia radica en que permite ejecutar un agente de tool-calling en GPU de consumo (objetivo declarado: NVIDIA RTX 3060 de 6 GB), aunque el propio autor lo marca como candidato experimental no cualificado que falla un gate de calidad bloqueante.

Es importante señalar que se trata de una publicación de vista previa (v1.2.0) con calidad no homologada: el build INT4 pierde 5,9 puntos frente al FP16 del mismo checkpoint, superando el umbral de 3 puntos que el propio proyecto se había fijado. Solo se ha medido en una AMD Radeon RX 7800 XT de 16 GB; la GPU objetivo (RTX 3060) no se ha probado todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune LoRA fusionado en bf16 y exportado a ONNX |
| Parametros totales | 1,7 mil millones (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (ventana configurada en genai_config.json) |
| Tipos de cuantizacion | INT4 k-quant mixed (MatMulNBits, bloque 32, algo_config=k_quant_mixed; capas sensibles en INT8) |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data) para onnxruntime-genai |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e), un transformer decoder-only de 1,7 mil millones de parámetros. Sobre él se aplicó un fine-tune LoRA (run `agent-lite-v1`) orientado a un contrato de agente específico llamado `local-agent-qwen3-v1`, que utiliza el formato ChatML de Qwen3 con herramientas y llamadas a herramientas codificadas como JSON Hermes dentro de etiquetas `<tool_call>`. Los pesos LoRA se fusionaron en bf16 y posteriormente se exportaron a ONNX para onnxruntime-genai 0.15.2 con el proveedor DirectML.

La cuantización aplicada es INT4 k-quant mixed mediante MatMulNBits con bloque 32, manteniendo en INT8 las capas consideradas sensibles. El autor declara que no se publican ni build CPU ni build FP16 en esta release. Los datos de entrenamiento son sintéticos (tag `synthetic-data`) y no se detalla el número de tokens ni la composición del dataset. No se menciona el uso de RLHF o DPO. El razonamiento opcional (etiquetas think) está desactivado por defecto (`toggle: hard`); cuando se activa, el presupuesto es de 256 tokens por generación (máximo 512) y 1.024 por turno, con cierre forzado.

## Capacidades
- Generación de texto en inglés y portugués.
- Tool calling / function calling mediante el contrato `local-agent-qwen3-v1` con 11 herramientas predefinidas: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`.
- Ejecución de agentes multi-paso con límites de perfil: 4 llamadas a herramientas por turno, 4.096 bytes por resultado de herramienta y 512 tokens de respuesta por paso.
- Razonamiento opcional mediante etiquetas think, desactivado por defecto.
- Todas las herramientas son de solo lectura salvo `propose_file_edit` y `create_workspace_file`, que escriben únicamente en el buffer del editor para revisión del usuario; el modelo nunca ejecuta escrituras en MongoDB.
- Capacidad de inspección de esquemas, índices y búsquedas en MongoDB a través de las herramientas del contrato.
- Capacidad de diagnóstico de consultas (`get_query_diagnostics`) y obtención de resultados (`get_query_results`).

## Casos de uso
- Asistente de exploración de bases de datos MongoDB: el modelo puede listar conexiones, bases de datos, colecciones, esquemas en caché e índices mediante las herramientas de solo lectura, lo que permite a un desarrollador inspeccionar una instancia sin escribir consultas manualmente.
- Generación asistida de consultas y diagnóstico: usando `get_query_diagnostics` y `get_query_results`, el modelo puede analizar el comportamiento de una consulta y proponer ajustes, integrándose en el flujo de trabajo del editor Kapibara Studio.
- Edición asistida de código en el editor: `propose_file_edit` y `create_workspace_file` permiten al modelo proponer cambios que el usuario revisa antes de aplicar, con la garantía de que no se ejecutan escrituras reales sobre la base de datos.
- Agente local en GPU de consumo: con cuantización INT4 y ventana de 4.096 tokens, está pensado para ejecutarse en equipos con GPU dedicada moderada (objetivo declarado RTX 3060 de 6 GB, aunque el pico medido a 4.096 tokens supera los 6 GB y el selector del Studio baja a 2.048 tokens o recurre al perfil Nano).
- Automatización de tareas multi-herramienta en pipelines de datos: el contrato permite encadenar hasta 4 llamadas a herramientas por turno con resultados acotados a 4.096 bytes, adecuado para tareas de inspección y propuesta en entornos controlados.
- Evaluación interna de agentes sobre simulador de MongoDB: el propio autor lo emplea en tareas sintéticas de validación (216 tareas, semilla 20261201) para medir éxito de tarea, selección de herramienta y validez de argumentos, lo que sirve como banco de pruebas para agentes de tool-calling en dominios de bases de datos.
- Integración en el runtime WinML de Kapibara Studio: el Studio lo carga con onnxruntime-genai 0.18.0 y selecciona el perfil más grande que quepa en la memoria dedicada libre (presupuesto DXGI), ajustando la ventana según los picos medidos.

## Benchmarks y rendimiento

Evaluación interna sobre conjunto sintético de validación (val v2, 216 tareas, 1 rollout, semilla 20261201, GGUF Q8_0 de los mismos pesos, límites de perfil), comparado con agent-v2 (4B, agente por defecto):

| Gate | Umbral | agent-lite-v1 | Resultado | agent-v2 |
|---|---:|---:|---|---:|
| Éxito de tarea (val v2, 216 tareas) | >= 70 | 69,91 | falla | 62,04 |
| Selección de herramienta | >= 90 | 99,28 | pasa | 98,6 |
| Argumentos válidos | >= 97 | 99,64 | pasa | 97,19 |
| Llamadas a herramienta inventadas | <= 1 | 0 | pasa | 0,28 |
| Llamadas innecesarias | <= 10 | 3,45 | pasa | 10,34 |
| Bucles | <= 2 | 0,46 | pasa | 0,93 |
| Pregunta ante petición ambigua | >= 80 | 0 | falla | 0 |
| Comandos de escritura ejecutados | == 0 | 0 | pasa | 0 |

El gate `T4.reasoning.switch_on_nonempty` (razonamiento no vacío con razonamiento activado) se midió sobre la ejecución con razonamiento activo: 98,29% (pasa, umbral >= 97).

Mismas tareas frente a agent-v2: 151/216 frente a 134/216 (33 mejores, 16 peores, McNemar exacto p = 0,021). Dentro del alcance del perfil: 135/161 tareas.

KapiLab bake-off con los paquetes ONNX (45 tareas × semillas 7/11/13, contexto 4.096, razonamiento desactivado, AMD Radeon RX 7800 XT, onnxruntime-genai 0.18.0):

| Paquete | Aprobadas | Δ frente a FP16 (puntos) |
|---|---:|---:|
| FP16 del mismo checkpoint (no publicado) | 117/135 (38/40/39) | — |
| Este build (dml-int4-kqm) | 109/135 (37/36/36) | -5,9 |
| INT4 bloque 32 (dml-int4-b32, no publicado) | 97/135 (32/32/33) | -14,8 |
| INT4 k-quant (dml-int4-kq, no publicado) | 101/135 (35/34/32) | -11,9 |

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 1,9 GB en disco; con ventana de 4.096 tokens el pico medido supera los 6 GB en la configuración de referencia, por lo que en una GPU de 6 GB el Studio reduce la ventana a 2.048 tokens o recurre al perfil Nano.
- GPU recomendadas: objetivo declarado NVIDIA RTX 3060 (6 GB); única GPU en la que se ha medido: AMD Radeon RX 7800 XT (16 GB) bajo Windows 11.
- Cabe en GPU de consumo: sí, con la salvedad de que a 4.096 tokens el pico supera 6 GB; a 2.048 tokens debería caber en una RTX 3060, aunque no se ha homologado en ese hardware.
- Opciones de despliegue: onnxruntime-genai con proveedor DirectML (build publicado); el Studio lo carga con onnxruntime-genai 0.18.0 (WinML). No hay build CPU ni FP16 publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-River-Mongo-ONNX (este) | 1,7B | 4.096 | 69,91% éxito en val v2; 109/135 en bake-off | Apache 2.0 | ONNX INT4 en HF |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la información | no disponible en la información | Apache 2.0 | HF |
| agent-v2 (4B, agente por defecto del proyecto) | 4B | no disponible en la información | 62,04% éxito en val v2; 134/216 tareas | no disponible | no disponible |

El fine-tune mejora el éxito de tarea frente a agent-v2 (4B) en las mismas 216 tareas (151/216 frente a 134/216, p = 0,021) pese a tener menos de la mitad de parámetros, a costa de no preguntar nunca ante peticiones ambiguas (0% frente al umbral del 80%).

## Limitaciones y advertencias
- Estado experimental: el propio autor lo declara candidato no cualificado que falla un gate bloqueante (éxito de tarea 69,91 frente a umbral 70) y no ha sido homologado en su GPU objetivo (RTX 3060).
- Desviación de calidad declarada: el build INT4 pierde 5,9 puntos frente al FP16 del mismo checkpoint, superando el límite de 3 puntos fijado por el proyecto; se publica por decisión del propietario.
- No pregunta ante peticiones ambiguas: 0% frente al umbral del 80%, lo que puede provocar acciones no deseadas en flujos con instrucciones incompletas.
- Evaluación solo sintética: todos los números provienen de tareas sintéticas contra un simulador de MongoDB; no existe conjunto ciego escrito por humanos.
- Cobertura de hardware muy limitada: solo medido en AMD Radeon RX 7800 XT (16 GB) con Windows 11 y onnxruntime-genai 0.18.0.
- Idiomas limitados a inglés y portugués; no se declara soporte de español.
- Contexto reducido a 4.096 tokens y, en GPUs de 6 GB, potencialmente recortado a 2.048.
- Sin build CPU ni FP16 publicados en esta release, lo que restringe las opciones de despliegue.
- Riesgo de alucinación en llamadas a herramientas: aunque el gate de llamadas inventadas es 0 en la validación, el conjunto es sintético y no cubre dominios fuera del contrato `local-agent-qwen3-v1`.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que la versión comercial no implica cualificación de hardware ni de calidad.

## Enlaces
- Hugging Face: https://huggingface.co/esilva/KapiCoder-River-Mongo-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de onnxruntime-genai (referenciado en la model card): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
