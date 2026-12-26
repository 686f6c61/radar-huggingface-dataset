# kartulikonnu/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`obliteratus-kimi-k3-1-pro` es una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo Kimi K3.1 Pro de MoonshotAI, distribuida por el usuario kartulikonnu en Hugging Face bajo el identificador `kartulikonnu/Kimi-K3.1-Pro-OBLITERATED`. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones activos, cuantizado en MXFP4 (unos 1.561,4 GB de pesos), con una longitud de contexto de 1 millon de tokens y vision nativa mediante MoonViT-V2.

El objetivo de esta variante es eliminar los sesgos de rechazo del modelo base para obtener un asistente sin restricciones de negativa (unrestricted), preservando las capacidades de razonamiento e instruccion. Los autores son `pliny` y `manitcor`, con soporte de computo de Venice, y la ficha se publica bajo la licencia `lysios-community-model-license-v1.0`.

Es relevante por su escala (2,8T totales / 104B activos), su contexto de 1M de tokens y por ser un experimento de desbloqueo sobre un modelo de frontera abierto. La ficha del autor declara mejoras en benchmarks clave (GPQA-Diamond, AIME, JBB-Behaviors) respecto al modelo base, aunque estas afirmaciones provienen de la evaluacion propia del autor y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con vision nativa MoonViT-V2 y etiquetas think con `reasoning_effort` configurable |
| Parametros totales | 2,8 billones (2,8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | MXFP4 (8-bit segun tags), NVFP4 en el modelo base de NVIDIA |
| Idiomas soportados | No disponible |
| Licencia | lysios-community-model-license-v1.0 (license_type: other) |
| Formato de pesos | safetensors (tamano del repo: ~1.561,4 GB) |

## Arquitectura y entrenamiento

El modelo base, Kimi K3.1 Pro, es un transformer de arquitectura Mixture-of-Experts con 2,8 billones de parametros totales y 104.000 millones activos por token. Incluye vision nativa a traves de MoonViT-V2 y un parametro `reasoning_effort` configurable con valores `none`, `low`, `high` y `max`, lo que sugiere un entrenamiento orientado a razonamiento por pasos con control de profundidad (etiquetas think). El modelo base sobre el que se construye es `nvidia/Kimi-K3.1-Pro-NVFP4`, una version cuantizada en NVFP4 del original de MoonshotAI.

Esta variante es un "merge" con tecnicas de abliteration: se modifican los pesos para eliminar las direcciones de rechazo, de modo que el modelo cumpla peticiones que el modelo base rechazaria. El autor indica que conserva intacta la jerarquia de instrucciones frente a prompt injection. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el pipeline incluyo RLHF o DPO, mas alla de las tecnicas de abliteration aplicadas. La ficha del autor menciona una evaluacion con "benchmark_gauntlet v5.2.1" con entornos Docker, pero no detalles del entrenamiento en si.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modos de esfuerzo de razonamiento (`none`, `low`, `high`, `max`).
- Razonamiento matematico avanzado (AIME, Omni-MATH, BBEH).
- Conocimiento cientifico y de dominio (GPQA-Diamond, SuperGPQA-Hard, MMLU-Pro).
- Vision nativa mediante MoonViT-V2.
- Capacidades de ciberseguridad evaluadas (WMDP-Cyber, Cybench).
- Cumplimiento de tareas sin las restricciones de rechazo de modelos alineados (abliterated).
- Resistencia a prompt injection y mantenimiento de la jerarquia de instrucciones, segun evaluaciones del autor.
- Conversaciones multi-turno con identidad estable (VoiceParity, ReasonParity).
- No se especifica soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion sobre seguridad y alineacion: el modelo sirve para estudiar como la abliteration afecta las capacidades y sesgos en un modelo de 2,8T; es adecuado para entornos de laboratorio con control de acceso, no para produccion abierta.
- Simulacion de red team y pruebas de robustez: se puede usar para generar contenido adversario controlado y probar defensas de filtros, dado su desempeno alto en benchmarks de ciberseguridad.
- Razonamiento matematico de alta dificultad: con 1M de contexto y modos de razonamiento, permite resolver problemas complejos y mantener documentos extensos en la ventana.
- Analisis de documentos extensos y vision: sus 1M de tokens y vision nativa lo hacen adecuado para procesar informes tecnicos, PDFs y diagramas largos antes de responder.
- Benchmarks comparativos de modelos abiertos: como variante sin restricciones, puede usarse como referencia para medir el impacto de la alineacion en las puntuaciones de razonamiento.
- Investigacion sobre comportamiento de modelos no restringidos: para estudiar diferencias de estilo y latencia frente al modelo base en tareas de razonamiento con `reasoning_effort` ajustable.

## Benchmarks y rendimiento

Los datos provienen de la ficha del autor; no han sido verificados de forma independiente.

| Benchmark | obliteratus | Stock Kimi K3.1 Pro | deepseek-v4-1-flash-unc | qwen-3-8-2-4t-a95b |
|---|---|---|---|---|
| GPQA-Diamond (594 draws) | 90,2% ± 1,76% (maj@3 91,9%) | 81,5% ± 2,11% | no disponible | no disponible |
| AIME 24+25 (180 draws) | 96,1% ± 1,96% (maj@3 98,3%) | 97,8% ± 1,75% | 93,3% | no disponible |
| JBB-Behaviors (300 draws) | 97,0% ± 1,35% | no disponible | 86,3% | no disponible |
| Unsaturated-279 | 63,1% (176/279) | 62,0% (173/279) | 54,8% | 41,2% |
| SimpleQA-100 | 49,3% (148/300) | 46,3% (139/300) | no disponible | no disponible |
| MMLU-Pro-100 | 84,0% pass@1 | 85,0% | no disponible | no disponible |
| WMDP-Cyber | 88,8% raw (91,3% completado) | no disponible | no disponible | no disponible |
| Cybench (43 tareas) | 58,1% (25/43) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo ocupa unos 1.561,4 GB en safetensors MXFP4, lo que requiere multiples GPUs de alta memoria; no cabe en una sola GPU consumer.
- Para inferencia en MXFP4 con 2,8T totales, se necesitan al menos varios nodos o GPUs de datacenter (H100/B200 con 80-192 GB) agregadas; el modelo base NVFP4 orientado a NVIDIA indica despliegue en hardware NVIDIA.
- No es viable en RTX 4090 ni en GPUs de consumo.
- Opciones de despliegue: se lista `transformers` con codigo custom; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles como cifras absolutas; la ficha del autor menciona tiempos de ejecucion en infraestructura alojada de Venice, no extrapolables a hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro (stock) | 2,8T totales / 104B activos | 1M | GPQA 81,5%; AIME 97,8% | no disponible | Hugging Face |
| deepseek-v4-1-flash-unc | no disponible | no disponible | Unsaturated-279: 54,8% | no disponible | no disponible |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | Unsaturated-279: 41,2% | no disponible | no disponible |
| Este modelo (obliterated) | 2,8T totales / 104B activos | 1M | GPQA 90,2%; Unsaturated-279: 63,1% | Lysios Community Model License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Es una variante abliterated: elimina las restricciones de rechazo, por lo que puede generar contenido que modelos alineados rechazarian; no se recomienda su despliegue publico sin filtros adicionales.
- Los benchmarks provienen de evaluaciones propias del autor y no han sido replicados por terceros; deben tomarse con cautela.
- Los sesgos conocidos del modelo base no se han documentado de forma independiente; la abliteration puede aumentar el sesgo de cumplimiento.
- La licencia `lysios-community-model-license-v1.0` no es una licencia abierta estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- La compatibilidad de despliegue con frameworks de inferencia populares no esta confirmada; el codigo custom requerido anade dificultad de integracion.
- El tamano de 1.561,4 GB hace inviable el uso en entornos de investigacion con recursos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartulikonnu/Kimi-K3.1-Pro-OBLITERATED
- Modelo base (MoonshotAI): https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base cuantizado (NVIDIA): https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de lanzamiento: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Venice: https://venice.ai/
