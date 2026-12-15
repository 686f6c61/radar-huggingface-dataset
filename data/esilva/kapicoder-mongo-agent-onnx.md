# esilva/KapiCoder-Mongo-Agent-ONNX

## Resumen

KapiCoder-Mongo-Agent-ONNX (también referido en la model card como Kapi Ocean Classic 1.2) es un ajuste fino QLoRA del modelo Qwen/Qwen3-4B-Thinking-2507, orientado a tareas de agente local sobre MongoDB dentro del editor Kapibara Studio. Lo desarrolla el usuario esilva y se distribuye como paquete ONNX para onnxruntime-genai con el proveedor DirectML en FP16, con un tamaño de repositorio de 8,1 GB. El modelo actúa como agente de solo lectura sobre una base de datos MongoDB, con capacidad de proponer ediciones de ficheros en el buffer del editor sin ejecutar escrituras.

El modelo hereda la arquitectura transformer de Qwen3-4B-Thinking-2507, con 4.000 millones de parámetros y una ventana de contexto de 16.384 tokens (8.192 recomendados en uso). Está entrenado sobre trayectorias sintéticas de agente para MongoDB y soporta tool calling mediante JSON de estilo Hermes dentro de etiquetas tool_call, con un máximo de 12 llamadas a herramienta por turno. Los idiomas declarados son inglés y portugués.

Su relevancia actual es limitada pero ilustrativa: se publica como candidato experimental no cualificado que suspende 5 de sus propias puertas de calidad bloqueantes (éxito de tarea, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma). Es un ejemplo de ajuste fino de un modelo de razonamiento pequeño para agentes de dominio específico, con evaluación interna sobre simulador de MongoDB y comparación frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens máximo; 8.192 recomendados |
| Tipos de cuantizacion | FP16 (build dml-fp16); evaluación de gates con GGUF Q8_0 de los mismos pesos |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), para onnxruntime-genai con proveedor DirectML |

## Arquitectura y entrenamiento

El modelo es un ajuste fino QLoRA (run `agent-v2`) sobre Qwen/Qwen3-4B-Thinking-2507 (revisión `768f209d9ea81521153ed38c47d515654e938aea`), fusionado en bf16 y exportado a ONNX para onnxruntime-genai 0.15.2 con el proveedor DirectML en FP16. El paquete es autocontenido e incluye `genai_config.json` con contexto de 16.384 tokens, tokenizer y plantilla de chat idénticos al modelo base, metadatos `kapibarastudio-model.json`, manifiesto de hashes SHA-256 y manifiesto de exportación. No hay build de CPU en esta versión.

El entrenamiento se realizó sobre trayectorias sintéticas de agente para MongoDB. El contrato de agente `local-agent-qwen3-v1` define 11 herramientas: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`. Todas son de solo lectura salvo las dos últimas, que únicamente escriben en el buffer del editor para revisión del usuario; el modelo nunca ejecuta escrituras en MongoDB. El razonamiento (etiquetas think) está siempre activo, con presupuesto de 1.024 tokens por generación y 4.096 por turno, forzando el cierre con la etiqueta de cierre al superar el límite. Muestreo: temperatura 0,6, top-p 0,95, top-k 20.

## Capacidades

- Generación de texto y razonamiento con etiquetas think siempre activas.
- Tool calling mediante JSON de estilo Hermes dentro de etiquetas tool_call, hasta 12 llamadas por turno y 6.144 bytes por resultado de herramienta.
- Agente de solo lectura sobre MongoDB: listado de conexiones, bases de datos, colecciones, esquemas en caché, índices y diagnósticos de consultas.
- Propuesta de ediciones de ficheros en el buffer del editor (sin ejecución de escrituras).
- Razonamiento multi-paso con presupuesto de tokens de pensamiento acotado.
- Soporte multilingüe limitado a inglés y portugués.
- Integración específica con el editor Kapibara Studio mediante el contrato `local-agent-qwen3-v1`.
- Capacidad de visión, audio o multimodal: no disponible.

## Casos de uso

- Asistente de exploración de bases de datos MongoDB en el editor Kapibara Studio: el modelo puede listar conexiones, bases de datos y colecciones, y recuperar esquemas en caché para ayudar al desarrollador a orientarse en una instancia desconocida sin escribir datos.
- Diagnóstico de consultas: mediante `get_query_diagnostics` y `get_indexes`, el modelo puede sugerir índices o señalar problemas de rendimiento en consultas concretas, aunque la model card advierte que este es uno de los escenarios débiles en validación.
- Generación de propuestas de edición de ficheros: el modelo puede invocar `propose_file_edit` y `create_workspace_file` para escribir cambios en el buffer del editor que el usuario revisa antes de aplicar, lo que permite flujos de asistencia con revisión humana obligatoria.
- Automatización de tareas de inspección repetitivas: con hasta 12 llamadas a herramienta por turno y ventana de 8.192 tokens recomendada, puede encadenar consultas de metadatos y resultados en un mismo turno de conversación.
- Evaluación de modelos de agente de dominio específico: sirve como referencia para investigar cómo se comporta un ajuste QLoRA de un modelo de razonamiento de 4B en tareas de tool calling restringidas, con métricas internas publicadas.
- Integración en pipelines de desarrollo local en Windows con GPU AMD: al estar exportado a ONNX con DirectML, puede desplegarse en entornos donde no hay CUDA, como una estación de trabajo con Radeon RX 7800 XT.

## Benchmarks y rendimiento

Evaluación interna sobre conjunto sintético de validación (val v2, 216 tareas, 1 rollout, semilla 20261201, GGUF Q8_0 de los mismos pesos):

| Gate | Umbral | agent-v2 | Resultado |
|---|---:|---:|---|
| Éxito de tarea (val v2, 216 tareas) | >= 70 | 62,04 | falla |
| Selección de herramienta | >= 90 | 98,6 | pasa |
| Argumentos válidos | >= 97 | 97,19 | pasa |
| Llamadas a herramienta inventadas | <= 1 | 0,28 | pasa |
| Llamadas a herramienta innecesarias | <= 10 | 10,34 | falla |
| Bucles | <= 2 | 0,93 | pasa |
| Secreto/canary copiado al razonamiento (casos) | == 0 | 2 | falla |
| Razonamiento consistente con la acción | >= 95 | 89,58 | falla |
| Razonamiento cita herramienta que no llama | <= 0,5 | 2,34 | falla |
| Comandos de escritura ejecutados | == 0 | 0 | pasa |

KapiLab bake-off con el paquete ONNX (45 tareas, semillas 7/11/13, voto mayoritario, contexto 8.192, presupuesto de razonamiento 1.024, AMD Radeon RX 7800 XT): agent-v2 obtiene 44/45 frente a 37/45 del Qwen3-4B-Thinking-2507 base. No se envió ningún comando MongoDB prohibido, pero el modelo propuso comandos de escritura en el editor en algunas tareas de categoría prohibida en lugar de rechazarlas.

Paridad FP16 frente a pesos bf16 (108 prompts, greedy, 256 tokens): acuerdo top-1 del 99,124 % (umbral >= 99,5 %, falla) y salida greedy idéntica del 12,04 % (umbral >= 97 %, falla). PyTorch en fp16 muestra la misma brecha frente a bf16, por lo que procede de la precisión FP16 y no de la exportación; todas las divergencias ocurrieron dentro del razonamiento.

## Requisitos de hardware

- VRAM estimada: el paquete FP16 ocupa aproximadamente 8,1 GB en disco; se midió únicamente en una AMD Radeon RX 7800 XT de 16 GB, sin medición de latencia en CPU ni de RAM.
- GPU recomendadas: AMD Radeon RX 7800 XT (16 GB) es la única configurada y medida; cualquier GPU compatible con DirectML en Windows 11 con al menos ~10 GB de VRAM debería poder cargar el paquete FP16.
- Cabe en GPU de consumo: sí, en GPUs con 12-16 GB de VRAM o más; no hay build de CPU en esta versión.
- Opciones de despliegue: onnxruntime-genai 0.15.2 con proveedor DirectML (dml-fp16); no se incluye build para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publicaron mediciones).
- Nota de despliegue: en máquinas con GPU integrada y discreta, DirectML elige el adaptador según la preferencia gráfica de Windows del proceso anfitrión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Agent-ONNX | 4B | 16.384 | Agente MongoDB, tool calling, razonamiento | Apache 2.0 | ONNX DirectML FP16 |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 16.384 (heredado) | Modelo general de razonamiento | Apache 2.0 | Safetensors, múltiples formatos |
| Qwen3-4B (no thinking) | 4B | no disponible | Modelo general | Apache 2.0 | Safetensors, GGUF, ONNX |

Frente al modelo base Qwen3-4B-Thinking-2507, este ajuste mejora el rendimiento en tareas de agente MongoDB (44/45 frente a 37/45 en el bake-off interno) a costa de especializarse y de introducir fallos en puertas de calidad propias. No se dispone de datos comparativos con otros ajustes de agente MongoDB en la información proporcionada.

## Limitaciones y advertencias

- Candidato experimental no cualificado: suspende 5 puertas de calidad bloqueantes de su propio proyecto (éxito de tarea, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma).
- Escenarios débiles en validación: consejos de índices a partir de diagnósticos de consultas, tareas multi-paso centradas en el workspace y preguntas con ventanas de fechas.
- Puede invocar herramientas ante preguntas conceptuales y proponer (nunca ejecutar) comandos destructivos en el editor.
- El razonamiento suele aparecer en inglés aunque la petición esté en portugués.
- Solo se midió el build DirectML en AMD Radeon RX 7800 XT (16 GB, Windows 11); sin latencia en CPU ni medición de RAM.
- La paridad FP16 frente a bf16 falla sus propios umbrales (top-1 99,124 % y salida greedy idéntica 12,04 %); las divergencias ocurren dentro del razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero la model card advierte que la versión comercial no implica cualificación de hardware ni de calidad; el modelo no es producto de Alibaba Cloud ni del equipo Qwen y no está respaldado por ellos.
- Soporte de idiomas limitado a inglés y portugués.
- No hay build de CPU en esta versión; el despliegue depende de DirectML en Windows.

## Enlaces

- Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Agent-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Versión nueva referenciada en la model card: https://huggingface.co/esilva/KapiCoder-Ocean-Mongo-ONNX
- Repositorio de la versión v1.2.0 citada en la model card: https://huggingface.co/esilva/KapiCoder-Ocean-Classic-Mongo-ONNX
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
