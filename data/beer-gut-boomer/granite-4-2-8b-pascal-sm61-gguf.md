# Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF

## Resumen

Granite-4.2-8B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base `ibm-granite/granite-4.2-8b` de IBM, publicada por el usuario Beer-Gut-Boomer. La particularidad de esta release es que no se trata de una cuantización genérica: ha sido producida mediante un pipeline específicamente diseñado para GPUs NVIDIA Pascal (`sm_61`, familias GP104/GP102 como GTX 1070, GTX 1080, Quadro P5000, Tesla P40 o Quadro P6000) y CPUs antiguas con AVX1 sin AVX2, un segmento de hardware habitualmente ignorado por las cuantizaciones comunitarias optimizadas para Tensor Cores de Ampere y Hopper.

El pipeline aplica un ajuste fino LoRA orientado a generación de código y tool calling (140 pasos sobre 3.783 ejemplos verificados de ejecución), una calibración `llama-imatrix` con un corpus de aproximadamente 630.000 tokens mayoritariamente de código Python/C++17/CUDA y JSON de tool calls, y una cuantización estricta a K-quants lineales (`Q4_K`, `Q6_K`, `Q8_0`) con normas y routers en F32. El resultado es un conjunto de ficheros GGUF auditados que evitan tipos de tensor problemáticos en Pascal (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4).

La relevancia de esta ficha es acotada: se trata de una release de nicho con 14 descargas y 0 likes en el momento de la consulta, orientada a un público muy específico (usuarios con hardware Pascal que quieren ejecutar un modelo de 8B en local). El modelo base subyacente es Granite 4.2 de 8B parámetros, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según modelo base `ibm-granite/granite-4.2-8b`; detalles de arquitectura no disponibles en la información proporcionada) |
| Parametros totales | 8B (según el identificador del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona KV de 131K en el contexto de planificación de VRAM, pero no se confirma como contexto nativo) |
| Tipos de cuantizacion | `Q4_K`, `Q6_K`, `Q8_0` (solo K-quants lineales; auditado sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.2-8b`, un transformer denso de 8B parámetros de IBM. La información proporcionada no detalla la arquitectura interna del base (número de capas, cabezas de atención, tipo de atención, etc.), por lo que esos datos deben consultarse en la model card original de IBM.

Sobre ese base, el autor aplica tres etapas diferenciadas. Primero, un ajuste fino LoRA (SFT) de 140 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 16, `lora_alpha=32`, `lr=2e-5` y schedule coseno, entrenado sobre 3.783 ejemplos de código y tool calls verificados por ejecución, con solapamiento cero respecto a los holdouts de evaluación `coding_eval_v1`; el adaptador se fusiona de vuelta a BF16. Segundo, una calibración `llama-imatrix` sobre un corpus de unos 630.000 tokens con composición 40% Python/C++17/CUDA `sm_61`, 25% tool calls y JSON, 20% matemáticas y razonamiento, y 15% prosa, para proteger los pesos sensibles a sintaxis y esquemas de herramientas frente a la pérdida por cuantización a 4 bits. Tercero, cuantización estricta a `Q4_K`/`Q6_K`/`Q8_0` con normas y routers en F32, verificada mediante el script `pascal_gguf_audit.py` que confirma cero tensores prohibidos.

La motivación técnica del pipeline es que Pascal `sm_61` carece de Tensor Cores y tiene una tasa nativa de FP16 de 1:64, pero sí soporta INT8 `__dp4a` de forma rápida. El bloque `Q4_K` (144 bytes, `qs[128]`) se alinea con líneas de caché GPU de 128 bytes y desempaqueta nibbles lineales de 4 bits en dos operaciones ALU antes del `__dp4a`, evitando las tablas de búsqueda de 9 operaciones de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código con énfasis en Python, C++17 y CUDA `sm_61`, reforzada por el LoRA y el corpus de calibración.
- Tool calling / function calling con formato JSON estructurado, reforzado explícitamente mediante ejemplos de tool calls en el SFT y en el corpus de imatrix.
- Razonamiento matemático (presente en el corpus de calibración al 20%).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en esta release.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente de código en local sobre hardware antiguo: el modelo puede emplearse en estaciones de trabajo con GTX 1070/1080, Quadro P5000 o Tesla P40 para autocompletar y generar funciones Python o C++17 sin depender de la nube, gracias a que la cuantización `Q4_K` (4,81 GiB) cabe en GPUs de 8 GB.
- Automatización de tool calling en pipelines internos: los ejemplos de tool call y JSON del SFT permiten integrar el modelo como planificador que emite llamadas a funciones en formato estructurado, adecuado para agentes sencillos de un solo paso o cadenas cortas.
- Generación de kernels CUDA para `sm_61`: el corpus de calibración incluye un 40% de código CUDA `sm_61`, lo que hace al modelo especialmente alineado con la generación de kernels compatibles con Pascal.
- Prototipado en entornos con CPU AVX1: al evitar tensores BF16/F16 y K-quants problemáticos, el modelo puede ejecutarse en hosts Ivy Bridge sin AVX2 mediante llama.cpp, útil para laboratorios con hardware legado.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia auditable (con `SHA256SUMS`) para medir el impacto de K-quants lineales frente a IQ-quants en Pascal.
- Despliegue en Quadro P5000 (16 GB): la variante `Q8_0` permite ejecutar el modelo a mayor precisión en GPUs de 16 GB sin offload a RAM.
- Fine-tuning posterior ligero: al estar bajo Apache 2.0 y en formato GGUF, no es directamente reentrenable, pero el base `ibm-granite/granite-4.2-8b` sí permite LoRA adicionales sobre el que partir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas; solo menciona que el SFT se validó contra holdouts de `coding_eval_v1`, sin publicar las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: `Q4_K` ocupa 4,81 GiB en disco; con overhead de contexto y KV cache, se recomienda presupuesto de 6-8 GB para la variante Q4_K. Las variantes `Q6_K` y `Q8_0` requieren más VRAM (no se detallan tamaños exactos en la información proporcionada, aunque el repo total es de 21,8 GB).
- GPU recomendadas: GTX 1070/1080, P4, Quadro P5000 para la variante Q4_K (tier objetivo 8-16 GB GP104); Quadro P5000 16 GB para Q8_0; Tesla P40 y Quadro P6000 para configuraciones multi-GPU.
- Cabe en consumer GPU: sí, en GPUs Pascal de 8 GB o más (GTX 1070/1080, GTX 1080 Ti) con la cuantización Q4_K.
- Opciones de despliegue: llama.cpp (custom `sm_61`), ik_llama.cpp, Pascal-GP102-sFNX-Port, y PolyStrata para casos con offload fuera de VRAM. No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-8B-Pascal-sm61-GGUF (esta release) | 8B | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |
| `ibm-granite/granite-4.2-8b` (base) | 8B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face, safetensors |
| Cuantizaciones GGUF comunitarias de Granite 4.2 8B | 8B | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF (orientadas a Ampere/Hopper) |

La comparativa directa con alternativas de otros fabricantes (Llama 3.1 8B, Qwen 2.5 7B, Mistral 7B) no está respaldada por datos de rendimiento en la información proporcionada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- La release tiene un alcance muy específico (Pascal `sm_61` y CPUs AVX1); en hardware moderno con Tensor Cores puede rendir peor que cuantizaciones estándar optimizadas para Ampere/Hopper.
- El LoRA de código y tool calling se entrenó con solo 140 pasos y 3.783 ejemplos; el impacto real sobre capacidades generales no está medido con benchmarks públicos.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación no evaluado en la información proporcionada; como cualquier modelo de 8B, puede generar código o llamadas a herramientas incorrectas.
- La cuantización a 4 bits introduce pérdida de precisión frente al base en BF16, mitigada pero no eliminada por el imatrix.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias del pipeline (llama.cpp custom, PolyStrata, sFNX) deben revisarse por separado.
- El repositorio tiene 14 descargas y 0 likes; no hay validación comunitaria extensa ni reportes independientes de calidad.
- La model card menciona KV de 131K en el contexto de planificación de VRAM, pero no confirma la longitud de contexto nativa del modelo.
- El recuento de parámetros de 8B proviene del identificador del modelo base y no está verificado en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Pipeline de entrenamiento y cuantización Pascal `sm_61`: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
