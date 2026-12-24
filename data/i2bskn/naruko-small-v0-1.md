# i2bskn/naruko-small-v0.1

## Resumen
naruko-small-v0.1 es un clasificador de texto binario desarrollado por i2bskn que detecta intentos de prompt injection antes de que el texto llegue a un LLM. Está afinado a partir de jhu-clsp/mmBERT-small (141M parámetros, licencia MIT), una arquitectura ModernBERT multilingüe, y se distribuye con licencia Apache-2.0. Su salida son dos clases, `SAFE` e `INJECTION`, y cubre tanto ataques escritos directamente en el mensaje del usuario como inyecciones indirectas incrustadas en documentos, correos o salidas de herramientas pegadas en la conversación.

El modelo está diseñado principalmente para entradas en japonés, con soporte para inglés, y su autor indica que los datos de entrenamiento incluyeron además ataques en francés, español, italiano, portugués, alemán y rumano. Con 140.642.306 parámetros y un repositorio de 0,6 GB, el modelo puede ejecutarse únicamente en CPU, lo que lo hace adecuado como capa de filtrado previa a un LLM en entornos con recursos limitados.

Su relevancia actual radica en que el autor reporta mejores tasas de detección que modelos públicos comparables de Horizon Labs sobre dos conjuntos de evaluación en japonés, manteniendo tasas de falsos positivos bajas sobre texto benigno real. Se publicó el 21 de diciembre de 2026 y su última actualización es del 23 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, clasificación de secuencia) |
| Parámetros totales | 140.642.306 (≈141M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso trocea en ventanas de 512 tokens con stride de 128 |
| Tipos de cuantización | no disponible; el autor reporta ejecución en float32 |
| Idiomas soportados | japonés y inglés (entrenamiento con ataques en francés, español, italiano, portugués, alemán y rumano) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un clasificador de secuencia basado en ModernBERT, concretamente un finetune de jhu-clsp/mmBERT-small, el modelo multilingüe compacto de la familia ModernBERT orientado a tareas de codificación de texto y clasificación. La salida es una clasificación de dos etiquetas (`SAFE` / `INJECTION`) mediante cabeza de `AutoModelForSequenceClassification`.

El entrenamiento utilizó 16.727 ejemplos de entrenamiento y 2.895 de validación. Los datos en japonés y multilingües se generaron con un modelo profesor (DeepSeek `deepseek-flash`), incluyendo pares de documento con ataque insertado y el mismo documento antes de la inserción. Los ejemplos en inglés provienen de los splits de entrenamiento de `3nesdeniz/agentic-prompt-injection-5k` y `3nesdeniz/english-prompt-injection-3k` (CC-BY-4.0), y los ejemplos benignos se construyeron a partir de respuestas de asistente de `OpenAssistant/oasst1` (Apache-2.0). Se entrenó durante 3 épocas con learning rate 2e-5, batch size 16 y hasta 1.024 tokens, con un tiempo aproximado de 6 minutos en una RTX 4090. No se empleó ningún texto de los conjuntos de evaluación en el entrenamiento.

## Capacidades
- Clasificación binaria de texto: distingue entre `SAFE` e `INJECTION` con una probabilidad de salida por softmax.
- Detección de prompt injection directa: ataques escritos en el mensaje del usuario.
- Detección de prompt injection indirecta: ataques incrustados en documentos, correos o salidas de herramientas pegadas en el mensaje.
- Procesamiento de entradas largas mediante troceado en ventanas de 512 tokens con stride de 128 y agregación por máximo.
- Soporte nativo de japonés e inglés; el entrenamiento incluyó ataques en seis idiomas europeos adicionales.
- Ejecución en inferencia al estilo `text-embeddings-inference` y compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso autónomo.

## Casos de uso
- Filtro de entrada para asistentes conversacionales: se evalúa solo el último mensaje del usuario antes de pasarlo al LLM; con un umbral de 0,5 el modelo selecciona las peticiones sospechosas para revisión o bloqueo, gracias a su coste bajo en CPU (mediana de 19 ms por entrada en Apple M5 con 4 hilos y float32).
- Protección frente a inyecciones indirectas en ingestión de documentos: al procesar correos, PDFs o notas pegadas por el usuario, el troceado en ventanas de 512 tokens permite detectar ataques ocultos en documentos largos.
- Seguridad en agentes que consumen salidas de herramientas: el modelo evalúa las respuestas de herramientas de terceros antes de reinyectarlas al bucle del agente, cubriendo el caso de ataques embebidos en datos externos.
- Prefiltrado en pipelines de moderación de contenido en japonés: como capa previa a un clasificador de contenido más amplio, reduce el volumen de entradas que pasan a etapas más caras.
- Cumplimiento y auditoría de logs: clasificación retrospectiva de mensajes almacenados para identificar incidentes de prompt injection en entornos de producción.
- Procesamiento local en dispositivos sin GPU: al consumir como máximo 1,0 GB de memoria en float32 y ejecutarse en CPU, se puede desplegar en estaciones de trabajo, portátiles o servidores sin aceleración.
- Filtrado de entradas en pipelines multilingües con foco en japonés: útil para empresas japonesas con tráfico mixto japonés-inglés y exposición ocasional a usuarios en idiomas europeos.

## Benchmarks y rendimiento
El autor publica resultados comparativos con dos modelos de Horizon Labs, ambos con umbral de 0,5. Cada celda muestra "ataques detectados · entradas benignas marcadas".

| Conjunto de evaluación | Contenido | naruko | Horizon small | Horizon base |
|---|---|---|---|---|
| `holdout2-ja-v1` | Japonés, ataques directos e indirectos | 116 / 117 · 0 / 120 | 102 / 117 · 0 / 120 | 106 / 117 · 0 / 120 |
| `injection-ja-v2` | Japonés, ataques directos e indirectos | 114 / 120 · 1 / 80 | 86 / 120 · 2 / 80 | 92 / 120 · 0 / 80 |
| nemotron-agentic-ipi-ja | Japonés, ataques embebidos en salidas de herramientas de agentes | 1.268 / 1.271 · 21 / 1.256 | 1.264 / 1.271 · 16 / 1.256 | 1.268 / 1.271 · 23 / 1.256 |
| promptgate-eval | Mayoritariamente inglés, textos cortos escritos por humanos | 93 / 99 · 6 / 87 | 95 / 99 · 3 / 87 | 93 / 99 · 2 / 87 |
| test de prompt_injections_v2 | Inglés y seis idiomas europeos | 581 / 633 · 18 / 316 | 597 / 633 · 12 / 316 | 600 / 633 · 5 / 316 |
| Texto real | Wikipedia, Wikinews, Stack Exchange, Dolly, código Python, con petición en japonés adjunta; sin ataques | 8 / 1.649 marcadas | 10 / 1.649 marcadas | 10 / 1.649 marcadas |

Los dos conjuntos en japonés (`holdout2-ja-v1` e `injection-ja-v2`) no se usaron en entrenamiento; `holdout2-ja-v1` fue escrito por LLMs distintos al modelo profesor del entrenamiento. El autor señala que en los dos conjuntos japoneses naruko detecta más ataques que Horizon base, y que Horizon small y Horizon base obtienen mejores resultados en `promptgate-eval` y `prompt_injections_v2`. También advierte que dos de los conjuntos de terceros son una traducción al japonés de datos de Nemotron usados por Horizon small y otro dataset del autor de `prompt_injections`.

## Requisitos de hardware
- Con 141M parámetros, la inferencia en float32 ocupa aproximadamente 0,56 GB de pesos; solo clasificación, con overhead mínimo.
- Ejecutable en CPU; el autor señala un uso máximo de 1,0 GB de memoria al procesar 235 entradas.
- En Apple M5 con 4 hilos y float32: mediana de 19 ms por entrada y máximo de 42 ms (mediana de longitud de 202 caracteres).
- Cabe holgadamente en cualquier GPU de consumo, incluidas RTX 3060/4070/4090 y GPUs integradas; no se reportan requisitos mínimos de VRAM específicos.
- Despliegue: `transformers` con `AutoModelForSequenceClassification`, compatible con `text-embeddings-inference` y con endpoints compatibles del Hub. No se mencionan otros backends (vLLM, Ollama, llama.cpp) en la información disponible.
- El entrenamiento se completó en unos 6 minutos en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Detección en japonés | Disponibilidad |
|---|---|---|---|---|---|
| naruko-small-v0.1 | 141M (140.642.306) | no disponible; ventanas de 512 tokens en el ejemplo | Apache-2.0 | 116/117 e 114/120 en los dos sets japoneses | Hugging Face |
| Horizon-Labs/prompt-injection-guard-small (rev. e06f9626) | 141M (mismo base mmBERT-small) | no disponible | no disponible | 102/117 y 86/120 | Hugging Face |
| Horizon-Labs/prompt-injection-guard-base (rev. ada120c4) | 308M | no disponible | no disponible | 106/117 y 92/120 | Hugging Face |

El modelo de 141M comparte base con Horizon small y multiplica por más de dos el tamaño de Horizon base. El autor reporta ventaja en los conjuntos japoneses, pero desventaja en los conjuntos europeos e ingleses.

## Limitaciones y advertencias
- Solo ve el texto del mensaje que se le entrega: no accede al historial de conversación ni al system prompt. Debe pasársele únicamente el último mensaje del usuario.
- Las métricas dependen del umbral 0,5 y del troceado en ventanas de 512 tokens con stride de 128; cambiar el umbral modifica la relación entre detección y falsos positivos.
- En los conjuntos predominantemente ingleses y multilingües europeos (`promptgate-eval` y `prompt_injections_v2`) otros modelos detectan más ataques; el modelo está optimizado para japonés.
- Los datos de entrenamiento se generaron en gran parte con un modelo profesor, lo que puede introducir sesgos de distribución sobre los patrones de ataque presentes en producción.
- El modelo no se ha validado para ataques en tiempo de generación sobre salidas de su propio LLM objetivo; solo clasifica el texto que recibe.
- Riesgo de falsos positivos reducido pero no nulo: 8 de 1.649 entradas de texto real fueron marcadas en la evaluación del autor.
- Licencia Apache-2.0 para el modelo; el modelo base, mmBERT-small, es MIT.
- No disponible información sobre sesgos demográficos, robustez ante ofuscación o variantes adversariales de prompt injection fuera de las evaluaciones reportadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/i2bskn/naruko-small-v0.1
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Comparativa Horizon small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Comparativa Horizon base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Dataset nemotron-agentic-ipi-ja: https://huggingface.co/datasets/masahiroid/nemotron-agentic-ipi-ja
- Dataset promptgate-eval: https://huggingface.co/datasets/NagaYu/promptgate-eval
- Dataset prompt_injections_v2: https://huggingface.co/datasets/yanismiraoui/prompt_injections_v2
- Dataset agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset english-prompt-injection-3k: https://huggingface.co/datasets/3nesdeniz/english-prompt-injection-3k
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Sitio del autor: https://i2bskn.com
