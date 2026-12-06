# jordimas/translategemma-27b-it-ct2

## Resumen

TranslateGemma 27B IT CT2 es la conversión a CTranslate2 del modelo google/translategemma-27b-it, un modelo de traducción automática neuronal construido sobre la arquitectura Gemma 3 y especializado en traducción multilingüe. La conversión la firma jordimas y mantiene los pesos en bfloat16, es decir, la precisión original sin cuantización adicional. Solo se ha convertido el submodelo de texto: los pesos de visión del modelo original no están incluidos en este repositorio.

El interés de esta ficha radica en que ofrece una vía de despliegue en producción con CTranslate2, un runtime de inferencia optimizado para CPU y GPU que reduce el consumo de memoria y mejora el throughput respecto a transformers en muchos escenarios. El repositorio ocupa 54,1 GB, coherente con un modelo de 27 000 millones de parámetros en bf16 (aproximadamente 2 bytes por parámetro), y requiere CTranslate2 4.9.2 o superior.

Al tratarse de una conversión de un modelo base de Google, la licencia aplicable es la Gemma Terms of Use, no una licencia de código abierto permisiva. Esto condiciona el uso comercial y debe revisarse antes de integrar el modelo en un producto. La model card no detalla la longitud de contexto, los idiomas exactos soportados ni los datos de entrenamiento; esos datos deben consultarse en la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3 (según modelo base; no detallado en la model card de la conversión) |
| Parametros totales | 27 000 millones (derivado del nombre y del tamaño del repo; no confirmado explícitamente en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos originales); int8 e int8_float16 disponibles en tiempo de ejecución vía CTranslate2 |
| Idiomas soportados | multilingüe (lista concreta no disponible en esta model card; remite al modelo original) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | CTranslate2 (modelo convertido); no incluye pesos de visión |

## Arquitectura y entrenamiento

La model card de esta conversión no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Se sabe que el modelo base es google/translategemma-27b-it, construido sobre Gemma 3, y que la conversión se realizó con la herramienta ct2-transformers-converter usando cuantización bfloat16, con CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1. El proceso elimina los pesos de visión y conserva únicamente el submodelo de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en esta model card. Para cualquier dato de entrenamiento o arquitectura detallada, hay que remitirse a la documentación de google/translategemma-27b-it.

## Capacidades

- Traducción automática multilingüe: el pipeline declarado es translation y el modelo acepta pares de códigos de idioma origen y destino en el prompt (por ejemplo, en a uk).
- Traducción de texto plano con plantilla de chat específica que incluye source_lang_code y target_lang_code.
- Soporte de generación por lotes (generate_batch) en CTranslate2, útil para procesar grandes volúmenes de segmentos.
- Ejecución en CPU y GPU mediante el parámetro device="auto" de CTranslate2.
- Posibilidad de reducir memoria con compute_type="int8" o "int8_float16" a costa de cierta pérdida de precisión.
- Capacidades de visión: no incluidas en esta conversión (los pesos de visión no se han convertido).
- Tool calling, agentes, modo thinking o audio: no documentados en la model card de esta conversión.

## Casos de uso

- Traducción por lotes de documentación técnica: el modelo puede procesar lotes de segmentos con generate_batch y códigos de idioma explícitos, lo que encaja en pipelines de localización que necesitan throughput alto en CPU o GPU.
- Localización de sitios web y aplicaciones: integrado en un servicio de traducción que recibe segmentos con idioma origen y destino, el modelo devuelve texto traducido en una sola pasada, sin necesidad de ingeniería de prompt compleja.
- Traducción de subtítulos y transcripciones: al aceptar segmentos cortos con códigos de idioma, se puede encadenar con sistemas de ASR para generar subtítulos multilingües.
- Servicio de traducción autoalojado: al ejecutarse con CTranslate2 en hardware propio, permite ofrecer traducción sin depender de APIs externas, con control sobre los datos.
- Traducción de correspondencia y atención al cliente: para respuestas multilingües en entornos donde se requiere confidencialidad y despliegue on-premise.
- Evaluación e investigación en traducción automática: al ser una conversión fiel en bf16, sirve para reproducir resultados del modelo original con un runtime alternativo y comparar latencias y calidades.

## Benchmarks y rendimiento

La model card proporciona una única medición: traducción inglés a ucraniano sobre FLORES-200 devtest (primeras 400 frases, decodificación greedy), cargando esta conversión con compute_type="int8".

| Benchmark | Metrica | Este modelo (CT2, int8) | Modelo original (bf16, transformers) |
|---|---|---|---|
| FLORES-200 en-uk devtest (400 frases, greedy) | BLEU | 21,52 | 22,05 |
| FLORES-200 en-uk devtest (400 frases, greedy) | chrF | 54,09 | 54,28 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan aproximadamente 54 GB, por lo que la inferencia en bf16 requiere alrededor de 54 GB de memoria más overhead.
- Con compute_type="int8" la memoria se reduce de forma significativa (aproximadamente la mitad o menos, según la implementación de CTranslate2), a costa de precisión (BLEU 21,52 frente a 22,05 en el test citado).
- GPU recomendadas: para bf16, GPU con 80 GB como A100 o H100. Para int8, GPU de 40-48 GB como A100 40 GB o L40S pueden ser suficientes, aunque no se confirma en la model card.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) en bf16; en int8 podría ser ajustado pero no está confirmado.
- Despliegue: CTranslate2 (versión 4.9.2 o superior) con device="auto" o "cuda"/"cpu"; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jordimas/translategemma-27b-it-ct2 | 27 000 M (derivado) | no disponible | CTranslate2 (bf16) | Gemma Terms of Use | Solo texto; conversión con runtime CT2 |
| google/translategemma-27b-it | 27 000 M (derivado) | no disponible | safetensors (transformers) | Gemma Terms of Use | Modelo original, incluye visión |
| Otros modelos de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: no es una licencia de código abierto permisiva; el uso comercial está sujeto a condiciones específicas que deben revisarse.
- Solo texto: los pesos de visión del modelo original no están incluidos, por lo que no se puede usar para tareas multimodales.
- Precisión reducida con int8: el propio autor documenta una caída de BLEU (21,52 frente a 22,05) y chrF (54,09 frente a 54,28) en el test citado.
- Riesgo de alucinación y errores de traducción: no se documentan evaluaciones de sesgo ni de fidelidad en dominios especializados.
- Idiomas soportados: la lista concreta no está en esta model card; debe consultarse el modelo original antes de asumir cobertura para un par de idiomas.
- Longitud de contexto no documentada: limita la planificación de cargas con documentos largos.
- Dependencia de CTranslate2 4.9.2 o superior: versiones anteriores no cargarán el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/translategemma-27b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
