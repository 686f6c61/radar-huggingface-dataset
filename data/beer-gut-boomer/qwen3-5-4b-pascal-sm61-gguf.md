# Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF

## Resumen

`Qwen3.5-4B-Pascal-sm61-GGUF` es una redistribucion cuantizada en GGUF del modelo base `Qwen/Qwen3.5-4B`, publicada por el usuario Beer-Gut-Boomer dentro de un pipeline propio denominado "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". No es un modelo nuevo: parte de los pesos de Qwen3.5-4B, aplica un ajuste fino LoRA orientado a generacion de codigo y tool calling, calibra con `llama-imatrix` sobre un corpus de codigo, y cuantiza estrictamente a formatos K-quant lineales (Q4_K, Q6_K, Q8_0) con normas y routers en F32.

La motivacion es el hardware NVIDIA Pascal (`sm_61`, GP108 a GP102): tarjetas como GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Tesla P40 o Quadro P6000, que carecen de Tensor Cores y tienen una tasa FP16 nativa muy baja (1:64), pero soportan INT8 `__dp4a`. El autor sostiene que los GGUF comunitarios habituales se optimizan para Ampere/Hopper y AVX2/AVX-512, dejando huecos de rendimiento y precision en Pascal y en hosts AVX1 como Ivy Bridge.

El resultado es un repositorio de 10,5 GB con al menos una variante Q4_K de 2,37 GiB, pensada para caber en GPUs de 4-6 GB de VRAM. La licencia es Apache 2.0, heredada del modelo base, y el pipeline publica una puerta de auditoria (`pascal_gguf_audit.py`) que verifica la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona KV de 131K en recetas de despliegue, sin confirmar el contexto nativo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales; normas y routers en F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y sobre el se aplica un ajuste fino LoRA SFT de 120 pasos sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango `r=16`, `lora_alpha=32`, tasa de aprendizaje `2e-5` y schedule coseno. El conjunto de entrenamiento son 3.783 ejemplos de codigo y tool calling verificados por ejecucion (`train_sft.jsonl`), con solapamiento cero declarado frente a los holdouts de `coding_eval_v1`. Tras el entrenamiento, el adaptador se fusiona en BF16.

La cuantizacion se calibra con `llama-imatrix` sobre un corpus de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`) compuesto por un 40% de Python/C++17/CUDA para `sm_61`, un 25% de tool calls y JSON, un 20% de matematicas y razonamiento y un 15% de prosa. El objetivo declarado es proteger los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas frente a la perdida de la cuantizacion a 4 bits. La cuantizacion final es estricta a Q4_K/Q6_K/Q8_0 con normas y routers en F32, y se valida con `pascal_gguf_audit.py` y sumas SHA256. La model card menciona tambien variantes del pipeline con QAT-LoRA falso-Q4_K (STE) y GRPO con recompensa de ejecucion para flagships MoE dispersos, pero no queda claro que esas tecnicas se apliquen a esta variante concreta de 4B.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Generacion de codigo, reforzada por el ajuste LoRA sobre ejemplos verificados por ejecucion.
- Tool calling y function calling con salida JSON estructurada (etiquetas `tool_call` reforzadas en el SFT).
- Razonamiento y matematicas, con un 20% del corpus de calibracion dedicado a estas tareas.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: la model card menciona RL sobre etiquetas think en flagships del pipeline, no confirmado para esta variante.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: el modelo cabe en 2,37 GiB en Q4_K y puede ejecutarse en una GTX 1050 Ti de 4 GB o una Quadro P2000/P2200 de 5 GB, lo que permite autocompletado y generacion de funciones en equipos sin Tensor Cores.
- Generacion de codigo en pipelines de CI/CD: el ajuste LoRA sobre ejemplos verificados por ejecucion y el soporte de tool calling permiten integrarlo en flujos que generan parches o scripts con validacion posterior.
- Agentes con llamadas a herramientas: el SFT refuerza el formato JSON de tool call, adecuado para agentes ligeros que consultan APIs o ejecutan comandos en entornos controlados.
- Prototipado de asistentes conversacionales en local: licencia Apache 2.0 y formato GGUF permiten desplegar un chatbot en llama.cpp u Ollama sin dependencias de nube.
- Educacion y aprendizaje de cuantizacion: el repositorio incluye scripts de auditoria y calibracion imatrix, util como referencia para quien quiera reproducir el pipeline en hardware Pascal.
- Inferencia fuera de VRAM con PolyStrata: para configuraciones con contexto largo (la model card cita KV de 131K), el pipeline propone `PeerExpertCache` y offload a RAM de host en equipos con 4-16 GB de VRAM.
- Evaluacion comparativa de K-quants en `sm_61`: util para medir el impacto de Q4_K frente a Q6_K/Q8_0 en tareas de codigo sobre GPUs sin Tensor Cores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K ocupa 2,37 GiB en disco; con overhead de contexto y KV cache, el autor la recomienda para GPUs de 4-6 GB (GTX 1050 Ti 4 GB, Quadro P2000/P2200 5 GB). Para Q6_K y Q8_0 no se detalla el tamano en la informacion disponible, aunque el autor sugiere Q8_0 para GPUs de 5 GB.
- GPU recomendadas: GTX 1050 Ti, Quadro P2000/P2200, GT 1030, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000 (todas Pascal `sm_61`).
- Cabe en GPU de consumo: si, en GTX 1050 Ti (4 GB) con Q4_K y en GPUs Pascal de 5 GB con Q8_0.
- Opciones de despliegue: llama.cpp (build personalizado `sm_61`), `ik_llama.cpp`, PolyStrata (`strata-poly`) para configuraciones fuera de VRAM, y los motores propios del autor (`Pascal-GP102-sFNX-Port`, `Q4R sFNX Race`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-4B-Pascal-sm61-GGUF | 4B | No disponible | GGUF (Q4_K/Q6_K/Q8_0) | Apache 2.0 | Cuantizacion auditada para Pascal `sm_61` con LoRA de codigo y tool calling |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Safetensors (BF16) | Apache 2.0 | Modelo original sin ajuste ni cuantizacion especifica para Pascal |
| GGUF comunitarios de Qwen3.5-4B | 4B | No disponible | GGUF (incluye IQ*, Q3_K, Q5_K) | Apache 2.0 | Cuantizaciones generales orientadas a Ampere/Hopper y AVX2/AVX-512 |

La diferencia principal frente al modelo base y a los GGUF comunitarios no esta en los parametros ni en el contexto, sino en el perfil de cuantizacion (solo K-quants lineales, sin IQ* ni Q5_K) y en el ajuste LoRA de codigo y tool calling. No hay datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- El modelo es una redistribucion cuantizada de Qwen3.5-4B; no se han publicado evaluaciones independientes que validen las mejoras declaradas por el ajuste LoRA.
- El recuento de parametros de 4B procede del nombre del modelo base y no esta verificado en la model card.
- La model card esta parcialmente truncada en la informacion proporcionada: no se listan todas las variantes GGUF del repositorio ni sus tamanos.
- La cuantizacion a 4 bits introduce perdida de precision, mitigada por la calibracion imatrix pero no eliminada; tareas de razonamiento complejo o codigo de sintaxis delicada pueden degradarse.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tool calling sin validacion posterior.
- Idiomas soportados no disponibles: no se puede asumir un multilingue robusto sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el ajuste LoRA ni sobre los datos de entrenamiento (3.783 ejemplos de procedencia no detallada).
- El despliegue optimo depende de motores personalizados del autor (llama.cpp `sm_61`, PolyStrata); en configuraciones estandar de llama.cpp el rendimiento puede diferir.
- Las recetas de multi-GPU y contexto de 131K citadas en la model card corresponden a otros modelos del pipeline, no necesariamente a esta variante de 4B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pipeline de entrenamiento y cuantizacion: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (offload fuera de VRAM): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race (multi-GPU): https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX (multi-GPU): https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
