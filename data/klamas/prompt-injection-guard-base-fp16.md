# klamas/prompt-injection-guard-base-fp16

## Resumen

Prompt Injection Guard (fp16, base, 308M) es una variante cuantizada a precisión float16 del modelo de clasificación de texto Horizon-Labs/prompt-injection-guard-base, desarrollado por Horizon Labs y redistribuido por el usuario klamas. Su función es detectar intentos de prompt injection, tanto directos como indirectos, y ataques de tipo jailbreak en entradas de texto dirigidas a sistemas basados en LLM. Se trata, por tanto, de un modelo guardián (guardrail) pensado para colocarse delante o alrededor de un agente o chatbot y filtrar contenido malicioso antes de que llegue al modelo principal.

La arquitectura es un `ModernBertForSequenceClassification` de aproximadamente 307,5 millones de parámetros, con una cabeza de clasificación binaria que produce dos logits (`SAFE` e `INJECTION`). El modelo es multilingüe y se distribuye bajo licencia Apache-2.0. Esta variante concreta solo convierte los pesos de float32 a float16, manteniendo idénticos tokenizador, mapeo de etiquetas y arquitectura respecto al modelo padre en su revisión v2.3.

Su relevancia práctica es doble: por un lado, reduce aproximadamente a la mitad el tamaño de los pesos (unos 0,6 GB) y la VRAM necesaria, de modo que cabe con holgura en una GPU de 4 GB; por otro lado, mantiene una concordancia de decisión del 100 % frente al modelo fp32 en el conjunto de evaluación del autor, lo que lo hace apto para despliegues en producción con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (transformer encoder, clasificación binaria) |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens recomendados en el ejemplo de uso; ventana de 2048 tokens con max-pool para documentos largos (receta del modelo padre) |
| Tipos de cuantizacion | float16 (fp16); el modelo padre dispone de otras variantes no detalladas aquí |
| Idiomas soportados | multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 615 MB) y ONNX (onnx/model_fp16.onnx, 616 MB, opset 17) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT con una cabeza de clasificación por secuencia. La salida cruda es un tensor `logits` de forma `[batch, 2]`, con puntuaciones pre-softmax para las clases `safe` e `injection`. La interpretación queda a criterio del despliegue: `argmax` para una etiqueta dura, softmax para obtener `P(injection)` y aplicar un umbral (el modelo padre usa 0,5 por defecto), o los logits en crudo si el pipeline aplica su propia calibración.

Esta variante fp16 no reentrena ni modifica la arquitectura: solo convierte los pesos de float32 a float16 y ajusta `config.json` para declarar `dtype: float16`, de modo que el checkpoint se carga de forma nativa sin upcast implícito. La conversión se realizó con Python 3.13, onnxruntime 1.32 (conversor `onnxruntime.transformers.float16` con `keep_io_types=True`) y safetensors 0.8. El tokenizador incorpora la corrección de escapes ANSI OSC introducida en la versión v2.2.2 del modelo padre. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación binaria de texto en dos clases: `SAFE` e `INJECTION`.
- Detección de prompt injection directa (instrucciones maliciosas explícitas en el prompt del usuario).
- Detección de prompt injection indirecta (instrucciones ocultas en contenido recuperado, documentos o resultados de herramientas).
- Detección de jailbreaks y intentos de elusión de políticas del modelo.
- Soporte multilingüe de entradas.
- Salida con probabilidad calibrable (`P(injection)`) para umbrales ajustables según el caso de uso.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su función es exclusivamente de filtrado y clasificación.

## Casos de uso

- Filtrado de entrada en chatbots: colocar el modelo delante del LLM principal para bloquear prompts con intentos de inyección antes de que lleguen al modelo generativo, con umbral ajustable sobre `P(injection)`.
- Protección de pipelines RAG: analizar los fragmentos recuperados de la base documental para detectar instrucciones inyectadas en documentos, un vector típico de prompt injection indirecta.
- Seguridad en agentes autónomos: validar las salidas de herramientas externas (resultados de APIs, correos, páginas web) antes de incorporarlas al contexto del agente.
- Moderación en plataformas de contenido generado: clasificar mensajes de usuarios en busca de intentos de jailbreak como parte de un sistema de guardrails.
- Despliegue en edge o en CPU: gracias a sus 0,6 GB de pesos en fp16 y a la variante ONNX con batch y secuencia dinámicos, puede ejecutarse en CPU con ONNX Runtime o en GPUs de 4 GB, lo que permite filtrar en el propio dispositivo.
- Servicio de clasificación de alto rendimiento: servir con vLLM (`--convert classify --dtype half`) para obtener latencia baja en un endpoint `/classify` con múltiples peticiones concurrentes.
- Evaluación de seguridad en CI/CD: integrar el modelo en pipelines de pruebas para detectar regresiones en la robustez frente a inyecciones de un sistema LLM antes de desplegarlo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de concordancia frente al modelo fp32 v2.3 sobre 400 textos del conjunto Horizon-Labs/prompt-injection-eval-suite (40 por archivo, `max_length=1024`), con umbral 0,5:

| Artefacto | Concordancia | Máx. \|ΔP\| | Media \|ΔP\| |
|---|---|---|---|
| onnx/model_fp16.onnx | 1.000 | 4,5e-3 | 9,5e-5 |
| model.safetensors (carga estricta fp16) | 1.000 | 5,2e-3 | 1,3e-4 |

Ambos artefactos superan el umbral de aceptación del repositorio padre (≥ 0,995) sin ningún cambio de decisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: unos 0,6 GB solo para los pesos; con overhead de activaciones y batch pequeño, cabe en una GPU de 4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090) es suficiente; para alto throughput, A100 o H100 con vLLM.
- Cabe en GPU consumer: sí, con holgura en 4 GB o más.
- Opciones de despliegue: transformers (`from_pretrained`), ONNX Runtime (CPU o CUDA), vLLM (`vllm serve ... --convert classify --dtype half`), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 308M parámetros y pesos fp16, se espera latencia de milisegundos por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klamas/prompt-injection-guard-base-fp16 | 307,5M | 1024-2048 tokens | Clasificación prompt injection / jailbreak | Apache-2.0 | Hugging Face (fp16, ONNX) |
| Horizon-Labs/prompt-injection-guard-base | 307,5M | 1024-2048 tokens | Clasificación prompt injection / jailbreak | Apache-2.0 | Hugging Face (fp32, modelo padre) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es un clasificador binario: no genera texto ni razona; solo etiqueta entradas como seguras o maliciosas.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier guardrail; el umbral de 0,5 es un valor por defecto y debe calibrarse según el caso de uso.
- Para documentos de más de ~2k tokens es necesario aplicar la receta de ventanas de 2048 tokens con max-pool del modelo padre; el truncado simple puede perder inyecciones al final del documento.
- La ventana de contexto es limitada (1024 tokens en el ejemplo de uso); entradas más largas requieren segmentación.
- La cobertura multilingüe no está cuantificada en la información disponible; el rendimiento puede variar entre idiomas.
- Al ser una conversión de precisión, hereda los sesgos y limitaciones del modelo padre; no se han publicado análisis de sesgo específicos.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de atribución a Horizon Labs (`LICENSE` y `NOTICE`).
- El `SHA256SUMS` original de la revisión v2.3 describía blobs antiguos y fallaba la verificación; los digests correctos están en la etiqueta v2.3.1 (archivos idénticos byte a byte a v2.3). Conviene verificar los hashes indicados en la model card antes de desplegar.
- No se han publicado cifras de latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klamas/prompt-injection-guard-base-fp16
- Modelo padre: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Etiqueta de checksums corregidos del padre: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base/tree/v2.3.1
- Conjunto de evaluación: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
- Organización Horizon Labs: https://huggingface.co/Horizon-Labs
