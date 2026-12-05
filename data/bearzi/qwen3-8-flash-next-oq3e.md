# bearzi/Qwen3.8-Flash-Next-oQ3e

## Resumen

Qwen3.8-Flash-Next-oQ3e es una cuantización del modelo Qwen/Qwen3.8-Flash-Next publicada por el usuario bearzi bajo el paraguas del proyecto oMLX (fork de MLX orientado a cuantización avanzada). No es un modelo entrenado desde cero, sino una conversión del checkpoint original de Qwen a un formato MLX afín de 3 bits para los expertos enrutados y 8 bits para el resto de matrices, con una tabla PLE (probablemente positional/language embedding) en FP8 tomada de la tabla oficial de Qwen. El resultado pesa 119 GB y está pensado para ejecutarse en Apple Silicon de gama alta.

El modelo base declarado tiene 183.599.998.739 parámetros totales según los safetensors, lo que lo sitúa en la categoría de modelos de gran escala con arquitectura presumiblemente MoE (la model card menciona "expertos enrutados" y "MTP", multi-token prediction). La cuantización oQ3e busca reducir el peso a un tamaño manejable en estaciones de trabajo Mac con 128-512 GB de memoria unificada, manteniendo una divergencia KL controlada frente al BF16 original.

La relevancia actual radica en que permite ejecutar un modelo de ~183B parámetros en hardware consumer de Apple (Mac Studio M3 Ultra de 512 GB y M5 Max de 128 GB) con velocidades de decodificación de 77-113 tok/s en un stream, gracias a técnicas de decodificación especulativa (MTP) y verificación batcheada. Es una release de infraestructura (release 4) más que de pesos: el checkpoint no cambia desde la release 2/3, pero el runtime oMLX introduce mejoras de rendimiento notables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y multi-token prediction (MTP); runtime MLX (oMLX) |
| Parametros totales | 183.599.998.739 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (expertos enrutados) + 8 bits (resto de matrices) en MLX affine; tabla PLE en FP8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0; license: other) |
| Formato de pesos | safetensors (MLX), cuantización afín MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura transformer con mezcla de expertos (MoE), dado que la model card distingue explícitamente entre "expertos enrutados" cuantizados a 3 bits y el resto de matrices a 8 bits. Incorpora además multi-token prediction (MTP), un mecanismo de decodificación especulativa que permite proponer varios tokens por ciclo de verificación y aceptarlos de forma adaptativa. El runtime oMLX implementa verificación batcheada multi-fila (VFAST), recurrencia parcial de GDN (probablemente gated delta net o similar) y atención causal corta de 3 filas para ventanas de hasta 256 claves.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card de esta ficha se centra exclusivamente en el proceso de cuantización: calibración propia, tabla PLE en FP8 procedente de Qwen, y refinamiento de redondeo oQe. La innovación técnica destacable es la verificación sin plugin (stock MLX affine) que carga y ejecuta en el fork oMLX con la etiqueta `oqel-poc-r4`, además de la fusión de transformada de Hadamard (`oQh`) y la eliminación de sincronizaciones GPU en `left_padding`.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un LLM de propósito general; la cuantización preserva las capacidades del checkpoint original, con una divergencia KL medida de 0.04383 (código) y 0.07933 (prosa) frente a BF16.
- Generación de código: la model card evalúa explícitamente sobre documentos de código de 16.384 tokens, lo que sugiere buen rendimiento en tareas de programación.
- Multi-token prediction (MTP): decodificación especulativa con aceptación media de 1.572-1.637 borradores por ciclo de verificación, lo que acelera la inferencia.
- Verificación batcheada: soporta decodificación multi-stream (1, 2 y 4 streams concurrentes) con verificación por lotes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base Qwen suele incluir estas capacidades.
- Capacidades especiales: modo de decodificación adaptativa MTP, offload de la tabla PLE a SSD para sistemas con memoria limitada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo está diseñado para ejecutarse en Mac Studio M3 Ultra (512 GB) o M5 Max (128 GB con PLE en SSD), permitiendo disponer de un LLM de ~183B parámetros en una estación de trabajo sin GPU dedicada.
- Servicio de completaciones multi-stream: con 4 streams concurrentes y MTP adaptativo alcanza 42,15 tok/s en M3 Ultra, adecuado para servir a varios usuarios simultáneos en un entorno de desarrollo o investigación.
- Generación de código asistida: la baja divergencia KL en código (0.04383) y las velocidades de prefill de 1.299-1.423 tok/s a 2k-8k tokens lo hacen apto para autocompletado y generación en editores o pipelines de CI/CD.
- Prototipado de agentes con contexto largo: el prefill rápido a 8k tokens (1.423 tok/s) permite procesar prompts extensos con documentación o historial de conversación en tiempos razonables.
- Evaluación de técnicas de cuantización: sirve como baseline stock para comparar contra la variante oQ3eL (con plugin), midiendo impacto de redondeo y verificación en calidad (KL) y velocidad.
- Investigación en decodificación especulativa: la implementación MTP con métricas de aceptación por ciclo permite estudiar el trade-off entre velocidad y precisión en distintos niveles de cuantización.
- Despliegue con offload de memoria: en sistemas de 128 GB, la opción `qwen4_ple_ssd_offload` permite mantener la tabla PLE en SSD y liberar memoria unificada para el resto del modelo.

## Benchmarks y rendimiento

Los datos disponibles son métricas de cuantización y velocidad, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación.

| Metrica | oQ3e (este) | oQ3eL |
|---|---|---|
| KL a BF16, codigo / prosa (M5 Max) | 0.04383 / 0.07933 | 0.03689 / 0.06506 |
| Verify vs decode KL (N1/N2) | 0.00136 / 0.00228 | dentro del suelo cross-chip |
| Borradores MTP aceptados por ciclo (32 prompts), M3 Ultra | 1.572 [1.425, 1.730] | 1.600 [1.447, 1.757] |
| Borradores MTP aceptados por ciclo, M5 Max | 1.637 | no medido |
| Decode tok/s, 1/2/4 streams, MTP off, M3 Ultra | 77.85 / 62.72 / 45.90 | 77.58 / 62.71 / 45.71 |
| Decode tok/s, 1/2/4 streams, MTP adaptativo, M3 Ultra | 113.59 / 72.94 / 42.15 | 112.74 / 74.56 / 43.50 |
| Prefill tok/s 2k / 8k, M3 Ultra | 1.299 / 1.423 | 1.286 / 1.409 |
| Time to first token, frio / caliente, M3 Ultra | 1.80 / 1.58 s | 1.81 / 1.60 s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 119 GB; se requiere un sistema con al menos 128 GB de memoria unificada para cargar el modelo completo. En Mac de 128 GB se recomienda mantener la tabla PLE en SSD mediante `"qwen4_ple_ssd_offload": true`.
- GPU recomendadas: Apple Silicon de gama alta. Medido en Mac Studio M3 Ultra (512 GB) y Mac Studio M5 Max (128 GB). No hay datos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de 128 GB o más. No cabe en RTX 4090 (24 GB) ni en configuraciones convencionales.
- Opciones de despliegue: oMLX (fork `oqel-poc-r4` de yohann-bearzi/omlx), servidor `omlx serve --model-dir`. No compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de la publicación, dado el formato MLX affine y las extensiones del runtime.
- Latencia y throughput: en M3 Ultra, TTFT de 1,80 s en frío y 1,58 s en caliente; decodificación de 77,85 tok/s (1 stream, MTP off) y 113,59 tok/s (1 stream, MTP adaptativo); prefill de 1.299 tok/s a 2k y 1.423 tok/s a 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ3e (este) | 183.6B | no disponible | qwen-community-1.0 | MLX safetensors (3/8 bits) | Baseline stock, sin plugin |
| Qwen3.8-Flash-Next-oQ3eL | 183.6B | no disponible | qwen-community-1.0 | MLX safetensors (3/8 bits + plugin) | Mejor KL (0.03689/0.06506), requiere plugin |
| Qwen/Qwen3.8-Flash-Next (BF16) | 183.6B | no disponible | qwen-community-1.0 | safetensors BF16 | Referencia de calidad; mayor peso y memoria |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el enlace oficial de licencia antes de desplegar en producción.
- El modelo está cuantizado a 3 bits en los expertos enrutados, lo que introduce una divergencia KL medible (0.04383 en código, 0.07933 en prosa) frente a BF16; puede degradar tareas sensibles a precisión numérica.
- El MTP adaptativo es más lento que desactivado con 4 streams concurrentes (42,15 vs 45,90 tok/s en M3 Ultra); la configuración óptima depende de la concurrencia.
- Requiere un runtime específico (oMLX fork `oqel-poc-r4`) y no es compatible con stacks estándar de inferencia; esto limita su portabilidad y soporte.
- En sistemas de 128 GB es obligatorio el offload de la tabla PLE a SSD, lo que puede afectar a la latencia y al desgaste del almacenamiento.
- No se dispone de información sobre sesgos, alucinación, idiomas soportados ni limitaciones de contexto del modelo base; deben evaluarse empíricamente antes de uso en producción.
- El checkpoint no ha cambiado desde la release 2/3; las mejoras de la release 4 son exclusivamente de runtime, por lo que no debe esperarse una mejora de calidad intrínseca del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ3e
- Variante oQ3eL: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ3eL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio oMLX: https://github.com/yohann-bearzi/omlx (rama `oqel-poc-r4`)
