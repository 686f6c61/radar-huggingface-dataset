# mopdEvaluation/Qwen3.5-4B-GRPO-math

## Resumen

Qwen3.5-4B-GRPO-math es un ajuste fino del modelo base Qwen3.5-4B-Base, publicado por el usuario mopdEvaluation en Hugging Face. El nombre sugiere que se ha entrenado con GRPO (Group Relative Policy Optimization) sobre tareas matematicas, aunque la model card no documenta el proceso de entrenamiento ni los datos utilizados. El modelo hereda la arquitectura y capacidades del Qwen3.5-4B original, un modelo causal con codificador de vision desarrollado por Alibaba Qwen.

El Qwen3.5-4B base combina una arquitectura hibrida de Gated DeltaNet (atencion lineal) y Gated Attention, con 32 capas y 4.660 millones de parametros. Soporta nativamente 262.144 tokens de contexto, extensible hasta 1.010.000, y esta disenado para tareas multimodales de imagen-texto. La relevancia de este ajuste concreto radica en su especializacion potencial en razonamiento matematico mediante RL, aunque al no haber publicado benchmarks propios, su rendimiento real en esa tarea no esta verificado.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria. La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el ajuste GRPO limita la confianza para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativo, extensible a 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base declara 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida con 32 capas organizadas en 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention usa 16 cabezas para Q y 4 para KV, con dimension de cabeza 256 y RoPE de 64 dimensiones. La FFN tiene dimension intermedia de 9216, hidden dimension de 2560 y embeddings de 248.320 tokens (con padding), atados a la salida LM. Incluye MTP (multi-token prediction) entrenado con multiples pasos.

El modelo base fue preentrenado y postentrenado por Alibaba Qwen, con fusion temprana de tokens multimodales y RL escalado en entornos multiagente. Sin embargo, la model card del ajuste mopdEvaluation no documenta el proceso GRPO especifico: no se indica el dataset matematico, el numero de pasos, la funcion de recompensa ni la composicion de datos. Solo el nombre del repositorio sugiere un ajuste con GRPO orientado a matematicas.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), heredado del modelo base.
- Procesamiento de imagenes junto con texto, gracias al codificador de vision del Qwen3.5-4B.
- Razonamiento matematico potencialmente reforzado mediante GRPO, aunque no verificado con benchmarks propios.
- Soporte de contexto largo: 262.144 tokens nativos, extensible a 1.010.000.
- Capacidades multilingues heredadas del modelo base (201 idiomas y dialectos declarados por Qwen).
- Compatibilidad con tool calling y function calling segun las capacidades del modelo base (no documentado en esta model card).
- Soporte de agentes y razonamiento multi-paso segun el modelo base (no documentado en esta model card).
- Etiquetas think: la model card del base menciona modo thinking, pero no se detalla en este ajuste.

## Casos de uso

- Razonamiento matematico asistido: el ajuste GRPO sugiere especializacion en resolucion de problemas matematicos; podria usarse para generar soluciones paso a paso en entornos educativos o de investigacion, aunque sin benchmarks propios no hay garantia de mejora frente al base.
- Analisis de documentos con imagenes y texto: al heredar el pipeline image-text-to-text, puede procesar capturas, diagramas o graficos junto con preguntas textuales en un mismo contexto.
- Procesamiento de contextos muy largos: con 262.144 tokens nativos, adecuado para analizar libros tecnicos, expedientes o repositorios de codigo extensos en una sola pasada.
- Experimentacion en investigacion de RL: util como punto de partida para estudiar los efectos de GRPO sobre un modelo base de 4B en tareas de matematicas.
- Prototipado de asistentes tecnicos: su tamano de 4,66 B permite desplegarlo en una sola GPU consumer o de gama media para pruebas de concepto.
- Evaluacion comparativa de ajustes: sirve como referencia para comparar el efecto de GRPO frente al Qwen3.5-4B-Base original en tareas STEM.
- Generacion de codigo con contexto visual: podria integrarse en herramientas que reciben capturas de pantalla o diagramas de arquitectura y generan codigo asociado, segun las capacidades del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este ajuste concreto. La model card del repositorio reproduce la tabla del Qwen3.5-4B base, que incluye resultados como MMLU-Pro 79,1 y MMLU-Redux (valor truncado en la informacion proporcionada), pero no hay datos especificos del ajuste GRPO-math ni comparacion con el base en tareas matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 16-24 GB para contextos largos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5 GB para pesos; en 4 bits, alrededor de 3 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion con contexto completo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090, 3090, 4080 y similares con cuantizacion o contexto reducido.
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del base); llama.cpp y Ollama no confirmados para esta arquitectura hibrida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-GRPO-math | 4,66 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Ajuste GRPO no documentado; sin benchmarks propios |
| Qwen3.5-4B (base) | 4 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Modelo original de Alibaba Qwen; benchmarks publicados |
| Qwen3.5-9B | no disponible | no disponible | Apache 2.0 | Version superior de la misma familia; MMLU-Pro 82,5 |
| GPT-OSS-20B | 20 B | no disponible | no disponible | Alternativa de otro proveedor; MMLU-Pro 74,8 |

## Limitaciones y advertencias

- No hay benchmarks publicados del ajuste GRPO-math; se desconoce si mejora o degrada el rendimiento del base en matematicas o en otras tareas.
- La model card no documenta el dataset, la funcion de recompensa ni los hiperparametros del entrenamiento GRPO, lo que impide evaluar la calidad del ajuste.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por informacion especifica del autor.
- Sesgos conocidos del modelo base no documentados en este repositorio; se heredan los del Qwen3.5-4B.
- Idiomas soportados no declarados en este repositorio; el base declara 201, pero el ajuste podria haber degradado alguno.
- 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datos de entrenamiento del ajuste antes de uso comercial.
- El pipeline image-text-to-text requiere gestionar entradas multimodales; no se detalla el soporte de tool calling en este ajuste concreto.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
