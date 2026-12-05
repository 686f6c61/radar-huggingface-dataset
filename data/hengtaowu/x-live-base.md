# HengtaoWu/X-Live-Base

## Resumen

X-Live Base es un modelo de lenguaje conversacional bilingüe (chino e inglés) desarrollado por HengtaoWu, publicado en Hugging Face en noviembre de 2026. Se trata de un ajuste fino (finetune) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, por lo que hereda su arquitectura transformer con mezcla de expertos (MoE) y su ventana de contexto nativa. El modelo está diseñado específicamente para diálogo de frontend y coordinación asíncrona de tareas, con la particularidad de que puede conversar de forma natural o emitir llamadas a herramientas nativas.

La propuesta diferencial de X-Live Base es su capacidad de emitir cuatro tool calls nativas predefinidas: `delegate` (iniciar una tarea en segundo plano), `update` (modificar una tarea activa), `inspect` (consultar el estado de una tarea) y `cancel` (detener una tarea). Todo ello se genera en un único flujo autorregresivo, de modo que el lenguaje natural y la llamada a herramienta comparten el mismo modelo y decodificador. Existe una variante hermana, X-Live Dual, que separa la decodificación del diálogo y de las herramientas en dos flujos independientes.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la librería transformers. Por su tamaño (30.500 millones de parámetros totales, con arquitectura MoE) y su enfoque en tool calling estructurado, resulta relevante para desarrolladores que construyen asistentes conversacionales con orquestación de tareas en segundo plano, aunque su adopción actual es todavía muy limitada (418 descargas y 2 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen3 |
| Parametros totales | 30.532.122.624 (30,5 B) |
| Parametros activos | no disponible (el modelo base Qwen3-30B-A3B sugiere ~3 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-30B-A3B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards), tokenizer.json, chat_template.jinja, tools.json, system_prompt.txt, xlive_protocol.json |

## Arquitectura y entrenamiento

X-Live Base es un finetune del modelo Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos de la familia Qwen3. El repositorio confirma la arquitectura `qwen3_moe` en las etiquetas de Hugging Face y un total de 30.532.122.624 parámetros en safetensors. El modelo se distribuye como pesos fusionados (merged weights) en 13 shards de safetensors, junto con el tokenizer, la plantilla de chat, el system prompt de frontend, los cuatro esquemas de herramientas (`tools.json`) y metadatos del protocolo en tiempo de ejecución (`xlive_protocol.json`).

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. La model card indica únicamente que se trata de un finetune conversacional orientado a tool calling y que el modelo base conserva sus términos upstream. La innovación técnica destacable es el uso de un único flujo autorregresivo para generar tanto lenguaje natural como tool calls, con cuatro herramientas nativas (`delegate`, `update`, `inspect`, `cancel`) y soporte de un modo de pensamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Emisión de cuatro tool calls nativas: `delegate`, `update`, `inspect` y `cancel`, para coordinar tareas asíncronas en segundo plano.
- Diálogo natural y llamada a herramienta generados por el mismo modelo en un único flujo autorregresivo.
- Soporte de function calling y tool use mediante esquemas JSON incluidos en el repositorio (`tools.json`).
- Modo de pensamiento (thinking) configurable a través de la plantilla de chat; puede desactivarse con `enable_thinking=False`.
- Compatibilidad con `endpoints_compatible` y despliegue en infraestructura de inferencia estándar de transformers.
- Capacidad de razonamiento y generación de código heredada del modelo base Qwen3-30B-A3B-Instruct-2507 (no verificada de forma específica en la información proporcionada).

## Casos de uso

- Asistentes de frontend conversacional: el modelo puede mantener diálogos multi-turno con el usuario y, cuando la petición lo requiere, emitir una llamada `delegate` para lanzar una tarea en segundo plano, manteniendo la conversación fluida mientras la tarea se ejecuta.
- Orquestación de tareas asíncronas: gracias a las herramientas `update`, `inspect` y `cancel`, el modelo puede gestionar el ciclo de vida completo de una tarea (crear, modificar, consultar y detener) sin salir del flujo conversacional.
- Automatización de atención al cliente con escalado a backoffice: el modelo atiende la conversación y delega en segundo plano las acciones que requieren procesamiento largo, como consultas a sistemas externos o generación de documentos.
- Integración en pipelines de agentes: al soportar tool calling estructurado y un protocolo de ejecución (`xlive_protocol.json`), puede integrarse como planificador en arquitecturas de agentes que necesitan coordinar subtareas.
- Asistentes bilingües chino-inglés: adecuado para productos con usuarios en ambos idiomas, ya que el modelo está entrenado explícitamente para zh y en.
- Prototipado de interfaces conversacionales con acciones: útil para equipos que construyen UIs donde el usuario pide algo y el sistema debe iniciar, monitorizar o cancelar procesos en segundo plano (por ejemplo, reservas, búsquedas o generación de informes).
- Evaluación de tool calling en investigación: su diseño de flujo único frente a la variante Dual lo convierte en un objeto de estudio para comparar estrategias de decodificación de diálogo y herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 61 GB solo para los pesos (el repositorio ocupa 61,1 GB), por lo que se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs con paralelismo de tensor.
- Con cuantización a 8 bits, la huella se reduciría a unos 30-35 GB, y a 4 bits a unos 16-18 GB, aunque no se publican variantes cuantizadas oficiales en la información disponible.
- GPU recomendadas: A100 80GB, H100 80GB, H200; en consumer GPU no cabe en bfloat16, y en 4 bits podría intentarse en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización no oficial, con riesgo de falta de memoria por el overhead de contexto.
- Opciones de despliegue: transformers con `device_map="auto"` (soporte oficial documentado), y previsiblemente vLLM, TGI o llama.cpp si se generan conversiones compatibles, aunque no se confirman en la información proporcionada.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3 B de parámetros activos (según el modelo base), el throughput debería ser superior al de un modelo denso de 30 B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Tool calling nativo | Disponibilidad |
|---|---|---|---|---|---|
| X-Live Base | 30,5 B (MoE) | no disponible | Apache 2.0 | Si (4 herramientas) | Hugging Face, ModelScope |
| Qwen3-30B-A3B-Instruct-2507 | ~30 B (MoE) | no disponible | Apache 2.0 (upstream) | Si (generico) | Hugging Face |
| X-Live Dual | no disponible | no disponible | Apache 2.0 | Si (flujos separados) | Hugging Face, ModelScope |

La comparativa se limita a los modelos directamente relacionados en la información proporcionada. No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Qwen3, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo generativo; especialmente relevante en la emisión de tool calls, donde una llamada mal formada o innecesaria puede romper la coordinación de tareas.
- Limitaciones de idioma: solo se declaran chino e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen y otros componentes conservan sus términos upstream, que deben revisarse.
- Adopción muy limitada (418 descargas, 2 likes), lo que implica escasa validación comunitaria y pocos reportes de fallos en producción.
- No se publican variantes cuantizadas oficiales, lo que dificulta el despliegue en hardware de consumo.
- El modelo está especializado en un conjunto cerrado de cuatro herramientas; no es un tool calling genérico y puede no adaptarse bien a esquemas de herramientas arbitrarios.
- No se documentan la longitud de contexto efectiva ni el número de tokens de entrenamiento del finetune, lo que limita la evaluación de su robustez en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/HengtaoWu/X-Live-Base
- ModelScope: https://www.modelscope.cn/models/HengtaoWu/X-Live-Base
- GitHub: https://github.com/HengtaoWu/xlive
- X-Live Dual en Hugging Face: https://huggingface.co/HengtaoWu/X-Live-Dual
- X-Live Dual en ModelScope: https://www.modelscope.cn/models/HengtaoWu/X-Live-Dual
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
