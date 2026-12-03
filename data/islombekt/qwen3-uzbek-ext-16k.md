# IslombekT/qwen3-uzbek-ext-16k

## Resumen

qwen3-uzbek-ext-16k es una extensión del tokenizador de Qwen3 desarrollada por IslombekT que añade 16.000 tokens específicos para uzbeko (en escritura latina, cirílica y latina reformada) al vocabulario original del modelo. El objetivo es reducir el coste de tokenización del uzbeko, un idioma con una cobertura limitada en los tokenizadores multilingües de propósito general, sin degradar el rendimiento en inglés ni romper la compatibilidad con los identificadores de token originales de Qwen3.

La extensión mantiene intactos los 151.669 identificadores de Qwen3 (incluidos los tokens especiales de chat y tool calling) y añade los nuevos tokens en el rango 151.669-167.668. Según la model card, el tokenizador resultante necesita un 47% menos de tokens para texto en uzbeko, con una media de 1,927 tokens por palabra frente a los 3,633 del tokenizador original.

El recurso es relevante para quienes quieran adaptar modelos Qwen3 al uzbeko mediante continued pretraining: la model card incluye un experimento con Qwen3-0.6B-Base que muestra mejoras de bits por byte en uzbeko (especialmente en cirílico, -5,7%) manteniendo el inglés prácticamente estable. No se trata de un modelo de lenguaje, sino de un tokenizador con instrucciones de integración y resultados de validación empírica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (extensión del tokenizador de Qwen3) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo Qwen3 base) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Uzbeko (latino, cirílico, latino reformado); compatible con el resto de idiomas de Qwen3 |
| Licencia | Apache 2.0 |
| Formato de pesos | Tokenizador (tokenizer.json, merges, vocabulario); incluye new_tokens.json |

## Arquitectura y entrenamiento

El tokenizador se construye continuando el algoritmo BPE sobre las piezas propias de Qwen3, aplicado a texto en uzbeko. De este modo, cada nueva fusión (merge) corresponde a una transición que el tokenizador de Qwen3 ya alcanza, lo que garantiza compatibilidad con el vocabulario original. Los nuevos tokens ocupan los identificadores 151.669-167.668 y no alteran ninguno de los 151.669 identificadores originales, incluidos los tokens especiales de chat y tool calling.

La model card documenta un experimento de continued pretraining con Qwen3-0.6B-Base: 538 pasos de 32.768 tokens, entrenando solo los embeddings y las dos capas inferiores y superiores. Los nuevos embeddings se inicializan como la media de las piezas de Qwen3 que reemplazan. Los resultados muestran mejoras de bits por byte de -4,4% en latino, -2,7% en latino reformado, -5,7% en cirílico y -2,9% en texto mixto, con una media uzbeka de -1,6%; el inglés en WikiText-2 mejora ligeramente (-1,0%). El texto de web latino empeora un +4,4%, atribuido a la falta de estandarización de apóstrofos antes de tokenizar. El autor advierte que una sola ejecución por configuración y recomienda mezclar texto en inglés durante el entrenamiento.

## Capacidades

- Tokenización eficiente de uzbeko en tres sistemas de escritura: latino, cirílico y latino reformado.
- Reducción del número de tokens por palabra de 3,633 a 1,927 de media (un 47% menos).
- Compatibilidad total con los identificadores de Qwen3, incluidos los tokens especiales de chat y tool calling.
- Integración con modelos Qwen3 mediante `resize_token_embeddings` e inicialización de nuevos embeddings a partir de las piezas originales.
- No es un modelo generativo: no realiza generación de texto, razonamiento ni tool calling por sí mismo; habilita esas capacidades en modelos Qwen3 tras el continued pretraining.
- Soporte para pipelines de adaptación lingüística de modelos Qwen3 al uzbeko.

## Casos de uso

- Adaptación de Qwen3 al uzbeko: usar el tokenizador como base para continued pretraining de modelos Qwen3 (0.6B, 4B, 8B, etc.) sobre corpus en uzbeko, reduciendo el coste computacional por la menor longitud de secuencia.
- Reducción de costes de inferencia en produccion: al necesitar un 47% menos de tokens para el mismo texto en uzbeko, disminuye el coste por consulta y se amplía el contexto efectivo disponible en modelos Qwen3 desplegados.
- Procesamiento de corpus uzbeko multiescritura: normalización y tokenización de documentos que mezclan latino, cirílico y latino reformado, frecuente en administración pública y medios de Uzbekistán.
- Fine-tuning supervisado en uzbeko: emplear el tokenizador en tareas de clasificación, extracción de información o resumen sobre textos uzbekos con modelos Qwen3 ajustados.
- Chatbots y asistentes en uzbeko: integrar el tokenizador en modelos Qwen3 con capacidad de tool calling, preservando los tokens especiales de chat intactos.
- Investigación en tokenización multilingüe: usar el recurso como referencia para estudiar el impacto de la extensión de vocabulario en lenguas de bajos recursos, con métricas de tokens por palabra y bits por byte documentadas.
- Despliegue en entornos con GPU limitada: la reducción de tokens permite procesar más texto por ventana de contexto en GPUs de gama media al servir modelos Qwen3 pequeños.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son métricas de tokenización y bits por byte del experimento con Qwen3-0.6B-Base.

| Metrica | Qwen3 | ext-16k | Cambio |
|---|---|---|---|
| Tokens/palabra, web latino | 3,199 | 2,006 | -37,3% |
| Tokens/palabra, latino | 3,518 | 1,815 | -48,4% |
| Tokens/palabra, latino reformado | 3,103 | 1,829 | -41,1% |
| Tokens/palabra, cirílico | 4,509 | 1,972 | -56,3% |
| Tokens/palabra, mixto | 3,838 | 2,014 | -47,5% |
| Tokens/palabra, media | 3,633 | 1,927 | -47,0% |

| Bits por byte (Qwen3-0.6B-Base, 538 pasos) | Qwen3 | ext-16k | Cambio |
|---|---|---|---|
| Web latino | 1,4925 | 1,5576 | +4,4% |
| Latino | 1,1624 | 1,1111 | -4,4% |
| Latino reformado | 1,4707 | 1,4303 | -2,7% |
| Cirílico | 0,6799 | 0,6411 | -5,7% |
| Mixto | 0,9968 | 0,9675 | -2,9% |
| Inglés (WikiText-2) | 1,3172 | 1,3046 | -1,0% |
| Media uzbeka | 1,1605 | 1,1415 | -1,6% |

## Requisitos de hardware

- El tokenizador en sí no requiere GPU; su uso es en CPU y con overhead despreciable.
- El coste de hardware corresponde al continued pretraining posterior: el experimento documentado se ejecutó en una T4 (149 min con tokenizador Qwen3, 164 min con ext-16k para 538 pasos de 32.768 tokens).
- Para entrenar modelos mayores (4B, 8B) se recomienda A100 40/80 GB u H100; para 0.6B-1.7B, RTX 4090 o A10G son suficientes con gradient checkpointing.
- Inferencia tras la adaptación: depende del modelo Qwen3 base y su cuantización (GGUF, AWQ, GPTQ); el tokenizador es compatible con vLLM, llama.cpp, Ollama y TGI al mantener el vocabulario de Qwen3.
- La reducción del 47% en tokens por palabra implica menor longitud de secuencia y, por tanto, mayor throughput y menor uso de memoria de activaciones en inferencia con texto uzbeko.

## Comparativa con modelos similares

| Recurso | Tipo | Idiomas | Tokens añadidos | Compatibilidad Qwen3 | Licencia |
|---|---|---|---|---|---|
| qwen3-uzbek-ext-16k | Extensión de tokenizador | Uzbeko | 16.000 | Total (IDs 0-151.668 intactos) | Apache 2.0 |
| Tokenizador Qwen3 original | Tokenizador base | Multilingüe | 0 | N/A | Apache 2.0 |
| Otros tokenizadores específicos de uzbeko | No disponible | Uzbeko | No disponible | No disponible | No disponible |

No se dispone de información sobre otras extensiones de tokenizador para uzbeko en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona por sí mismo; requiere continued pretraining sobre un modelo Qwen3.
- El texto de web latino empeora un +4,4% en bits por byte, probablemente por la falta de estandarización de apóstrofos (', ', ʻ) antes de tokenizar; el autor lo señala como hipótesis no probada.
- Los nuevos tokens se aprendieron de texto que usa el apóstrofo ʻ, por lo que palabras con otros marcadores no los aprovechan.
- Los resultados de continued pretraining provienen de una sola ejecución por configuración (sin intervalos de confianza) y con un modelo pequeño (0.6B); no está garantizado que se trasladen a modelos mayores.
- Ambas ejecuciones perdieron algo de inglés; se recomienda mezclar texto en inglés durante el entrenamiento.
- La versión v1.0 sobrescribía cuatro tokens especiales de Qwen3 (tool_response y think); debe usarse v1.1 para modelos de chat o thinking.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del modelo Qwen3 base y de los datos de continued pretraining.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (Digitaluz/uzbek-language-corpus) está bajo ODC-By v1.0, que exige atribución.
- No se han publicado evaluaciones en tareas downstream (comprensión, generación, código) para el modelo adaptado.

## Enlaces

- Hugging Face: https://huggingface.co/IslombekT/qwen3-uzbek-ext-16k
- Tokenizador base Qwen3: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Corpus uzbeko (Digitaluz): https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Repositorio Qwen3 (referencia): https://github.com/QwenLM/Qwen3
