# jordimas/translategemma-12b-it-ct2

## Resumen

TranslateGemma 12B IT es un modelo de traducción automática desarrollado por Google, construido sobre la arquitectura Gemma 3 y especializado en traducción multilingüe. Este repositorio concreto (`jordimas/translategemma-12b-it-ct2`) es una conversión del modelo original a formato CTranslate2, realizada por el usuario jordimas, manteniendo la precisión original en bfloat16 sin cuantización adicional. La conversión incluye únicamente el modelo de texto: los pesos de visión del Gemma 3 original no están presentes.

El modelo resuelve el problema de la traducción neuronal multilingüe de alta calidad con un único modelo de 12 mil millones de parámetros, evitando la necesidad de mantener pares de modelos especializados por idioma. Su relevancia práctica radica en el formato CTranslate2, que permite despliegues de inferencia eficientes en CPU y GPU con soporte para cuantización int8 e int8_float16, lo que reduce los requisitos de memoria a costa de cierta precisión.

La conversión está pensada para entornos de producción donde se prioriza el rendimiento y la integración con el ecosistema CTranslate2 (usado habitualmente por servidores de traducción como LibreTranslate). Requiere CTranslate2 4.9.2 o superior y hereda la licencia Gemma del modelo base, con las restricciones de uso que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), convertido a CTranslate2 |
| Parametros totales | 12B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (por defecto), int8, int8_float16 |
| Idiomas soportados | multilingue (lista concreta no disponible en la informacion proporcionada) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (directorio de modelo binario) |

## Arquitectura y entrenamiento

El modelo base es `google/translategemma-12b-it`, una variante de Gemma 3 ajustada para traducción. La arquitectura subyacente es un transformer decoder-only con atención por ventanas deslizantes y atención global, característica de la familia Gemma 3, aunque la model card de esta conversión no detalla la configuración exacta de capas, cabezas ni dimensión oculta. La conversión a CTranslate2 preserva la precisión bfloat16 original y no aplica cuantización, por lo que el comportamiento numérico debería ser muy cercano al del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La única innovación técnica documentada en esta conversión es el uso de CTranslate2 como motor de inferencia, que implementa optimizaciones como fusión de operadores, gestión eficiente de memoria y decodificación por lotes. El prompt de uso emplea una plantilla de chat con campos `source_lang_code` y `target_lang_code`, lo que indica que el modelo acepta indicaciones explícitas de idioma origen y destino.

## Capacidades

- Traducción de texto entre idiomas, con indicación explícita de idioma origen y destino mediante la plantilla de chat.
- Soporte multilingüe (la lista concreta de idiomas no está disponible en la información proporcionada).
- Generación de texto condicionada a un par de idiomas, con decodificación greedy o por muestreo (`sampling_topk`).
- Inferencia por lotes mediante `generate_batch` de CTranslate2.
- No incluye capacidades de visión: los pesos multimodales del Gemma 3 original no se han convertido.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Traducción automática en servidores de código abierto: el formato CTranslate2 es el que consumen motores como LibreTranslate, por lo que este repositorio puede integrarse directamente en dichos servidores para ofrecer traducción multilingüe con un único modelo de 12B.
- Traducción por lotes de documentación técnica: la API `generate_batch` permite procesar varios segmentos en paralelo, adecuada para pipelines de localización de manuales y textos largos.
- Servicio de traducción con requisitos de memoria ajustados: la cuantización int8 o int8_float16 reduce el consumo de VRAM/RAM, permitiendo desplegar en GPUs de gama media o en CPU con mayor throughput.
- Traducción de contenido generado por usuarios en plataformas web: el modelo acepta indicación explícita de idioma origen y destino, lo que simplifica el enrutamiento en aplicaciones con detección previa de idioma.
- Evaluación comparativa de motores de traducción: al mantener bfloat16 sin cuantizar, sirve como referencia de calidad frente a variantes cuantizadas del mismo modelo.
- Integración en herramientas de traducción asistida: el modelo puede generar traducciones base que un traductor humano revise, reduciendo el esfuerzo en flujos de postedición.

## Benchmarks y rendimiento

La model card incluye una evaluación de traducción inglés-ucraniano sobre FLORES-200 devtest (primeras 400 frases, decodificación greedy):

| Metrica | Este modelo (CT2, bf16) | Original (transformers, bf16) |
|---|---|---|
| BLEU (en-uk) | 24,06 | 23,88 |
| chrF (en-uk) | 55,81 | 55,66 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 23,6 GB, coherente con pesos en bfloat16 de un modelo de 12B parámetros.
- VRAM estimada en bfloat16: en torno a 24 GB solo para pesos, más memoria para el contexto y el estado de decodificación; se recomienda una GPU con 40 GB o más (A100 40GB, A100 80GB, H100).
- Con `compute_type="int8"`: los pesos se reducen aproximadamente a la mitad (unos 12 GB), lo que permite desplegar en GPUs de 24 GB como la RTX 4090 o la A10G.
- Con `compute_type="int8_float16"` en GPU: reduce memoria respecto a bfloat16 manteniendo parte de la precisión en coma flotante.
- En CPU: viable con int8, aunque el throughput será inferior; CTranslate2 está optimizado para CPU con instrucciones vectoriales.
- Opciones de despliegue: CTranslate2 (Python API), servidores compatibles con CT2 como LibreTranslate; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| jordimas/translategemma-12b-it-ct2 | 12B | no disponible | CTranslate2 | Gemma | Conversión bf16 sin visión |
| google/translategemma-12b-it | 12B | no disponible | safetensors (transformers) | Gemma | Modelo original, incluye visión |
| NLLB-200 (variantes 3.3B/54B) | 3,3B / 54B | no disponible | varios | CC-BY-NC (3.3B) | Modelo de traducción de Meta, licencia no comercial en algunas variantes |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La conversión no incluye los pesos de visión del Gemma 3 original; cualquier caso de uso multimodal no es posible con este repositorio.
- La lista concreta de idiomas soportados no está documentada en esta model card; debe consultarse la del modelo original.
- La cuantización int8 o int8_float16 reduce la precisión de traducción; la propia model card advierte de "cierto coste en precisión".
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados o idiomas de bajos recursos, habitual en modelos de traducción neuronal.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- Requiere CTranslate2 4.9.2 o superior; versiones anteriores no cargarán el modelo.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos web es probable que herede sesgos de género y culturales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jordimas/translategemma-12b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
