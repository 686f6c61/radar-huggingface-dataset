# Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF

## Resumen

Granite-4.2-8B-Pascal-sm61-GGUF es una reedición en formato GGUF del modelo ibm-granite/granite-4.2-8b de IBM, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". El objetivo no es crear un modelo nuevo, sino adaptar los pesos de un transformer de 8.000 millones de parámetros para que funcionen de forma eficiente en GPU NVIDIA Pascal (compute capability sm_61, desde GP108 hasta GP102), arquitecturas sin Tensor Cores y con tasa nativa FP16 de 1:64, donde las cuantizaciones habituales con tablas de búsqueda o bitwidths impares penalizan gravemente el rendimiento.

Para ello se aplica un LoRA de ajuste supervisado centrado en código y tool calling (140 pasos, r=16, lora_alpha=32, sobre 3.783 ejemplos verificados), una calibración con llama-imatrix sobre un corpus de unos 630.000 tokens con predominio de Python, C++17 y CUDA, y una cuantización estricta a K-quants lineales Q4_K, Q6_K y Q8_0 con normas y routers en F32, auditada para garantizar cero tensores BF16, F16, IQ*, Q3_K, Q5_K o MXFP4.

La relevancia práctica es directa: permite ejecutar un modelo conversacional de 8B en tarjetas como GTX 1070, GTX 1080 o Quadro P5000 con un camino de inferencia optimizado para la instrucción INT8 `__dp4a` de Pascal, y con los pesos calibrados específicamente para preservar precisión en código estructurado y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base ibm-granite/granite-4.2-8b), cuantizado en GGUF; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 8B segun el nombre del modelo base; el recuento de parametros del repo no esta verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de bitwidth par) con normas y routers en F32; auditado con cero BF16, F16, IQ*, Q3_K, Q5_K y MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 21,8 GB, libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.2-8b, un transformer de 8.000 millones de parámetros. Sobre esa base, el autor aplica un LoRA de ajuste supervisado (SFT) de 140 pasos dirigido a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) con rango 16, lora_alpha 32, learning rate 2e-5 y schedule coseno, entrenado sobre 3.783 ejemplos de código y de etiquetas tool_call verificados por ejecución, con solapamiento cero respecto al conjunto de evaluación coding_eval_v1. El adaptador se fusiona posteriormente en BF16 sin deriva apreciable respecto al modelo base.

Después se realiza una calibración con llama-imatrix sobre un corpus de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA para sm_61, 25 % tool_call/JSON, 20 % matemáticas y razonamiento, 15 % prosa), lo que guía el redondeo de Q4_K y Q6_K hacia los pesos más sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. La cuantización final se restringe a K-quants lineales con normas y routers en F32, auditada mediante pascal_gguf_audit.py y SHA256SUMS. La justificación técnica es que block_q4_K (144 bytes, qs[128]) se alinea a líneas de caché GPU de 128 bytes y desempaqueta nibbles lineales en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de IQ4_XS y el tráfico extra de máscaras de Q5_K, algo crítico en Pascal, sin Tensor Cores y con FP16 nativo muy lento.

## Capacidades

- Generación de texto conversacional en pipeline text-generation.
- Generación y edición de código, reforzada específicamente con ejemplos Python, C++17 y CUDA.
- Soporte de tool calling y function calling con formato JSON estructurado mediante etiquetas tool_call, reforzado en el LoRA y en la calibración imatrix.
- Razonamiento matemático básico, presente en el 20 % del corpus de calibración.
- Capacidad conversacional multi-turno (tag conversational).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se declaran capacidades de visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Atención al cliente con herramientas: el modelo puede mantener conversaciones multi-turno e invocar APIs mediante tool calling JSON, y el ajuste específico en etiquetas tool_call reduce errores de formato en producción.
- Asistente de programación local en estaciones de trabajo antiguas: al estar calibrado con código Python, C++17 y CUDA y optimizado para `__dp4a`, permite autocompletado y generación de funciones en equipos con GTX 1070/1080 o Quadro P5000 sin GPU moderna.
- Agente de automatización de tareas de desarrollo: el soporte de function calling permite encadenar llamadas a herramientas (lectura de ficheros, ejecución de tests, consultas a APIs) en pipelines de CI/CD o scripts de mantenimiento.
- Generación de código en entornos con GPU legacy: en servidores con Tesla P40 o Quadro P6000 se puede desplegar con llama.cpp o ik_llama.cpp adaptado a sm_61 y servir generación de código a equipos internos.
- Prototipado educativo e investigación en inferencia cuantizada: el repo documenta un pipeline reproducible (LoRA, imatrix, auditoría de cuantización) útil para estudiar el impacto de la cuantización en modelos de 8B sobre hardware sin Tensor Cores.
- Resolución de problemas matemáticos y razonamiento estructurado en local: adecuado para prototipos de asistente técnico en estaciones aisladas sin conexión a servicios en la nube.
- Evaluación comparativa de cuantizaciones: los perfiles Q4_K, Q6_K y Q8_0 permiten medir el compromiso precisión/memoria en un mismo modelo y hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K, en torno a 5-6 GB de pesos más overhead de contexto (estimación orientativa para un modelo de 8B; no publicada por el autor); Q6_K aproximadamente 7-8 GB y Q8_0 en torno a 9-10 GB.
- GPU objetivo declaradas: tier 3 (8-16 GB, GP104) como GTX 1070, GTX 1080, P4 y Quadro P5000; el pipeline cubre también GP108 (GT 1030, GTX 1050 Ti, Quadro P2000/P2200) y GP102 (GTX 1080 Ti, Tesla P40, Quadro P6000).
- Cabe en GPU consumer: sí, en GTX 1070/1080 (8 GB) con Q4_K o Q6_K y en Quadro P5000 (16 GB) con Q8_0; Q8_0 no cabe en tarjetas de 8 GB.
- Opciones de despliegue: llama.cpp e ik_llama.cpp con parches sm_61, Pascal-GP102-sFNX-Port y PolyStrata (strata-poly) para ejecución con desbordamiento a RAM del host en GPUs de 4-16 GB. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Granite-4.2-8B-Pascal-sm61-GGUF | 8B (no verificado) | No disponible | GGUF Q4_K/Q6_K/Q8_0 | Apache-2.0 | Optimizado para Pascal sm_61 con LoRA de código y tool calling |
| ibm-granite/granite-4.2-8b | 8B | No disponible | Safetensors (modelo base) | Apache-2.0 | Modelo original de IBM; no optimizado para sm_61 |
| Q4_K/Q6_K/Q8_0 estándar de Granite-4.2-8B | 8B | No disponible | GGUF | Apache-2.0 | Cuantizaciones comunitarias genéricas, sin imatrix específico ni auditoría sm_61 |

La comparativa con otros modelos de 8B (Llama 3.1 8B, Qwen2.5 7B, Mistral 7B) no está respaldada por datos de benchmarks en la información disponible.

## Limitaciones y advertencias

- El LoRA de código y tool calling puede desplazar ligeramente el comportamiento conversacional general respecto al modelo base; el autor afirma cero deriva, pero no aporta métricas.
- No hay benchmarks publicados que respalden las mejoras de precisión tras la cuantización.
- El recuento de parámetros del repo está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Idiomas soportados y longitud de contexto no están documentados; no se debe asumir un contexto largo sin comprobarlo con el modelo base.
- Riesgo de alucinación inherente a un modelo de 8B en cuantización de 4 bits, especialmente en dominios fuera de código y matemáticas.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM.
- Para producción en Pascal es necesario usar los motores recomendados (llama.cpp sm_61, ik_llama.cpp o PolyStrata); el rendimiento en GPU modernas no está caracterizado en la información disponible.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Tier GP104 8-16 GB: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Matriz de motores: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (estudio con RTX 1050 Ti 4 GB): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Monitor en la nube: https://hypo30285.github.io/pascal-factory-monitor/
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
