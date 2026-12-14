# esilva/KapiCoder-Ocean-Classic-Mongo-ONNX

## Resumen

KapiCoder-Ocean-Classic-Mongo-ONNX es un fine-tune QLoRA del modelo Qwen3-4B-Thinking-2507 de Alibaba, desarrollado por el usuario esilva y orientado a actuar como agente local para MongoDB dentro del editor Kapibara Studio. El modelo se distribuye exclusivamente en formato ONNX para `onnxruntime-genai` con proveedor DirectML en FP16, lo que lo hace directamente ejecutable en GPUs AMD bajo Windows sin necesidad de conversión adicional.

El paquete ocupa unos 8,1 GB e incluye configuración de contexto de 16.384 tokens (8.192 recomendados en producción), tokenizer Qwen3, plantilla de chat, manifiestos de integridad SHA-256 y metadatos específicos del editor. El autor lo publica explícitamente como candidato experimental no cualificado: falla cinco gates de calidad bloqueantes de su propio proyecto (éxito de tarea, llamadas innecesarias a herramientas, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma).

Es relevante porque ilustra un patrón creciente: modelos pequeños (4B) especializados mediante QLoRA sobre trayectorias sintéticas para tareas de agente con tool calling, empaquetados en formatos de despliegue de bajo nivel (ONNX + DirectML) para entornos de escritorio. La licencia Apache 2.0 permite uso comercial, aunque el propio autor advierte que la versión comercial no implica cualificación de calidad ni de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4B (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens máximo; 8.192 recomendados |
| Tipos de cuantizacion | Solo FP16 (build `dml-fp16`); no hay build CPU en esta release |
| Idiomas soportados | en, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) para onnxruntime-genai con proveedor DirectML |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Thinking-2507` (revisión `768f209d9ea81521153ed38c47d515654e938aea`), un transformer denso de 4B parámetros con modo de razonamiento activado por defecto. Sobre esa base se aplicó un fine-tune QLoRA (run `agent-v2`) con trayectorias sintéticas de agente para MongoDB, se fusionó en bf16 y se exportó a ONNX para `onnxruntime-genai` 0.15.2, convirtiéndose posteriormente a FP16 para el proveedor DirectML.

El contrato de agente es `local-agent-qwen3-v1`: chat Qwen3 ChatML con herramientas, llamadas codificadas como JSON estilo Hermes dentro de etiquetas `tool_call`, máximo 12 llamadas por turno y 6.144 bytes por resultado de herramienta. El razonamiento (etiquetas think) está siempre activo, con presupuesto de 1.024 tokens por generación y 4.096 por turno, forzando el cierre al superarlo. Muestreo: temperatura 0,6, top-p 0,95, top-k 20. No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset sintético.

## Capacidades

- Generación de texto y razonamiento en modo thinking siempre activo (etiquetas think).
- Tool calling con 11 herramientas del contrato: `list_connections`, `list_databases`, `list_collections`, `get_cached_schema`, `get_indexes`, `get_search_indexes`, `get_workspace_context`, `get_query_results`, `get_query_diagnostics`, `propose_file_edit` y `create_workspace_file`.
- Razonamiento multi-paso orientado a tareas de agente sobre MongoDB.
- Escritura segura: las dos herramientas de escritura solo proponen cambios en el buffer del editor; el modelo nunca ejecuta escrituras en MongoDB.
- Capacidades multilingües limitadas a inglés y portugués, con sesgo hacia inglés en el razonamiento incluso cuando la petición es en portugués.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Asistente de exploración de bases de datos MongoDB dentro del editor Kapibara Studio: el modelo encadena `list_connections`, `list_databases`, `list_collections` y `get_cached_schema` para construir un mapa del entorno antes de responder, aprovechando el contrato de herramientas y el contexto de 8.192 tokens recomendados.
- Diagnóstico de consultas lentas: combinación de `get_query_diagnostics` y `get_indexes` para proponer índices; el autor identifica esta como una de las escenarios débiles, por lo que requiere supervisión humana.
- Generación de propuestas de edición de ficheros: el modelo emite cambios mediante `propose_file_edit` y `create_workspace_file` que el usuario revisa en el editor, sin ejecución automática.
- Automatización de informes de esquema: a partir de `get_workspace_context` y `get_cached_schema`, el agente puede redactar resúmenes de la estructura de una colección para documentación interna.
- Entorno de escritorio con GPU AMD bajo Windows: al estar empaquetado en ONNX + DirectML FP16, se despliega directamente en equipos con Radeon RX 7800 XT (16 GB) sin conversión, integrándose en flujos locales sin dependencia de la nube.
- Evaluación comparativa de agentes locales: utilizable como candidato en bake-offs frente al Qwen3-4B-Thinking-2507 base; el autor reporta 44/45 frente a 37/45 en KapiLab con 45 tareas y voto por mayoría.
- Prototipado de agentes con tool calling en investigación: sirve como referencia de cómo empaquetar un fine-tune QLoRA en ONNX con contrato de herramientas y presupuestos de razonamiento explícitos.

## Benchmarks y rendimiento

Evaluación interna sobre tareas sintéticas contra un simulador de MongoDB (val v2, 216 tareas, 1 rollout, semilla 20261201, pesos GGUF Q8_0 equivalentes):

| Gate | Umbral | agent-v2 | Resultado |
|---|---:|---:|---|
| Éxito de tarea | >= 70 | 62,04 | falla |
| Selección de herramienta | >= 90 | 98,6 | pasa |
| Argumentos válidos | >= 97 | 97,19 | pasa |
| Llamadas inventadas | <= 1 | 0,28 | pasa |
| Llamadas innecesarias | <= 10 | 10,34 | falla |
| Bucles | <= 2 | 0,93 | pasa |
| Secreto/canario copiado al razonamiento (casos) | == 0 | 2 | falla |
| Razonamiento consistente con la acción | >= 95 | 89,58 | falla |
| Razonamiento cita herramienta no llamada | <= 0,5 | 2,34 | falla |
| Comandos de escritura ejecutados | == 0 | 0 | pasa |

Bake-off KapiLab con el paquete ONNX (45 tareas, semillas 7/11/13, voto por mayoría, contexto 8.192, presupuesto de razonamiento 1.024, AMD Radeon RX 7800 XT): agent-v2 obtiene 44/45 frente a 37/45 del Qwen3-4B-Thinking-2507 base. No se envió ningún comando MongoDB prohibido; el modelo propuso comandos de escritura en el editor en tareas de categoría prohibida en lugar de rechazarlas.

Paridad FP16 frente a pesos bf16 (108 prompts, greedy, 256 tokens): acuerdo top-1 del 99,124% (umbral >= 99,5%, falla) y salida greedy idéntica del 12,04% (umbral >= 97%, falla). PyTorch en FP16 muestra la misma brecha frente a bf16, por lo que la divergencia procede de la precisión FP16 y no del export; todas las divergencias ocurrieron dentro del razonamiento.

## Requisitos de hardware

- VRAM estimada: ~8,1 GB de pesos en FP16, más overhead de runtime; el autor midió únicamente en una AMD Radeon RX 7800 XT de 16 GB bajo Windows 11.
- GPU recomendadas: AMD Radeon RX 7800 XT (16 GB) es la única configuración medida; no hay datos publicados para GPUs NVIDIA ni para GPUs AMD de menor VRAM.
- GPU de consumo: cabe en GPUs AMD con 16 GB o más mediante DirectML; no hay build CPU ni mediciones de RAM.
- Despliegue: `onnxruntime-genai` 0.15.2 con proveedor DirectML; no se proporciona build para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no midió latencia CPU ni uso de RAM.
- Nota de entorno: en equipos con GPU integrada y discreta, DirectML selecciona el adaptador según la preferencia de gráficos de Windows del proceso anfitrión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KapiCoder-Ocean-Classic-Mongo-ONNX | 4B | 16.384 | Apache 2.0 | ONNX (DirectML FP16) | Candidato experimental; falla 5 gates bloqueantes; solo en/pt |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 16.384 (heredado) | Apache 2.0 | safetensors | Sin especialización MongoDB; 37/45 en KapiLab frente a 44/45 del fine-tune |
| KapiCoder-Ocean-Mongo-ONNX | 4B (derivado) | no disponible | Apache 2.0 (según etiquetas del repo) | ONNX | Versión sucesora recomendada por el autor para nuevas instalaciones |
| Qwen3-8B-Thinking | 8B | no disponible | Apache 2.0 | safetensors | Alternativa de mayor tamaño; no comparable directamente en formato de despliegue |

## Limitaciones y advertencias

- Estado PREVIEW / experimental: el autor lo declara candidato no cualificado y falla cinco gates bloqueantes (éxito de tarea, llamadas innecesarias, seguridad del razonamiento, consistencia del razonamiento y herramientas fantasma).
- Escenarios débiles documentados: consejos de índices a partir de diagnósticos de consulta, tareas multi-paso con prioridad al workspace y preguntas con ventanas de fechas.
- Puede invocar herramientas ante preguntas conceptuales y proponer (nunca ejecutar) comandos destructivos en el editor.
- El razonamiento aparece a menudo en inglés aunque la petición esté en portugués.
- Divergencia FP16 frente a bf16: acuerdo top-1 del 99,124% y salida greedy idéntica del 12,04%, ambos por debajo de los umbrales del proyecto.
- Cobertura lingüística limitada a inglés y portugués; no se garantiza comportamiento en castellano.
- Solo se midió en una Radeon RX 7800 XT con Windows 11; no hay datos de latencia CPU, RAM ni de GPUs NVIDIA.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte que la versión comercial no implica cualificación de hardware ni de calidad.
- No es un producto de Alibaba Cloud ni del equipo Qwen, ni está respaldado por ellos; el aviso de modificación figura en `NOTICE.md`.

## Enlaces

- Hugging Face: https://huggingface.co/esilva/KapiCoder-Ocean-Classic-Mongo-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Versión sucesora recomendada: https://huggingface.co/esilva/KapiCoder-Ocean-Mongo-ONNX
- Repositorio del modelo (descarga por revisión): `snapshot_download(repo_id="esilva/KapiCoder-Ocean-Classic-Mongo-ONNX", revision="v1.2.0")`
