# mopdEvaluation/Qwen3.5-4B-GRPO-SearchQA

## Resumen

Qwen3.5-4B-GRPO-SearchQA es un ajuste fino del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario mopdEvaluation. Se trata de un modelo multimodal de tipo image-text-to-text entrenado con GRPO (Group Relative Policy Optimization) sobre un conjunto de datos orientado a tareas de busqueda y respuesta a preguntas (SearchQA). El modelo hereda la arquitectura hibrida de Qwen3.5, que combina capas de atencion lineal (Gated DeltaNet) con capas de atencion tradicional con compuerta (Gated Attention), y anade un codificador de vision para el procesamiento conjunto de texto e imagenes.

El modelo base Qwen3.5-4B forma parte de la familia Qwen3.5 desarrollada por Alibaba, que introduce avances en aprendizaje multimodal con fusion temprana, eficiencia arquitectonica mediante atencion lineal hibrida y generalizacion de aprendizaje por refuerzo a gran escala. Con 4.659.865.088 parametros totales y una longitud de contexto nativa de 262.144 tokens (extensible hasta 1.010.000), el modelo esta disenado para tareas que requieren ventanas de contexto amplias y comprension multimodal.

La relevancia de este ajuste concreto radica en su especializacion mediante RL (GRPO) para tareas de busqueda y QA, lo que potencialmente mejora el rendimiento en escenarios de recuperacion de informacion y respuesta a preguntas multi-paso. Sin embargo, al tratarse de un modelo de evaluacion con cero descargas y sin documentacion adicional sobre el proceso de entrenamiento, su madurez y validacion en produccion son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; hibrida (Gated DeltaNet + Gated Attention) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se especifica si es MoE; el modelo base Qwen3.5-4B no se describe como MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-4B es un transformer causal hibrido con las siguientes caracteristicas: 32 capas organizadas en un patron de 8 bloques, cada uno compuesto por 3 sub-bloques de Gated DeltaNet (atencion lineal) seguidos de 1 sub-bloque de Gated Attention (atencion tradicional con compuerta). La dimension oculta es de 2560, con un tamano de embedding de tokens de 248.320 (con padding) y una dimension intermedia de FFN de 9216. Las cabezas de atencion lineal son 32 para V y 16 para QK con dimension de cabeza 128, mientras que la Gated Attention utiliza 16 cabezas para Q y 4 para KV con dimension de cabeza 256. Incluye Multi-Token Prediction (MTP) entrenado con multiples pasos y un codificador de vision para el procesamiento de imagenes.

El proceso de entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales, lo que segun la model card logra paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual. El ajuste especifico de este repositorio (GRPO-SearchQA) emplea Group Relative Policy Optimization, un algoritmo de aprendizaje por refuerzo, sobre el dataset SearchQA. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF en esta fase de ajuste.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) gracias al codificador de vision integrado.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento multi-paso y capacidades de agente, heredadas del entrenamiento del modelo base con RL a escala de millones de agentes.
- Soporte de tool calling / function calling (segun las capacidades del modelo base Qwen3.5, aunque no se detalla en la model card del ajuste).
- Capacidades multilingues ampliadas a 201 idiomas y dialectos.
- Especializacion en tareas de busqueda y respuesta a preguntas (SearchQA) mediante ajuste con GRPO.
- Modo de pensamiento (thinking mode) potencialmente disponible a traves de etiquetas think, segun la arquitectura del modelo base.
- Generacion de codigo y matematicas (heredado del modelo base).

## Casos de uso

- **Respuesta a preguntas con recuperacion de informacion (RAG)**: el ajuste con SearchQA y su contexto de 262.144 tokens permiten integrar grandes volumenes de documentos recuperados y generar respuestas contextualizadas en sistemas de preguntas y respuestas sobre dominios especializados.
- **Atencion al cliente multimodal**: el modelo puede procesar capturas de pantalla, imagenes de productos o documentos junto con texto para resolver consultas de usuarios, aprovechando su pipeline image-text-to-text y su ventana de contexto extendida para mantener conversaciones multi-turno con historial largo.
- **Analisis de documentos e imagenes tecnicas**: en entornos de ingenieria o legal, el modelo puede extraer informacion de diagramas, graficos o documentos escaneados y combinarla con texto para generar resumenes o respuestas precisas.
- **Asistentes de investigacion**: con contexto extensible hasta 1.010.000 tokens, el modelo puede procesar articulos cientificos completos, multiples papers y figuras, respondiendo preguntas que requieren correlacionar informacion visual y textual.
- **Generacion de codigo asistida por imagenes**: el modelo puede interpretar diagramas de arquitectura, mockups de UI o capturas de errores y generar codigo o explicaciones tecnicas correspondientes, integrable en pipelines de desarrollo.
- **Sistemas de agentes multi-paso**: gracias a su entrenamiento con RL a escala de agentes y su soporte de tool calling, puede orquestar flujos de trabajo que requieran busqueda web, consulta de APIs y sintesis de resultados multimodales.
- **Analisis de imagenes medicas o industriales con soporte textual**: el modelo puede describir hallazgos en imagenes y correlacionarlos con historiales clinicos o manuales tecnicos, siempre con supervision humana dada la criticidad del dominio.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base Qwen3.5-4B, no al ajuste GRPO-SearchQA. No se han publicado resultados de benchmarks especificos para este ajuste en la informacion disponible.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | 92.5 | no disponible en el fragmento |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo tiene 4.659.865.088 parametros. En precision FP16/BF16 requiere aproximadamente 9,3 GB solo para los pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, alrededor de 4,7 GB; en 4 bits, aproximadamente 2,3 GB (sin contar overhead).
- **GPU recomendadas**: para FP16, una GPU con al menos 16-24 GB de VRAM (RTX 4090, A100 40GB, H100). Para cuantizacion 4-bit, puede caber en GPUs consumer con 8-12 GB (RTX 3060 12GB, RTX 4070).
- **Cabe en consumer GPU**: si, en cuantizaciones de 4 u 8 bits en GPUs con 8 GB o mas de VRAM.
- **Opciones de despliegue**: transformers, vLLM, SGLang, KTransformers (segun la model card del modelo base). No se confirma soporte de llama.cpp u Ollama en la informacion disponible.
- **Latencia y throughput estimados**: no disponibles. La arquitectura hibrida con atencion lineal (Gated DeltaNet) esta disenada para alto throughput y baja latencia, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-GRPO-SearchQA | 4,66B | 262.144 (ext. 1.010.000) | Apache 2.0 | Ajuste GRPO para SearchQA; multimodal |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | Modelo base sin ajuste especifico; multimodal |
| Qwen3.5-9B | 9B | no disponible | Apache 2.0 | Version superior de la misma familia; MMLU-Pro 82,5 |
| GPT-OSS-20B | 20B | no disponible | no disponible | MMLU-Pro 74,8; referencia comparativa en benchmarks |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos especificos para este ajuste. Al heredar el modelo base, puede presentar sesgos linguisticos y culturales derivados de los datos de pre-entrenamiento.
- **Riesgo de alucinacion**: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en tareas de QA donde el ajuste GRPO puede no eliminar este comportamiento.
- **Limitaciones de contexto o idioma**: aunque el modelo base soporta 201 idiomas, no se especifica que idiomas estan cubiertos en el ajuste SearchQA; el rendimiento en idiomas distintos del ingles puede degradarse.
- **Restricciones de licencia**: licencia Apache 2.0, que permite uso comercial, modificacion y distribucion, siempre que se incluya el aviso de licencia y atribucion correspondiente.
- **Caveats para produccion**: el modelo tiene cero descargas y cero likes, lo que indica falta de validacion por la comunidad. No se proporcionan detalles sobre el dataset SearchQA utilizado, hiperparametros de GRPO ni evaluaciones del ajuste. Se recomienda realizar una evaluacion exhaustiva antes de desplegarlo en produccion. La fecha de creacion (2026-12-13) es futura respecto a la mayoria de modelos disponibles, lo que puede indicar que se trata de un artefacto de evaluacion o experimental.

## Enlaces

- [Hugging Face - mopdEvaluation/Qwen3.5-4B-GRPO-SearchQA](https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-SearchQA)
- [Modelo base Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- [Blog de Qwen3.5](https://qwen.ai/blog?id=qwen3.5)
- [Qwen Chat](https://chat.qwen.ai)
- [Licencia Apache 2.0 del modelo base](https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE)
