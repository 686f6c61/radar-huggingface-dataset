# mopdEvaluation/Qwen3.5-9B-GRPO-instruction_following

## Resumen

Qwen3.5-9B-GRPO-instruction_following es un ajuste fino del modelo base Qwen3.5-9B-Base, desarrollado por el usuario mopdEvaluation y publicado en Hugging Face. El modelo hereda la arquitectura hibrida de Qwen3.5, que combina capas de atencion lineal Gated DeltaNet con capas de atencion completa (Gated Attention) en un patron repetido, y anade un encoder de vision para tareas de imagen-texto. El ajuste se ha realizado mediante GRPO (Group Relative Policy Optimization) orientado a mejorar el seguimiento de instrucciones.

El modelo resuelve tareas multimodales de generacion de texto e imagen-texto, con un enfasis declarado en el cumplimiento preciso de instrucciones. Es relevante porque aplica tecnicas de RL sobre un modelo de 9B parametros con contexto nativo de 262.144 tokens, lo que lo situa en una franja de tamano accesible para despliegue en infraestructura moderada mientras conserva capacidades de razonamiento, codigo y comprension visual.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o de baja difusion. La model card no documenta hiperparametros de entrenamiento, composicion del dataset de RL ni resultados de benchmarks especificos del ajuste GRPO; los datos disponibles provienen de la model card del modelo base Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de vision; hibrida Gated DeltaNet + Gated Attention con FFN |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (la model card no indica configuracion MoE para esta variante; menciona MoE a nivel de familia) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato safetensors; compatible con vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido. El layout de capas es 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, tres capas de atencion lineal Gated DeltaNet por cada capa de atencion completa, repetido ocho veces, sumando 32 capas. La dimension oculta es 4096, el FFN tiene dimension intermedia 12288 y el embedding de tokens es de 248.320 (con padding). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. Incluye MTP (multi-token prediction) entrenado con multiples pasos y un encoder de vision para entrada imagen-texto.

El modelo base Qwen3.5-9B se entrena en dos fases (pre-entrenamiento y post-entrenamiento) con fusion temprana de tokens multimodales, y la familia declara RL escalado en entornos multi-agente. Sobre esa base, esta variante aplica GRPO para el ajuste de seguimiento de instrucciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de RL, ni si se aplico DPO adicional.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto, salida texto).
- Razonamiento, codigo y matematicas, segun los benchmarks del modelo base.
- Comprension visual: pipeline declarado image-text-to-text con encoder de vision.
- Seguimiento de instrucciones reforzado mediante GRPO (objetivo declarado del ajuste).
- Soporte multilingue amplio: 201 idiomas y dialectos segun la model card del base.
- Compatibilidad con tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: la familia declara RL en entornos multi-agente, pero no se detalla para esta variante.
- Modo thinking: la model card del base menciona variantes Thinking en la familia; no se confirma para este checkpoint.

## Casos de uso

- Asistentes multimodales de documentacion: el modelo puede recibir capturas de pantalla o diagramas junto con texto y generar explicaciones, aprovechando el encoder de vision y el contexto de 262.144 tokens para procesar documentos extensos.
- Analisis de imagenes tecnicas en soporte: interpretacion de capturas de error, diagramas de arquitectura o interfaces para generar diagnosticos y pasos de resolucion en conversaciones multi-turno.
- Generacion de codigo asistida: el modelo base obtiene resultados competitivos en benchmarks de codigo; este ajuste con GRPO puede integrarse en pipelines de revision o generacion de parches con instrucciones estrictas de formato.
- Procesamiento de documentos largos: con contexto nativo de 262.144 tokens, es adecuado para resumir contratos, informes o bases de codigo completas en una sola pasada.
- Despliegue multilingue: con 201 idiomas declarados, sirve para atencion al cliente o traduccion asistida en mercados con varios idiomas y dialectos.
- Evaluacion de seguimiento de instrucciones: al ser un checkpoint ajustado con GRPO para instruction following, es util como referencia en experimentos de evaluacion comparativa de tecnicas de RL.
- Prototipado en investigacion: su tamano de ~9,65B y licencia Apache 2.0 permiten experimentacion y ajuste posterior sin restricciones de uso comercial.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Qwen3.5-9B segun su model card. No se han publicado resultados de benchmarks especificos del ajuste GRPO en la informacion disponible.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

El extracto de la model card se interrumpe en la fila de MMLU-Redux para Qwen3.5-9B, por lo que no se dispone del resto de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-12 GB; en 4 bits: en torno a 6-8 GB (estimaciones a partir del tamano de parametros; no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para BF16 ajustado o cuantizaciones.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion, y potencialmente en GPUs de 16 GB con cuantizacion agresiva.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (segun la model card); llama.cpp u Ollama no estan confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-GRPO-instruction_following | ~9,65B | 262.144 (ext. 1.010.000) | Apache 2.0 | Ajuste GRPO sobre Qwen3.5-9B-Base; multimodal |
| Qwen3.5-4B | ~4B | no disponible en el extracto | Apache 2.0 | Version menor de la misma familia; MMLU-Pro 79,1 |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos, MoE) | no disponible en el extracto | no disponible en el extracto | MMLU-Pro 80,9; variante thinking |
| GPT-OSS-20B | 20B | no disponible en el extracto | no disponible en el extracto | MMLU-Pro 74,8 |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad para este checkpoint concreto.
- Riesgo de alucinacion inherente a los modelos generativos; el ajuste GRPO no garantiza veracidad factual.
- El repositorio tiene 0 descargas y 0 likes, y no incluye detalles del dataset de RL ni de hiperparametros; la reproducibilidad del ajuste no esta garantizada.
- La model card no especifica resultados de benchmarks del checkpoint ajustado, solo del base; el rendimiento real del ajuste es desconocido.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base Qwen3.5-9B-Base enlazados en la model card antes de uso comercial.
- El soporte de tool calling y agentes no esta confirmado para esta variante.
- La arquitectura hibrida Gated DeltaNet puede no estar soportada por todos los runtimes de inferencia; verificar compatibilidad con llama.cpp u Ollama antes de desplegar.
- El contexto extendido a 1.010.000 tokens puede degradar la calidad y aumentar drasticamente el consumo de memoria; validar en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-instruction_following
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
