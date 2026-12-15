# Beer-Gut-Boomer/Muse-Glimmer-30B-Pascal-sm61-GGUF

## Resumen

Muse-Glimmer-30B-Pascal-sm61-GGUF es una redistribución cuantizada en formato GGUF del modelo base `meta-models/Muse-Glimmer-30B`, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". El objetivo no es crear un modelo nuevo, sino adaptar los pesos originales para que funcionen de forma eficiente en GPUs NVIDIA de arquitectura Pascal (compute capability `sm_61`, familias GP108 a GP102) y en hosts antiguos con CPU Ivy Bridge (`AVX1` sin `AVX2`).

La propuesta técnica se centra en tres decisiones: cuantización exclusivamente lineal con K-quants de ancho de bits par (`Q4_K`, `Q6_K`, `Q8_0`), ausencia total de tensores `BF16`, `F16`, `IQ*`, `Q3_K`, `Q5_K` o `MXFP4`, y calibración de importancia mediante `llama-imatrix` sobre un corpus propio de unos 630K tokens orientado a código y tool calling. El modelo base tiene 27.854.794.240 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de 30B densos o híbridos.

Es relevante ahora porque el ecosistema GGUF mainstream está optimizado para Tensor Cores de Ampere/Hopper y CPUs con `AVX2`/`AVX-512`, dejando sin alternativas cuidadas a un parque muy amplio de hardware legacy (Tesla P40, Quadro P6000, GTX 1080 Ti, GTX 1050 Ti, Quadro P2000/P2200) que sigue en uso en laboratorios y estaciones de trabajo con presupuesto limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada del modelo base `meta-models/Muse-Glimmer-30B`; la model card no detalla si es transformer denso, MoE o híbrida) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (la model card menciona un presupuesto de KV de `131K` en las recetas de despliegue, sin confirmar que sea la longitud máxima oficial) |
| Tipos de cuantización | `Q4_K`, `Q6_K`, `Q8_0` (exclusivamente K-quants lineales de ancho par; `F32` en norms/routers) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama.cpp` e `ik_llama.cpp`) |

## Arquitectura y entrenamiento

No se ha aplicado ningún tipo de fine-tuning sobre el modelo base: la model card declara explícitamente `do_lora = False` y cero actualizaciones por gradiente, de modo que los pesos de `meta-models/Muse-Glimmer-30B` se mantienen intactos para evitar olvido catastrófico y deriva de comportamiento. El trabajo realizado es exclusivamente de conversión y cuantización.

La cuantización se apoya en una calibración `llama-imatrix` sobre un corpus propio de aproximadamente 630K tokens con la composición siguiente: 40% Python/C++17/CUDA orientado a `sm_61`, 25% pares `tool_call`/JSON, 20% matemáticas y razonamiento, y 15% prosa. Esta mezcla sesga las matrices de importancia hacia los pesos sensibles a sintaxis de código, esquemas de herramientas y salidas estructuradas, de forma que el redondeo de `Q4_K` y `Q6_K` preserve esas regiones. La justificación técnica para Pascal es que `sm_61` carece de Tensor Cores y tiene una tasa FP16 nativa de 1:64, mientras que sí dispone de `__dp4a` para INT8; el bloque `block_q4_K` (144 bytes, `qs[128]`) se alinea con líneas de caché GPU de 128 bytes y desempaqueta nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`.

El repositorio incluye una puerta de auditoría (`pascal_gguf_audit.py`) con resultado PASS y un fichero `SHA256SUMS`. Los ficheros GGUF publicados emplean `Q4_K` en pesos con `Q6_K` en embeddings y capa de salida, más `F32` en norms y routers.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (los idiomas no están listados en la model card; el pipeline es `text-generation` con tag `conversational`).
- Tool calling y function calling: la calibración `imatrix` dedica un 25% del corpus a pares `tool_call`/JSON, lo que indica soporte y énfasis en salidas estructuradas.
- Razonamiento matemático y de varios pasos: el 20% del corpus de calibración es matemáticas y razonamiento.
- Generación de código en Python, C++17 y CUDA, con énfasis específico en kernels para `sm_61`.
- Capacidades multilingües: no disponibles (no se documentan).
- Modo de razonamiento extendido: la model card menciona etiquetas think en el contexto de entrenamiento de otros modelos del pipeline, pero no confirma que este GGUF las use.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Inferencia local en GPUs Pascal con presupuesto ajustado: el `Q4_K` de unos 18 GiB cabe en una Quadro P6000 de 24 GB sin offload, y el `Q6_K` (~24 GiB) o `Q8_0` (~32 GiB) en un par de P6000 en configuración dual. Es el escenario principal para el que se diseñó la release.
- Despliegue en estaciones de trabajo legacy con CPU Ivy Bridge: al no contener `BF16`, `F16` ni `IQ*`, el modelo evita rutas de dequantización problemáticas en hosts `AVX1` sin `AVX2`/`FMA`/`BMI2`, permitiendo ejecutar `llama.cpp` en máquinas que de otro modo quedarían fuera.
- Generación de código con tool calling en pipelines internos: la calibración `imatrix` sobre JSON y `tool_call` reduce la degradación de cuantización en esquemas y salidas estructuradas, lo que resulta útil para agentes que emiten llamadas a herramientas en entornos con GPU antigua.
- Prototipado de agentes multi-paso en investigación con hardware donado: el modelo base de 27.85B parámetros ofrece capacidad de razonamiento suficiente para experimentos de planificación y self-repair sin requerir infraestructura moderna.
- Servicio de chat conversacional de baja concurrencia: el tag `conversational` y el pipeline `text-generation` permiten montar un endpoint compatible con la API de OpenAI mediante `llama.cpp` server o `ik_llama.cpp`, orientado a uso interno con pocos usuarios simultáneos.
- Evaluación comparativa de cuantizaciones en hardware `sm_61`: el repositorio publica varias cuantizaciones (`Q4_K`, `Q6_K`, `Q8_0`) con `SHA256SUMS` y auditoría, lo que facilita estudios de trade-off calidad/memoria en GPUs sin Tensor Cores.
- Reproducción de experimentos con requisitos de trazabilidad: la combinación de auditoría PASS, `SHA256SUMS` y ausencia de fine-tuning permite justificar que los resultados obtenidos con este GGUF son atribuibles al modelo base y no a modificaciones de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad, ni comparaciones cuantitativas frente a otras cuantizaciones del mismo modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: `Q4_K` aproximadamente 18 GiB; `Q6_K` aproximadamente 24 GiB; `Q8_0` aproximadamente 32 GiB, según las cifras de la model card para un presupuesto de KV de 131K.
- GPU recomendadas: Quadro P6000 24 GB (single-GPU para `Q4_K`), doble Quadro P6000 48 GB (para `Q6_K` y `Q8_0`), Tesla P40, GTX 1080 Ti, GTX 1070/1080, Quadro P5000, Quadro P2000/P2200, GTX 1050 Ti y GT 1030 para cuantizaciones menores o con offload.
- Cabe en GPU consumer: sí, en GTX 1080 Ti (11 GB) solo con offload a RAM del host; en GTX 1050 Ti (4 GB) requiere el motor `PolyStrata` con `PeerExpertCache`.
- Opciones de despliegue: `llama.cpp` personalizado para `sm_61`, `ik_llama.cpp` personalizado, `Pascal-GP102-sFNX-Port`, `PolyStrata` (`strata-poly`) para escenarios out-of-VRAM, y `Q4R sFNX Race` o `Qwen3.8-27B sFNX` para configuraciones multi-GPU con TP=2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Enfoque |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Pascal-sm61-GGUF | 27.85B | No disponible | `Q4_K`, `Q6_K`, `Q8_0` | Apache 2.0 | Optimizado para Pascal `sm_61` y CPU `AVX1` |
| `meta-models/Muse-Glimmer-30B` (base) | 27.85B | No disponible | Checkpoints nativos (incluye `MXFP4` en algunas variantes) | Apache 2.0 | Modelo original sin cuantización para Pascal |
| GGUFs comunitarios estándar de modelos 30B | ~30B | Variable | `Q4_K_M`, `Q5_K_M`, `IQ4_XS`, etc. | Variable | Orientados a Ampere/Hopper y CPU `AVX2`/`AVX-512` |

La diferencia clave frente a los GGUFs comunitarios convencionales no está en parámetros ni contexto, sino en la selección deliberada de cuantizaciones lineales de ancho par y la ausencia de formatos problemáticos en `sm_61`, junto con una calibración `imatrix` específica para código y tool calling. No se dispone de datos de rendimiento comparativos publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo base no aporta métricas de fiabilidad y la cuantización `Q4_K` puede incrementar la degradación en tareas sensibles a precisión numérica.
- Limitaciones de contexto e idioma: la longitud de contexto oficial no está confirmada (solo se menciona un presupuesto de KV de 131K en recetas de despliegue) y los idiomas soportados no están listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-30B` de forma independiente.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad; la auditoría `pascal_gguf_audit.py` y los `SHA256SUMS` son controles del propio autor y no una certificación independiente; el despliegue en GPUs consumer de gama baja requiere motores no estándar (`PolyStrata`, `Pascal-GP102-sFNX-Port`) cuyo soporte y mantenimiento no están garantizados.
- La model card menciona entrenamiento LoRA, QAT-LoRA, GRPO y `DFlash2` para otros modelos del pipeline, pero no para este GGUF, que se declara conversión sin cambios de pesos; no debe asumirse que herede esas mejoras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Muse-Glimmer-30B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Factoría de cuantización Pascal `sm_61`: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor `Pascal-GP102-sFNX-Port`: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Motor `PolyStrata`: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Motor `Q4R sFNX Race`: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Motor `Qwen3.8-27B sFNX`: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
