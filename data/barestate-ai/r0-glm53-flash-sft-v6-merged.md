# Barestate-ai/r0-glm53-flash-sft-v6-merged

## Resumen
r0-glm53-flash-sft-v6-merged es un modelo multimodal de tipo imagen-texto-a-texto publicado por Barestate-ai el 31 de diciembre de 2026. No es un entrenamiento desde cero: se trata de una fusión completa en BF16 del modelo base zai-org/GLM-5.3-Flash-BF16 (arquitectura glm5_next, 45 capas, 288 expertos, aproximadamente 320 000 millones de parámetros totales y 18 000 millones activos en configuración MoE) con el adaptador LoRA r0-glm53-flash-sft-v6 integrado directamente en los pesos.

La operación resuelve un problema de despliegue: un adaptador LoRA requiere cargar el modelo base más los pesos del adaptador y aplicar la suma en tiempo de inferencia, mientras que la versión fusionada permite servir un único checkpoint con el comportamiento del ajuste supervisado ya incorporado. Es relevante para equipos que necesitan reproducir o desplegar el ajuste sin infraestructura PEFT adicional y con la licencia MIT del modelo base.

El repositorio ocupa 642,7 GB y contiene 120 shards safetensors, tokenizer, processor, plantilla de chat y la configuración de generación heredados del base. El autor advierte explícitamente de que no se ha ejecutado una carga completa del modelo ni una evaluación de benchmarks sobre esta copia fusionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida (glm5_next), 45 capas, 288 expertos enrutados, atención densa + atención lineal (MLA) |
| Parámetros totales | 321 323 031 390 (aproximadamente 320 B) |
| Parámetros activos | 18 B (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No documentados en la información disponible; el repo se distribuye en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), 120 shards; índice model.safetensors.index.json |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con 45 capas, de las cuales 42 son capas con adaptadores MoE (capas 3 a 44) y una capa MTP adicional (capa 45) no modificada. Combina atención densa, atención lineal (MLA), MLP de expertos compartidos y MLP denso. Los 288 expertos enrutados emplean tres proyecciones por experto: w1 (gate_proj), w2 (down_proj) y w3 (up_proj), mapeadas desde el formato shared_outer_v1 de Fireworks.

El adaptador se entrenó en Fireworks AI sobre el checkpoint glm-5p3-flash dentro del run run-50b0252edaf048b1ac99945c4f103510, 157 pasos, con pérdida final de entrenamiento de 0,1187 y pérdida final de evaluación de 0,0969. Los datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO) no están disponibles.

La fusión se realizó tensor a tensor en float32 y redondeo posterior a bfloat16 mediante la fórmula W' = W + (lora_alpha / r) * (B @ A), con lora_alpha = 32 y r = 16, esto es, escala 2,0. Los deltas de los expertos enrutados se calculan como (A @ B_e)^T o (A_e @ B)^T y se aplican a los 288 expertos de las 42 capas MoE. Se modificaron 36 784 tensores base en 118 de los 120 shards BF16; los shards 104 y 105 se copiaron sin cambios. El mapeo se validó contra el índice del base y las cabeceras safetensors con 0 claves ausentes y 0 discrepancias de forma o tipo, y se verificaron manualmente 18 tensores fusionados con 0 diferencias frente al redondeo esperado. El código de fusión está incluido como merge_adapter.py y procede del repositorio vivekpal1/r0-merge.

## Capacidades
- Generación de texto y modalidad imagen-texto-a-texto (pipeline declarado: image-text-to-text).
- Razonamiento conversacional de múltiples turnos, dado el ajuste supervisado con datos conversacionales.
- Capacidad de ruta de mezcla de expertos con 18 B de parámetros activos, con menor coste por token que un modelo denso de tamaño equivalente.
- Comportamiento de ajuste SFT heredado del adaptador r0-glm53-flash-sft-v6.
- Soporte de tool calling, function calling, agentes, matemáticas, código y multimodalidad más allá de imagen-texto: no se documenta de forma explícita en la información disponible.

## Casos de uso
- Despliegue de un asistente conversacional multimodal: un único checkpoint BF16 con comportamiento SFT permite servir texto e imágenes sin cargar adaptadores LoRA en producción ni mantener dos artefactos sincronizados.
- Evaluación comparativa de ajustes SFT sobre un mismo modelo base: al fusionar el adaptador en los pesos, se puede medir el efecto neto del SFT sin el sesgo de inferencia PEFT y comparar frente al base original.
- Investigación sobre mezclas de expertos a gran escala: el modelo conserva los 288 expertos enrutados y las 42 capas MoE del base, lo que permite analizar el impacto del ajuste en expertos individuales mediante inspección de los tensores fusionados.
- Pipelines de anonimización y preprocesado documental con imágenes: el pipeline image-text-to-text permite procesar documentos escaneados con instrucciones conversacionales dentro de un flujo batch.
- Generación de código con instrucciones en texto: el modelo destaca en razonamiento y código según la evaluación habitual de la familia GLM (verificado aquí solo por el ajuste SFT sobre datos conversacionales; benchmarks no disponibles).
- Replicación científica de la fusión: el repositorio incluye merge_adapter.py y la validación del mapeo, lo que permite reproducir la fusión de shard 106 byte a byte (con la salvedad del diff de 2 elementos BF16 por orden de suma CPU/BLAS).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado ninguna evaluación OMS Bench ni carga completa sobre esta copia fusionada.

| Benchmark | Resultado |
|---|---|
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |
| OMS Bench | No ejecutado |

## Requisitos de hardware
- VRAM estimada: 643 GB en BF16 (2 bytes por parámetro). En cuantización 8 bits, aproximadamente 320 GB; en 4 bits, aproximadamente 160 GB. Los tipos de cuantización concretos no están documentados.
- GPU recomendadas: se requiere un nodo multi-GPU de alta capacidad; con 8x H100 80 GB se cubre justo BF16 si el framework permite reparto de expertos, y 8x A100 80 GB no alcanza en BF16 salvo cuantización. En FP8/4 bits serían necesarios menos nodos, pero no hay guías publicadas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) ni en una estación de trabajo con 128 GB de RAM en BF16; solo sería viable con cuantización agresiva (4 bits) en un Mac Studio/Ultra con 192 GB unificados o similar, y no hay soporte documentado.
- Opciones de despliegue: librería transformers con Glm5NextForConditionalGeneration (config declara transformers_version 5.16.0). No hay documentación sobre vLLM, llama.cpp, Ollama, TGI ni SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barestate-ai/r0-glm53-flash-sft-v6-merged | 320 B | 18 B | No disponible | MIT | Hub, 0 descargas |
| zai-org/GLM-5.3-Flash-BF16 (base) | 320 B | 18 B | No disponible | MIT | Hub, público |
| zai-org/GLM-5.3-Flash (FP8) | 320 B | 18 B | No disponible | MIT | Hub, público |
| Barestate-ai/r0-glm53-flash-sft-v6 (LoRA) | Adaptador | — | No disponible | No disponible | Hub, público |

La ventaja frente al base BF16 es el ajuste SFT ya incorporado; frente al adaptador LoRA, la ausencia de carga adicional y la posibilidad de servir un solo artefacto; frente al FP8 oficial, el mayor tamaño (643 GB frente a una versión cuantizada) y que no es una release oficial cuantizada.

## Limitaciones y advertencias
- No se ha ejecutado una carga completa del modelo ni una evaluación de benchmarks sobre esta copia fusionada; el rendimiento real tras la fusión es desconocido.
- El adaptador se entrenó sobre el checkpoint de Fireworks glm-5p3-flash, no necesariamente idéntico al BF16 público zai-org/GLM-5.3-Flash-BF16; puede haber diferencias por incompatibilidades de pesos entre versiones.
- El adapter_config.json tiene base_model_name_or_path vacío, por lo que la procedencia exacta del base es una inferencia razonada y no un metadato explícito.
- El repositorio es público solo porque la cuota gratuita de almacenamiento privado es de 100 GB; no es una release oficial y tiene 0 descargas y 0 likes a la fecha.
- El modelo base es MIT, pero el adaptador no tiene licencia explícita declarada en la información disponible; el uso comercial podría requerir confirmar los términos del adaptador r0-glm53-flash-sft-v6.
- Requiere una versión de transformers con soporte de Glm5NextForConditionalGeneration (config declara 5.16.0); el despliegue con versiones anteriores fallará.
- El tamaño de 643 GB implica requisitos de almacenamiento e infraestructura muy elevados y no es apto para GPU de consumo.
- Los sesgos, riesgos de alucinación, idiomas soportados y longitud de contexto no están documentados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Barestate-ai/r0-glm53-flash-sft-v6-merged
- Adaptador LoRA: https://huggingface.co/Barestate-ai/r0-glm53-flash-sft-v6
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Hermano FP8 citado en la model card: https://huggingface.co/zai-org/GLM-5.3-Flash
- Script de fusión: https://github.com/vivekpal1/r0-merge
- Procedencia Fireworks: accounts/vivekpal-k759imvj2bq/models/r0-glm53-flash-sft-v6-20261230-0938 (checkpoint glm-5p3-flash, run run-50b0252edaf048b1ac99945c4f103510-step-157)
