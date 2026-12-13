# mopdEvaluation/Qwen3.5-4B-GRPO-code

## Resumen

Qwen3.5-4B-GRPO-code es un ajuste fino del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario mopdEvaluation en Hugging Face. Se trata de una variante entrenada con GRPO (Group Relative Policy Optimization) orientada a tareas de codigo, lo que sugiere un proceso de aprendizaje por refuerzo para mejorar el rendimiento en generacion y razonamiento sobre codigo. El modelo conserva la arquitectura multimodal del Qwen3.5 original, con pipeline image-text-to-text y licencia Apache 2.0.

El modelo base Qwen3.5-4B forma parte de la familia Qwen3.5 desarrollada por Alibaba (equipo Qwen), que introduce una arquitectura hibrida eficiente combinando Gated Delta Networks (atencion lineal) con atencion con compuertas, ademas de un encoder de vision para el procesamiento multimodal. Con aproximadamente 4.660 millones de parametros reales en safetensors, 32 capas y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, el modelo esta disenado para cargas de trabajo de agentes, razonamiento, codigo y comprension visual.

La relevancia de esta ficha radica en que combina un modelo base reciente y de tamano compacto con un ajuste especifico para codigo mediante RL, lo que lo hace candidato para pipelines de generacion de codigo y agentes de desarrollo en entornos con recursos limitados. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, por lo que se trata de una publicacion muy reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de vision; hibrida: Gated DeltaNet (atencion lineal) + Gated Attention, con FFN y MTP |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (la model card no especifica configuracion MoE para esta variante) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precision original; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en el repo; la model card del base menciona 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang y KTransformers segun la model card del base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B base: un transformer causal con encoder de vision y un layout hibrido de 32 capas organizadas como 8 bloques de 3 capas de Gated DeltaNet (atencion lineal, 32 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de 1 capa de Gated Attention (16 cabezas Q, 4 cabezas KV, dimension de cabeza 256, RoPE de 64 dimensiones). La dimension oculta es 2560, el FFN tiene dimension intermedia 9216 y el embedding de tokens es de 248.320 entradas (con padding), atado a la salida LM. Incluye MTP (multi-token prediction) entrenado con multiples pasos. La model card del base menciona ademas un enfoque de "early fusion" multimodal y una arquitectura hibrida con Mixture-of-Experts disperso, aunque para esta variante concreta no se detalla la configuracion MoE.

En cuanto al entrenamiento, la model card del base describe pre-entrenamiento y post-entrenamiento con RL a escala (millones de entornos de agentes) y soporte de infraestructura asincrona. El sufijo "GRPO-code" del repositorio indica que esta variante concreta fue ajustada mediante Group Relative Policy Optimization sobre tareas de codigo, aunque el autor no publica detalles sobre el dataset, el numero de tokens de entrenamiento, la composicion de datos ni hiperparametros de RL. Esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-4B.
- Generacion y razonamiento sobre codigo, presumiblemente reforzado por el ajuste GRPO (no se documentan metricas especificas).
- Procesamiento multimodal image-text-to-text gracias al encoder de vision del modelo base.
- Comprension visual y respuesta a consultas sobre imagenes, segun el pipeline declarado.
- Soporte de contexto largo: hasta 262.144 tokens nativos y extension hasta 1.010.000.
- Capacidades multilingues amplias segun la model card del base (201 idiomas y dialectos), aunque no verificadas para esta variante.
- Compatibilidad con tool calling y function calling: no documentado explicitamente para esta variante; el base menciona agentes y entornos multi-agente.
- Modo thinking: la model card del base no detalla etiquetas think para esta variante; no disponible.
- Decodificacion especulativa via MTP (multi-token prediction) en el modelo base.

## Casos de uso

- Generacion de codigo en produccion: el ajuste GRPO-code sugiere especializacion en tareas de programacion; puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o proponer parches, con la ventaja de un modelo de 4,66 B que cabe en GPUs de gama media.
- Asistente de desarrollo en IDE: con contexto de 262.144 tokens puede mantener el contexto de repositorios medianos y responder consultas sobre multiples ficheros, usando el encoder de vision para interpretar capturas de pantalla o diagramas.
- Revision de codigo automatizada: analisis de diffs y deteccion de errores en pull requests, aprovechando el razonamiento del modelo y su capacidad de contexto largo para revisar cambios extensos.
- Agentes de automatizacion de tareas de desarrollo: orquestacion multi-paso con tool calling (si el base lo soporta) para ejecutar comandos, consultar documentacion y modificar ficheros, con contexto suficiente para mantener el estado de la tarea.
- Documentacion tecnica asistida: generacion de docstrings, README y documentacion de API a partir de codigo fuente y capturas de diagramas, combinando las capacidades de texto y vision.
- Analisis de imagenes tecnicas: interpretacion de diagramas de arquitectura, capturas de errores o esquemas de UI para generar explicaciones o codigo asociado, gracias al pipeline image-text-to-text.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo de 4,66 B, permite iteracion local en una RTX 4090 o similar con cuantizacion, sin depender de APIs externas.

## Benchmarks y rendimiento

La model card del modelo base Qwen3.5-4B incluye resultados de benchmarks de lenguaje. Se reproducen a continuacion los datos disponibles para Qwen3.5-4B junto a modelos comparables citados en la misma tabla. No se han publicado resultados especificos para la variante GRPO-code en la informacion disponible.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | 91,4 (aprox.) | no disponible en el extracto |

Nota: la tabla del extracto se corta tras MMLU-Redux; no se dispone de mas filas de benchmarks en la informacion proporcionada. No se han publicado resultados de benchmarks especificos del ajuste GRPO-code.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision original (BF16/FP16), los 4,66 B de parametros requieren aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 16-24 GB de VRAM para contexto largo.
- Con cuantizacion a 8 bits, la huella de pesos baja a unos 4,7 GB; a 4 bits, a unos 2,4-3 GB, permitiendo inferencia en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de alto throughput; RTX 4090 (24 GB) para inferencia local en precision completa con contexto moderado; RTX 3090/4080 para cuantizacion.
- Cabe en GPU consumer: si, especialmente con cuantizacion; en BF16 requiere GPUs de 24 GB o mas para contexto largo.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del base); llama.cpp y Ollama no estan confirmados para esta arquitectura hibrida en la informacion disponible.
- Latencia y throughput: no disponibles; la arquitectura hibrida con atencion lineal y MTP sugiere mejoras de throughput frente a transformers densos equivalentes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-code (esta ficha) | 4,66 B | 262.144 (ext. 1.010.000) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-4B (base) | 4 B | 262.144 (ext. 1.010.000) | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9 B (aprox.) | no disponible en el extracto | 82,5 | Apache 2.0 (presumible) | Hugging Face |
| GPT-OSS-20B | 20 B | no disponible | 74,8 | no disponible | no disponible |

La comparativa se limita a los modelos citados en la tabla de benchmarks del base. No se dispone de datos de rendimiento especificos del ajuste GRPO-code ni de alternativas de codigo del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye model card propia ni documentacion del proceso de ajuste GRPO: se desconoce el dataset, los hiperparametros y los criterios de evaluacion del ajuste.
- Cero descargas y cero likes: no hay validacion comunitaria ni evidencia de calidad en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado por el ajuste RL si no se valido exhaustivamente.
- Sesgos conocidos: no documentados para esta variante; el modelo base puede heredar sesgos de sus datos de pre-entrenamiento.
- Limitaciones de idioma: aunque el base declara 201 idiomas, no se confirma el rendimiento multilingue de esta variante ni su comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y de los datos de entrenamiento del ajuste.
- Compatibilidad de despliegue: la arquitectura hibrida (Gated DeltaNet + Gated Attention) puede no estar soportada por todas las herramientas de inferencia; verificar vLLM/SGLang/llama.cpp antes de desplegar.
- El pipeline declarado es image-text-to-text, pero no se documenta el rendimiento de la variante en tareas de vision tras el ajuste de codigo.
- Fecha de creacion muy reciente (diciembre de 2026) y autor no verificado: tratar como modelo experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
