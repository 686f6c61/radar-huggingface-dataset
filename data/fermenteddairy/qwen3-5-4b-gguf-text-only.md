# fermentedDairy/Qwen3.5-4B-GGUF-Text-Only

## Resumen

Qwen3.5-4B-GGUF-Text-Only es una cuantizacion en formato GGUF del modelo Qwen3.5-4B, publicada por el usuario fermentedDairy a partir de los pesos originales de Qwen (Alibaba). El modelo base es un modelo causal multimodal (texto e imagen) de 4.205.751.296 parametros que combina un encoder de vision con un language model de arquitectura hibrida, y esta disenado para razonamiento, codigo, agentes y comprension visual. Esta variante concreta se distribuye como GGUF y se etiqueta como "text-only", lo que sugiere un uso orientado a inferencia de texto en entornos con recursos limitados.

La relevancia de esta ficha radica en que Qwen3.5 introduce una arquitectura hibrida con Gated Delta Networks (atencion lineal) y atencion con compuertas, junto con un contexto nativo de 262.144 tokens extensible hasta 1.010.000. El modelo base declara soporte para 201 idiomas y dialectos, entrenamiento con RL a gran escala y una infraestructura de entrenamiento multimodal de alta eficiencia. La cuantizacion GGUF de Unsloth Dynamic 2.0 busca preservar la precision del modelo original reduciendo el peso en disco y VRAM.

Esta publicacion tiene 0 descargas y 0 likes en el momento de la consulta, esta creada el 2026-12-06 y su repo ocupa 71,3 GB. La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de informacion sobre el proceso exacto de cuantizacion aplicado ni sobre los niveles de cuantizacion incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de vision; hibrida con Gated DeltaNet (atencion lineal) y Gated Attention, mas FFN |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (el modelo base no se declara como MoE en la informacion disponible; la model card menciona "sparse Mixture-of-Experts" como caracteristica de la familia, sin detallar para la variante 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0); niveles concretos no disponibles |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); el modelo base en safetensors/Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer causal con encoder de vision y una arquitectura hibrida. El layout de capas es 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), es decir, combina bloques de atencion lineal Gated DeltaNet con bloques de atencion con compuertas. La dimension oculta es 2560, con 32 capas, embedding de tokens de 248.320 (padded) y salida LM atada al embedding. El FFN tiene dimension intermedia de 9216. En Gated DeltaNet hay 32 cabezas lineales para V y 16 para QK con dimension de cabeza 128; en Gated Attention hay 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de 64 dimensiones. El modelo se entrena con multi-token prediction (MTP) multi-step.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales ("early fusion") y escalado de RL en entornos con millones de agentes. La model card menciona paridad cross-generacional con Qwen3 y superacion de Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual. No se detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset. La variante GGUF de Unsloth Dynamic 2.0 aplica cuantizacion selectiva para preservar la precision en capas sensibles, aunque no se especifican los detalles tecnicos de esta publicacion concreta.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion de codigo y matematicas (el modelo base reporta resultados en benchmarks de lenguaje y STEM).
- Comprension visual: el modelo base incluye encoder de vision y pipeline image-text-to-text; esta variante GGUF se etiqueta como "Text-Only", por lo que la vision podria no estar operativa en este formato.
- Soporte de tool calling / function calling segun las capacidades declaradas de la familia Qwen3.5 (no confirmado de forma explicita para esta variante en la informacion disponible).
- Soporte de agentes y entornos multi-agente (entrenamiento RL con scaffolds de agentes a gran escala en el modelo base).
- Capacidades multilingues: 201 idiomas y dialectos.
- Modo thinking: la familia Qwen3.5 incluye variantes con razonamiento; no se confirma si esta variante expone etiquetas think.
- Contexto largo: hasta 262.144 tokens nativos y 1.010.000 extensibles.

## Casos de uso

- Analisis de documentos extensos: el contexto nativo de 262.144 tokens permite procesar informes, expedientes o libros completos en una sola pasada sin troceado, adecuado para resumen y extraccion de entidades.
- Generacion de codigo en produccion: el modelo base reporta buen rendimiento en benchmarks de codigo; la variante GGUF puede desplegarse en pipelines de CI/CD con llama.cpp o Ollama para autocompletado y revision de parches.
- Asistentes conversacionales multi-turno: con 4B parametros y cuantizacion GGUF, se puede servir en una sola GPU consumer para chatbots con historial largo gracias al contexto extendido.
- Razonamiento y matematicas asistidas: util para tutoria o resolucion de problemas paso a paso, con la advertencia de verificar calculos por riesgo de alucinacion.
- Procesamiento multilingue: con 201 idiomas declarados, sirve para traduccion, clasificacion y atencion al cliente en mercados con varios idiomas.
- Agentes automatizados: el entrenamiento RL del modelo base en entornos de agentes lo hace candidato para orquestacion de tareas con tool calling, aunque en esta variante GGUF el soporte de herramientas debe validarse.
- Despliegue en entornos con recursos limitados: al ser GGUF, permite inferencia en CPU o GPU de gama media, util para prototipos y entornos de desarrollo sin clúster.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B, con categorias de Knowledge & STEM (MMLU-Pro, etc.). Sin embargo, en la informacion proporcionada la tabla aparece truncada y no se incluyen los valores numericos de las filas. Por tanto:

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para un modelo de 4B en GGUF se estima entre 2,5 y 3 GB en cuantizacion Q4 y entre 8 y 9 GB en FP16, aunque estos valores son orientativos y no estan confirmados en la informacion.
- GPU recomendadas: no disponible en la informacion; por tamano, una RTX 3060/4060 con 8-12 GB podria alojar cuantizaciones bajas, y una A100/H100 para mayor throughput.
- Cabe en GPU consumer: probable en cuantizaciones de 4-8 bits segun el tamano final de los archivos GGUF, que no se detallan.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y SGLang (el modelo base declara compatibilidad con Transformers, vLLM, SGLang y KTransformers; para GGUF, llama.cpp y Ollama son las opciones naturales).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (este, GGUF) | 4B | 262.144 (ext. 1.010.000) | Apache 2.0 | GGUF | Variante text-only de un modelo multimodal |
| Qwen3.5-9B | 9B | no disponible | Apache 2.0 (segun familia) | safetensors | Version superior de la misma familia |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | no disponible | no disponible | Alternativa de la generacion anterior |
| GPT-OSS-20B | 20B | no disponible | no disponible | no disponible | Comparado en la tabla del modelo base |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros y contexto.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en matematicas y datos factuales.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo base declara cobertura de 201 idiomas, lo que puede implicar variabilidad de calidad entre idiomas.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, el rendimiento en ventanas muy largas no esta verificado en esta variante.
- Vision: la variante se etiqueta como "Text-Only", por lo que las capacidades visuales del modelo base podrian no estar disponibles o no haber sido validadas en este GGUF.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada en la model card.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad; el repo ocupa 71,3 GB, lo que puede implicar multiples archivos de cuantizacion no documentados.
- No se especifican los niveles de cuantizacion incluidos ni el proceso exacto aplicado por el autor.
- El pipeline declarado es image-text-to-text, lo que puede generar confusion sobre el soporte real de vision en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fermentedDairy/Qwen3.5-4B-GGUF-Text-Only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Guia de Unsloth para Qwen3.5: https://unsloth.ai/docs/models/qwen3.5
- Guia de fine-tuning de Qwen3.5 con Unsloth: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Documentacion de Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
