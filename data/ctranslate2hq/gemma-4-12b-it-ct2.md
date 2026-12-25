# CTranslate2HQ/gemma-4-12b-it-ct2

## Resumen

Gemma 4 12B IT en formato CTranslate2 es una conversión cuantizada en `bfloat16` del modelo `google/gemma-4-12B-it`, publicada por el usuario CTranslate2HQ. Se trata de un modelo de generación de texto conversacional, multilingüe, de aproximadamente 12.000 millones de parámetros, orientado a tareas de instrucciones y diálogo. La conversión solo incluye el modelo de texto: los pesos de visión y audio del modelo original no están presentes en este repositorio.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue optimizada para CPU y GPU mediante el runtime CTranslate2, con un tamaño de repositorio de 23,9 GB que corresponde a pesos en `bfloat16`. Al derivar de Gemma 4 12B IT, hereda la licencia Apache 2.0 y el soporte multilingüe del modelo base, aunque el autor advierte de que las condiciones de uso y licencia del modelo original son aplicables a esta conversión.

El modelo está pensado para desarrolladores que necesitan ejecutar inferencia de un LLM de 12B con CTranslate2 en entornos con recursos limitados o en producción con requisitos de latencia controlados, sacrificando las capacidades multimodales del modelo original a cambio de un artefacto más ligero y compatible con el ecosistema CTranslate2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 12B IT; conversión CTranslate2) |
| Parametros totales | ~12B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (única cuantización publicada en este repo) |
| Idiomas soportados | multilingüe (sin lista detallada) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (ct2) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `google/gemma-4-12B-it` en la información proporcionada. Por el nombre y la familia Gemma, se trata de un transformer decoder-only de aproximadamente 12.000 millones de parámetros, pero no se confirman detalles como número de capas, dimensiones ocultas, mecanismo de atención o si incorpora innovaciones como atención lineal o decodificación especulativa.

Respecto al entrenamiento, no se han proporcionado datos sobre número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a CTranslate2 se realizó con `ct2-transformers-converter` usando `--quantization bfloat16`, con CTranslate2 4.9.5 y transformers 5.27.1, y se copiaron los archivos `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json` y `tokenizer_config.json`. El autor indica explícitamente que solo se convirtió el modelo de texto y que los pesos de visión y audio no están incluidos.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Soporte multilingüe, con evaluación específica en traducción inglés-ucraniano (FLORES-200).
- Traducción automática: el ejemplo de uso de la model card es una tarea de traducción en-uk.
- Generación de texto con decodificación greedy (`sampling_topk=1`) y control de longitud (`max_length`).
- Inferencia en CPU y GPU mediante CTranslate2 (`device="auto"`, `compute_type="auto"`).
- Capacidades de visión y audio: no disponibles en esta conversión (excluidas del modelo original).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Traducción automática en producción: el modelo se ha evaluado en FLORES-200 en-uk con BLEU 25,58 y chrF 55,63, lo que lo hace adecuado para pipelines de traducción inglés-ucraniano en entornos con CTranslate2. Se usaría cargando el `Generator` con `compute_type="auto"` y aplicando la plantilla de chat con la instrucción de traducción.
- Inferencia en CPU para entornos sin GPU: CTranslate2 está optimizado para CPU y el ejemplo de la model card se ejecuta con `device="auto"` en CPU, lo que permite desplegar un modelo de 12B en servidores sin acelerador gráfico.
- Generación de texto conversacional en aplicaciones de chat: el modelo soporta plantilla de chat y decodificación greedy, adecuado para asistentes conversacionales con respuestas deterministas.
- Procesamiento por lotes (batch) de textos: la API `generate_batch` permite procesar múltiples prompts en paralelo, útil para tareas de generación masiva como resúmenes o reescritura.
- Integración en servicios con requisitos de latencia controlada: al usar `bfloat16` y CTranslate2, se reduce el uso de memoria frente a pesos en float32, permitiendo despliegues en GPUs de gama media.
- Evaluación de modelos multilingües: el modelo sirve como referencia para comparar conversiones CTranslate2 frente al modelo original en tareas de traducción y generación multilingüe.
- Prototipado de aplicaciones de texto sin dependencia de frameworks pesados: la librería `ctranslate2` permite cargar el modelo con pocas dependencias (junto con `transformers` para el tokenizador).

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| FLORES-200 devtest (en-uk, primeras 400 frases, greedy, CPU auto) | BLEU | 25,58 |
| FLORES-200 devtest (en-uk, primeras 400 frases, greedy, CPU auto) | chrF | 55,63 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,9 GB en `bfloat16`, por lo que se necesita aproximadamente esa cantidad de memoria para cargar los pesos completos (más overhead de activaciones y KV cache). No se dispone de estimaciones para cuantizaciones menores (int8, int4) en este repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño (~24 GB en bf16), serían necesarias GPUs con al menos 24 GB de VRAM (por ejemplo, A100 40GB/80GB, H100, RTX 3090/4090 de 24 GB) para cargar los pesos completos, aunque no se confirma en la documentación.
- Cabe en consumer GPU: potencialmente en GPUs de 24 GB (RTX 3090, RTX 4090) en bfloat16, pero no está confirmado en la información disponible.
- Opciones de despliegue: CTranslate2 (librería `ctranslate2`), con `device="auto"` y `compute_type="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible. La evaluación se realizó en CPU con decodificación greedy sobre 400 frases, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-4-12b-it-ct2 | ~12B | no disponible | apache-2.0 | CTranslate2 (bf16) | Solo texto; sin visión ni audio |
| google/gemma-4-12B-it | ~12B | no disponible | apache-2.0 (según repo) | no disponible | Modelo base original; incluye visión y audio |
| Otros modelos de 12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Gemma 4, podrían heredarse sesgos del modelo base, pero no se documentan.
- Riesgo de alucinación: no se documenta; como todo LLM de generación de texto, existe riesgo de generar contenido incorrecto.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada. El soporte multilingüe se declara de forma genérica, sin lista de idiomas; la única evaluación publicada es en-uk.
- Restricciones de licencia: la licencia del repositorio es Apache 2.0, pero el autor advierte de que las condiciones de uso y licencia del modelo original (`google/gemma-4-12B-it`) son aplicables a esta conversión. Es necesario revisar la licencia del modelo base antes de uso comercial.
- Capacidades multimodales ausentes: los pesos de visión y audio no están incluidos; no se debe usar este artefacto para tareas de imagen o audio.
- Cuantización única: solo se publica `bfloat16`; no hay versiones int8 o int4 en este repositorio, lo que limita el despliegue en hardware con menos de ~24 GB de memoria.
- Conversión de terceros: el repositorio lo publica CTranslate2HQ, no Google; la fidelidad respecto al modelo original no está verificada más allá de la evaluación FLORES-200 reportada.
- Repositorio con pocas descargas (35) y 0 likes en el momento de la consulta, lo que indica baja adopción y poca validación comunitaria.
- Fecha de creación del repositorio: 2026-12-24; verificar compatibilidad con versiones de CTranslate2 y transformers indicadas (4.9.5 y 5.27.1).

## Enlaces

- Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-4-12b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
- Paper FLORES-200: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
