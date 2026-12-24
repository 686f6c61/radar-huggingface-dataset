# Inferact/GLM-5.4-NVFP4

## Resumen
GLM-5.4-NVFP4 es una versión cuantizada del modelo GLM-5.4 desarrollada por Inferact a partir del checkpoint oficial de zai-org. El modelo conserva la arquitectura Loop Transformer del original (con 78 capas y un bloque MoE de expertos enrutados) y aplica cuantización NVFP4 (FP4 E2M1) a los expertos enrutados de las 75 capas MoE del decodificador, mientras mantiene el resto de pesos en MXFP8 o BF16 sin cambios. El resultado es un checkpoint de 440 GB frente a los 780 GB de la versión MXFP8 oficial, con una reducción de aproximadamente el 43 % en tamaño.

La relevancia de esta versión radica en que permite servir el modelo en hardware Blackwell (SM100) mediante vLLM, con soporte para decodificación especulativa MTP, atención dispersa FLASHINFER_MLA_SPARSE y caché KV en NVFP4. El modelo está orientado a generación de texto y conversación en inglés y chino, con soporte de tool calling, razonamiento configurable mediante el parámetro `reasoning_effort` y etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con 78 capas y 75 capas MoE enrutadas (capas 3 a 77), más capa MTP (capa 78) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP8, BF16, FP32 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | other (misma licencia que zai-org/GLM-5.4) |
| Formato de pesos | safetensors, cuantizacion NVFP4/MXFP8 para vLLM |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Loop Transformer de GLM-5.4, con 78 capas de las cuales 75 (capas 3 a 77) contienen expertos enrutados MoE. En esta versión cuantizada, los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) usan NVFP4: pesos FP4 (E2M1) con una escala E4M3 por cada 16 valores y una escala global FP32 por experto, más una escala de activación global estática por experto. El resto de componentes —proyecciones de atención, indexador DSA, expertos compartidos, MLP densos de capas 0 a 2, capa MTP, router, embeddings, `lm_head` y codificador de visión— permanecen en MXFP8 o BF16 sin modificar respecto al checkpoint oficial. La cuantización se registra en `config.json` con `quant_method: mxfp8`, `moe_quant_algo: NVFP4` y `moe_nvfp4_layers`.

El proceso de cuantización empleó GPTQ secuencial partiendo de los expertos en BF16 de zai-org/GLM-5.4-BF16. Se ejecutaron dos modelos en paralelo: el checkpoint MXFP8 como profesor y un estudiante con expertos cuantizados capa por capa, calibrado sobre las activaciones del propio estudiante. El conjunto de calibración consta de unas 100 secuencias (hasta 0,9 M tokens) de salidas del propio GLM-5.4, incluyendo trayectorias multi-turno de uso de herramientas y respuestas de un solo turno en inglés y chino.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento con nivel de esfuerzo configurable mediante `reasoning_effort` y opción `clear_thinking` (etiquetas think).
- Tool calling y function calling con parser dedicado (`glm47`) y auto-selección de herramientas en vLLM.
- Razonamiento agéntico multi-paso, con trayectorias de uso de herramientas empleadas incluso en la calibración.
- Decodificación especulativa mediante capa MTP (hasta 3 tokens especulativos).
- Atención dispersa con backend FLASHINFER_MLA_SPARSE y caché KV en NVFP4 (`nvfp4_ds_mla`).
- Visión: el checkpoint incluye codificador de visión en BF16 (capacidad heredada del modelo base).

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling y razonamiento configurable, integrándose vía API compatible con OpenAI mediante vLLM.
- Asistentes de programación agénticos: soporta trayectorias de uso de herramientas y decodificación especulativa MTP, adecuado para tareas de edición y generación de código paso a paso.
- Despliegue en producción con hardware Blackwell: la cuantización NVFP4 reduce el peso del checkpoint de 780 GB a 440 GB, permitiendo servir el modelo en 4 GPU GB300 con paralelismo tensorial de 4.
- Pipelines de agentes con múltiples pasos: el soporte de tool calling con parser `glm47` y auto-selección de herramientas facilita orquestación de agentes en entornos de CI/CD.
- Sistemas bilingües inglés-chino: el modelo está entrenado y calibrado con datos en ambos idiomas, siendo adecuado para aplicaciones translingües.
- Razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite equilibrar latencia y profundidad de razonamiento según la carga, útil para entornos con requisitos de latencia variables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 440 GB en disco; el reparto exacto de VRAM por GPU depende de la configuración de paralelismo y no está detallado en la información disponible.
- GPU recomendadas: Blackwell (SM100) obligatorio para NVFP4, como GPU GB300 (ejemplo oficial con 4 GPU en una bandeja GB300 y `--tensor-parallel-size 4`).
- No cabe en GPU consumer: NVFP4 requiere SM100 (Blackwell), por lo que no es viable en RTX 4090 ni en GPUs anteriores.
- Opciones de despliegue: vLLM (vía `vllm/vllm-openai:glm54`), con `--attention-backend FLASHINFER_MLA_SPARSE`, `--kv-cache-dtype nvfp4_ds_mla`, `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`, `--tool-call-parser glm47` y `--reasoning-parser glm47`. No se mencionan llama.cpp, Ollama ni TGI para NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato de expertos | Tamano del checkpoint | Hardware | Idiomas | Licencia |
|---|---|---|---|---|---|
| Inferact/GLM-5.4-NVFP4 | NVFP4 (expertos enrutados) | 440 GB | Blackwell (SM100) | en, zh | other |
| zai-org/GLM-5.4 (MXFP8) | MXFP8 | 780 GB | vLLM GLM-5.4 | en, zh | other |
| zai-org/GLM-5.4-BF16 | BF16 | no disponible | no disponible | en, zh | other |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible, pero se trata de un modelo LLM generativo, por lo que el riesgo está presente como en cualquier modelo de su clase.
- Limitaciones de idioma y contexto: solo se declaran inglés y chino; la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: licencia "other", igual a la de zai-org/GLM-5.4; es necesario revisar la licencia original para confirmar condiciones de uso comercial.
- Hardware: NVFP4 exige GPU Blackwell (SM100); no es desplegable en GPUs anteriores ni consumer.
- Producción: el checkpoint depende de kernels y backends concretos de vLLM (FLASHINFER_MLA_SPARSE, `flashinfer_gvr2`, caché KV NVFP4); su disponibilidad y madurez son requisitos previos para el despliegue.

## Enlaces
- Hugging Face (cuantización): https://huggingface.co/Inferact/GLM-5.4-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Checkpoint BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia: https://huggingface.co/zai-org/GLM-5.4/blob/main/LICENSE
- Receta de vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- Paper: https://arxiv.org/abs/2602.15763
