# Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF

## Resumen

Ornith-1.5-9B-Pascal-sm61-GGUF es una redistribución cuantizada en GGUF del modelo base `ornith-ai/Ornith-1.5-9B`, publicada por el usuario Beer-Gut-Boomer. Su rasgo diferencial no es la arquitectura del modelo subyacente, sino el pipeline de cuantización: está específicamente optimizada para GPUs NVIDIA Pascal (`sm_61`, familia GP104/GP102, como GTX 1070/1080, GTX 1080 Ti, Quadro P5000 o Tesla P40) y para hosts antiguos con CPU Ivy Bridge (AVX1+F16C, sin AVX2).

El pipeline aplica un ajuste LoRA dirigido a código y tool calling (120 pasos, `r=16`, `lora_alpha=32`, `lr=2e-5`), calibración con `llama-imatrix` sobre un corpus de ~630K tokens (40% Python/C++17/CUDA `sm_61`, 25% tool calls/JSON, 20% matemáticas, 15% prosa) y una cuantización estricta a K-quants lineales (`Q4_K`/`Q6_K`/`Q8_0`) con normas y routers en F32, auditada con `pascal_gguf_audit.py` y `SHA256SUMS`.

Es relevante porque las GPUs Pascal carecen de Tensor Cores y tienen una tasa nativa FP16 de 1:64, pero sí soportan INT8 `__dp4a` rápido. Los GGUF comunitarios habituales, orientados a Ampere/Hopper, rinden y pierden precisión de forma subóptima en este hardware; este release propone un perfil de cuantización alineado a líneas de caché de 128 B y descompresión de nibbles en 2 operaciones ALU antes del `__dp4a`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de la arquitectura base no disponibles) |
| Parametros totales | 9B según el nombre del modelo; el recuento no está verificado por la plataforma |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona KV de 131K en las recetas de despliegue, sin confirmar el contexto nativo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales; normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base `ornith-ai/Ornith-1.5-9B`, del que no se proporcionan detalles estructurales (número de capas, dimensiones, tipo de atención) en la información disponible. Lo que sí se documenta es el proceso de adaptación y cuantización aplicado sobre él.

El pipeline consta de tres fases. Primero, un SFT con LoRA dirigido a código y tool calling sobre 3.783 ejemplos verificados por ejecución, con solapamiento cero respecto a los holdouts de `coding_eval_v1`, aplicado a las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y fusionado limpiamente en BF16. Segundo, calibración con `llama-imatrix` sobre un corpus de ~630K tokens con mezcla 40/25/20/15 (código Python/C++17/CUDA `sm_61`, tool calls/JSON, matemáticas/razonamiento, prosa) para proteger los pesos sensibles a sintaxis y esquemas de herramientas frente a la pérdida de 4 bits. Tercero, cuantización estricta a K-quants lineales con auditoría automatizada que verifica cero tensores prohibidos.

La innovación técnica destacable es la alineación del bloque `block_q4_K` (144 B, `qs[128]`) a líneas de caché de 128 B de la GPU, que permite desempaquetar nibbles de 4 bits linealmente en 2 operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de 9 operaciones de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`. El repositorio incluye además sumas SHA256 para verificación de integridad.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en la model card).
- Generación y reparación de código, con énfasis en Python, C++17 y CUDA `sm_61` según la composición del corpus de calibración.
- Tool calling / function calling con formato JSON estricto (etiquetas `tool_call` reforzadas mediante el LoRA de SFT).
- Razonamiento matemático y de múltiples pasos (20% del corpus de calibración).
- Modo de razonamiento con etiquetas think (la model card menciona RL sobre etiquetas think en el pipeline general de la factoría).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de código en estaciones de trabajo con GPU Pascal: el modelo puede integrarse en editores o scripts de CLI sobre una GTX 1070/1080 8 GB con la variante `Q4_K` (5,19 GiB), aprovechando el LoRA de código y la calibración imatrix para mantener la precisión sintáctica en 4 bits.
- Generación de código CUDA para `sm_61` en producción: la calibración incluye un 40% de Python/C++17/CUDA `sm_61`, lo que lo hace adecuado para generar y corregir kernels compatibles con GPUs Pascal sin Tensor Cores.
- Automatización de tool calling y agentes: el LoRA reforzó 3.783 ejemplos verificados de tool calls y JSON, por lo que es apropiado para pipelines que requieran salidas estructuradas estrictas (esquemas de herramientas, llamadas a API).
- Despliegue en hardware heredado con 4–16 GB de VRAM: con `PolyStrata` (`PeerExpertCache` + Harmonic PLL) puede ejecutarse fuera de VRAM con offload a RAM del host, lo que permite servir el modelo en un Z420 con RTX 1050 Ti 4 GB o similar.
- Reparación y verificación de código en CI/CD: el pipeline de la factoría menciona recompensas verificadas por compilador para Python/C++17, lo que encaja con tareas de autocompletado y corrección de errores en pipelines de integración.
- Servicio de chat conversacional en entornos con GPUs Tesla P40 o Quadro P5000 (16 GB): la variante `Q8_0` cabe en esos 16 GB y ofrece la máxima fidelidad disponible en este repositorio.
- Evaluación comparativa de cuantizaciones en hardware antiguo: el repositorio incluye auditoría y sumas SHA256, útil para estudios de degradación por cuantización en Pascal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de un conjunto de evaluación `coding_eval_v1` y de holdouts sin solapamiento, pero no reporta métricas numéricas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: la variante `Q4_K` ocupa 5,19 GiB en disco (pesos + embeddings/out en Q6_K + normas F32); la variante `Q6_K` y `Q8_0` no tienen tamaño explícito en la información disponible, aunque el repo completo suma 22,7 GB.
- GPU recomendadas por la model card: GTX 1070/1080/P4 8 GB para `Q4_K`, GTX 1080 Ti 11 GB para `Q6_K`, Quadro P5000 16 GB para `Q8_0`.
- Cabe en GPU consumer: sí, en GTX 1070/1080 8 GB con `Q4_K`; en GTX 1080 Ti 11 GB con `Q6_K`.
- Motores de despliegue recomendados: `ik_llama.cpp` con soporte `sm_61`, `llama.cpp` personalizado, `Pascal-GP102-sFNX-Port` para inferencia single-GPU en VRAM; `PolyStrata` (`strata-poly`) para offload fuera de VRAM; configuración multi-GPU con TP=2 (dual P6000/P40) para modelos que excedan una tarjeta.
- Latencia y throughput: no disponibles. La model card menciona que el pipeline está pensado para maximizar rendimiento en Pascal mediante `__dp4a` y alineación a caché, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Pascal-sm61-GGUF | 9B (sin verificar) | No disponible | Q4_K, Q6_K, Q8_0 lineales | MIT | Optimizado para Pascal `sm_61` |
| `ornith-ai/Ornith-1.5-9B` (base) | 9B | No disponible | Pesos originales (BF16 presumiblemente) | No disponible | Modelo base sin cuantizar |
| GGUF comunitarios genéricos de modelos 9B | ~9B | Variable | Q4_K_M, IQ4_XS, Q5_K, Q3_K | Variable | Orientados a Ampere/Hopper y AVX2/AVX-512 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La diferencia documentada es de diseño: este release evita cuantizaciones `IQ*`, `Q3_K`, `Q5_K`, `BF16`, `F16` y `MXFP4`, que la model card considera subóptimas o problemáticas en `sm_61`.

## Limitaciones y advertencias

- El recuento de parámetros de 9B procede del nombre del modelo y no está verificado por la plataforma; no debe inferirse VRAM a partir de él sin comprobar los tamaños de archivo reales.
- No se documentan idiomas soportados; el comportamiento multilingüe es desconocido.
- No hay benchmarks publicados que respalden las afirmaciones de mejora de precisión tras la cuantización o el LoRA.
- El LoRA de código y tool calling se entrenó con 3.783 ejemplos, un volumen modesto; puede haber sobreajuste al formato de tool call esperado y degradación fuera de ese dominio.
- La cuantización a 4 bits introduce pérdida de precisión inherente; la calibración imatrix la mitiga, pero no la elimina.
- El modelo está orientado a un nicho de hardware muy concreto (Pascal `sm_61` y hosts AVX1); en Ampere/Hopper o CPUs modernas puede no ofrecer ventajas frente a GGUF estándar.
- Riesgo de alucinación no evaluado en la información disponible.
- La licencia MIT del repositorio de cuantización no necesariamente cubre los términos del modelo base `ornith-ai/Ornith-1.5-9B`, cuya licencia no se detalla; conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Factoría de entrenamiento Pascal `sm_61`: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
