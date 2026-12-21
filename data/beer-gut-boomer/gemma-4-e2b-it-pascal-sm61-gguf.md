# Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF

## Resumen

`Gemma-4-E2B-it-Pascal-sm61-GGUF` es una redistribución en formato GGUF del modelo `google/gemma-4-E2B-it`, publicada por el usuario Beer-Gut-Boomer mediante su pipeline "Pascal `sm_61` 18-Model LLM Training & Audited K-Quant Factory". Su propósito no es mejorar el modelo base, sino ofrecer una cuantización auditada y optimizada específicamente para GPUs NVIDIA Pascal (`sm_61`, familias GP108 a GP102) y hosts antiguos con AVX1, donde las cuantizaciones comunitarias habituales (orientadas a Tensor Cores y AVX2/AVX-512) rinden mal o directamente no son compatibles.

El modelo base tiene 4.647.450.147 parámetros según los metadatos del Hub y se distribuye en dos variantes GGUF: `Q4_K` (3,16 GiB) y `Q8_0` (4,64 GiB), con normas y routers en F32. La cuantización se calibró con `llama-imatrix` sobre un corpus de unos 630K tokens con sesgo hacia código (Python/C++17/CUDA), tool calling en JSON, matemáticas y prosa. No se aplicó ningún ajuste fino con gradiente (`do_lora = False`), por lo que los pesos proceden íntegramente del checkpoint original de Google.

Es relevante ahora porque permite ejecutar un modelo de ~4,6B parámetros en hardware Pascal de gama baja y media (GT 1030, GTX 1050 Ti, Quadro P2000, GTX 1080 Ti, Tesla P40) usando la aceleración INT8 `__dp4a` nativa, con una auditoría binaria que garantiza la ausencia de tensores problemáticos (`BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K`, `MXFP4`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B-it`; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 32768` |
| Tipos de cuantizacion | `Q4_K` (pesos) + `Q6_K` (embd/out) + F32 (norms/routers); `Q8_0` (pesos/embd/out) + F32 (norms/routers) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de su identificador (`gemma-4-E2B-it`), por lo que no es posible confirmar si se trata de un transformer denso, un MoE o una arquitectura híbrida. El pipeline de cuantización sí está documentado con detalle: se parte del checkpoint nativo de Google sin aplicar LoRA ni RL (`do_lora = False`), para evitar olvido catastrófico y deriva de comportamiento, y se convierte a cuantizaciones K-quant lineales de ancho de bits par (`Q4_K`, `Q6_K`, `Q8_0`) con normas y routers en F32.

La calibración de importancia se realizó con `llama-imatrix` sobre un corpus de aproximadamente 630K tokens con la siguiente composición: 40% Python/C++17/CUDA para `sm_61`, 25% tool calling y JSON, 20% matemáticas y razonamiento, y 15% prosa. El objetivo es que el redondeo de `Q4_K`/`Q6_K` preserve los pesos de mayor energía asociados a sintaxis de código, esquemas de herramientas y salidas estructuradas. La elección de K-quants lineales responde a las limitaciones de Pascal: sin Tensor Cores, con una tasa FP16 nativa de 1:64 y con soporte rápido de INT8 `__dp4a`; `block_q4_K` (144 B, `qs[128]`) se alinea a líneas de caché de 128 B y desempaqueta nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de 9 operaciones de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`.

El pipeline general de la factoría incluye además etapas de LoRA SFT, QAT-LoRA con STE simulando `Q4_K`, y GRPO con recompensas verificadas por compilador más `DFlash2`, pero la model card indica explícitamente que estas etapas se omitieron en este modelo base para mantener una conversión sin deriva.

## Capacidades

- Generación de texto conversacional, dado que el modelo base es la variante `-it` (instruction-tuned) de Gemma 4 E2B.
- Tool calling y function calling con formato JSON, reforzado por la calibración del `imatrix` con un 25% de tokens de tool calling.
- Generación de código en Python, C++17 y CUDA, área priorizada en la calibración (40% del corpus).
- Razonamiento matemático y de varios pasos, con un 20% del corpus de calibración dedicado a matemáticas y razonamiento.
- Soporte de etiquetas think, mencionado en la descripción del pipeline de RL de la factoría (aplicable a otros modelos del mismo pipeline; no confirmado explícitamente para este).
- Ejecución con FlashAttention y reutilización de KV cache mediante llama.cpp, sFNX o PolyStrata, según el ejemplo de arranque.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: un desarrollador con una GTX 1050 Ti o una Quadro P2000 puede ejecutar el modelo en local con `Q4_K` (3,16 GiB) para autocompletado, explicación de código y generación de fragmentos Python o C++17, aprovechando la calibración específica en código y la aceleración `__dp4a` de Pascal.
- Agentes con tool calling en entornos con recursos limitados: el modelo puede emitir llamadas a funciones en JSON para orquestar scripts locales, dado que la cuantización preserva los pesos sensibles a esquemas de herramientas gracias al 25% de tokens de tool calling en el `imatrix`.
- Servidor de chat local en una Tesla P40 o GTX 1080 Ti: con `Q8_0` (4,64 GiB) y `llama-server` con `-c 32768` y FlashAttention activado, se puede desplegar un endpoint HTTP compatible con OpenAI para uso personal o de equipo pequeño.
- Prototipado de pipelines RAG en hardware de bajo coste: la ventana de contexto de hasta 32K tokens (según el ejemplo de arranque) permite incluir documentos extensos en el prompt sin necesidad de GPUs modernas.
- Educación e investigación en cuantización: el repositorio incluye `SHA256SUMS` y una auditoría binaria reproducible (`pascal_gguf_audit.py`), lo que lo convierte en un caso de estudio útil para quienes investigan K-quants lineales frente a cuantizaciones con tablas de búsqueda en hardware sin Tensor Cores.
- Evaluación comparativa de cuantizaciones: al ofrecer `Q4_K` y `Q8_0` del mismo modelo base con la misma calibración, permite medir empíricamente la pérdida de precisión frente a velocidad en Pascal.
- Despliegue en hosts con CPU AVX1 (Ivy Bridge): la factoría declara compatibilidad con workstations sin AVX2/FMA/BMI2, lo que habilita inferencia en equipos heredados donde otras builds de llama.cpp fallan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de prefill/decode en tok/s y las evaluaciones `coding_eval_v1` se realizan en hardware HP Z420 (GP102, GP106, GP107, GP108) tras completar el lote en la nube y se registran en el repositorio de la factoría, pero no incluye cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: `Q4_K` ocupa 3,16 GiB en disco y está pensado para GPUs de 2–4 GB (GT 1030 2 GB, P400, GTX 1050 Ti 4 GB); `Q8_0` ocupa 4,64 GiB y requiere al menos 6 GB para margen de contexto y KV cache.
- GPUs objetivo del pipeline: GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000 (todas `sm_61`, familias GP108 a GP102).
- Cabe en GPU de consumo: sí, en GTX 1050 Ti (4 GB) con `Q4_K`; en GT 1030 (2 GB) con `Q4_K` y contexto reducido; en GTX 1070/1080 y 1080 Ti con `Q8_0` sin problemas.
- Opciones de despliegue: llama.cpp (con `-ngl 999 -fa on`), sFNX, PolyStrata; el ejemplo de la model card usa `llama-server` con `-c 32768`.
- Latencia y throughput estimados: no disponible (la model card no publica cifras; remite al repositorio de la factoría).
- Hosts CPU: compatibles con AVX1 (Ivy Bridge, sin AVX2/FMA/BMI2), según declara la factoría.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| `Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF` | 4,65B | no disponible (ejemplo con 32K) | `Q4_K`, `Q8_0` auditados para `sm_61` | Apache-2.0 | Cuantizacion para Pascal |
| `google/gemma-4-E2B-it` (modelo base) | 4,65B | no disponible | safetensors nativos | Apache-2.0 | Modelo original de Google |
| GGUFs comunitarios de Gemma 4 E2B (Ampere/Hopper) | 4,65B | no disponible | `Q4_K_M`, `IQ4_XS`, `Q5_K_M`, `MXFP4` | Apache-2.0 | Optimizados para Tensor Cores y AVX2 |

La diferencia clave frente a los GGUFs comunitarios estándar es la restricción estricta a K-quants lineales de ancho par y la ausencia de tensores `IQ*`, `Q3_K`, `Q5_K`, `BF16`, `F16` y `MXFP4`, lo que evita las rutas lentas o inexistentes en `sm_61` y en CPUs AVX1. Frente al modelo base de Google, la ventaja es la reducción de tamaño (3,16 GiB en `Q4_K`) y la calibración específica para código y tool calling; la desventaja es la pérdida inherente de precisión de la cuantización.

## Limitaciones y advertencias

- La cuantización `Q4_K` introduce pérdida de precisión frente al checkpoint nativo; aunque el `imatrix` mitiga el impacto en código y tool calling, no lo elimina.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación del modelo base; al ser una redistribución, hereda los del original `google/gemma-4-E2B-it`.
- Las mediciones de rendimiento en hardware real (tok/s, `coding_eval_v1`) no están publicadas en la información disponible; la verificación se limita a la auditoría binaria de tensores y a las sumas SHA256.
- La auditoría cubre la estructura de los tensores, no la calidad de las salidas; conviene validar el modelo en la tarea concreta antes de usarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar también los términos del modelo base de Google.
- El repositorio de checkpoints de la factoría (`Beer-Gut-Boomer/pascal-training-checkpoints`) es privado, por lo que no se puede reproducir la calibración desde cero con los datos publicados.
- El contexto de 32K aparece solo en el ejemplo de arranque; no se confirma en la model card como longitud máxima soportada.
- El pipeline menciona etapas de LoRA, QAT-LoRA y GRPO aplicadas a otros modelos de la factoría; no deben asumirse en esta versión, que declara `do_lora = False`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Factoría de entrenamiento y cuantización: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Checkpoints de la factoría (archivo privado): https://huggingface.co/Beer-Gut-Boomer/pascal-training-checkpoints
