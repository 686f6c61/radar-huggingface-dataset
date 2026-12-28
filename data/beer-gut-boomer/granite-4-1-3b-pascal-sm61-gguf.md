# Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF

## Resumen

Granite-4.1-3B-Pascal-sm61-GGUF es una redistribución en formato GGUF de `ibm-granite/granite-4.1-3b` (modelo base de IBM Granite 4.1 de 3.000 millones de parámetros) optimizada específicamente para GPU NVIDIA Pascal con capacidad de cómputo `sm_61` (GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080) y para hosts x86 con AVX1 sin AVX2. La publica el usuario `Beer-Gut-Boomer` dentro de su colección "Pascal Factory", un conjunto de releases auditados destinados a hardware antiguo donde los GGUF comunitarios convencionales, orientados a Tensor Cores Ampere/Hopper y a CPUs AVX2/AVX-512, rinden y degradan mal.

El valor diferencial de esta versión no es el modelo base, sino el pipeline de adaptación: un LoRA SFT de 100 pasos sobre 3.783 ejemplos verificados de código y etiquetas tool call, calibración con `llama-imatrix` sobre un corpus de unos 630.000 tokens con sesgo hacia Python/C++17/CUDA y JSON de llamadas a herramientas, y una cuantización restringida a `Q4_K`, `Q6_K` y `Q8_0` lineales más normas y routers en F32, auditada para garantizar cero tensores BF16, F16, IQ*, Q3_K, Q5_K o MXFP4.

Es relevante ahora porque permite ejecutar un modelo instructivo de 3B con soporte de tool calling en tarjetas de 4 a 6 GB de VRAM sin Tensor Cores, un nicho muy amplio en estaciones de trabajo y homelabs de segunda mano. La licencia Apache 2.0 del base se mantiene.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-4.1-3b); no se detalla en la información disponible si es densa o MoE |
| Parametros totales | 3B (según nombre del modelo base `granite-4.1-3b`; recuento sin verificar en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (lineales, sin IQ*, Q3_K, Q5_K, MXFP4 ni BF16/F16); normas y routers en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con SHA256SUMS y `.audit.json`) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.1-3b` de IBM, sobre el que el autor aplica tres etapas adicionales: (1) LoRA SFT de 100 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, con `r=16`, `lora_alpha=32`, `lr=2e-5` y scheduler coseno) entrenado con 3.783 ejemplos de código y etiquetas tool call verificados por ejecución, sin solapamiento con los conjuntos de evaluación `coding_eval_v1`, fusionado después en BF16; (2) calibración con `llama-imatrix` sobre `imatrix_pascal_coding.txt` de aproximadamente 630.000 tokens (40 % Python/C++17/CUDA sm_61, 25 % etiquetas tool call/JSON, 20 % matemáticas y razonamiento, 15 % prosa) para proteger los pesos sensibles a sintaxis y esquemas de herramientas; y (3) cuantización lineal en `Q4_K`/`Q6_K`/`Q8_0` con normas y routers en F32, verificada con `pascal_gguf_audit.py`.

La elección de los formatos responde a las limitaciones de Pascal: sin Tensor Cores y con tasa FP16 nativa 1:64, pero con soporte rápido de INT8 `__dp4a`. Los bloques `block_q4_K` (144 B con `qs[128]`) encajan en líneas de caché de 128 B y desempaquetan níbles de 4 bits en dos operaciones antes de `__dp4a`, evitando las tablas de búsqueda de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`. Para los MoE sparse, el autor emplea además Fake-Q4_K STE QAT-LoRA, aunque en este modelo concreto la ficha indica que la conversión se hace sin deriva sobre el base.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational` en el repo).
- Generación de código Python, C++17 y CUDA `sm_61`, reforzada de forma explícita mediante LoRA e imatrix.
- Soporte de tool calling / function calling con formato de etiquetas tool call y salida JSON estructurada.
- Razonamiento matemático y multi-paso (20 % del corpus de calibración).
- Uso como modelo base para agentes sencillos integrables en pipelines que requieran salida estructurada.
- Capacidades multilingües: no disponibles en la información del repo; se asumen las del base Granite 4.1.
- No se declaran capacidades de visión ni audio en esta versión.

## Casos de uso

- Atención al cliente en homelab con tarjetas de 4 GB: el modelo cabe en GPUs Pascal de gama media-alta con cuantización Q4_K y mantiene el formato de tool call para enrutar consultas a servicios internos.
- Asistente de código en equipos con GTX 1050 Ti o Quadro P2000: los ejemplos LoRA de Python y C++17 permiten autocompletado y generación de funciones sin depender de Tensor Cores.
- Generación de scripts CUDA `sm_61`: el corpus de calibración incluye ejemplos específicos de CUDA para arquitecturas Pascal, lo que ayuda a evitar errores de API que aparecen en modelos genéricos.
- Automatización de pipelines de CI/CD con salida JSON: la calibración con imatrix sobre etiquetas tool call y JSON reduce la probabilidad de formatos mal cerrados en llamadas a herramientas.
- Inferencia offline en estaciones de trabajo Ivy Bridge (AVX1): el conjunto de cuantizaciones evita kernels que requieren AVX2/FMA/BMI2 y permite desplegar con `llama.cpp` en CPUs sin extensiones modernas.
- Razonamiento matemático básico asistido por herramientas: el 20 % del corpus de calibración cubre matemáticas y razonamiento, lo que resulta útil para asistentes que combinan cálculo simbólico con llamadas a calculadora.
- Prototipado de agentes multi-paso en entornos restringidos por VRAM: los 3B parámetros en Q4_K caben en GPUs de 4 GB y dejan margen para el contexto y el runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K, aproximadamente 2,0-2,5 GB para los pesos de 3B; en Q6_K, alrededor de 3,0-3,5 GB; en Q8_0, entorno a 3,5-4,0 GB. Añadir espacio para caché KV según contexto.
- GPUs objetivo declaradas: Tier 1/Tier 2 Pascal (GTX 1050 Ti, Quadro P2000/P2200, GT 1030) con 4-6 GB de VRAM. La guía del autor menciona también GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000 para el resto de la colección.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti (4 GB), GTX 1060 6 GB, GTX 1070/1080 y superiores; en Q4_K también en GPUs de 4 GB con contexto moderado.
- Opciones de despliegue: `llama.cpp` (estándar y fork `ik_llama.cpp` con soporte `sm_61`), Ollama (el repo indica `endpoints_compatible`), y los engines recomendados en `ENGINE_MODEL_MATRIX.md` del autor, incluido `Pascal-GP102-sFNX-Port`.
- Latencia y throughput: no disponibles en la información del repo.
- CPUs sin AVX2: la colección está diseñada también para hosts Ivy Bridge con AVX1 y `F16C` exclusivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Orientacion |
|---|---|---|---|---|---|
| Granite-4.1-3B-Pascal-sm61-GGUF (este) | 3B | No disponible | GGUF Q4_K/Q6_K/Q8_0 lineal | Apache 2.0 | Pascal sm_61 y AVX1 |
| ibm-granite/granite-4.1-3b (base) | 3B | No disponible | Safetensors BF16 | Apache 2.0 | Uso general |
| GGUFs comunitarios estándar de Granite 4.1 3B | 3B | No disponible | GGUF con IQ*/Q5_K típicos | Apache 2.0 | Ampere/Hopper y AVX2+ |

La diferencia respecto al base y a los GGUF comunitarios radica en la restricción estricta de cuantizaciones compatibles con Pascal, el LoRA de código y tool calling y la calibración imatrix específica.

## Limitaciones y advertencias

- La información no detalla sesgos conocidos del modelo; hereda los del base Granite 4.1 de IBM.
- Riesgo de alucinación habitual en modelos de 3B; la calibración con imatrix reduce el ruido de cuantización, pero no elimina ese riesgo.
- Longitud de contexto no disponible: conviene verificar la del base antes de usarlo en conversaciones largas o documentos extensos.
- Idiomas soportados no disponibles en el repo; la ficha del base debe consultarse para multilingüismo detallado.
- El recuento de parámetros no está verificado en el repo (aviso explícito de Hugging Face) y la estimación de VRAM se basa en el nombre del base.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor no declara evaluación de deriva del LoRA sobre capacidades fuera de código y tool calling.
- El modelo no declara soporte de visión ni audio; no debe usarse para tareas multimodales.
- La auditoría de cuantización se realizó con `pascal_gguf_audit.py` y `SHA256SUMS`; verificar hashes si se sospecha manipulación de los ficheros.
- Aviso del autor: los nombres `-Q4_K_M.gguf` y `-Q6_K.gguf` siguen convenciones de Hugging Face, Ollama y `llama.cpp`, aunque los tensores en disco son estrictamente `Q4_K`/`Q6_K`/`Q8_0` + F32 sin `Q5_K`; algunos runtimes pueden mostrar etiquetas que no reflejan el contenido real.
- Las etiquetas think pueden aparecer en las salidas del base; el autor menciona RL sobre esa sintaxis en modelos MoE de la colección, no en este 3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Guía de arquitectura Pascal sm_61: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Matriz de engines: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Estudios económicos: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Paper de filosofía del proyecto: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en vivo: https://hypo30285.github.io/pascal-factory-monitor/
- Repo Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
