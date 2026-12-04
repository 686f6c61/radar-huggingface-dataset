# HenryBrown29/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tuning) del modelo ibm-granite/granite-4.0-h-micro, publicado por el usuario HenryBrown29 en Hugging Face. El modelo está especializado en una tarea muy concreta: comprimir contextos largos de sesiones de agentes de programación (hasta 120.000 tokens) en un resumen estructurado con nueve encabezados, siguiendo el formato exigido por el validador de la arena del subred Bittensor SN129, operado por microtensor-io.

El modelo parte de la arquitectura Granite MoE Hybrid de IBM (etiqueta granitemoehybrid en Hugging Face), con aproximadamente 3.191 millones de parámetros totales según los pesos en safetensors y un repositorio de 6,4 GB. El ajuste se realizó mediante LoRA de rango 64 fusionado en bf16 en tres etapas con tasas de aprendizaje decrecientes y decaimiento coseno, sobre un conjunto de datos específico de compresión de contexto (microtensor-io/ctx-compress-3b-120k) que incluye sesiones reales y sintéticas, con énfasis en sesiones densas en errores e identificadores.

Su relevancia es acotada pero clara: no es un modelo de propósito general, sino una pieza de infraestructura para pipelines de agentes de código que necesitan reducir el consumo de contexto sin perder información crítica (nombres de errores, identificadores, trazas). La licencia es "other" bajo el nombre microtensor-submission, lo que condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (granitemoehybrid), derivado de ibm-granite/granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 (~3,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (contexto de entrada de la tarea de compresión) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a términos de microtensor.cloud |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Granite MoE Hybrid de IBM, etiquetada como granitemoehybrid en el repositorio. Se trata de un transformer con componentes de mezcla de expertos (MoE) e hibridación, aunque la model card no detalla la proporción de parámetros activos ni la configuración exacta de expertos. Los pesos publicados suman 3,19 mil millones de parámetros en safetensors.

El entrenamiento consistió en un ajuste fino supervisado con LoRA de rango 64, posteriormente fusionado en bf16, ejecutado en tres etapas con tasas de aprendizaje de 6e-5, 3e-5 y 1,5e-5 respectivamente, cada una con decaimiento coseno. Las etapas tuvieron 160, 100 y 75 pasos, con semillas 5, 19 y 29. El conjunto de datos es microtensor-io/ctx-compress-3b-120k (split de entrenamiento), que combina sesiones reales y sintéticas; se sobreponderaron las sesiones con alta densidad de errores e identificadores, y se priorizaron aquellas con ocho o más nombres de error distintos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Compresión de contexto largo: recibe sesiones de agente de programación de hasta 120.000 tokens y genera un resumen estructurado en un formato de nueve encabezados.
- Preservación de información técnica crítica: el entrenamiento prioriza sesiones densas en errores e identificadores, lo que orienta al modelo a retener nombres de error, trazas e identificadores en el resumen.
- Generación de texto en formato estructurado: produce salidas con encabezados fijos según el esquema del validador de la arena.
- Especialización en dominios de código: el material de entrenamiento son sesiones de agentes de programación.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad nativa; el modelo es un componente dentro de un pipeline de agentes, no un agente autónomo.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Compresión de historial en agentes de código: integrar el modelo al final de una sesión larga de un agente de programación para generar un resumen de nueve encabezados que se reinyecte como contexto en la siguiente iteración, reduciendo el consumo de tokens sin perder errores ni identificadores.
- Memoria a largo plazo en asistentes de desarrollo: almacenar resúmenes comprimidos de sesiones previas y recuperarlos cuando el agente retome una tarea, aprovechando la ventana de 120.000 tokens para procesar el histórico completo.
- Depuración asistida: resumir sesiones con muchas trazas de error para que un ingeniero humano revise rápidamente qué falló, qué identificadores aparecieron y qué cambios se intentaron.
- Participación en la arena de Bittensor SN129: el modelo está entrenado específicamente para el formato del validador de microtensor-subnet, por lo que su uso natural es como minero en esa subred.
- Generación de informes de sesión para auditoría: producir resúmenes estructurados y consistentes de sesiones de agente que puedan archivarse o compararse entre ejecuciones.
- Investigación sobre compresión de contexto: servir como referencia o baseline para estudiar técnicas de summarización de contextos largos en dominios de código, dado que el dataset y el método de entrenamiento están documentados.
- Preprocesado en pipelines RAG para código: condensar conversaciones o logs extensos antes de indexarlos en un sistema de recuperación, reduciendo el ruido y el tamaño de los documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,19 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 6,4 GB; se recomienda al menos 8-10 GB de VRAM para bf16 con margen para el contexto, y más si se procesan secuencias cercanas a 120.000 tokens (la caché KV crece linealmente con la longitud de contexto).
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos completos de 120k con buen throughput; L40S o RTX 6000 Ada como alternativas.
- GPU de consumo: cabe en GPUs de consumo con 16 GB o más (RTX 4090, RTX 4080, RTX 3090) para bf16 con contextos moderados; para contextos muy largos conviene cuantización o GPUs con más memoria.
- Opciones de despliegue: transformers (el ejemplo de la model card usa AutoModelForCausalLM con torch_dtype bfloat16); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura híbrida MoE en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | ~3,19 mil millones | 120k (entrada de tarea) | Compresión de contexto de agentes de código | other (microtensor-submission) | Hugging Face |
| ibm-granite/granite-4.0-h-micro | no disponible en la informacion | no disponible en la informacion | Propósito general | no disponible en la informacion | Hugging Face |
| Alternativas de compresión de contexto de código | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoría (compresores de contexto especializados) no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base, del que este ajuste hereda arquitectura y tamaño.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para una única tarea (resumen de sesiones de agente de código en un formato de nueve encabezados); su rendimiento fuera de ese dominio no está documentado y probablemente sea deficiente.
- Licencia restrictiva: la licencia "other" con nombre microtensor-submission y enlace a los términos de microtensor.cloud condiciona el uso comercial; es necesario revisar dichos términos antes de cualquier despliegue en producción.
- Idiomas no documentados: no se especifica qué idiomas soporta; el material de entrenamiento son sesiones de código, mayoritariamente en inglés técnico.
- Riesgo de alucinación: como todo modelo generativo, puede inventar nombres de error o identificadores que no aparecían en la sesión original, lo que en un contexto de depuración es especialmente peligroso.
- Contexto de 120k: procesar secuencias tan largas exige recursos de memoria considerables y puede degradar la calidad del resumen en los extremos de la ventana.
- Datos de entrenamiento limitados: el ajuste se hizo con pocos pasos (160/100/75) y un dataset específico; el riesgo de sobreajuste al formato del validador de SN129 es alto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Adopción mínima: 21 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- Fecha de creación inusual (2026-12-02): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenryBrown29/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Repositorio del subred: https://github.com/microtensor-io/microtensor-subnet
- Términos de licencia: https://www.microtensor.cloud/terms
