# CTranslate2HQ/gemma-4-31b-it-ct2

## Resumen

Gemma 4 31B IT (CTranslate2) es una conversión al formato de CTranslate2 del modelo google/gemma-4-31B-it, publicada por la organización CTranslate2HQ. Se trata de un modelo de generación de texto conversacional y multilingüe de 31.000 millones de parámetros, pensado para su uso en pipelines de traducción e inferencia eficiente mediante el runtime de OpenNMT.

Esta conversión incorpora únicamente el modelo de texto: los pesos de visión y audio del modelo original no se incluyen. La cuantización aplicada es `bfloat16`, lo que mantiene la precisión del original mientras reduce el tamaño del repositorio a 61,6 GB. El contenido del repositorio está empaquetado en el formato propio de CTranslate2 y se carga con la librería `ctranslate2`.

La ficha resulta relevante para desarrolladores que necesitan desplegar un modelo de 31B con buena calidad multilingüe en CPU o GPU con un runtime optimizado y una API de inferencia estable, sin depender de los pesos de visión o audio del modelo original. La licencia declarada en el repositorio es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto transformador; detalles del original no incluidos en la información disponible) |
| Parámetros totales | 31.000 millones (según denominación del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 |
| Idiomas soportados | multilingüe (sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles sobre la arquitectura interna, los datos de entrenamiento ni las técnicas de alineación del modelo original google/gemma-4-31B-it. La model card de esta conversión únicamente indica que se trata de una conversión a CTranslate2 con cuantización `bfloat16`, que solo incorpora el modelo de texto y que el proceso se realizó con CTranslate2 4.9.5 y transformers 5.27.1.

La conversión se llevó a cabo con la herramienta `ct2-transformers-converter` sobre el modelo base, copiando los ficheros auxiliares `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json` y `tokenizer_config.json`. No se especifica si el modelo original usa MoE, atención lineal u otras innovaciones.

## Capacidades

- Generación de texto y conversación multi-turno, tal como corresponde a un modelo con sufijo IT (instruction-tuned).
- Traducción automática multilingüe: la model card muestra un ejemplo de traducción inglés-ucraniano y una evaluación en FLORES-200.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: sí, el modelo se declara multilingüe, aunque no se detalla la lista de idiomas.
- Capacidades especiales: no disponibles; las capacidades de visión y audio del modelo original no se incluyen en esta conversión.

## Casos de uso

- Traducción automática en producción: el modelo se puede integrar con CTranslate2 para traducir textos multilingües con decodificación greedy; la evaluación en FLORES-200 en-uk reporta BLEU 29,68 y chrF 58,8, lo que da una referencia de calidad para ese par de idiomas.
- Motivación de conversiones de runtime: los equipos que ya usan CTranslate2 pueden desplegar un modelo de 31B con una API nativa (`ctranslate2.Generator`) sin reescribir sus pipelines de inferencia.
- Procesamiento por lotes en CPU: la model card reporta la evaluación ejecutada en CPU con `device="auto"`, lo que indica que la conversión está pensada para escenarios con GPU limitada o ausente.
- Sistemas de generación de texto conversacional: el chat template viene incluido, de modo que se puede usar con `apply_chat_template` para asistencia conversacional.
- Prototipado de aplicaciones de traducción y contenido multilingüe: la cuantización bfloat16 ofrece un equilibrio entre precisión y tamaño de 61,6 GB, útil en servidores con VRAM alta o en nodos de CPU con suficiente RAM.
- Evaluación de modelos de 31B open source: sirve como punto de comparación frente a otras cuantizaciones y runtimes del mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FLORES-200 devtest (en-uk) | BLEU 29,68; chrF 58,8 | Primeras 400 frases, decodificación greedy, dispositivo CPU (`auto`) |

No se han publicado en la información disponible resultados adicionales de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 61,6 GB en bfloat16; se requiere memoria equivalente para cargar los pesos (no se ofrecen otras cuantizaciones en esta conversión).
- GPU recomendadas: no disponibles de forma explícita; por tamaño, encaja en GPU de clase A100 80 GB o H100 80 GB. No cabe en una GPU de consumo típica (RTX 4090 de 24 GB) sin cuantización adicional, que esta conversión no proporciona.
- Cabe en GPU de consumo: no, con los formatos disponibles (solo bfloat16).
- Opciones de despliegue: CTranslate2 (runtime nativo, `ctranslate2.Generator`), con tokenizador y chat template de transformers. No se ofrecen versiones GGUF, vLLM ni Ollama.
- Latencia y throughput: no disponibles; la model card solo indica que la evaluación se ejecutó en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Runtime |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-4-31b-it-ct2 | 31.000 millones | no disponible | bfloat16 | Apache 2.0 | CTranslate2 |
| google/gemma-4-31B-it | 31.000 millones | no disponible | no disponible en esta ficha | no disponible en esta ficha | transformers |
| Otros modelos de 30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a esta conversión; no se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: las capacidades de visión y audio del modelo original no están incluidas.
- Sin cuantizaciones más agresivas: al ofrecerse solo bfloat16 (61,6 GB), el despliegue exige una memoria considerable; no hay versiones int8/int4 que faciliten el uso en GPU de consumo.
- Idiomas: se declara multilingüe, pero no se detalla la cobertura ni la calidad por idioma.
- Sesgos y alucinación: no se han publicado datos en la información disponible; deben evaluarse antes de uso en producción.
- Licencia: el repositorio declara Apache 2.0, pero la propia model card remite a los términos del modelo original; conviene verificar la licencia del modelo base antes de un uso comercial.
- Calidad de la conversión: los benchmarks solo cubren un par de idiomas (en-uk) y 400 frases; no hay evidencia de rendimiento en otras tareas ni en otros idiomas.
- Repositorio reciente y sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-4-31b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de CTranslate2: https://github.com/OpenNMT/CTranslate2
