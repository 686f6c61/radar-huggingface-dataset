# Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF

## Resumen

Granite-4.1-3B-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo base ibm-granite/granite-4.1-3b de IBM, publicada por el usuario Beer-Gut-Boomer. No se trata de un modelo nuevo, sino de una conversión optimizada específicamente para GPUs NVIDIA Pascal (arquitectura sm_61, como GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080 y Tesla P40) y para hosts antiguos con CPU AVX1 sin AVX2 ni FMA.

El autor aplica un pipeline propio (Pascal sm_61 LLM Training Factory) que combina un LoRA SFT dirigido a código y tool calling, una calibración imatrix específica para código y una cuantización lineal estricta en Q4_K, Q6_K y Q8_0, con auditoría automática que garantiza la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4. El objetivo es evitar las penalizaciones de rendimiento que sufren los GGUF comunitarios estándar en hardware Pascal, que carece de Tensor Cores y tiene una tasa FP16 nativa de 1:64, pero sí soporta instrucciones INT8 `__dp4a`.

El modelo resultante es relevante para desarrolladores e investigadores que necesitan ejecutar un LLM de 3B parámetros en equipos con GPUs Pascal de 4-6 GB de VRAM o en estaciones de trabajo antiguas, manteniendo capacidades de generación de código y tool calling con precisión razonable tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.1 de IBM; detalles de arquitectura interna no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar; el nombre indica 3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona 131K KV como referencia de memoria) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (cuantización lineal estricta, con normas y routers en F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, ik_llama.cpp, PolyStrata) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-4.1-3b, un transformer de 3B parámetros de IBM. Sobre ese base, el autor aplica tres etapas: primero, un LoRA SFT de 100 pasos sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj; r=16, lora_alpha=32, lr=2e-5, schedule coseno) entrenado con 3.783 ejemplos verificados de código y tool calling (`<tool_call>`), sin solapamiento con el conjunto de evaluación `coding_eval_v1`. Después, el LoRA se fusiona en BF16.

La segunda etapa es la calibración con `llama-imatrix` sobre un corpus de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`) compuesto por un 40% de Python/C++17/CUDA sm_61, un 25% de tool calling/JSON, un 20% de matemáticas y razonamiento y un 15% de prosa. Esta calibración guía el redondeo de Q4_K y Q6_K para proteger los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas.

La tercera etapa es la cuantización lineal estricta a Q4_K, Q6_K y Q8_0 con normas y routers en F32, auditada mediante `pascal_gguf_audit.py`, que verifica cero tensores prohibidos (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4) y publica SHA256SUMS. La justificación técnica es que `block_q4_K` (144 B, qs[128]) se alinea con líneas de caché GPU de 128 B y descomprime nibbles de 4 bits lineales en 2 operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de IQ4_XS y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generación de texto conversacional en inglés (el pipeline de calibración incluye prosa, aunque los idiomas soportados no se detallan).
- Generación de código en Python, C++17 y CUDA sm_61, reforzada mediante el LoRA SFT y la calibración imatrix específica.
- Tool calling y function calling con formato `<tool_call>` y JSON estructurado, reforzado en el entrenamiento.
- Razonamiento matemático básico (el corpus de calibración incluye un 20% de matemáticas y razonamiento).
- Capacidad de ejecución en GPUs Pascal sm_61 con instrucciones INT8 `__dp4a` y en CPUs AVX1 sin AVX2/FMA/BMI2.
- Compatibilidad con motores de inferencia llama.cpp, ik_llama.cpp, PolyStrata y sFNX.
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información proporcionada.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: el modelo puede generar y completar código Python/C++17/CUDA en equipos con GTX 1050 Ti o Quadro P2000, aprovechando el LoRA de código y la calibración imatrix que protege los pesos sensibles a sintaxis.
- Automatización de tool calling en pipelines internos: el entrenamiento específico en `<tool_call>` y JSON permite integrar el modelo como planificador de llamadas a funciones en flujos de agentes ligeros, con salida estructurada verificable.
- Chat conversacional de bajo consumo en GPUs de 4-6 GB: la versión Q4_K (1,85 GiB) cabe en VRAM de GTX 1050 Ti 4 GB, permitiendo desplegar un asistente conversacional local sin offload.
- Prototipado de agentes multi-paso en hardware legacy: combinado con PolyStrata (`PeerExpertCache`) cuando los pesos exceden la VRAM de una sola tarjeta, el modelo puede ejecutar cadenas de razonamiento y llamadas a herramientas en un Z420 con RTX 1050 Ti.
- Evaluación de cuantizaciones en investigación: el repositorio incluye auditoría SHA256SUMS y scripts de verificación, lo que lo convierte en un caso de estudio reproducible para medir el impacto de la cuantización K-quant lineal en modelos de 3B.
- Generación de scripts de automatización y parseo JSON: la combinación de tool calling y calibración en JSON lo hace adecuado para tareas de extracción de datos estructurados en entornos con recursos limitados.
- Despliegue en servidores con CPU AVX1: al evitar tensores BF16/F16 y cuantizaciones no lineales, el modelo puede ejecutarse en hosts Ivy Bridge sin AVX2 mediante llama.cpp, sirviendo como backend de generación de texto de baja latencia en redes internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: la versión Q4_K ocupa 1,85 GiB, por lo que cabe en GPUs de 4 GB (GTX 1050 Ti). Las versiones Q6_K y Q8_0 requieren más VRAM; la model card recomienda Q8_0 para Quadro P2000/P2200 de 5 GB.
- GPU recomendadas: GTX 1050 Ti 4 GB (Q4_K/Q6_K), Quadro P2000/P2200 5 GB (Q8_0), GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000.
- Cabe en GPU consumer: sí, en GTX 1050 Ti y superiores de la gama Pascal.
- Opciones de despliegue: llama.cpp, ik_llama.cpp (compilación sm_61), PolyStrata (`strata-poly`) para pesos que exceden la VRAM de una tarjeta, y el port Pascal-GP102-sFNX-Port.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona que el pipeline busca evitar las penalizaciones de los GGUF estándar en Pascal, pero no aporta cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.1-3B-Pascal-sm61-GGUF | 3B (no verificado) | No disponible | Apache 2.0 | GGUF (Q4_K/Q6_K/Q8_0) | Optimizado para Pascal sm_61 y AVX1; LoRA de código y tool calling |
| ibm-granite/granite-4.1-3b | 3B | No disponible | Apache 2.0 | Safetensors (BF16) | Modelo base original de IBM; requiere cuantización para GPUs limitadas |
| GGUF comunitarios estándar de Granite 4.1 3B | 3B | No disponible | Apache 2.0 | GGUF (incluye IQ*, Q5_K, BF16) | Orientados a Ampere/Hopper y CPUs AVX2/AVX-512; penalizan en Pascal |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio está sin verificar; el tamaño real de pesos debe confirmarse antes de planificar despliegues.
- Los idiomas soportados no están documentados; el pipeline de calibración está mayoritariamente en inglés, por lo que el rendimiento en castellano no está garantizado.
- La longitud de contexto no se detalla en la información proporcionada; la referencia a 131K KV en la model card sugiere que el modelo base podría soportar contextos largos, pero no se confirma.
- El LoRA SFT se entrenó solo 100 pasos sobre 3.783 ejemplos, lo que puede limitar la generalización fuera de los dominios de código y tool calling.
- La cuantización Q4_K introduce pérdida de precisión frente al base BF16; la calibración imatrix mitiga pero no elimina este efecto.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento del LoRA deben cumplir también con sus respectivas licencias.
- El despliegue en Pascal requiere motores específicos (ik_llama.cpp compilado para sm_61, PolyStrata); los GGUF estándar de llama.cpp pueden no aprovechar las optimizaciones.
- No se han publicado benchmarks que validen el rendimiento tras el LoRA y la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Repositorio del pipeline: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Port sFNX: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
