# mopdEvaluation/Qwen3.5-9B-GRPO-code

## Resumen

Qwen3.5-9B-GRPO-code es un ajuste fino del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mopdEvaluation en Hugging Face. El nombre sugiere un entrenamiento mediante GRPO (Group Relative Policy Optimization) orientado a tareas de código, aunque la model card del repositorio reproduce integramente la documentacion del modelo base Qwen3.5-9B sin detallar el proceso de ajuste especifico ni los datos utilizados en el mismo. Se trata, por tanto, de una variante post-entrenada sobre la que no se ofrece informacion diferenciada del original.

El modelo base Qwen3.5-9B pertenece a la familia Qwen3.5 desarrollada por Alibaba, con una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion con compuertas y una red feed-forward de tipo Mixture-of-Experts dispersa. Integra ademas un codificador de vision, lo que lo convierte en un modelo multimodal de entrada imagen-texto. Con 9.653.104.368 parametros totales y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, esta disenado para cargas de razonamiento, codigo, agentes y comprension visual.

Su relevancia actual radica en la combinacion de un tamano contenido (9B) con contexto ultralargo y capacidades multimodales, lo que lo situa en un punto de equilibrio entre coste de inferencia y rendimiento. La licencia Apache 2.0 facilita su adopcion comercial, aunque la falta de documentacion especifica sobre el ajuste GRPO-code limita la evaluacion de sus capacidades reales en tareas de programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida de Gated DeltaNet (atencion lineal) y Gated Attention, con FFN tipo MoE dispersa |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con vLLM, SGLang y KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con 32 capas organizadas en 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La dimension oculta es 4096, la dimension intermedia de la FFN es 12288 y el embedding de tokens alcanza 248.320 entradas (con padding). El modelo incorpora entrenamiento con MTP (multi-token prediction) en varios pasos y un codificador de vision con fusion temprana de tokens multimodales.

Segun la model card del base, el entrenamiento combina pre-entrenamiento y post-entrenamiento, con aprendizaje por refuerzo escalado en entornos multiagente y una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO de forma explicita. Respecto al ajuste especifico de esta variante (GRPO orientado a codigo), no se proporciona informacion sobre hiperparametros, dataset ni metodologia en la documentacion disponible.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto).
- Comprension visual: la fusion temprana de tokens multimodales permite tareas de vision junto con texto.
- Codigo y matematicas: el ajuste GRPO-code sugiere especializacion en programacion, aunque no se documenta el alcance.
- Soporte de tool calling y function calling (heredado del modelo base Qwen3.5).
- Razonamiento multi-paso y uso en agentes, con entrenamiento RL en entornos multiagente.
- Capacidades multilingues amplias (201 idiomas y dialectos).
- Modo de razonamiento extendido (etiquetas think) segun la familia Qwen3.5.
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers.

## Casos de uso

- Generacion de codigo en produccion: el ajuste GRPO-code apunta a tareas de programacion; puede integrarse en pipelines de CI/CD para autocompletado, refactorizacion y generacion de tests, aunque la ausencia de benchmarks especificos obliga a validacion previa.
- Analisis de documentacion tecnica con imagenes: gracias al codificador de vision y al contexto de 262.144 tokens, puede procesar diagramas de arquitectura, capturas de pantalla de errores y documentacion escaneada junto con texto.
- Agentes autonomos multi-paso: el entrenamiento RL en entornos multiagente y el soporte de tool calling lo hacen adecuado para orquestacion de tareas con llamadas a APIs y razonamiento encadenado.
- Atencion al cliente multilingue: los 201 idiomas y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso y usuarios de distintas regiones.
- Revision de codigo asistida: puede analizar repositorios completos dentro de la ventana de contexto y detectar patrones, inconsistencias o vulnerabilidades en bloques grandes de codigo.
- Procesamiento de documentos largos: informes, contratos o articulos de investigacion de hasta cientos de miles de tokens, con extraccion de informacion y resumen.
- Asistencia en investigación STEM: con MMLU-Pro de 82,5 en el base, es util para consultas tecnicas y resolucion de problemas cientificos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Qwen3.5-9B, no al ajuste GRPO-code. No se han publicado resultados de benchmarks especificos de esta variante en la informacion disponible.

| Benchmark | Qwen3.5-9B | Qwen3.5-4B | Qwen3-30BA3B-Thinking-2507 | Qwen3-Next-80B-A3B-Thinking | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 82,5 | 79,1 | 80,9 | 82,7 | 74,8 | 80,8 |
| MMLU-Redux | no disponible (truncado) | no disponible | 91,4 | 92,5 | 87,8 | 91,0 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19,3 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 5-6 GB (estimaciones, no confirmadas en la documentacion).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) en BF16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto moderado, y en RTX 3090/4080 con cuantizacion.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers (segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-code | 9,65B | 262.144 (ext. 1,01M) | no disponible (base: 82,5) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | no disponible | no disponible | 79,1 | Apache 2.0 (segun familia) | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

## Limitaciones y advertencias

- No se documenta el proceso de ajuste GRPO-code: se desconoce el dataset, los hiperparametros y el alcance real de la especializacion en codigo.
- No hay benchmarks propios del modelo ajustado; los datos mostrados corresponden al base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede inventar APIs o funciones inexistentes.
- Sesgos potenciales derivados de los datos de pre-entrenamiento del base, no evaluados en esta variante.
- El contexto extendido hasta 1.010.000 tokens puede degradar la calidad en los extremos de la ventana; no se especifica la metodologia de extension.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datos de ajuste antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- La model card no aporta informacion sobre idiomas especificos del ajuste ni sobre rendimiento multilingue tras el GRPO.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
