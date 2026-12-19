# CTranslate2HQ/gemma-4-12b-it-ct2

## Resumen

Gemma 4 12B IT (CTranslate2) es la conversión al formato CTranslate2 del modelo google/gemma-4-12B-it, publicada por la organización CTranslate2HQ. Se trata de un modelo de generación de texto conversacional de 12.000 millones de parámetros, orientado a instrucciones (variante IT) y con soporte multilingüe, que Google distribuye bajo licencia Apache 2.0. La conversión emplea cuantización bfloat16 y está pensada para su uso con la librería CTranslate2, lo que facilita la inferencia optimizada en CPU y GPU sin necesidad de cargar el modelo original en formato Transformers.

El modelo base Gemma 4 12B IT incluye, según la model card de la conversión, componentes de visión y audio, pero esta conversión de CTranslate2 solo incorpora el modelo de texto: los pesos de visión y audio no están incluidos. El repositorio ocupa 23,9 GB y se ha publicado en diciembre de 2026. Es relevante para desarrolladores que necesitan desplegar un modelo de 12B con inferencia eficiente (cuantización bfloat16, soporte de CTranslate2) en entornos donde Transformers no es la opción más adecuada, por ejemplo, servicios de traducción o generación de texto en producción.

La información disponible sobre esta conversión es escasa: no se detallan arquitectura interna, número exacto de tokens de entrenamiento ni resultados de benchmarks más allá de una evaluación de traducción en FLORES-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-12B-it; conversión CTranslate2) |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 |
| Idiomas soportados | multilingüe (sin lista concreta en la información disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (convertido desde el modelo base en formato Transformers) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base google/gemma-4-12B-it en la documentación proporcionada. La conversión se ha realizado con la herramienta `ct2-transformers-converter` de CTranslate2 (versión 4.9.4) junto con transformers 5.10.0, aplicando cuantización `bfloat16` y copiando los ficheros auxiliares `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `tokenizer.json` y `tokenizer_config.json`. Solo se ha convertido el modelo de texto; los pesos de visión y audio del modelo base no están incluidos.

No se indica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá del propio formato CTranslate2 y la cuantización bfloat16.

## Capacidades

- Generación de texto conversacional en modo instrucciones (variante IT).
- Traducción automática: la model card incluye un ejemplo de traducción inglés-ucraniano y una evaluación en FLORES-200 (en-uk).
- Soporte multilingüe (etiqueta `multilingual`; no se detalla la lista de idiomas).
- Plantilla de chat (`chat_template.jinja`) para formatear conversaciones con roles de usuario y asistente.
- No se documentan capacidades de visión ni audio en esta conversión (los pesos correspondientes no están incluidos).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento (thinking) en la información disponible.

## Casos de uso

- Traducción automática en producción: el modelo se ha evaluado en FLORES-200 (en-uk) con resultados de BLEU 25,58 y chrF 55,63 en decodificación greedy sobre CPU, lo que indica que es utilizable para pipelines de traducción con CTranslate2.
- Generación de texto conversacional en servicios backend: mediante `ctranslate2.Generator` con `device="auto"` y `compute_type="auto"`, se puede integrar en APIs de chat con la plantilla de chat incluida.
- Inferencia en CPU para entornos sin GPU: la conversión CTranslate2 con cuantización bfloat16 está pensada para ejecutarse en CPU (la evaluación publicada se realizó en CPU), lo que permite desplegar el modelo en servidores sin acelerador.
- Procesamiento por lotes (batch): la API `generate_batch` de CTranslate2 permite procesar múltiples peticiones en paralelo, adecuada para tareas de traducción o generación masiva de texto.
- Sistemas multilingües de atención al cliente: al ser un modelo multilingüe con plantilla de chat, puede gestionar conversaciones en varios idiomas, aunque no se documenta la lista concreta de idiomas ni la longitud de contexto.
- Integración en pipelines de traducción existentes con CTranslate2: al ser compatible con la librería CTranslate2, se puede sustituir o complementar modelos de traducción ya desplegados en ese runtime.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FLORES-200 devtest, en-uk, primeras 400 frases | BLEU 25,58; chrF 55,63 | Decodificación greedy, en CPU (`auto`) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 23,9 GB en cuantización bfloat16, por lo que la carga completa de los pesos requiere del orden de esa cifra de memoria (no confirmado en la información disponible).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: CTranslate2 (librería principal, con `ctranslate2.Generator`, `device="auto"` y `compute_type="auto"`); la evaluación publicada se realizó en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-4-12b-it-ct2 | 12B | no disponible | apache-2.0 | CTranslate2 (bfloat16) | Conversión solo texto; evaluación FLORES-200 en-uk |
| google/gemma-4-12B-it | 12B | no disponible | apache-2.0 (según la conversión) | Transformers | Modelo base original; incluye visión y audio según la model card de la conversión |
| Otras alternativas de 12B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La conversión solo incluye el modelo de texto: no incluye los pesos de visión ni de audio del modelo base, por lo que no puede usarse para tareas multimodales.
- No se documenta la longitud de contexto ni la lista concreta de idiomas soportados.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia indicada es apache-2.0, pero la model card remite a la licencia del modelo original google/gemma-4-12B-it, que es la que aplica a esta conversión; conviene verificar los términos del modelo base antes de uso comercial.
- El rendimiento en benchmarks es muy limitado en la información disponible (solo una evaluación de traducción en FLORES-200), por lo que no hay evidencia publicada de rendimiento en razonamiento, código o matemáticas.
- Al ser una conversión de terceros (CTranslate2HQ) y no del autor original, no hay garantía de equivalencia exacta con el modelo base en todas las tareas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-4-12b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
