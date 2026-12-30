# InterstellaB/LifeMate-Qwen3.5-4B

## Resumen

LifeMate-Qwen3.5-4B es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B desarrollado por el usuario InterstellaB como solucion para el Zalo AI Challenge 2026, un concurso centrado en solicitudes de voz en vietnamita. El modelo actua como agente conversacional: recibe dos transcripciones ASR (Automatic Speech Recognition) de una peticion de voz del usuario y responde con una secuencia ordenada de llamadas a herramientas (tool calls) en formato XML de Qwen3.5.

El problema que aborda es la orquestacion de agentes sobre entradas de voz potencialmente ruidosas, combinando dos transcripciones independientes para reducir errores de reconocimiento. El entrenamiento se realizo en dos fases: primero un SFT con LoRA (r=16) sobre 9.678 conversaciones, seguido de un refinamiento con GRPO (Group Relative Policy Optimization) usando la puntuacion de la competicion como recompensa. Los adaptadores se fusionaron en los pesos finales.

Con 4,66 mil millones de parametros totales, una ventana de contexto de 16.384 tokens y licencia Apache-2.0, el modelo es relevante para quienes necesitan un agente ligero con soporte nativo de tool calling y flujo multimodal de voz a accion, aunque su especializacion es estrecha y orientada a un caso de uso concreto del concurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, base multimodal image-text-to-text) |
| Parametros totales | 4.659.865.088 (4,66 mill. millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (usados en entrenamiento) |
| Tipos de cuantizacion | No disponible (repo principal en safetensors; no se declaran versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamano del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5. Segun la model card, el codificador de vision (vision encoder) y la cabeza MTP (Multi-Token Prediction) heredados del modelo base no fueron entrenados durante el ajuste; permanecen congelados y son los originales del base.

El proceso de entrenamiento consta de dos etapas ejecutadas con LoRA de rango 16: (1) SFT (Supervised Fine-Tuning) sobre 9.678 conversaciones; (2) GRPO, una tecnica de aprendizaje politico con recompensa, usando la puntuacion de la competicion Zalo AI Challenge 2026 como funcion de recompensa. Los adaptadores LoRA se fusionaron en los pesos finales. El formato de llamada a herramientas empleado es el XML de Qwen3.5, con etiquetas `<tool_call>`, `<function=...>` y `<parameter=...>`. No se especifican en la model card el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO adicional. Los datos de entrenamiento de la competicion no se liberan publicamente.

## Capacidades

- Generacion de texto y razonamiento en vietnamita, orientado a la interpretacion de peticiones de usuario.
- Soporte de tool calling en formato XML nativo de Qwen3.5, con generacion de llamadas ordenadas.
- Operacion como agente conversacional multi-paso (agent loop).
- Procesamiento multimodal de entrada imagen-texto (heredado del base), aunque orientado en este ajuste a transcripciones ASR.
- Comprension de dos transcripciones ASR por turno de usuario para mitigar errores de reconocimiento.
- Capacidades multilingues limitadas: la model card declara unicamente vietnamita (vi).
- No se declara modo de razonamiento explicitado (etiquetas think), vision especializada ni audio directo; el audio se procesa via transcripciones externas.

## Casos de uso

- Atencion al cliente por voz en vietnamita: el modelo recibe dos transcripciones ASR de una consulta y genera llamadas a herramientas (por ejemplo, consultar pedidos o agendas) de forma ordenada, aprovechando la redundancia de las dos transcripciones para reducir el impacto de errores ASR.
- Asistentes de voz para tareas transaccionales: integracion en un pipeline ASR -> LifeMate -> ejecucion de acciones, con contexto de hasta 16.384 tokens para mantener estado de la conversacion y esquemas de herramientas en el prompt.
- Automatizacion de reservas y gestion de citas: el modelo convierte una peticion hablada en una secuencia de llamadas a funciones (seleccionar fecha, recurso y confirmar), adecuado porque el entrenamiento con GRPO optimiza la puntuacion final de la tarea.
- Orquestacion de agentes en entornos de bajo presupuesto: al tener 4,66 mil millones de parametros, puede desplegarse en una unica GPU consumer/media y servir como cerebro de agente ligero.
- Evaluacion y replicacion de pipelines de competicion: util para investigadores que quieran reproducir el enfoque SFT+GRPO con recompensa por tarea en un modelo de 4B con soporte de tool calling.
- Sistemas de voz para entornos con ruido controlado mediante doble transcripcion: la combinacion de dos motores ASR (PhoWhisper-large y Gipformer-68M, modelos relacionados del mismo autor) y la fusion en el prompt permite al modelo reconciliar discrepancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 9,3 GB de pesos mas overhead de activaciones y cache KV; se recomienda al menos 16 GB de VRAM para contexto de 16.384 tokens.
- VRAM en cuantizacion de 8 bits: aproximadamente 5-6 GB; en 4 bits: aproximadamente 3-4 GB (estimaciones basadas en el numero de parametros, no verificadas por el autor).
- GPU recomendadas: H100, A100 (40/80 GB) o L40S para produccion; RTX 4090 (24 GB) para investigacion y desarrollo; RTX 3090/4070 Ti (12-24 GB) posible con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 y tarjetas de 16-24 GB en bf16; en tarjetas de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (recomendado en la model card, con `--max-model-len 16384 --enable-prefix-caching --seed 0`), transformers; llama.cpp/Ollama no se declaran explicitamente al no haber GGUF publicado.
- Latencia y throughput: no disponibles; la model card recomienda decodificacion greedy.
- Nota: el autor recomienda usar el prompt exacto y el agent loop del codigo de la solucion; desviarse puede degradar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LifeMate-Qwen3.5-4B | 4,66 B | 16.384 tokens | Agente de voz en vietnamita + tool calling | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 B | No disponible | Modelo general multimodal | Apache-2.0 | Hugging Face |
| LifeMate-PhoWhisper-large | No disponible | No disponible | Transcripcion ASR (componente del pipeline) | No disponible | Hugging Face |
| LifeMate-Gipformer-68M | 68 M (aprox.) | No disponible | Transcripcion ASR (componente del pipeline) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre el ajuste y el modelo base ni con otros agentes de voz vietnamitas.

## Limitaciones y advertencias

- Modelo especializado en un unico prompt y flujo de competicion: la model card advierte que fue entrenado sobre un prompt concreto (reglas, contexto de usuario, esquemas de herramientas y dos transcripciones por turno) y recomienda usar el prompt exacto y el agent loop del codigo de la solucion.
- Sesgos: no documentados; al entrenarse con datos de competicion no liberados, no es posible auditar la composicion del dataset.
- Riesgo de alucinacion: no se aporta informacion; en tareas de tool calling, las llamadas mal formadas o a herramientas inexistentes son un riesgo relevante.
- Cobertura de idiomas limitada al vietnamita (vi); no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tambien es Apache-2.0, por lo que la fusion es compatible. No se informa de restricciones adicionales.
- Caveat de produccion: el uso en dominios distintos de la gestion de solicitudes de voz vietnamitas requiere reentrenamiento o ajuste; las cabezas de vision y MTP no fueron entrenadas en el ajuste, por lo que su comportamiento es el del base y no se optimiza para tareas visuales especificas.
- Descargas y likes del repositorio a fecha de publicación: 0 y 0, lo que indica ausencia de validacion externa.
- Los modelos auxiliares ASR (LifeMate-PhoWhisper-large y LifeMate-Gipformer-68M) son necesarios para replicar el flujo completo y tienen su propia disponibilidad y licencias no detalladas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterstellaB/LifeMate-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo relacionado (transcripcion 1): https://huggingface.co/InterstellaB/LifeMate-PhoWhisper-large
- Modelo relacionado (transcripcion 2): https://huggingface.co/InterstellaB/LifeMate-Gipformer-68M
- Codigo de la solucion ZAIC 2026 Lifemate: https://github.com/Lam03tn/ZAIC-2026-Lifemate
