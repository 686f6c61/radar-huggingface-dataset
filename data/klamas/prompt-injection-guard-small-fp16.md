# klamas/prompt-injection-guard-small-fp16

## Resumen

Prompt Injection Guard small fp16 es una variante cuantizada a float16 del modelo Horizon-Labs/prompt-injection-guard-small (revisión v2.7.2), un clasificador de texto de arquitectura ModernBERT con 140,6 millones de parámetros. Lo publica el usuario klamas en Hugging Face y su función es detectar intentos de prompt injection y jailbreak en entradas dirigidas a sistemas basados en modelos de lenguaje. La conversión solo altera el tipo de los pesos de float32 a float16; la arquitectura, el tokenizador y el mapeo de etiquetas (SAFE / INJECTION) se mantienen idénticos al modelo padre.

El modelo resuelve un problema de seguridad concreto en despliegues de LLM y agentes: clasificar binariamente si un texto contiene instrucciones maliciosas antes de que lleguen al modelo principal. Al ser un clasificador pequeño y ligero (unos 0,28 GB en fp16), puede colocarse como guardrail en pipelines de producción con requisitos de latencia bajos, incluso en hardware modesto.

Su relevancia actual radica en que el ecosistema de agentes y aplicaciones con tool calling expone superficies de ataque crecientes, y este modelo ofrece una capa de defensa determinista y rápida de integrar. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales más allá de la atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (transformer encoder) |
| Parámetros totales | 140.642.306 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (truncación recomendada a 1024 en el artefacto ONNX; ventanas de 2048 con max-pool para documentos largos) |
| Tipos de cuantización | fp16 (float16); el modelo padre ofrece int8 en su propio repositorio, no reutilizado aquí |
| Idiomas soportados | multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch/transformers), ONNX (opset 17, eager attention, batch y secuencia dinámicos) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT, la evolución moderna de BERT que incorpora mejoras en eficiencia de atención y soporte de contexto largo. La salida es un tensor `logits` de forma `[batch, 2]` con puntuaciones pre-softmax para las clases `[safe, injection]`. La interpretación queda a criterio del despliegue: `argmax` para etiqueta dura, softmax para obtener P(injection) y aplicar un umbral (el valor por defecto del modelo padre es 0,5 sobre P(injection)), o los logits en bruto si el pipeline aplica su propia calibración.

Esta variante fp16 se generó mediante conversión directa de pesos float32 a float16, con `config.json` modificado únicamente para declarar `dtype: float16`, de modo que el checkpoint carga de forma nativa sin upcast implícito. El artefacto ONNX se produjo con `onnxruntime.transformers.float16` (keep_io_types=True), preservando entradas int64 y salida fp32 de logits. La procedencia se verificó contra los sha256 de la revisión v2.7.2 del repositorio padre (commit e06f9626dc214338093993e1ac7a6bc687b1a555). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación binaria de texto: distingue entre entradas seguras (SAFE) e intentos de prompt injection o jailbreak (INJECTION).
- Detección de instrucciones maliciosas dirigidas a LLM y agentes.
- Soporte multilingüe, según los metadatos del modelo.
- Salida con logits en bruto o probabilidad calibrada, adaptable a umbrales propios.
- Procesamiento de documentos largos mediante ventanas de 2048 tokens con max-pool.
- Integración como guardrail previo a la inferencia del modelo principal.
- Compatibilidad con vLLM en modo clasificación, ONNX Runtime y transformers.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en aplicaciones de chat: se ejecuta el clasificador sobre cada mensaje del usuario antes de enviarlo al LLM principal; si P(injection) supera el umbral, se bloquea o se registra el intento. Su tamaño de 0,28 GB permite desplegarlo en la misma instancia que el modelo generativo o en una separada de bajo coste.
- Protección de agentes con tool calling: en sistemas donde el modelo puede ejecutar acciones (APIs, bases de datos, correo), clasificar las instrucciones entrantes evita que un atacante induzca al agente a realizar operaciones no autorizadas.
- Moderación de contenido generado por usuarios en plataformas: procesar comentarios o mensajes en busca de intentos de manipulación dirigidos a bots públicos, con latencia baja gracias a la inferencia fp16.
- Guardrail en pipelines RAG: clasificar los documentos recuperados y las consultas antes de construir el prompt final, detectando inyecciones embebidas en fuentes externas.
- Evaluación de seguridad en CI/CD: ejecutar el clasificador como test automático sobre conjuntos de prompts de ataque conocidos para validar que los cambios en el sistema no degradan la defensa.
- Monitorización y auditoría en producción: registrar la distribución de P(injection) sobre el tráfico real para detectar campañas de ataque y ajustar umbrales.
- Despliegue en dispositivos con recursos limitados: al caber en una GPU de 2 GB o ejecutarse en CPU con ONNX Runtime (529 ms/texto en Apple Silicon), es viable en entornos de borde o instancias pequeñas.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad frente a la versión fp32 v2.7.2 sobre 400 textos muestreados de Horizon-Labs/prompt-injection-eval-suite (40 por archivo), con umbral 0,5:

| Artefacto | Truncación | Acuerdo con fp32 | Máx. \|ΔP\| | Media \|ΔP\| |
|---|---|---|---|---|
| onnx/model_fp16.onnx | max_length=1024 | 1.000 | 5,1e-3 | 1,2e-4 |
| model.safetensors (carga estricta fp16) | max_length=8192 | 0,995 (398/400) | 2,9e-3 | no disponible |

El umbral de aceptación del repositorio padre exige ≥ 0,995; ambos artefactos lo cumplen. Los dos cambios de decisión en el safetensors se producen en textos con P(injection) dentro del ruido fp16 respecto al corte de 0,5. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo es un clasificador y no un generador.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,28 GB para los pesos en fp16; con overhead de activaciones y batch pequeño, menos de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs de gama baja o integradas.
- Cabe en GPU de consumo: sí, en cualquier modelo con 2 GB o más.
- Opciones de despliegue: transformers (`from_pretrained`), ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), vLLM (`vllm serve ... --convert classify --dtype half`), Text Embeddings Inference (tag endpoints_compatible).
- Latencia: en CPU con ONNX Runtime sobre Apple Silicon, 529 ms/texto frente a 925 ms/texto del grafo fp32 (1,75 veces más rápido). No se dispone de datos de throughput en GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| klamas/prompt-injection-guard-small-fp16 | 140,6 M | 8192 | safetensors, ONNX | Apache-2.0 | Variante fp16 del modelo padre |
| Horizon-Labs/prompt-injection-guard-small (fp32) | 140,6 M | 8192 | safetensors, ONNX, int8 | Apache-2.0 | Modelo original; mayor huella (~0,56 GB) |
| Modelos de guardrails genéricos (p. ej. clasificadores de toxicidad) | variable | variable | variable | variable | No especializados en prompt injection; no disponible comparación directa |

No se dispone de datos de rendimiento comparativo con alternativas específicas de detección de prompt injection en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador binario: no genera texto ni razona; su utilidad depende del umbral y la calibración elegidos.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier clasificador; el umbral 0,5 es un valor por defecto, no una garantía.
- Los dos cambios de decisión observados en la carga fp16 con contexto completo (max_length=8192) se producen cerca del umbral; en producción conviene validar con datos propios.
- La truncación a 1024 tokens en el artefacto ONNX puede perder señales en entradas largas; para documentos extensos debe aplicarse la receta de ventanas de 2048 tokens con max-pool.
- No se dispone de información sobre sesgos específicos del modelo ni sobre la composición del dataset de entrenamiento.
- Aunque la licencia Apache-2.0 permite uso comercial, debe conservarse la atribución a Horizon Labs (LICENSE y NOTICE).
- No sustituye a una defensa en profundidad: un guardrail de entrada no cubre ataques en la salida del modelo, en herramientas externas o en canales laterales.

## Enlaces

- Hugging Face: https://huggingface.co/klamas/prompt-injection-guard-small-fp16
- Modelo padre: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Dataset de evaluación: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
- Organización Horizon Labs: https://huggingface.co/Horizon-Labs
