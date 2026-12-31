# Mr123x67/Qwen2.5-Coder-3B-Instruct-heretic

## Resumen
Qwen2.5-Coder-3B-Instruct-heretic es una variante "abliterated" (decensored) de Qwen/Qwen2.5-Coder-3B-Instruct, publicada por el usuario Mr123x67 (el README atribuye la creación a "RACER IS OP / saidutta69"). Mediante ablación direccional con Heretic v1.2.0 se suprimen las direcciones de rechazo modificando pesos concretos (proyecciones de salida de atención y down-projections del MLP) en lugar de reentrenar.

El modelo base es un transformer de 3,085,938,688 parámetros (3,1B) orientado a generación de código y conversación, con una ventana de contexto de 32.768 tokens en la familia Qwen2.5-Coder. Es relevante para desarrolladores que buscan un asistente de código local sin rechazos y ejecutable en GPU de consumo o CPU mediante GGUF. El repositorio incluye 15 cuantizaciones GGUF (de Q2_K a F16) además de los pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, dense) |
| Parametros totales | 3.085.938.688 (3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (capacidad del modelo base Qwen2.5-Coder-3B; no se indica en la ficha del derivado) |
| Tipos de cuantizacion | GGUF: Q2_K, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, F16; safetensors en precisión nativa |
| Idiomas soportados | en (según metadatos); el modelo base Qwen2.5-Coder soporta múltiples idiomas, no detallados aquí |
| Licencia | qwen-research (etiqueta "other" con enlace a la licencia del base) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El derivado conserva la arquitectura del modelo base Qwen2.5-Coder-3B-Instruct: un transformer denso de 3,1B parámetros entrenado por Alibaba Qwen, cuya arquitectura y datos de entrenamiento no se describen en la información de esta ficha. El proceso de derivación es una ablación direccional (abliteration) con Heretic v1.2.0 aplicada sobre los pesos: no hay fine-tuning adicional, por lo que los pesos son los mismos que los del base con la dirección de rechazo eliminada.

Los hiperparámetros de ablación publicados son direction_index 24,63; attn.o_proj con max_weight 1,09 (posición 21,15), min_weight 0,82 (distancia 6,59); y mlp.down_proj con max_weight 1,43 (posición 23,59), min_weight 1,25 (distancia 10,69). La sección de rendimiento de la model card reporta una divergencia KL de 0,0163 y 3/100 rechazos frente a los 100/100 del modelo original, pero la propia FAQ del autor advierte que esa ejecución es anterior al directorio `reproduce/` y pide no citar un score para este checkpoint. No se detallan datos de RLHF/DPO, número de tokens de entrenamiento ni composición del dataset.

## Capacidades
- Generación de texto y diálogo en inglés con plantilla de chat (`apply_chat_template`).
- Generación y completado de código (SFT de Qwen2.5-Coder), con capacidad de razonamiento y matemáticas heredada del base.
- Instrucciones de chat (variante Instruct del base).
- Cumplimiento directo sin guardrails de rechazo en las peticiones que el base rechazaría.
- Ejecución en local en GPU de consumo y en CPU mediante GGUF.
- Tool calling / function calling y capacidades de agente: no se documentan específicamente en la ficha; se limitan a lo que herede Qwen2.5-Coder-3B-Instruct.
- Multilingüe: no disponible (solo se declara inglés en los metadatos).
- Visión/audio: no disponible.

## Casos de uso
- Asistente de código local en portátil: cargar un Q4_K_M de ~1,8 GB en llama.cpp u Ollama permite autocompletado y explicación de código sin conexión, cabe en una GPU de 6-8 GB o en RAM de sistema.
- Agente de código autónomo sin filtros de rechazo: para flujos que requieren que el modelo responda a peticiones técnicas que el modelo base suele rechazar, con la salvedad de que no hay filtrado de seguridad encima.
- Generación de scripts de automatización y administración de sistemas: permite completar snippets de shell/Python recurrentes en pipelines internos con cuantizaciones Q8_0 en tarjetas de 24 GB.
- Depuración y revisión de código en herramientas IDE: integrable vía API compatible con endpoints (etiqueta `endpoints_compatible`) o servidor llama.cpp para revisión de diffs y explicación de errores.
- Despliegue en entornos aislados (air-gapped): el peso de 1,7-2,0 GB en Q4 permite servirlo en un contenedor sin red y con CPU-only, útil en laboratorios o cadenas de montaje.
- Investigación sobre robustez de guardrails: como artefacto experimental para estudiar qué supone eliminar la dirección de rechazo en un modelo de código de 3B.
- Roleplay o conversación sin censura: el tag `roleplay` indica orientación a ese uso, con la advertencia de seguridad correspondiente.

## Benchmarks y rendimiento
De la información disponible solo hay métricas internas de la ablación frente al modelo original:

| Metrica | Este modelo | Qwen2.5-Coder-3B-Instruct |
|---|---|---|
| Divergencia KL | 0,0163 | 0 (por definición) |
| Rechazos | 3/100 | 100/100 |

La FAQ del autor advierte que esa ejecución antecede al directorio `reproduce/` y recomienda no citar estos números como reproducción. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada (pesos): ~5,75 GB en F16; ~3,06 GB en Q8_0; ~2,36 GB en Q6_K; ~1,80 GB en Q4_K_M; ~1,63 GB en IQ4_XS; ~1,19 GB en Q2_K. Sumar ~1 GB para contexto según la model card.
- Equivalencias GPU listadas por el autor: RTX 3090/4090/5090 (24 GB) con Q8_0 (~3,3 GB); RTX 4080/5080/4060 Ti 16G con Q6_K (~2,6 GB); RTX 3060/4070/5070 (12 GB) con Q5_K_M (~2,3 GB); RTX 4060/3070 (8 GB) con Q4_K_M (~2,0 GB); GTX 1660 Super/2060/3050 laptop (6 GB) con IQ4_XS (~1,9 GB); CPU-only o Apple Silicon con Q4_K_M en RAM de sistema.
- Cabe en GPU de consumo desde 6 GB (con cuantización agresiva); en CPU funciona con el modelo en RAM.
- Opciones de despliegue: transformers, llama.cpp (`llama serve`), Ollama, LM Studio, Jan, vLLM, SGLang; tags `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-Instruct-heretic | 3,1B | 32.768 (base) | KL 0,0163 / 3 rechazos de 100 (no reproducido) | qwen-research | HF, 0 descargas, 0 likes |
| Qwen2.5-Coder-3B-Instruct (base) | 3,1B | 32.768 | Guardrails activos (100/100 rechazos según la tabla del derivado) | qwen-research | Hugging Face, oficial Qwen |
| Qwen2.5-Coder-3B (base pre-instruct) | 3,1B | 32.768 | no disponible en esta ficha | qwen-research | Hugging Face, oficial Qwen |

No se dispone de modelos comparables adicionales evaluados en la información proporcionada.

## Limitaciones y advertencias
- La supresión de rechazos es intencionada y no existe filtrado de seguridad añadido: el modelo cumplirá peticiones que el base rechazaría, incluidas algunas que no debería.
- La métrica de refusals/KL no es reproducible según la propia FAQ; no debe usarse como garantía de calidad del derivado.
- La ablación puede degradar ligeramente la fidelidad al base (KL 0,0163 reportado), con riesgo de alucinación y de respuestas incorrectas en tareas de código.
- Licencia qwen-research: condiciones específicas de la licencia de Qwen2.5-Coder; hay que revisar el enlace antes de un uso comercial.
- Solo se declara soporte de inglés en los metadatos; el rendimiento en otros idiomas no está verificado.
- Repositorio con 0 descargas y 0 likes y publicado el 31-12-2026: no hay validación comunitaria ni garantía de reproducibilidad; el tamaño del repo es de 39,4 GB por las 15 cuantizaciones.
- Los enlaces del quickstart apuntan a `saidutta69/...` mientras el ID del repositorio es `Mr123x67/...`: verificar rutas antes de ejecutar.

## Enlaces
- Ficha en Hugging Face: https://huggingface.co/Mr123x67/Qwen2.5-Coder-3B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Modelo base (sin instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Heretic: https://github.com/p-e-w/heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de la model card: https://photu.kashyalabanavli.site/racer-is-op.png
