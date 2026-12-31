# Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E2B-it-Pascal-sm61-GGUF es una recuantización en formato GGUF del modelo Google Gemma 4 E2B-it, orientada específicamente a GPUs NVIDIA Pascal (arquitectura `sm_61`, de GP108 a GP102). El modelo lo publica Beer-Gut-Boomer bajo el paraguas de su proyecto Pascal Factory y su objetivo es doble: preservar la precisión original mediante calibración `FP64` I-Matrix y adaptación DoRA de bajo rango, y eliminar cualquier formato de tensor incompatible con Pascal (`BF16`, `F16`, quants `IQ*`, `Q3_K`, `Q5_K` o `MXFP4`).

Con 4.647.450.147 parámetros totales y una ventana de contexto de 8.192 tokens en modo razonamiento `think`, el modelo está diseñado para equipos modestos de 2 a 6 GB de VRAM, como GT 1030, GTX 1050 Ti, GTX 1060 o Quadro P2200. El repo ofrece cinco archivos GGUF con distintos niveles de compresión y de procesado (Tier-1 directo o Tier-3 con I-Matrix y DoRA fusionado en precision `FP64`), lo que permite a homelabs con hardware antiguo ejecutar un modelo instructivo conversacional moderno.

La relevancia de esta ficha radica en que cubre un nicho concreto y frecuentemente ignorado: usuarios con GPUs Pascal que no pueden beneficiarse de los kernels optimizados para Tensor Cores de Ampere o Hopper. La licencia de los pesos publicados es Apache 2.0, y el repo acumula 6.488 descargas desde su creación en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible; se mencionan SSM y routers en la documentación de auditoría) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (modo razonamiento `think`, configurable) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (K-quants lineales de ancho de bits par) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (safetensors no disponible en este release) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B-it`, y sobre él se aplica un proceso de recuantización sin entrenamiento por gradiente (`do_lora = False`) que mantiene los pesos originales intactos. La calibración se realiza con `llama-imatrix` acumulado en `FP64` sobre un corpus propio de aproximadamente 630.000 tokens (`imatrix_pascal_coding.txt`), con la siguiente composición: 40 % Python/C++17/CUDA `sm_61`, 25 % llamadas a herramientas y JSON, 20 % matemáticas y razonamiento, y 15 % prosa. El objetivo de esta calibración es que el redondeo de los quants K preserve los pesos con mayor energía en código y tool calling.

Las variantes Tier-3 incorporan además una adaptación DoRA de 250 pasos con rango r=16 y alpha=32, fusionada en precisión `FP64` antes de la recuantización final. Las Tier-1 aplican solo reconversión directa de formato. La auditoría final, verificada con `pascal_gguf_audit.py` y sumas SHA256, confirma cero tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` o `MXFP4` en los archivos Tier-3. Se menciona la presencia de routers y SSM en la documentación de capas auditadas, lo que sugiere un diseño híbrido, aunque la arquitectura exacta no se detalla.

## Capacidades

- Generación de texto conversacional en modo instructivo, con modo razonamiento `think` configurable.
- Soporte de tool calling y salida estructurada en JSON, reforzado por la calibración con corpus específico de `tool_call` y JSON.
- Razonamiento de múltiples pasos y matemáticas, con datos de entrenamiento del corpus I-Matrix orientados a esta área.
- Generación y edición de código en Python, C++17 y CUDA orientado a `sm_61`.
- Soporte multilingüe: no disponible (no se documenta en la model card).
- Ventana de contexto de 8.192 tokens, apta para conversaciones multiturno moderadas.

## Casos de uso

- Asistente de programación en homelab con GTX 1050 Ti o GT 1030: con `gemma-4-e2b-it-PF-Q4_K_M.gguf` (4,41 GiB) cabe en 4-6 GB de VRAM y puede servir como copilot local para C++ y Python sin enviar código a servicios externos.
- Atención al cliente en aplicaciones ligeras: el modelo gestiona diálogos multiturno con hasta 8.192 tokens de contexto y soporta salida estructurada JSON para integrarlo en flujos de ticket o CRM.
- Automatización de pipelines con tool calling: la calibración incluye un 25 % de ejemplos de `<tool_call>` y JSON, lo que lo hace utilizable como generador de llamadas a herramientas en orquestadores tipo LangChain o similares.
- Procesado por lotes en GPUs de datacenter antiguas: Tesla P40 y Quadro P6000 (24 y 24 GB respectivamente) pueden cargar el `gemma-4-e2b-it-PF-Q8_0.gguf` (5,74 GiB) y atender varias peticiones concurrentes vía llama.cpp o vLLM.
- Educación e investigación con recursos limitados: útil para reproducir experimentos de razonamiento y evaluación de cuantizaciones en hardware Pascal sin acceso a GPUs modernas.
- Generación de código CUDA para tarjetas de la propia familia `sm_61`: el corpus de calibración contiene un 40 % de fragmentos Python/C++17/CUDA orientados a este target, lo que mejora la precisión de sugerencias en ese dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según archivo: `gemma4_e2b-pascal-Q4_K_M.gguf` 3,16 GiB; `gemma-4-e2b-it-PF-Q4_K_M.gguf` 4,41 GiB; `gemma-4-e2b-it-PF-Q6_K.gguf` 4,79 GiB; `gemma4_e2b-pascal_q8_0.gguf` 4,64 GiB; `gemma-4-e2b-it-PF-Q8_0.gguf` 5,74 GiB.
- GPUs objetivo: familia Pascal `sm_61` de GP108 a GP102 — GT 1030, GTX 1050 Ti, GTX 1060, GTX 1070/1080, GTX 1080 Ti, Quadro P2000/P2200, Quadro P5000/P6000 y Tesla P40.
- Cabe en GPUs consumer de gama baja con la variante Q4_K_M personalizada (3,16 GiB) en tarjetas de 4 GB; los archivos Tier-3 Q6_K y Q8_0 requieren al menos 6-8 GB.
- Requisitos de software: driver NVIDIA 580 LTS (o `nvdriver` P2P), CUDA 12.6-12.9 (estrictamente inferior a 13.0) y GGUF v3 estándar. La documentación apunta también a hosts con CPU `AVX1` (Ivy Bridge) sin `AVX2`, `FMA` o `BMI2`.
- Opciones de despliegue: llama.cpp, y cualquier runtime compatible con GGUF v3. No se indica soporte explícito de Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-E2B-it-Pascal-sm61-GGUF | 4.647M | 8.192 | Apache 2.0 | Recuantización GGUF optimizada para `sm_61` |
| google/gemma-4-E2B-it | no disponible | 8.192 (según la model card de esta ficha) | Apache 2.0 | Modelo base original, pesos completos |
| Otras recuantizaciones GGUF de Gemma 4 E2B | no disponible | variable | Apache 2.0 | No se dispone de información específica en la búsqueda |

No se ha localizado información sobre modelos comparables de otros autores en la documentación proporcionada; la comparativa se limita al modelo base y a la falta de datos sobre otras recuantizaciones.

## Limitaciones y advertencias

- No se han publicado tasas de alucinación, sesgos ni evaluaciones de seguridad en la información disponible.
- Al ser una recuantización sin entrenamiento (`do_lora = False`), el modelo hereda tanto las capacidades como las limitaciones del Gemma 4 E2B-it original.
- La cuantización Q4_K_M introduce pérdida de precisión frente a `FP16`; aunque el I-Matrix está calibrado para código y tool calling, tareas fuera de ese dominio pueden degradarse más.
- La ventana de contexto efectiva es de 8.192 tokens; documentos o conversaciones más largos requerirán truncado o fragmentación.
- Requiere driver NVIDIA 580 LTS y CUDA 12.6-12.9; versiones de CUDA 13.0 o superiores no están soportadas según la model card.
- La licencia Apache 2.0 del repo publicado aplica a esta recuantización; para uso comercial conviene verificar también la licencia y los términos del modelo base original.
- La arquitectura exacta del modelo base no se detalla en la documentación, lo que impide evaluar de forma precisa qué componentes (atención, SSM, routers) podrían verse afectados por la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guía de arquitectura y buscador de GPUs sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Script de auditoría `pascal_gguf_audit.py` (ubicado en el Space de arquitectura): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección Starter HomeLab Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Página de apoyo al autor: https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00
