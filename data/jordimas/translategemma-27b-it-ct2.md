# jordimas/translategemma-27b-it-ct2

## Resumen

TranslateGemma 27B IT CT2 es la conversión a CTranslate2 del modelo google/translategemma-27b-it, un modelo especializado en traducción automática desarrollado por Google sobre la arquitectura Gemma 3. Esta versión, publicada por el usuario jordimas, mantiene los pesos en bfloat16 (sin cuantización) y descarta los pesos de visión del modelo original, conservando únicamente la torre de texto. El resultado es un artefacto de 54,1 GB optimizado para inferencia eficiente mediante el runtime de CTranslate2.

El modelo resuelve el problema de la traducción automática multilingüe de alta calidad con un modelo de 27 000 millones de parámetros, ofreciendo una alternativa a los servicios de traducción propietarios que puede desplegarse en infraestructura propia. Su relevancia radica en que combina la calidad de un modelo grande de Google con un formato de pesos (CTranslate2) pensado para producción: menor latencia, soporte de cuantización int8 en tiempo de ejecución y despliegue sin dependencia de frameworks de transformers completos.

La ficha se centra en esta conversión concreta: un modelo de traducción texto-a-texto, con contexto heredado del modelo base Gemma 3, licencia Gemma y soporte multilingüe. No incluye visión y requiere CTranslate2 >= 4.9.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), solo torre de texto |
| Parametros totales | 27 000 millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (pesos publicados); int8 e int8_float16 en tiempo de ejecucion via CTranslate2 |
| Idiomas soportados | multilingue (lista concreta no disponible; consultar model card original) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (directorio de modelo CT2), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base google/translategemma-27b-it es un transformer decoder-only de la familia Gemma 3, especializado mediante ajuste fino para traducción automática. Esta conversión a CTranslate2 preserva la precisión original en bfloat16 y elimina los pesos de visión, por lo que el artefacto resultante contiene solo el modelo de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La innovación técnica de esta publicación es la conversión a CTranslate2, un runtime de inferencia que aplica optimizaciones de bajo nivel (fusión de operadores, gestión de memoria, soporte de cuantización dinámica) y que permite ejecutar el modelo con `compute_type="int8"` o `int8_float16` en GPU para reducir el consumo de memoria a costa de una ligera pérdida de precisión. La conversión se realizó con CTranslate2 4.9.2 y transformers 5.25.1 mediante `ct2-transformers-converter`.

## Capacidades

- Traducción automática texto-a-texto entre pares de idiomas multilingües, con códigos de idioma de origen y destino especificados en el mensaje.
- Generación de texto condicionada por plantilla de chat (`apply_chat_template`), con estructura de mensajes que incluye `source_lang_code`, `target_lang_code` y el texto a traducir.
- Soporte multilingüe heredado del modelo base; la lista exacta de idiomas debe consultarse en la model card original.
- Inferencia por lotes (`generate_batch`) para procesar múltiples segmentos en paralelo.
- Decodificación greedy (`sampling_topk=1`) y control de longitud máxima de salida.
- No incluye capacidades de visión en esta conversión.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías entre idiomas europeos con un único pase, aprovechando su especialización en traducción y su contexto amplio para mantener coherencia terminológica en párrafos largos.
- Localización de interfaces de software: integrado en un pipeline de CI/CD mediante CTranslate2, permite traducir cadenas de recursos (JSON, YAML) de forma por lotes con `generate_batch`, reduciendo el coste frente a APIs propietarias.
- Traducción de contenido editorial y prensa: adecuado para volúmenes medios de texto donde se requiere calidad alta y control sobre la infraestructura, con la posibilidad de ajustar `compute_type` a int8 para abaratar el coste por token.
- Subtitulado y transcripción multilingüe: combinado con un sistema de ASR, el modelo traduce segmentos cortos de forma secuencial; su naturaleza texto-a-texto y la decodificación greedy favorecen la reproducibilidad.
- Traducción de correspondencia y atención al cliente: permite procesar conversaciones multi-turno traduciendo cada mensaje con el contexto de idioma explícito, desplegable en servidores propios para cumplir requisitos de residencia de datos.
- Investigación en traducción automática: sirve como referencia de 27B parámetros en formato CTranslate2 para comparar latencia y calidad (BLEU/chrF) frente a modelos más pequeños o cuantizados, con resultados reproducibles en FLORES-200.

## Benchmarks y rendimiento

La model card de esta conversión reporta una evaluación en FLORES-200 devtest (primeras 400 frases, decodificación greedy) para inglés a ucraniano:

| Metrica | Este modelo (int8) | Original bf16 (transformers) |
|---|---|---|
| BLEU | 21,52 | 22,05 |
| chrF | 54,09 | 54,28 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Los pesos en bfloat16 ocupan aproximadamente 54 GB, por lo que la inferencia en bf16 requiere al menos una GPU con 80 GB (A100 80GB, H100 80GB) o reparto en múltiples GPU.
- Con `compute_type="int8"` el consumo de memoria se reduce sustancialmente (estimación orientativa en torno a 27-30 GB), lo que permite ejecución en una A100 40GB o en configuraciones multi-GPU de consumo.
- Con `compute_type="int8_float16"` en GPU se reduce aún más el uso de memoria, a costa de precisión.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) en bf16; en int8 podría requerir reparto o no ser viable en una sola tarjeta de 24 GB.
- Opciones de despliegue: CTranslate2 (runtime nativo, requisito >= 4.9.2), con integración vía Python (`ctranslate2.Generator`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jordimas/translategemma-27b-it-ct2 | ~27B | no disponible | CTranslate2 | Gemma | Conversion texto, sin vision, bf16 |
| google/translategemma-27b-it | ~27B | no disponible | transformers (safetensors) | Gemma | Modelo original con vision |
| Modelos de traduccion especializados de menor tamano (p. ej. familia NLLB o M2M) | no disponible | no disponible | varios | varias | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha convertido la torre de texto; las capacidades de visión del modelo original no están disponibles.
- Los sesgos del modelo base Gemma 3 pueden propagarse a las traducciones; no se documenta una evaluación de sesgos específica para esta conversión.
- Riesgo de alucinación y de traducciones infieles en textos ambiguos, dominios muy especializados o idiomas con pocos recursos.
- La licencia Gemma Terms of Use impone restricciones al uso comercial y obligaciones de atribución; debe revisarse antes de desplegar en producción.
- La cuantización int8 introduce una pérdida medible de calidad (BLEU 21,52 frente a 22,05 en el par en-uk evaluado).
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no son compatibles.
- El repositorio tiene un tamaño de 54,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- No se documentan limitaciones específicas de longitud de contexto ni de idiomas concretos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordimas/translategemma-27b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
