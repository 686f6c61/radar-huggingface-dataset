# CTranslate2HQ/gemma-3-12b-it-ct2

## Resumen

CTranslate2HQ/gemma-3-12b-it-ct2 es una conversión al formato CTranslate2 del modelo google/gemma-3-12b-it, un modelo de lenguaje de 12.000 millones de parámetros desarrollado por Google. La conversión ha sido realizada por la organización CTranslate2HQ y cuantiza los pesos a bfloat16 para su uso con la librería CTranslate2, orientada a inferencia eficiente en CPU y GPU. Solo se ha convertido el modelo de texto: los pesos de visión del Gemma 3 original no están incluidos.

El modelo base, Gemma 3 12B IT, es un transformer decoder-only ajustado para instrucciones, con soporte multilingüe y una ventana de contexto amplia. Esta conversión resulta relevante para desarrolladores que necesitan desplegar el modelo con CTranslate2, un runtime optimizado para traducción automática y generación de texto que ofrece menor huella de memoria y mayor throughput que las implementaciones estándar de PyTorch, especialmente en entornos de producción con recursos limitados.

La ficha se basa en la información disponible en el repositorio de Hugging Face; los datos no presentes en la model card se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 12B IT) |
| Parametros totales | 12.000 millones (12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (segun la model card) |
| Idiomas soportados | Multilingue (segun tags del repositorio) |
| Licencia | Gemma (terminos de la licencia Gemma de Google) |
| Formato de pesos | CTranslate2 (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 12B IT, un transformer decoder-only de 12.000 millones de parámetros desarrollado por Google y ajustado para instrucciones (IT, instruction-tuned). La conversión a CTranslate2 mantiene la arquitectura del modelo original pero transforma los pesos al formato binario propio de CTranslate2 con cuantización bfloat16. Según la model card, solo se convierte el modelo de texto; los pesos de visión del Gemma 3 original no están incluidos en este repositorio.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión se realizó con CTranslate2 4.9.4 y transformers 5.27.1, según indica la model card. El repositorio ocupa 23,6 GB, coherente con pesos en bfloat16 de un modelo de 12B parámetros.

## Capacidades

- Generación de texto conversacional en modo instrucciones (pipeline text-generation).
- Soporte multilingüe, según los tags del repositorio y el ejemplo de traducción inglés-ucraniano incluido en la model card.
- Traducción automática: la model card incluye una evaluación en FLORES-200 (en-uk) con resultados de BLEU y chrF.
- No se documentan en la información disponible capacidades de visión (los pesos de visión no están incluidos en esta conversión).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso específicas de esta conversión.
- No se documenta un modo de razonamiento (thinking mode) en la información disponible.

## Casos de uso

- Traducción automática en producción: el modelo puede integrarse en pipelines de traducción mediante CTranslate2, aprovechando su runtime optimizado. La evaluación en FLORES-200 (en-uk, BLEU 28,96, chrF 57,72) indica un rendimiento razonable para traducción de calidad media.
- Generación de texto conversacional en CPU: CTranslate2 permite ejecutar el modelo en entornos sin GPU dedicada, lo que lo hace adecuado para servicios de chat o asistentes desplegados en infraestructura convencional.
- Procesamiento por lotes (batch) de textos: la API `generate_batch` de CTranslate2 facilita el procesamiento de múltiples solicitudes en paralelo, útil para tareas de resumen, clasificación o generación masiva de contenido.
- Servicios de atención al cliente multilingües: el soporte multilingüe del modelo base permite gestionar conversaciones en varios idiomas con un único despliegue.
- Integración en pipelines de CI/CD para generación de documentación o mensajes de commit: el modelo puede invocarse desde scripts Python con la librería ctranslate2, sin necesidad de infraestructura GPU.
- Evaluación comparativa de runtimes: este repositorio sirve como referencia para medir el rendimiento de CTranslate2 frente a otras implementaciones (vLLM, llama.cpp) con el mismo modelo base.

## Benchmarks y rendimiento

La model card incluye una única evaluación:

| Benchmark | Configuracion | Resultado |
|---|---|---|
| FLORES-200 devtest (en-uk) | Primeras 400 frases, decodificacion greedy | BLEU 28,96; chrF 57,72 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) para esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 23,6 GB en bfloat16, por lo que se requiere memoria suficiente para cargar los pesos (aproximadamente 24 GB en GPU o RAM).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo (12B en bfloat16), cabría esperar que requiera GPUs con al menos 24 GB de VRAM (por ejemplo, A100, H100 o RTX 4090), aunque este dato no está confirmado en la model card.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño de pesos sugiere que una RTX 4090 (24 GB) podría ser el límite mínimo.
- Opciones de despliegue: CTranslate2 (librería principal), con soporte para CPU y GPU mediante `device="auto"` y `compute_type="auto"`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CTranslate2HQ/gemma-3-12b-it-ct2 | 12B | No disponible | Gemma | CTranslate2 (bfloat16) | Conversion solo texto, sin vision |
| google/gemma-3-12b-it | 12B | No disponible en esta ficha | Gemma | Safetensors (original) | Modelo base original, incluye vision |
| Otras conversiones CTranslate2 de modelos 12B | No disponible | No disponible | Variable | CTranslate2 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone en la información proporcionada de datos de rendimiento comparativo con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Solo se incluye el modelo de texto: los pesos de visión del Gemma 3 original no están presentes, por lo que no se pueden realizar tareas de visión.
- La licencia Gemma de Google impone restricciones de uso comercial; es necesario revisar los términos completos de la licencia Gemma antes de desplegar el modelo en producción.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar información incorrecta o inventada; no se documentan mecanismos de mitigación específicos en la información disponible.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no está indicada en la model card; el soporte multilingüe se menciona en los tags pero no se detallan los idiomas cubiertos ni su calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente sin validación comunitaria extensa.
- La cuantización bfloat16 no reduce significativamente el tamaño frente al modelo original; para despliegues con menos memoria sería necesario generar cuantizaciones adicionales (int8, int4) con CTranslate2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CTranslate2HQ/gemma-3-12b-it-ct2
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
