# mopdEvaluation/Qwen3.5-2B-GRPO-math

## Resumen

Qwen3.5-2B-GRPO-math es un ajuste fino del modelo base Qwen3.5-2B-Base, publicado por el usuario mopdEvaluation en Hugging Face. Se trata de una variante entrenada con GRPO (Group Relative Policy Optimization) orientada a tareas de matematicas, partiendo de la arquitectura multimodal Qwen3.5 de Alibaba. El modelo conserva la pipeline image-text-to-text del original, por lo que mantiene capacidad de procesar imagenes ademas de texto, aunque el ajuste especifico se centra en razonamiento matematico.

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con capas de atencion con compuertas, organizadas en un patron de 6 bloques de 3 capas lineales seguidas de 1 capa de atencion completa. Con 2.274 millones de parametros y una ventana de contexto nativa de 262.144 tokens, esta pensado para prototipado, ajuste fino especifico y desarrollo.

La relevancia de esta ficha radica en que documenta un modelo de la generacion Qwen3.5 con licencia Apache 2.0, contexto muy amplio para su tamano y capacidad multimodal, pero con muy poca informacion publicada sobre el proceso de ajuste GRPO especifico, el dataset utilizado o los resultados obtenidos. El repositorio no presenta descargas ni interacciones, lo que sugiere un experimento de evaluacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con transformers, vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del base; no disponible para el ajuste |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 2048 |
| Capas | 24 (6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Embedding de tokens | 248.320 (padded, atado a la salida) |
| FFN intermedio | 6144 |
| Cabezas atencion lineal | 16 para V y 16 para QK, dimension 128 |
| Cabezas atencion con compuertas | 8 para Q y 2 para KV, dimension 256, RoPE 64 |
| MTP | entrenado con multi-steps |
| Tamano del repo | 4,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B combina dos mecanismos de atencion en un layout hibrido: capas de Gated DeltaNet (atencion lineal con estado recurrente) intercaladas con capas de atencion completa con compuertas. El patron es 6 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN), lo que da 24 capas en total. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo la calidad de atencion completa. El modelo incorpora ademas un modulo MTP (multi-token prediction) entrenado con multiples pasos, util para decodificacion especulativa.

Segun la model card del base, el entrenamiento incluye pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales, RL escalado en entornos multi-agente y cobertura de 201 idiomas. El ajuste especifico de esta variante, segun el nombre del repositorio, aplica GRPO sobre tareas de matematicas, aunque no se detalla el dataset, el numero de pasos, la composicion de recompensas ni si se congelaron capas del vision encoder. No hay informacion publicada sobre el proceso de RLHF/DPO adicional ni sobre la mezcla exacta de datos de entrenamiento del ajuste.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) heredado del base Qwen3.5-2B.
- Razonamiento matematico reforzado mediante GRPO, orientado a problemas de tipo competicion y calculo multi-paso.
- Procesamiento de imagenes en pipeline image-text-to-text (por ejemplo, diagramas o problemas matematicos visuales).
- Soporte multilingue amplio segun la model card del base (201 idiomas y dialectos).
- Capacidad de tool calling y function calling heredada del base, aunque no verificada especificamente en este ajuste.
- Modo thinking (etiquetas think) segun el base Qwen3.5, no confirmado para el ajuste.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones multi-turno.
- Decodificacion especulativa mediante MTP del modelo base.

## Casos de uso

- Resolucion de problemas matematicos paso a paso: el ajuste GRPO esta orientado a este dominio, por lo que puede emplearse como tutor o solucionador de ejercicios con razonamiento explicito, aprovechando el modo thinking si esta disponible.
- Verificacion de calculos en pipelines de analisis: integrado como paso de validacion de expresiones y resultados numericos en flujos de datos, con contexto suficiente para incluir el enunciado completo.
- Procesamiento de enunciados matematicos con imagenes: gracias a la pipeline image-text-to-text, puede recibir capturas de problemas o diagramas y extraer la formulacion antes de resolver.
- Prototipado de asistentes educativos: el tamano de 2B permite desplegarlo en una sola GPU consumer para demos de tutoria matematica con contexto largo de conversacion.
- Generacion de datos sinteticos de matematicas: util para crear pares pregunta-respuesta con razonamiento detallado que alimenten otros entrenamientos, dado su ajuste especifico en el dominio.
- Evaluacion comparativa de tecnicas de RL: al ser un ajuste GRPO documentado en el nombre, sirve como referencia para experimentos academicos sobre optimizacion con recompensas verificables.
- Extraccion de informacion de documentos tecnicos extensos: con 262.144 tokens de contexto puede procesar manuales o papers completos y responder preguntas sobre formulas y derivaciones.

## Benchmarks y rendimiento

La model card del base Qwen3.5-2B incluye resultados comparativos, pero no se han publicado resultados especificos del ajuste GRPO-math en la informacion disponible. Los datos del base son los siguientes:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B (base) | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro (non-thinking) | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux (non-thinking) | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval (non-thinking) | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado resultados de benchmarks del ajuste GRPO-math (GSM8K, MATH, AIME u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 4,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 6-8 GB para contexto corto.
- Cuantizacion a 8 bits: unos 2,3 GB de pesos; a 4 bits: unos 1,2 GB, aunque no se confirman formatos GGUF oficiales en el repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con contexto completo de 262K tokens; RTX 4090 (24 GB) o RTX 3090 para inferencia en FP16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 con cuantizacion o contexto reducido.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers segun la model card del base; llama.cpp/Ollama no confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-math | 2,27B | 262.144 | no disponible (base: 55,3) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B | 0,8B | 262.144 (segun base) | 29,7 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No hay informacion publicada sobre el dataset, hiperparametros o criterios de evaluacion del ajuste GRPO, lo que impide verificar la calidad del entrenamiento.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso o validacion por parte de la comunidad.
- Riesgo de alucinacion en razonamiento matematico: el ajuste puede producir pasos plausibles pero incorrectos, especialmente en problemas de varios pasos; conviene verificar resultados.
- El ajuste puede degradar capacidades generales del base al especializarse en matematicas (olvido catastrofico), sin datos que lo confirmen o descarten.
- No se detalla si el vision encoder fue ajustado o congelado; el rendimiento multimodal tras el GRPO es incierto.
- La licencia Apache 2.0 permite uso comercial, pero el autor del ajuste no ofrece garantias ni soporte.
- El contexto nativo de 262.144 tokens requiere hardware de gama alta y tecnicas de atencion eficiente; en consumer GPU habra que reducirlo.
- No se confirman formatos GGUF ni soporte en llama.cpp/Ollama para esta arquitectura hibrida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
