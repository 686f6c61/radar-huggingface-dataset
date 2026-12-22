# kingjones777/Qwen3.6-35B-A3B-SuperRoc-GGUF

## Resumen

Qwen3.6-35B-A3B-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario kingjones777. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.505.251.456 parámetros totales y 3B parámetros activos (según la nomenclatura A3B del nombre), orientado a conversación, razonamiento y generación de código. La cuantización está optimizada para ejecutarse en chips AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el motor de inferencia Super Roc, un fork de llama.cpp/ggml con soporte para formatos ROCm-FP4.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 35B puede ejecutarse en hardware consumer de AMD con velocidades de generación de hasta 195 tok/s (con contexto de 8k) y procesamiento de prompt de hasta 1845 tok/s, gracias a la combinación de cuantización FP4, decodificación especulativa con el bloque MTP nativo del modelo y el motor Super Roc. El repositorio incluye también un proyector multimodal (mmproj) en BF16, lo que confirma capacidades de visión.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El modelo se distribuye exclusivamente en formato GGUF y está pensado para despliegue local en equipos con 128 GB de memoria unificada (como el Ryzen AI Max+ 395).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con bloque MTP para decodificación especulativa |
| Parametros totales | 35.505.251.456 (35.5B) |
| Parametros activos | 3B (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | ROCm-FP4 (Q4_0_ROCMFP4_STRIX_LEAN-MTPq8); proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 19.64 GB + mmproj de 0.90 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de tipo Mixture of Experts con 35.5B parámetros totales y 3B parámetros activos por token. La cuantización SuperRoc conserva el bloque MTP (Multi-Token Prediction) del modelo original para habilitar decodificación especulativa, lo que permite generar varios tokens por paso de verificación y aumentar el throughput de generación. El formato ROCm-FP4 es una cuantización de 4 bits optimizada para las unidades de matriz de las GPU AMD RDNA 3.5 (gfx1151), desarrollada por el equipo ROCmFPX y adaptada por Super Roc.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, ya que la model card de esta cuantización no incluye esos detalles y solo remite al modelo base. La innovación técnica destacable de esta ficha es la integración del bloque MTP en el GGUF cuantizado, junto con el motor Super Roc que implementa decodificación especulativa (`--speculative mtp -d 2 --min-draft-tokens 1`), prompt lookup y caché de prompt (6961 de 6986 tokens cacheados en el segundo turno).

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Generación de código (medido a 127.5 tok/s en dos prompts de código).
- Capacidades de visión: el repositorio incluye un proyector multimodal `mmproj-Qwen3.6-35B-A3B-BF16.gguf` y la model card reporta "Vision: pass".
- Modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Soporte de tool calling / function calling: la model card reporta 7/8 llamadas requeridas y 6/8 automáticas en las pruebas realizadas.
- Decodificación especulativa mediante el bloque MTP nativo del modelo.
- Caché de prompt para conversaciones multi-turno (6961/6986 tokens reutilizados en el turno 2).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens y caché de prompt, lo que reduce la latencia en turnos sucesivos (6961 de 6986 tokens cacheados en el turno 2). Es adecuado porque el motor Super Roc está optimizado para gfx1151 y alcanza 90-195 tok/s de generación.
- Generación de código en un IDE local: con 127.5 tok/s de generación de código y soporte de tool calling, puede integrarse en asistentes de programación que necesiten ejecutar funciones o consultar herramientas. La ventana de 131k tokens permite incluir archivos de código extensos en el prompt.
- Análisis de documentos con visión: el proyector multimodal BF16 permite procesar imágenes junto con texto (la model card reporta "Vision: pass"), útil para extraer información de capturas, diagramas o documentos escaneados en un flujo local.
- Automatización de agentes con tool calling: la tasa de 7/8 llamadas requeridas y 6/8 automáticas indica que el modelo puede encadenar llamadas a herramientas en flujos de agente, aunque no es perfecto y requiere validación en producción.
- Razonamiento con modo thinking activable: para tareas que requieren pasos intermedios explícitos (matemáticas, análisis lógico), se puede activar el modo thinking por petición mediante `chat_template_kwargs.enable_thinking`, manteniéndolo desactivado para respuestas rápidas.
- Despliegue en Lemonade: la model card documenta la integración con Lemonade (`lemonade pull Qwen3.6-35B-A3B`), lo que facilita su uso en entornos de escritorio con configuración mínima.
- Procesamiento de prompts largos en lote: con 1734.7 tok/s en p1k y 1845.2 tok/s en p8k, es adecuado para tareas de resumen o extracción sobre documentos largos en una sola pasada.

## Benchmarks y rendimiento

La model card proporciona métricas de rendimiento medidas en Ryzen AI Max+ 395 (128 GB, Super Roc 0.20.0, una petición a la vez, 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 19 |
| Prompt tok/s (p1k) | 1734.7 |
| Prompt tok/s (p8k) | 1845.2 |
| Generacion tok/s (p1k) | 90.4 |
| Generacion tok/s (p8k) | 195.08 |
| Generacion de codigo tok/s | 127.5 (media de 2 prompts) |
| Tool calls (requeridas / automaticas) | 7/8 / 6/8 |
| Cache de prompt turno 2 (cacheado / prompt) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | mtp |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el archivo principal GGUF ocupa 19.64 GB y el proyector multimodal 0.90 GB, por lo que se necesita al menos ~21 GB de memoria para cargar ambos. La model card indica que el modelo está probado en Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo principal y el único con velocidades publicadas. La model card menciona una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Si cabe en GPU consumer: sí, en GPUs AMD con al menos ~21 GB de memoria (o con offload parcial a memoria del sistema, a menor velocidad, según la model card).
- Opciones de despliegue: Super Roc (motor principal, fork de llama.cpp/ggml), Lemonade (integrado mediante `lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: carga en 19 s; generación de 90.4 tok/s (p1k) a 195.08 tok/s (p8k); procesamiento de prompt de 1734.7 tok/s (p1k) a 1845.2 tok/s (p8k); código a 127.5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-SuperRoc-GGUF | 35.5B totales / 3B activos | 131.072 tokens | 90.4-195.08 tok/s gen (Strix Halo) | Apache 2.0 | GGUF, Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35.5B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos MoE de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base Qwen/Qwen3.6-35B-A3B, del que esta ficha es una cuantización. No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta cuantización; al ser una cuantización FP4, puede introducir degradación adicional respecto al modelo base en tareas sensibles a precisión numérica.
- Limitaciones de contexto o idioma: el contexto máximo configurado es de 131.072 tokens; los idiomas soportados no están documentados en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveats para producción: las velocidades publicadas corresponden a una sola petición simultánea en Ryzen AI Max+ 395 con Super Roc 0.20.0; no hay datos de concurrencia, ni de latencia bajo carga, ni de rendimiento en otras GPU AMD (solo hay build de vista previa). La tasa de tool calling (6/8 automáticas) indica que no es fiable al 100% en flujos de agente sin validación. El modelo depende de un motor específico (Super Roc) para las velocidades anunciadas; en otros motores GGUF el rendimiento puede diferir. La cuantización ROCm-FP4 es específica de AMD y no es portable a NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-35B-A3B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
