# CTranslate2HQ/translategemma-4b-it-ct2

## Resumen

TranslateGemma 4B IT CT2 es la conversión a CTranslate2 del modelo google/translategemma-4b-it, un modelo especializado en traducción automática desarrollado por Google sobre la arquitectura Gemma 3. Esta versión, publicada por CTranslate2HQ, mantiene los pesos en bfloat16 (la precisión original, sin cuantización adicional) y conserva únicamente el componente de texto, descartando los pesos de visión del modelo original. Está pensada para despliegues de inferencia eficientes con la librería CTranslate2, ampliamente usada en pipelines de traducción en producción.

El modelo resuelve el problema de la traducción multilingüe de alta calidad con un modelo de 4.000 millones de parámetros, un tamaño que permite ejecutarlo en hardware relativamente modesto comparado con alternativas de mayor escala. Su formato CTranslate2 ofrece ventajas de rendimiento y menor consumo de memoria frente a la inferencia directa con Transformers, manteniendo una calidad prácticamente idéntica: en la evaluación inglés-ucraniano sobre FLORES-200 devtest, la conversión obtiene un BLEU de 23,30 frente al 23,46 del original en bf16.

Es relevante para equipos que ya trabajan con CTranslate2 o que necesitan integrar traducción neuronal en servicios con requisitos estrictos de latencia y memoria. La licencia Gemma de Google impone condiciones específicas de uso que deben revisarse antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), solo componente de texto |
| Parametros totales | 4.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos originales); int8 e int8_float16 soportados en inferencia via CTranslate2 |
| Idiomas soportados | multilingue (lista concreta no disponible en la informacion proporcionada) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | CTranslate2 (CT2); requiere CTranslate2 >= 4.9.2 |

## Arquitectura y entrenamiento

El modelo base es google/translategemma-4b-it, construido sobre la arquitectura Gemma 3 en su variante de 4.000 millones de parámetros, especializada para traducción mediante ajuste de instrucciones (IT, instruction-tuned). El modelo original incluye capacidades multimodales (visión), pero esta conversión a CTranslate2 incluye exclusivamente los pesos del modelo de texto, por lo que la funcionalidad de imagen no está disponible.

La conversión se realizó con la herramienta ct2-transformers-converter manteniendo la cuantización bfloat16, es decir, sin pérdida de precisión respecto al original. Se emplearon CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Traducción automática multilingüe con control explícito de idioma de origen y destino mediante códigos ISO en la plantilla de chat (`source_lang_code`, `target_lang_code`).
- Generación de texto condicionada por plantilla de chat con roles de usuario/asistente.
- Inferencia eficiente en CPU y GPU mediante CTranslate2, con soporte de `compute_type` automático, bfloat16, int8 e int8_float16.
- Procesamiento por lotes (`generate_batch`) para servir múltiples peticiones de traducción de forma concurrente.
- Decodificación greedy (`sampling_topk=1`) y control de longitud máxima de salida.
- Capacidades de visión: no disponibles en esta conversión (pesos de imagen no incluidos).
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede integrarse como paso de traducción automática en flujos de publicación de documentación multilingüe, procesando lotes de cadenas con `generate_batch` y control explícito de idioma origen/destino.
- Localización de interfaces de producto: servir traducciones de cadenas de UI en tiempo casi real desde un servicio CTranslate2, con cuantización int8 para reducir memoria en instancias compartidas.
- Traducción de atención al cliente multilingüe: normalizar mensajes entrantes de usuarios a un idioma común antes de pasarlos a un sistema de clasificación o enrutamiento, aprovechando el control de códigos de idioma por petición.
- Subtitulado y transcripción multilingüe: traducir segmentos de texto procedentes de sistemas ASR (reconocimiento automático del habla) en lotes, con baja latencia gracias a la inferencia optimizada de CTranslate2.
- Enriquecimiento de corpus y datasets: traducción masiva de textos para investigación lingüística o construcción de datasets paralelos, con evaluación de calidad mediante BLEU/chrF sobre FLORES-200.
- Servicio de traducción on-premise: despliegue en infraestructura propia sin dependencia de APIs externas, adecuado para organizaciones con requisitos de soberanía de datos, usando CPU con int8 o GPU con int8_float16.
- Traducción dentro de aplicaciones de escritorio o edge: el tamaño de 4B en bfloat16 (repo de 7,8 GB) permite despliegues en estaciones de trabajo con GPU de consumo, integrando CTranslate2 como librería embebida.

## Benchmarks y rendimiento

Evaluación de traducción inglés-ucraniano sobre FLORES-200 devtest (primeras 400 frases, decodificación greedy):

| Metrica | CT2 bf16 (esta conversion) | Original bf16 (transformers) |
|---|---|---|
| BLEU | 23,30 | 23,46 |
| chrF | 53,34 | 53,44 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 8-9 GB para pesos e inferencia (el repositorio ocupa 7,8 GB); con int8 o int8_float16 se reduce aproximadamente a la mitad.
- GPU recomendadas: A100, H100 o L40S para alto throughput en producción; RTX 4090, RTX 3090 o A10G para despliegues de menor escala.
- GPU de consumo: cabe en tarjetas con 12 GB o más en bfloat16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); en int8 puede ajustarse en GPUs de 8 GB.
- CPU: viable con cuantización int8, aunque con mayor latencia; adecuado para volúmenes moderados.
- Opciones de despliegue: CTranslate2 (librería Python nativa), con servidor propio; no se indica soporte directo de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del tipo de cómputo elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TranslateGemma 4B IT CT2 (este) | ~4B | no disponible | CTranslate2 | Gemma | Solo texto; optimizado para inferencia CT2 |
| google/translategemma-4b-it | ~4B | no disponible | safetensors (transformers) | Gemma | Modelo original con visión; referencia de calidad (BLEU 23,46) |
| NLLB-200 (variantes 1.3B/3.3B) | 1,3B / 3,3B | no disponible | safetensors, CT2 | CC-BY-NC | Modelo de traducción de Meta; licencia no comercial en varias variantes |

La comparación con NLLB-200 se ofrece como referencia de categoría (traducción neuronal multilingüe de tamaño similar); no se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el modelo de texto: no dispone de capacidades de visión presentes en el modelo original.
- Licencia Gemma Terms of Use: impone condiciones específicas para uso comercial y redistribución; es obligatorio revisarlas antes de desplegar en producción.
- Riesgo de alucinación y de traducciones incorrectas en dominios especializados o pares de idiomas poco representados; no se dispone de evaluación por par de idiomas más allá de inglés-ucraniano.
- La lista completa de idiomas soportados no está disponible en la información proporcionada; debe consultarse la model card del modelo original.
- La cuantización int8 o int8_float16 reduce el uso de memoria pero puede degradar la calidad de traducción; el autor advierte de "cierto coste en precisión".
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no son compatibles.
- Longitud de contexto no documentada en esta conversión; conviene validar el comportamiento con textos largos antes de usarla en producción.
- Sesgos conocidos: no documentados en la información disponible; heredables del modelo base y de sus datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/translategemma-4b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-4b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
