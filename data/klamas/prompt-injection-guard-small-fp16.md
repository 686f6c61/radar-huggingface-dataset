# klamas/prompt-injection-guard-small-fp16

## Resumen

Prompt Injection Guard Small fp16 es una variante cuantizada a precisión de 16 bits del clasificador Horizon-Labs/prompt-injection-guard-small, publicado por el usuario klamas. Se trata de un modelo de clasificación de texto basado en la arquitectura ModernBERT, con 140.642.306 parámetros, diseñado específicamente para detectar intentos de prompt injection y jailbreak en entradas dirigidas a sistemas LLM, agentes conversacionales y pipelines con guardrails.

El modelo resuelve un problema de seguridad concreto: identificar si un texto contiene una instrucción maliciosa destinada a secuestrar el comportamiento de un modelo de lenguaje. Devuelve dos logits (`safe` e `injection`) que permiten tanto una etiqueta dura mediante `argmax` como una decisión umbralizada sobre `P(injection)`, con un corte por defecto de 0,5. Su naturaleza multilingüe y su reducido tamaño lo hacen apto para filtrar entradas en tiempo real antes de que lleguen al modelo principal.

La relevancia de esta variante concreta radica en su eficiencia: al convertir los pesos de fp32 a fp16, el checkpoint ocupa aproximadamente 0,28 GB, cabe holgadamente en una GPU de 2 GB y acelera la inferencia en CPU (medido 1,75× más rápido que el grafo fp32 en ONNX Runtime sobre Apple Silicon). Incluye tanto pesos safetensors como un grafo ONNX fp16 listo para producción, manteniendo una concordancia de decisión binaria de 1.000 frente al modelo original en la ventana de truncamiento de 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT para clasificación de secuencias (`ModernBertForSequenceClassification`) |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud completa del modelo base); ventana recomendada de 2048 tokens con max-pool para documentos largos |
| Tipos de cuantizacion | fp16 (pesos convertidos de fp32 a float16); el repo base ofrece además int8 en ONNX, no reutilizado aquí |
| Idiomas soportados | multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 281 MB) y ONNX (`onnx/model_fp16.onnx`, 282 MB, opset 17) |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForSequenceClassification` estándar. ModernBERT es una familia de encoders transformer que incorpora mejoras de eficiencia sobre BERT clásico, como atención con RoPE, alternancia de capas de atención global y local, y un preprocesado más eficiente. La salida cruda es un tensor `logits` de forma `[batch, 2]`, con puntuaciones pre-softmax para las clases `safe` e `injection`. El tokenizador y el mapeo de etiquetas son idénticos a los del modelo padre en la revisión v2.7.2.

Esta variante concreta no reentrena ni modifica la arquitectura: solo convierte los pesos de float32 a float16 y ajusta `config.json` para declarar `dtype: float16`, de modo que el checkpoint se carga de forma nativa sin upcast implícito. La conversión se realizó con Python 3.13, `onnxruntime` 1.32 (conversor `onnxruntime.transformers.float16` con `keep_io_types=True`) y `safetensors` 0.8. Los archivos fuente se tomaron de la revisión v2.7.2 (commit `e06f9626dc214338093993e1ac7a6bc687b1a555`) y se verificaron contra los oids sha256 de LFS de la API de Hugging Face. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo padre.

## Capacidades

- Clasificación binaria de texto en dos clases: `SAFE` e `INJECTION`.
- Detección de prompt injection y jailbreak en entradas de usuario.
- Salida de logits crudos y de probabilidad calibrable (`P(injection)`), lo que permite ajustar umbrales según el caso de uso.
- Procesamiento multilingüe de entradas.
- Inferencia por lotes con batch y secuencia dinámicos en el grafo ONNX.
- Integración con pipelines de guardrails y con agentes LLM como filtro previo.
- Soporte de despliegue en transformers, ONNX Runtime, vLLM (modo classify) y Text Embeddings Inference (tag `text-embeddings-inference`).
- Ventana de contexto de hasta 8192 tokens, con receta de ventanas de 2048 tokens y max-pool para documentos más largos.

## Casos de uso

- Filtrado previo de entradas en asistentes conversacionales: el clasificador se ejecuta sobre cada mensaje del usuario antes de enviarlo al LLM principal y bloquea aquellos con `P(injection)` superior al umbral, reduciendo la superficie de ataque sin añadir latencia perceptible gracias a su tamaño reducido.
- Protección de agentes autónomos con tool calling: antes de que un agente ejecute una herramienta o interprete una instrucción recuperada de una fuente externa (correo, web, documento), el guard clasifica ese texto y evita que instrucciones inyectadas secuestren el flujo de acciones.
- Moderación en pipelines RAG: los documentos recuperados se pasan por el clasificador para detectar contenido envenenado o instrucciones ocultas antes de incorporarlos al contexto del modelo generador, usando ventanas de 2048 tokens con max-pool para fragmentos largos.
- Gateway de seguridad para APIs LLM: despliegue en vLLM con `--convert classify` y `--dtype half` para servir el endpoint `/classify` a alta concurrencia, aplicando umbrales distintos por tenant o por tipo de aplicación.
- Monitorización y auditoría de tráfico: clasificación por lotes de logs de conversaciones para identificar intentos de jailbreak retroactivamente y alimentar paneles de seguridad o sistemas de alerta.
- Filtro en el borde (edge) o en CPU: al ocupar unos 0,28 GB y ejecutarse 1,75× más rápido que fp32 en ONNX Runtime sobre CPU, puede desplegarse en servidores sin GPU o en entornos con recursos limitados para prefiltrar antes de un segundo clasificador más pesado.
- Protección de correo y mensajería: análisis de mensajes entrantes que puedan contener instrucciones dirigidas a asistentes de correo basados en LLM, con decisión umbralizada y registro de la puntuación para revisión humana.

## Benchmarks y rendimiento

Los datos disponibles comparan esta variante fp16 con el modelo fp32 v2.7.2 sobre 400 textos muestreados de Horizon-Labs/prompt-injection-eval-suite (40 por archivo), usando el criterio de aceptación del repo padre (concordancia ≥ 0,995):

| Artefacto | Truncamiento | Concordancia | Máx. \|ΔP\| | Media \|ΔP\| |
|---|---|---|---|---|
| `onnx/model_fp16.onnx` | `max_length=1024` | 1.000 | 5,1e-3 | 1,2e-4 |
| `model.safetensors` (carga estricta fp16) | `max_length=8192` (peor caso) | 0,995 (398/400) | 2,9e-3 | no disponible |

Los dos cambios de decisión en la ejecución de safetensors corresponden a textos situados dentro del ruido fp16 respecto al corte de 0,5 (todos con \|ΔP\| ≤ 2,9e-3); en la ventana de 1024 tokens el artefacto ONNX no produce ningún cambio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,28 GB solo para pesos; con activaciones y batch pequeño, por debajo de 1 GB.
- Cabe en cualquier GPU consumer con 2 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Ejecución en CPU viable: ONNX Runtime con `CPUExecutionProvider` alcanza 529 ms/texto frente a 925 ms/texto del grafo fp32 en Apple Silicon (1,75× más rápido).
- Opciones de despliegue: transformers (`from_pretrained`), ONNX Runtime (CPU o CUDA), vLLM (`vllm serve ... --convert classify --dtype half`) y Text Embeddings Inference.
- Throughput y latencia: no se han publicado cifras de throughput por lotes ni de latencia en GPU en la información disponible; la única medición concreta es la de CPU mencionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| klamas/prompt-injection-guard-small-fp16 | 140,6 M | 8192 | safetensors, ONNX fp16 | Apache-2.0 | Variante fp16 del guard de Horizon Labs; concordancia 1.000 con fp32 en 1024 tokens |
| Horizon-Labs/prompt-injection-guard-small (fp32) | 140,6 M | 8192 | safetensors, ONNX fp32 e int8 | Apache-2.0 | Modelo padre; mayor huella (~0,56 GB en fp32) y menor velocidad en CPU |
| Clasificadores de prompt injection de propósito general (p. ej. modelos BERT/DistilBERT de terceros) | variable | variable | variable | variable | No se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- Es un clasificador binario, no un modelo generativo: no produce texto ni razona; solo puntúa la probabilidad de inyección.
- Hereda los sesgos y los falsos positivos/negativos del modelo padre; no se han publicado análisis de sesgo específicos en la información disponible.
- Riesgo de elusión por parte de atacantes que adapten sus prompts al clasificador (adversarial prompting); conviene combinarlo con otras capas de defensa.
- La ventana nativa es de 8192 tokens, pero para documentos más largos debe aplicarse la receta de ventanas de 2048 tokens con max-pool del modelo padre; un truncamiento ingenuo puede perder instrucciones inyectadas al final del texto.
- El umbral por defecto de 0,5 puede no ser adecuado para todos los dominios; se recomienda calibrar `P(injection)` con datos propios.
- Licencia Apache-2.0 permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE` del modelo original y atribuir a Horizon Labs.
- El modelo se publicó en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.
- No se dispone de información sobre el dataset de entrenamiento original ni sobre evaluación en idiomas distintos del inglés más allá de la etiqueta multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/klamas/prompt-injection-guard-small-fp16
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Dataset de evaluación: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
- Organización Horizon Labs: https://huggingface.co/Horizon-Labs
