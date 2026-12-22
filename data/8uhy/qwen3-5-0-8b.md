# 8uhy/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es la variante mas pequena de la familia Qwen3.5, desarrollada por el equipo Qwen (Alibaba). Se trata de un modelo causal de lenguaje con codificador visual integrado, entrenado con fusion temprana de tokens multimodales, lo que le permite procesar simultaneamente texto e imagenes dentro de una unica arquitectura. Con 873 millones de parametros y una ventana de contexto nativa de 262.144 tokens, esta pensado para prototipado, ajuste fino especifico de tareas e investigacion.

La arquitectura combina capas de Gated DeltaNet (atencion lineal) con capas de Gated Attention clasica en un esquema hibrido de 24 capas, lo que reduce el coste computacional frente a un transformer denso equivalente. La model card declara soporte para 201 idiomas y dialectos, y el modelo se distribuye bajo licencia Apache 2.0. Esta ficha corresponde a la copia publicada por el usuario 8uhy en Hugging Face, derivada del modelo base Qwen/Qwen3.5-0.8B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador visual; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 (0,8B) |
| Parametros activos | no disponible (la model card menciona MoE disperso en la descripcion de la familia, pero no detalla parametros activos para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 24 capas organizado como 6 bloques de la forma 3 x (Gated DeltaNet -> FFN) seguido de 1 x (Gated Attention -> FFN). La Gated DeltaNet emplea 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 1024, la dimension intermedia del FFN es 3584 y el vocabulario tiene 248.320 tokens (con embedding atado a la salida). Incluye MTP (multi-token prediction) entrenado con multiples pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusion temprana de tokens multimodales. La model card menciona escalado de RL en entornos de millones de agentes y una eficiencia de entrenamiento multimodal cercana al 100% respecto a texto puro. No se detallan el numero exacto de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y modo con etiquetas think (la model card distingue "Non-Thinking Mode" en los benchmarks).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento, codigo y matematicas, con paridad declarada frente a Qwen3 y superioridad frente a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RL escalado en entornos multi-agente.
- Compatibilidad con tool calling / function calling: no se detalla explicitamente en la informacion disponible.
- Decodificacion con multi-token prediction (MTP) para acelerar la inferencia.

## Casos de uso

- Prototipado rapido de asistentes multimodales: con 0,8B de parametros y contexto de 262.144 tokens, el modelo cabe en GPU de consumo y permite iterar sobre prompts y flujos de vision-lenguaje sin infraestructura dedicada.
- Ajuste fino especifico de tareas: la model card lo orienta explicitamente a fine-tuning por tarea; su tamano reducido permite LoRA o QLoRA en una sola GPU consumer.
- Clasificacion y extraccion de informacion de documentos con imagenes: al aceptar entrada image-text-to-text, puede procesar capturas, formularios o diagramas junto con instrucciones textuales.
- Agentes ligeros en entornos simulados: el entrenamiento con RL en entornos multi-agente lo hace adecuado para prototipos de agentes con razonamiento multi-paso y etiquetas think.
- Generacion de codigo asistida en local: util para autocompletado o explicacion de fragmentos en entornos de desarrollo sin conexion a la nube.
- Evaluacion comparativa de arquitecturas hibridas: como referencia para investigar el rendimiento de Gated DeltaNet frente a atencion clasica en modelos pequenos.
- Traduccion y atencion multilingue de bajo coste: con 201 idiomas declarados, sirve para prototipos de traduccion o clasificacion linguistica en produccion ligera.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo Non-Thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval), matematicas (GSM8K) ni de vision para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo de pesos, mas overhead de KV cache; con contexto largo la KV cache crece de forma significativa.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits: alrededor de 0,5 GB. Los formatos concretos de cuantizacion no estan documentados en la informacion disponible.
- Cabe en cualquier GPU consumer moderna (RTX 3060, 4060, 4090) e incluso en GPUs integradas o CPU con llama.cpp, siempre que se gestione el contexto.
- Opciones de despliegue declaradas: Hugging Face Transformers, vLLM, SGLang y KTransformers. No se menciona soporte explicito de llama.cpp, Ollama o TGI en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0,8B | 262.144 | 29,7 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B | 2B | no disponible | 55,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | Hugging Face |

La ventaja diferencial de Qwen3.5-0.8B frente a sus hermanos mayores es el contexto nativo de 262.144 tokens y la entrada multimodal, a costa de un rendimiento inferior en benchmarks de conocimiento general.

## Limitaciones y advertencias

- Rendimiento en conocimiento general claramente inferior a modelos de 1,7B a 4B de la misma familia (MMLU-Pro 29,7 frente a 40,2 de Qwen3-1.7B).
- La model card advierte que, por su escala, el uso previsto es prototipado, ajuste fino por tarea e investigacion, no despliegue en produccion de alta exigencia.
- Riesgo de alucinacion elevado en tareas de conocimiento factual dado el tamano reducido del modelo.
- La model card no detalla sesgos conocidos ni limitaciones por idioma; el soporte de 201 idiomas es una declaracion del autor sin evaluacion publicada en la informacion disponible.
- Aunque la licencia es Apache 2.0 (permite uso comercial), esta copia concreta es un repositorio de terceros (8uhy) con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial de Qwen.
- No se documentan tipos de cuantizacion ni resultados de benchmarks de vision o codigo, lo que limita la evaluacion previa al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/8uhy/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
