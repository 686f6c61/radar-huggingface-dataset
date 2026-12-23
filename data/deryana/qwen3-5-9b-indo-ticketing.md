# deryana/qwen3.5-9b-indo-ticketing

## Resumen

`deryana/qwen3.5-9b-indo-ticketing` es un ajuste fino mediante LoRA de Qwen3.5-9B, desarrollado por el usuario deryana, especializado en convertir mensajes de trabajo en indonesio (formales, coloquiales, con jerga o erratas) en tickets estructurados en JSON. El modelo resuelve la tarea de enrutamiento y extracción de información: decide si crear un ticket, clasifica el intent, descompone la petición en elementos de trabajo, asigna dominio propietario, tipo de tarea y prioridad.

Es relevante porque aborda un caso de uso empresarial muy concreto (mesas de ayuda y sistemas de ticketing en indonesio) con un modelo de 9B parámetros ejecutable en GPU de consumo mediante cuantización de 4 bits. El repositorio incluye el adaptador LoRA en 16 bits, una versión GGUF Q4_K_M de 5,24 GB, el system prompt exacto usado en entrenamiento y métricas de evaluación sobre 650 muestras de test. El modelo está pensado para funcionar en modo no-thinking con un system prompt fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B, ajuste LoRA) |
| Parametros totales | 9B (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,24 GB); adaptador LoRA en 16 bits |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter LoRA), GGUF (modelo completo cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se ajusta con LoRA en bf16 (r=16, alpha=16) usando Unsloth. El conjunto de datos es `deryana/indo-enterprise-ticketing-sft`, con 5.200 muestras de entrenamiento, 650 de validación y 650 de test. Se entrenó durante 2 épocas (650 pasos) con batch efectivo de 16, learning rate 2e-4 con scheduler coseno, y la pérdida se calcula únicamente sobre las respuestas del asistente. La mejor pérdida de validación fue 0,2305. El entrenamiento se realizó en una NVIDIA L4 durante aproximadamente 6,7 horas.

Una innovación operativa destacable es que el template dentro del GGUF está bloqueado al modo no-thinking, y que el system prompt debe coincidir exactamente con `system_prompt.txt` para reproducir el comportamiento de entrenamiento. Si se usa el adaptador LoRA directamente, hay que invocar `apply_chat_template(..., add_generation_prompt=True, enable_thinking=False)`.

## Capacidades

- Generación de texto en indonesio con salida estructurada en JSON.
- Clasificación de decisión (por ejemplo, `create_ticket`) e intent (`issue_report`).
- Descomposición de una sola petición en múltiples elementos de trabajo (`work_items`).
- Asignación de dominio propietario (`domain`), dominios de apoyo (`supporting domains`), tipo de tarea (`task_type`) y prioridad.
- Campo `confidence` y estado `ready_for_routing` en la salida.
- Manejo de registros formales, coloquiales, jerga y erratas en indonesio.
- Modo no-thinking obligatorio; no se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Mesa de ayuda interna en indonesio: el modelo recibe un mensaje de empleado (por ejemplo, "laptop gw lemot bgt, sekalian minta akses vpn") y devuelve un JSON con los work items separados, dominio y prioridad, listo para enrutar al equipo correspondiente.
- Enrutamiento automático de tickets: la salida incluye `decision`, `intent` y `domain`, lo que permite dirigir cada petición al equipo propietario sin intervención humana en los casos de alta confianza.
- Extracción de información en pipelines de ingestión: el JSON estructurado se puede validar en servidor y persistir directamente en una base de datos de ticketing.
- Preclasificación con revisión humana: dado que dominio y task type son los campos más débiles, el modelo sirve como primer paso que un agente corrige antes de procesar el ticket.
- Normalización de mensajes informales: convierte mensajes con jerga o erratas en descripciones estructuradas y resúmenes (`summary`) aprovechables por sistemas posteriores.
- Despliegue en entornos con GPU de consumo: la versión Q4_K_M de 5,24 GB permite ejecutar el modelo en Ollama o llama.cpp sobre GPUs de 8 GB, con unas 14 tokens/s en una AMD Radeon RX 6600 (Vulkan) y una mediana de 13,5 segundos por mensaje tras cargar el modelo.

## Benchmarks y rendimiento

Las métricas son el porcentaje de muestras que coinciden exactamente con la clave de respuesta. Para los campos de work item, todos los elementos de un mensaje deben ser correctos. "Routing completo" exige que decision, intent y todos los dominios sean correctos a la vez.

| Field | 16-bit (650 muestras) | 16-bit (38 muestras) | Q4_K_M (38 muestras) |
|---|---|---|---|
| JSON válido | 100,0% | 100,0% | 100,0% |
| Decision | 98,0% | 97,4% | 97,4% |
| Intent | 90,6% | 89,5% | 86,8% |
| Número de work items | 96,9% | 97,4% | 94,7% |
| Domain | 85,1% | 86,8% | 86,8% |
| Supporting domains | 90,9% | 92,1% | 89,5% |
| Task type | 82,6% | 76,3% | 73,7% |
| Prioridad | 88,0% | 84,2% | 81,6% |
| Routing completo | 77,8% | 76,3% | 73,7% |

Las dos últimas columnas usan las mismas 38 muestras de test aleatorias y son una referencia aproximada (un acierto equivale a 2,6 puntos). La referencia principal es la columna de 650 muestras.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 5,24 GB, por lo que cabe en GPUs de 8 GB.
- GPU recomendadas: el autor reporta ejecución en AMD Radeon RX 6600 (8 GB, Vulkan). El entrenamiento se hizo en NVIDIA L4; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM usando la cuantización Q4_K_M.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido) y llama.cpp; el adaptador LoRA en 16 bits se puede cargar sobre `unsloth/Qwen3.5-9B` con el stack de transformers.
- Latencia y throughput: aproximadamente 14 tokens/s en AMD Radeon RX 6600 con Q4_K_M y Ollama; mediana de 13,5 segundos por mensaje tras cargar el modelo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El modelo base es Qwen3.5-9B y el ajuste es específico para ticketing en indonesio, sin que el autor haya incluido referencias a otros modelos de la misma categoría.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deryana/qwen3.5-9b-indo-ticketing | 9B | no disponible | routing completo 77,8% (650 muestras) | Apache-2.0 | Hugging Face (GGUF + LoRA) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento y test son sintéticos y provienen de la misma fuente; la precisión sobre mensajes reales de empresas no está probada.
- `domain` y `task_type` son los campos más débiles (85,1% y 82,6% en 16 bits sobre 650 muestras); conviene ofrecer a los operadores una forma de corregir el ticket antes de procesarlo.
- El valor `confidence` no es una probabilidad calibrada y no debe usarse como único criterio de automatización.
- La lista de dominios, intent y campos está fijada por el dataset; añadir categorías nuevas requiere reentrenamiento.
- Es obligatorio validar el JSON en el lado del servidor antes de usarlo.
- El system prompt debe coincidir exactamente con `system_prompt.txt` y el modelo debe usarse en modo no-thinking; el template del GGUF está bloqueado a ese modo.
- Restricción de idioma: el modelo está orientado únicamente a indonesio.
- Licencia Apache-2.0, heredada del modelo base Qwen3.5-9B; no se documentan restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/deryana/qwen3.5-9b-indo-ticketing
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base (fine-tune): https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/deryana/indo-enterprise-ticketing-sft
