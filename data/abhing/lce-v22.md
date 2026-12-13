# abhing/lce-v22

## Resumen

lce-v22 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario abhing en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, construido sobre la arquitectura Qwen3.5 de 4B parametros. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026.

El modelo hereda la arquitectura hibrida de Qwen3.5, que combina Gated Delta Networks (atencion lineal) con atencion con compuertas, e incorpora un encoder de vision para el procesamiento multimodal. Cuenta con 4.539.265.536 parametros totales segun los pesos en safetensors y un contexto nativo de 262.144 tokens, extensible hasta 1.010.000 tokens. El modelo base declara soporte para 201 idiomas y dialectos.

La relevancia de esta ficha es limitada: al ser un fine-tuning sin model card propia (la card del repositorio es la del modelo base Qwen3.5-4B), no hay informacion publicada sobre el dataset de ajuste, el proposito especifico del fine-tuning ni los resultados obtenidos. Se desconoce que diferencia a lce-v22 de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) y Gated Attention, mas encoder de vision |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no se declara como MoE en la informacion del repositorio) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en el repositorio; el modelo base declara 201 idiomas y dialectos |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida: un layout de 8 bloques compuestos por 3 capas de Gated DeltaNet (atencion lineal, con 32 cabezas para V y 16 para QK, dimension de cabeza 128) seguidas de 1 capa de Gated Attention (16 cabezas para Q y 4 para KV, dimension de cabeza 256, RoPE de 64 dimensiones). La dimension oculta es 2560, con 32 capas, FFN de dimension intermedia 9216 y embedding de tokens de 248.320 (con padding, atado a la salida LM). Incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos y un encoder de vision para el procesamiento image-text-to-text.

Segun la model card del modelo base, Qwen3.5 se entreno con fusion temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento incluye pre-entrenamiento y post-entrenamiento, con RL escalado en entornos de millones de agentes. No hay informacion disponible sobre el dataset, el numero de tokens ni el procedimiento de ajuste especifico empleado para producir lce-v22 a partir del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes combinada con texto, gracias al encoder de vision del modelo base.
- Razonamiento, codigo y matematicas (heredados del modelo base Qwen3.5-4B).
- Capacidades de agente y razonamiento multi-paso (el modelo base se entreno con RL en entornos de agentes).
- Soporte multilingue amplio (el modelo base declara 201 idiomas y dialectos).
- Compatibilidad con tool calling / function calling: no confirmado especificamente para este fine-tuning; el modelo base esta orientado a agentes.
- Modo thinking: la model card del modelo base menciona variantes Thinking en la comparativa de benchmarks, pero no se confirma que este fine-tuning lo active.
- No se dispone de informacion sobre capacidades de audio.

## Casos de uso

- Descripcion y analisis de imagenes: el modelo puede recibir una imagen y texto y generar descripciones o respuestas sobre el contenido visual, adecuado para tareas de image-text-to-text.
- Extraccion de informacion de documentos escaneados: al combinar vision y contexto largo (262.144 tokens), puede procesar documentos con multiples paginas y responder preguntas sobre ellos.
- Asistencia conversacional multimodal: gestion de dialogos multi-turno con entradas de imagen y texto, aprovechando el pipeline conversational declarado.
- Prototipado de agentes visuales: el modelo base se entreno con RL para entornos de agentes, por lo que puede integrarse en flujos que requieran interpretar capturas de pantalla o imagenes y decidir acciones.
- Generacion de codigo asistida por capturas: a partir de una imagen de una interfaz o un error, el modelo puede generar o corregir codigo, combinando vision y capacidades de codigo del base.
- Analisis de imagenes medicas o tecnicas en investigacion: uso experimental para describir o clasificar imagenes, siempre con supervision humana dada la falta de validacion publicada de este fine-tuning.
- Traduccion y atencion al cliente multilingue con soporte de imagenes: el modelo base cubre 201 idiomas, lo que permite atender consultas con capturas o fotos en distintos idiomas.

## Benchmarks y rendimiento

La model card del repositorio reproduce los benchmarks del modelo base Qwen3.5-4B. No se han publicado resultados especificos del fine-tuning lce-v22. Los datos disponibles del modelo base son:

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | GPT-OSS-20B |
|---|---|---|---|---|
| MMLU-Pro | 79.1 | 82.5 | 80.9 | 74.8 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

Nota: el extracto de la model card se corta durante la tabla de MMLU-Redux, por lo que solo se dispone de los valores completos de MMLU-Pro. No se deben inferir el resto de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 9 GB solo para pesos (4.539 M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, 12-16 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB de pesos, aunque los tipos de cuantizacion no estan confirmados para este repositorio.
- GPU recomendadas: A100 o H100 para contexto largo (262K tokens) y despliegue en produccion; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 con contexto reducido, o en 8 GB con cuantizacion (no confirmada).
- Opciones de despliegue: la model card del base indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lce-v22 (este) | 4B | 262.144 (ext. 1.010.000) | no disponible (fine-tuning) | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | 79.1 | apache-2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | 82.5 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74.8 | no disponible | no disponible |

## Limitaciones y advertencias

- No hay model card propia: la card del repositorio es la del modelo base, por lo que se desconoce el proposito, el dataset y las caracteristicas del fine-tuning.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin evaluacion publicada de este fine-tuning no puede cuantificarse.
- Sesgos: no documentados para este fine-tuning; hereda los sesgos del modelo base y de los datos de ajuste desconocidos.
- Contexto e idioma: aunque el base declara 201 idiomas, no se confirma que el fine-tuning los preserve.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos de ajuste.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes): no hay evidencia de calidad ni de reproducibilidad.
- No se han publicado benchmarks del fine-tuning; los resultados mostrados corresponden al modelo base y no deben atribuirse a lce-v22.
- Uso en produccion desaconsejado sin evaluacion previa propia, dado el desconocimiento del proceso de ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abhing/lce-v22
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
