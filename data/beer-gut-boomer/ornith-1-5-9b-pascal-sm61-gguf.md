# Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF

## Resumen

Ornith-1.5-9B-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo base ornith-ai/Ornith-1.5-9B, publicada por el usuario Beer-Gut-Boomer. El objetivo de esta release no es crear un modelo nuevo, sino ofrecer una versión optimizada específicamente para GPUs NVIDIA Pascal (sm_61, como GTX 1070/1080, P4, P5000, GTX 1080 Ti o Tesla P40) y para hosts antiguos con AVX1, donde las cuantizaciones comunitarias habituales rinden peor o directamente no son compatibles.

La release aplica un LoRA SFT de 120 pasos orientado a código y tool calling sobre las proyecciones de atención (r=16, lora_alpha=32, lr=2e-5), fusionado después en BF16, seguido de una calibración con llama-imatrix sobre unos 630K tokens (40% Python/C++17/CUDA, 25% tool_call/JSON, 20% matemáticas, 15% prosa). Finalmente se cuantiza estrictamente a K-quants lineales Q4_K, Q6_K y Q8_0 con normas y routers en F32, verificando con un script de auditoría que no queden tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4.

Con 1.244 descargas y licencia MIT, es relevante ahora porque permite ejecutar un modelo de 9B en hardware Pascal sin Tensor Cores ni soporte nativo eficiente de FP16, aprovechando la instrucción INT8 `__dp4a` y la alineación de `block_q4_K` a líneas de caché de 128 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del base ornith-ai/Ornith-1.5-9B; detalles concretos no disponibles) |
| Parametros totales | 9B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales; normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 9B parámetros del que no se detallan en la información disponible ni el número de capas, ni las cabezas de atención, ni la composición exacta del dataset original de pretraining. Sobre ese base, esta release aplica un LoRA SFT de 120 pasos sobre las proyecciones q_proj, k_proj, v_proj y o_proj (r=16, lora_alpha=32, lr=2e-5, schedule coseno) con 3.783 ejemplos de código y tool calling verificados por ejecución, sin solapamiento con los holdouts de coding_eval_v1. El adaptador se fusiona limpiamente en BF16 antes de cuantizar.

La cuantización se guía con llama-imatrix sobre un corpus de calibración de aproximadamente 630K tokens (40% Python/C++17/CUDA sm_61, 25% tool_call/JSON, 20% matemáticas y razonamiento, 15% prosa), lo que protege los pesos sensibles a sintaxis y esquemas de herramientas frente a la pérdida de precisión de 4 bits. La auditoría con pascal_gguf_audit.py confirma 0 tensores BF16, 0 F16, 0 IQ*, 0 Q3_K, 0 Q5_K y 0 MXFP4, acompañada de SHA256SUMS. La elección de K-quants lineales responde a que Pascal sm_61 carece de Tensor Cores, tiene una tasa nativa de FP16 de 1:64 y sí soporta INT8 `__dp4a` rápido; `block_q4_K` (144 B, qs[128]) se alinea a líneas de caché de 128 B y desempaqueta nibbles en 2 operaciones ALU antes de `__dp4a`.

## Capacidades

- Generación de texto conversacional (tag conversational en la model card).
- Generación de código reforzada mediante el LoRA SFT de código y tool calling.
- Tool calling / function calling con formato JSON estricto, reforzado en el SFT y en la calibración imatrix.
- Razonamiento matemático (cubierto en el 20% del corpus de calibración).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card menciona etiquetas think en el contexto de RL para flagships MoE, no confirmado para esta release 9B.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: el modelo puede generar y completar código Python/C++17/CUDA en equipos con GTX 1070/1080 o Tesla P40, aprovechando la cuantización Q4_K alineada a sm_61 y el LoRA de código para mejorar la precisión sintáctica.
- Agentes con tool calling en producción ligera: el SFT sobre 3.783 ejemplos de tool_call y la calibración imatrix con 25% de JSON refuerzan el formato de llamadas a herramientas, adecuado para pipelines de automatización con presupuesto de VRAM de 8-16 GB.
- Autocompletado y revisión de código en IDE local: con Q4_K de 5,19 GiB cabe en GTX 1070/1080 de 8 GB y en GTX 1080 Ti de 11 GB (Q6_K), permitiendo inferencia local sin offload.
- Despliegue en clústeres heredados con AVX1: hosts Ivy Bridge sin AVX2/FMA/BMI2 pueden ejecutar la release gracias a la selección estricta de K-quants lineales y a motores como PolyStrata o ik_llama.cpp.
- Generación de scripts de automatización con salida JSON: útil para tareas de extracción estructurada y generación de configuraciones donde el formato estricto es crítico.
- Prototipado de agentes multi-paso en investigación: el modelo sirve como base para experimentos de razonamiento multi-paso y self-repair en entornos con hardware limitado, dado su tamaño de 9B y licencia MIT.
- Evaluación comparativa de cuantizaciones en Pascal: la release incluye auditoría y SHA256SUMS, lo que la hace útil como referencia reproducible para medir impacto de Q4_K/Q6_K/Q8_0 en sm_61.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K alrededor de 5,19 GiB de pesos (más KV cache); Q6_K y Q8_0 no se detallan en tamaño exacto en la información disponible.
- GPU recomendadas por cuantización según la model card: GTX 1070/1080/P4 8 GB para Q4_K; GTX 1080 Ti 11 GB para Q6_K; Quadro P5000 16 GB para Q8_0.
- Cabe en GPU consumer: sí, en GTX 1070, GTX 1080, GTX 1080 Ti y GPUs Pascal de 8-16 GB; también en GPUs más modernas con suficiente VRAM.
- Opciones de despliegue: ik_llama.cpp (sm_61), llama.cpp, Pascal-GP102-sFNX-Port, PolyStrata (strata-poly) para casos con offload a RAM, y configuraciones multi-GPU con TP=2 en dual P6000/P40.
- Latencia y throughput: no disponibles en la información proporcionada.
- Hardware objetivo declarado: Tier 3 (8-16 GB, GP104: GTX 1070/1080, P4, P5000), con soporte adicional para GT 1030, GTX 1050 Ti, Quadro P2000/P2200, Tesla P40, Quadro P6000 y workstations Ivy Bridge AVX1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Pascal-sm61-GGUF (esta release) | 9B | no disponible | MIT | GGUF (Q4_K/Q6_K/Q8_0) | Optimizado para Pascal sm_61 y AVX1 |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | MIT (heredada) | BF16/safetensors (no confirmado) | Modelo base sin cuantización específica para Pascal |
| GGUFs comunitarios estándar de modelos 9B | 9B | variable | variable | GGUF (incluye IQ*, Q3_K, Q5_K) | Orientados a Ampere/Hopper y AVX2/AVX-512 |

La ventaja diferencial de esta release frente al base y a GGUFs comunitarios es la ausencia de tensores problemáticos en Pascal (sin IQ*, sin Q5_K, sin BF16/F16) y el LoRA específico de código/tool calling, a costa de no ofrecer cuantizaciones de menor bitwidth como Q3_K o IQ2/IQ3 que sí suelen estar en releases comunitarias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un base 9B sin documentación de dataset, los sesgos del modelo original se heredan.
- Riesgo de alucinación: no cuantificado; el LoRA SFT de 120 pasos es corto y no elimina el riesgo de alucinación del base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución, siempre manteniendo el aviso de copyright; conviene verificar la licencia del modelo base ornith-ai/Ornith-1.5-9B.
- Caveat de producción: el recuento de parámetros de 9B no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir del nombre del modelo.
- La cuantización Q4_K introduce pérdida de precisión inherente; la calibración imatrix la mitiga pero no la elimina.
- El LoRA se entrenó con 3.783 ejemplos, un volumen modesto; el rendimiento en dominios de código fuera de Python/C++17/CUDA puede ser inferior.
- La auditoría garantiza ausencia de ciertos formatos de tensor, no la corrección funcional del modelo.
- El repo ocupa 22,7 GB, lo que incluye múltiples cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de la factoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
