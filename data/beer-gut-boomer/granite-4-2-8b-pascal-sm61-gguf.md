# Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF

## Resumen

Granite-4.2-8B-Pascal-sm61-GGUF es una reedición cuantizada en GGUF del modelo base ibm-granite/granite-4.2-8b de IBM, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal sm_61 LLM Training Factory". El objetivo no es crear un modelo nuevo de propósito general, sino adaptar un modelo de 8.000 millones de parámetros a hardware NVIDIA Pascal (arquitectura sm_61, GP104/GP102, sin Tensor Cores y con tasa FP16 nativa de 1:64) y a hosts x86 con AVX1 sin AVX2, mediante cuantización K-quant lineal (Q4_K, Q6_K, Q8_0) y calibración con llama-imatrix.

La ficha cubre la versión cuantizada del repositorio, no el modelo original de IBM. La información disponible procede de la model card del autor y de los metadatos de Hugging Face; no se han publicado datos de benchmarks ni especificaciones detalladas del modelo base en esa información, por lo que varios campos figuran como "no disponible".

El interés actual del release es práctico: permite ejecutar un modelo conversacional de 8B en tarjetas como GTX 1070, GTX 1080, Tesla P4 o Quadro P5000 con llama.cpp y variantes optimizadas para sm_61, algo que las cuantizaciones estándar orientadas a Tensor Cores y AVX2/AVX-512 penalizan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-4.2-8b); no se especifica en la información disponible si es decoder-only puro, MoE o híbrido |
| Parámetros totales | No disponible (el nombre del modelo indica 8B; el recuento no está verificado) |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona "131K KV" en el contexto de requisitos de VRAM, sin confirmar el límite oficial) |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (lineal, sin BF16/F16/IQ*/Q3_K/Q5_K/MXFP4); normas y routers en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-4.2-8b, un modelo de IBM de aproximadamente 8.000 millones de parámetros según su denominación. La información proporcionada no detalla el número de capas, dimensiones, tipo de atención ni el número de tokens de entrenamiento del modelo original, por lo que esos datos deben consultarse en la model card de IBM.

Sobre ese modelo, el autor aplica tres etapas documentadas:

1. **LoRA SFT orientada a código y tool calling**: 140 pasos de fine-tuning sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) con r=16, lora_alpha=32 y learning rate 2e-5 con schedule coseno, usando 3.783 ejemplos de código y llamadas a herramientas verificados por ejecución (train_sft.jsonl), con solapamiento cero respecto a los conjuntos de evaluación coding_eval_v1. El adaptador se fusiona en BF16.
2. **Calibración con llama-imatrix**: se usa un corpus de aproximadamente 630.000 tokens (40% Python/C++17/CUDA sm_61, 25% tool_call/JSON, 20% matemáticas y razonamiento, 15% prosa) para calcular pesos de importancia de activaciones y proteger las capas críticas para código frente a la pérdida de precisión del 4-bit.
3. **Cuantización K-quant lineal estricta y auditoría**: solo se permiten pesos Q4_K, Q6_K y Q8_0 con normas y routers en F32; se verifica con pascal_gguf_audit.py que no haya tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4, y se publican sumas SHA256.

La justificación técnica de este perfil es que Pascal sm_61 carece de Tensor Cores y tiene una tasa FP16 nativa de 1:64, pero soporta INT8 mediante la instrucción __dp4a. El bloque Q4_K (144 bytes, qs[128]) se alinea con líneas de caché de 128 bytes y desempaqueta nibbles lineales en dos operaciones ALU antes de __dp4a, evitando tablas de búsqueda de 9 operaciones (IQ4_XS) y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generación de texto conversacional en inglés (el pipeline es text-generation y el tag conversational está presente; los idiomas no están listados).
- Generación de código, reforzada por la LoRA SFT sobre Python, C++17 y CUDA sm_61.
- Tool calling / function calling con formato JSON de etiquetas tool_call, reforzado tanto en la LoRA como en la calibración imatrix.
- Razonamiento matemático y multi-paso, presente en el corpus de calibración (20% matemáticas y razonamiento).
- Capacidad de seguir instrucciones estructuradas y producir salidas JSON.
- No se documentan capacidades de visión, audio, modo thinking explícito ni agentes autónomos más allá del tool calling.

## Casos de uso

- **Asistente de código en estaciones de trabajo antiguas**: un desarrollador con una GTX 1070 u 8 GB de VRAM puede ejecutar la variante Q4_K (4,81 GiB) con llama.cpp y obtener autocompletado y generación de funciones Python/C++ sin depender de la nube.
- **Agente de tool calling en local**: la LoRA y la calibración imatrix están orientadas a producir llamadas a herramientas en JSON; el modelo puede integrarse en un bucle de agente que invoque APIs locales o scripts mediante el formato tool_call.
- **Generación de kernels CUDA para sm_61**: el corpus de calibración incluye un 40% de CUDA sm_61, por lo que el modelo está ajustado para asistir en la escritura de kernels compatibles con Pascal.
- **Despliegue en Quadro P5000 (16 GB) con Q8_0**: la model card recomienda Q8_0 para esta tarjeta, permitiendo mayor fidelidad en un entorno de oficina o laboratorio con GPU profesional antigua.
- **Inferencia fuera de VRAM con PolyStrata**: para configuraciones con menos VRAM que el peso del modelo (por ejemplo, GTX 1050 Ti de 4 GB), el autor documenta el motor PolyStrata con PeerExpertCache para descargar capas a RAM del host.
- **Procesamiento por lotes en hosts AVX1**: en servidores Ivy Bridge sin AVX2, el perfil K-quant lineal evita las rutas de decuantización que dependen de AVX2/FMA/BMI2, manteniendo compatibilidad con llama.cpp.
- **Evaluación comparativa de cuantizaciones**: útil como referencia para medir la degradación de Q4_K frente a Q8_0 en tareas de código y tool calling sobre hardware Pascal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM para Q4_K**: el archivo granit_4_2_8b-pascal_q4k.gguf ocupa 4,81 GiB; con overhead de contexto y KV cache, se recomienda un mínimo de 8 GB de VRAM para contexto moderado.
- **VRAM para Q6_K y Q8_0**: no se publican tamaños exactos en la información disponible; el autor indica Q8_0 como opción para Quadro P5000 de 16 GB.
- **GPU recomendadas (Pascal sm_61)**: GTX 1070/1080 (8 GB), Tesla P4 (8 GB), Quadro P5000 (16 GB), GTX 1080 Ti, Tesla P40, Quadro P6000; el autor clasifica el modelo en el "Tier 3 (8–16 GB GP104)".
- **GPU modernas**: al ser GGUF estándar, debería funcionar en Ampere/Hopper con llama.cpp, aunque el perfil de cuantización está optimizado para sm_61.
- **Opciones de despliegue**: llama.cpp estándar, ik_llama.cpp con soporte sm_61, Pascal-GP102-sFNX-Port y PolyStrata para configuraciones fuera de VRAM.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite-4.2-8B-Pascal-sm61-GGUF | ~8B (según nombre, no verificado) | No disponible | Apache-2.0 | Hugging Face (523 descargas, 1 like) | Cuantización GGUF optimizada para Pascal sm_61 con LoRA de código y tool calling |
| ibm-granite/granite-4.2-8b | ~8B (según nombre) | No disponible | Apache-2.0 (según el derivado) | Hugging Face, modelo oficial de IBM | Modelo base sin adaptaciones para Pascal |
| Otras cuantizaciones GGUF de Granite-4.2-8B | ~8B | No disponible | Apache-2.0 | Hugging Face (comunidad) | Orientadas a Ampere/Hopper y CPUs AVX2/AVX-512, sin auditoría de tensores para sm_61 |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: no documentados en la información disponible; al ser un derivado de un modelo de IBM, hereda los sesgos del modelo base.
- **Alucinación**: riesgo estándar de los modelos de 8B; la cuantización Q4_K puede incrementarlo ligeramente frente a Q8_0.
- **Idiomas**: no se especifican los idiomas soportados; el corpus de calibración es mayoritariamente en inglés.
- **Contexto**: la longitud de contexto oficial del modelo base no se detalla en la información; el autor menciona "131K KV" en el contexto de requisitos de VRAM, pero no está confirmado como límite operativo.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM.
- **Auditoría**: el autor afirma que la auditoría pasa con 0 tensores prohibidos y publica SHA256SUMS; no hay verificación independiente en la información disponible.
- **Madurez del release**: 523 descargas y 1 like indican un uso muy limitado; el repositorio tiene 21,8 GB y fue creado y actualizado en diciembre de 2026.
- **LoRA aplicada**: el modelo no es idéntico al base; el fine-tuning de 140 pasos puede introducir deriva en tareas distintas de código y tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.2-8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Proyecto Pascal sm_61 LLM Training Factory: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
