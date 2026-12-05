# MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct

## Resumen

Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct es un checkpoint derivado de Qwen/Qwen3-Coder-Next, desarrollado por MubitLabs mediante una técnica de edición de pesos sin entrenamiento por gradiente (zero-train weight editing). Se trata de un modelo MoE de 60.334 millones de parámetros totales que resulta de eliminar físicamente el 25% de los expertos enrutados en las 48 capas MoE del modelo base, pasando de 512 a 384 expertos por capa, sin tocar el experto compartido (`shared_expert.down_proj.weight`).

El objetivo del modelo es reducir el coste de despliegue del base (159,3 GB en BF16) hasta 120,7 GB en BF16 y 60,3 GB en FP8, permitiendo que quepa en una única GPU H100 de 80 GB en lugar de requerir una H200 de 141 GB. La selección de expertos se realiza con una variante multi-dominio de REAP (OpenMOSE), calibrada sobre tareas de edición de pesos: emisión de planes JSON, síntesis de auditores adversariales, cirugía de pesos en PyTorch y razonamiento técnico.

La relevancia actual del modelo radica en que consigue retener e incluso superar ligeramente la precisión del base en su dominio objetivo (66,2% Macro-4 frente a 65,0%) mientras reduce el tamaño un 24,3% y mejora el throughput de decodificación medido un 5,4%. Es un experimento de compresión de MoE orientado a producción, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_next), 48 capas MoE con expertos enrutados y experto compartido |
| Parametros totales | 60.334.455.552 (60,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 (verificado con vLLM `--quantization fp8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (40 shards, 55.959 tensores), 120,67 GB en BF16 |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen3-Coder-Next. La modificación consiste en la eliminación física de 128 de los 512 expertos enrutados por capa (25%) en las 48 capas MoE, usando selección REAP multi-dominio con hooks cero (OpenMOSE). No hay entrenamiento por gradiente: los pesos restantes se conservan tal cual, y el experto compartido no se modifica. El resultado son 384 expertos por capa (`num_experts = 384` en `config.json`) y un checkpoint de 55.959 tensores repartidos en 40 shards safetensors.

La calibración se realizó con prompts disjuntos de las suites de evaluación, cubriendo cuatro dominios: emisión estricta de planes JSON de edición, síntesis de auditores adversariales, cirugía de pesos en PyTorch y razonamiento técnico. La verificación de recarga confirma una diferencia máxima absoluta de logits de 0,00e+00 frente al modelo recortado en memoria sin hooks en tiempo de ejecución, lo que garantiza que el recorte es determinista y reproducible. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO, ya que el proceso no incluye entrenamiento.

## Capacidades

- Generación de texto y razonamiento técnico en el dominio de edición de pesos de modelos.
- Emisión de planes de edición en JSON estricto (100% de validez de esquema en Track 1).
- Síntesis de auditores adversariales con umbrales y detección de look-alikes (95% de validez de esquema en Track 2).
- Cirugía de pesos ejecutable en PyTorch y diagnóstico de bugs (100% de precisión en Track 3).
- Razonamiento STEM (MMLU-STEM) y generación de código (HumanEval) con retención parcial.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el dominio de edición implica planificación estructurada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Automatización de pipelines de compresión de modelos: el modelo puede generar planes JSON de edición de pesos y validar su esquema, integrándose en herramientas internas de poda o cuantización que necesiten un asistente especializado.
- Auditoría de modelos comprimidos: gracias a su capacidad de síntesis de auditores adversariales (Track 2), puede generar casos de prueba que detecten regresiones en checkpoints recortados antes de desplegarlos.
- Diagnóstico de bugs en código de cirugía de pesos: con 100% de precisión en Track 3, es adecuado para revisar scripts de manipulación de tensores en PyTorch y señalar errores de forma o dispositivo.
- Asistente de investigación en compresión MoE: puede razonar sobre estrategias de selección de expertos y comparar métricas de divergencia KL en dominios fuera de distribución.
- Generación de código en producción con restricciones de VRAM: al caber en una H100 de 80 GB en FP8, permite desplegar un asistente de código en una sola GPU con un coste proyectado de 1,50 USD por millón de tokens de salida en vLLM.
- Evaluación de retención STEM: útil como modelo de referencia para medir cuánto conocimiento científico y de código sobrevive a una poda del 25% en arquitecturas MoE.
- Despliegue en clústeres con GPUs de 80 GB: sustituye al base en entornos donde no hay H200 de 141 GB, manteniendo precisión en el dominio de edición.

## Benchmarks y rendimiento

Evaluación en BF16 sobre 1x NVIDIA B300 SXM6 AC, con `trust_remote_code=False` y `use_kernels=False`. Suites disjuntas de calibración (n=20 por track).

| Modelo | Expertos/capa | BF16 / FP8 (GB) | T1 JSON | T2 Auditor | T3 Code | T4 STEM+HE | Macro-4 | C4 KL (media / mediana) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Coder-Next (base) | 512 | 159,3 / 79,7 | 60,0% | 55,0% | 65,0% | 80,0% | 65,0% | 0,0000 / 0,0000 |
| Generic C4 REAP (25%) | 384 | 120,7 / 60,3 | 10,0% | 45,0% | 5,0% | 50,0% | 27,5% | 0,1103 / 0,0222 |
| Single-Domain Code REAP (25%) | 384 | 120,7 / 60,3 | 60,0% | 70,0% | 65,0% | 65,0% | 65,0% | 0,8656 / 0,4601 |
| Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct | 384 | 120,7 / 60,3 | 60,0% | 60,0% | 70,0% | 75,0% | 66,2% | 0,5294 / 0,1807 |

Detalles medidos adicionales:

- Media de Tracks 1 a 3: 63,3% (+3,3 pp sobre el base, 60,0%).
- Track 4: MMLU-STEM 90,0% (9/10, retención exacta del base) y HumanEval 60,0% (6/10).
- Throughput en decodificación eager a 384 expertos (`batch_size=8`, `use_kernels=False`): 96,9 tok/s (+5,4% frente al base, 91,9 tok/s).
- Coste proyectado en vLLM FP8 sobre 1x H100 SXM de 80 GB: 1,50 USD por millón de tokens de salida (4,39 USD/hora, multiplicador de batching continuo 12x, ciclo de trabajo 70%); la tasa eager medida es de 12,59 USD/M.
- Reducción de tamaño: 38,7 GB menos en BF16 (159,35 GB a 120,67 GB).

## Requisitos de hardware

- VRAM estimada: 120,7 GB en BF16; 60,3 GB en FP8.
- GPU recomendadas: 1x H100 SXM de 80 GB en FP8; 1x H200 de 141 GB en BF16; el base requiere H200 incluso en FP8.
- Cabe en consumer GPU: no disponible; el checkpoint FP8 de 60,3 GB excede la VRAM de GPUs de consumo actuales (RTX 4090 con 24 GB).
- Opciones de despliegue: `transformers` (con `trust_remote_code=False`), vLLM con `--quantization fp8`. Otros motores (llama.cpp, Ollama, TGI) no están confirmados en la información disponible.
- Latencia y throughput: 96,9 tok/s en decodificación eager con `batch_size=8` y `use_kernels=False` en B300; proyección vLLM FP8 de 1,50 USD/M de tokens de salida en H100 de 80 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Expertos/capa | Contexto | Macro-4 | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Qwen/Qwen3-Coder-Next | 79,7B (según repo) | 512 | no disponible | 65,0% | Apache 2.0 | Hugging Face |
| Mubit-...-REAP-50pct | no disponible | 256 | no disponible | no disponible | Apache 2.0 | Hugging Face (82,0 GB BF16 / 41,0 GB FP8) |
| Generic C4 REAP (25%) | 60,3B | 384 | no disponible | 27,5% | no disponible | referencia de benchmark |
| Single-Domain Code REAP (25%) | 60,3B | 384 | no disponible | 65,0% | no disponible | referencia de benchmark |
| Mubit-...-REAP-25pct | 60,3B | 384 | no disponible | 66,2% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El recorte está optimizado para el dominio de edición de pesos; en prosa web C4 la divergencia KL media es 0,5294 (mediana 0,1807) frente al base, lo que indica degradación fuera de dominio.
- HumanEval cae de 70,0% (7/10) en el base a 60,0% (6/10) en la partición de evaluación de n=10.
- Las suites de evaluación son pequeñas (n=20 por track, n=10 en HumanEval y MMLU-STEM), por lo que la significación estadística es limitada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el comportamiento del base Qwen3-Coder-Next.
- Sesgos conocidos: no disponibles; hereda las consideraciones de la model card del base.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero se heredan las consideraciones del modelo base.
- Para despliegues en GPU L40S de 48 GB, el autor remite a la variante REAP-50pct (256 expertos, 41,0 GB FP8), que prioriza huella de memoria sobre retención STEM.
- El modelo no ha sido entrenado; cualquier capacidad nueva respecto al base es consecuencia del recorte, no de aprendizaje.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Variante REAP-50pct: https://huggingface.co/MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct
