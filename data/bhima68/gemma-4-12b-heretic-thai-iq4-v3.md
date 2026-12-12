# Bhima68/gemma-4-12B-heretic-thai-IQ4-v3

## Resumen

Gemma 4 12B Heretic Thai IQ4 v3 es una cuantización GGUF del modelo `igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic`, publicada por el usuario Bhima68. Se trata de una versión afinada para escritura creativa en tailandés, derivada de la familia Gemma 4 de Google (12B parámetros, arquitectura transformer densa) y posteriormente "abliterada" o modificada para eliminar restricciones de alineación (de ahí el término "heretic"). Sobre esa base se ha aplicado una cuantización de 4 bits con calibración imatrix específica para tailandés.

El modelo resuelve un nicho muy concreto: generación de ficción y prosa creativa en tailandés en hardware de consumo, sin necesidad de GPU. Su calibración imatrix se generó a partir de un corpus privado de ficción tailandesa (501 chunks), lo que sesga la cuantización hacia el vocabulario y los patrones estilísticos de ese género. Los archivos IQ4_XS (~6,64 GB) e IQ4_NL (~6,98 GB) están pensados para ejecutarse en CPU con llama.cpp o LM Studio.

Es relevante ahora porque combina tres tendencias: la popularización de las cuantizaciones de 4 bits con imatrix para preservar calidad en idiomas de bajos recursos, la demanda de modelos sin censura para escritura creativa, y la existencia de la familia Gemma 4 con 11.907.350.576 parámetros reales. No obstante, conviene subrayar que el modelo no ha sido evaluado con benchmarks publicados y su uso previsto es estrictamente la escritura creativa en tailandés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4) |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (recomendado por el autor) |
| Tipos de cuantización | IQ4_XS, IQ4_NL, F16 |
| Idiomas soportados | Tailandés (th); el modelo base Gemma 4 soporta multilingüe, pero esta ficha se limita a th |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Gemma 4, con 11.907.350.576 parámetros. El modelo base indicado es `igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic`, una variante "heretic" (abliterada) del Gemma 4 12B instruct, originalmente entrenado con Quantization-Aware Training (QAT) a q4_0 y desquantizado. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la model card proporcionada.

La innovación técnica de esta ficha es la cuantización: se aplicaron IQ4_XS e IQ4_NL con una imatrix generada a partir de un corpus privado de ficción tailandesa de 501 chunks (aproximadamente el 100% del archivo fuente). La imatrix permite que la cuantización de 4 bits preserve mejor los pesos relevantes para el vocabulario y las estructuras del tailandés, un idioma con tokenización menos eficiente en modelos mayoritariamente angloparlantes. El proceso se realizó con llama.cpp.

## Capacidades

- Generación de texto y prosa creativa en tailandés, con especial énfasis en ficción y narrativa.
- Escritura de diálogos, descripciones de escenas y desarrollo de personajes en tailandés.
- Continuación de textos y reescritura estilística dentro del género de ficción.
- Conversación multi-turno (tag "conversational" en Hugging Face).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al tailandés según la model card; el modelo base Gemma 4 es multilingüe, pero esta cuantización está calibrada para th.
- No se documenta un modo "thinking" ni etiquetas think en la información disponible.

## Casos de uso

- Escritura de ficción en tailandés en local: el modelo está calibrado con un corpus de ficción tailandesa, por lo que genera prosa con vocabulario y estructuras narrativas propias del género; se ejecuta en CPU con llama.cpp sin GPU.
- Generación de borradores de novelas o relatos cortos: con 16.384 tokens de contexto y temperatura 0,7–0,9, permite mantener coherencia en capítulos de extensión media y explorar variantes estilísticas.
- Diálogos de personajes: la calibración imatrix sobre ficción favorece la generación de conversaciones con registro coloquial tailandés; útil para guionistas o autores que necesitan borradores rápidos.
- Reescritura y expansión de escenas: el archivo IQ4_NL, con mayor calidad pero más lento (~1,7 tok/s en CPU), es adecuado para pasadas de refinamiento de escenas detalladas; el IQ4_XS (~4,3 tok/s) sirve para iteraciones rápidas.
- Prototipado de asistentes de escritura en tailandés: al ser compatible con endpoints y llama.cpp, puede integrarse en un backend local para herramientas de asistencia creativa sin depender de la nube.
- Investigación sobre cuantización y sesgo lingüístico: permite estudiar cómo una imatrix específica de dominio afecta a la calidad de un modelo de 12B en un idioma de bajos recursos, comparando IQ4_XS frente a IQ4_NL y F16.
- Generación de contenido creativo sin filtros de alineación: al derivar de una variante "heretic", el modelo no aplica las restricciones habituales del instruct original, lo que puede interesar a autores que trabajan con temáticas sensibles (con las advertencias legales y éticas correspondientes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados por el autor son de velocidad en CPU:

| Archivo | Tamaño | Velocidad en CPU |
|---|---|---|
| IQ4_XS v3 | ~6,64 GB | ~4,3 tok/s |
| IQ4_NL v3 | ~6,98 GB | ~1,7 tok/s |
| F16 | ~23,8 GB | No disponible |

## Requisitos de hardware

- VRAM estimada: 0 GB si se ejecuta en CPU; para offload parcial en GPU, IQ4_XS requiere al menos ~7 GB de VRAM y IQ4_NL ~7,5 GB (más overhead de contexto).
- GPU recomendadas: no se especifican; el autor plantea uso exclusivo en CPU (GPU Offload: 0 layers). Cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070) podría hacer offload parcial, pero no está documentado.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más para los archivos IQ4; el F16 (~23,8 GB) requiere GPUs de 24 GB (RTX 3090, RTX 4090) o más.
- Opciones de despliegue: llama.cpp y LM Studio (documentados por el autor); también compatible con endpoints. No se mencionan vLLM ni TGI.
- Latencia y throughput: ~4,3 tok/s con IQ4_XS en CPU y ~1,7 tok/s con IQ4_NL en CPU, según el autor.
- Configuración recomendada: contexto 16.384, KV cache Q8_0, 0 capas en GPU, hilos iguales a los núcleos físicos de CPU, temperatura 0,7–0,9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Bhima68/gemma-4-12B-heretic-thai-IQ4-v3 | 11,9B | 16.384 | IQ4_XS / IQ4_NL / F16 | Apache 2.0 | Ficción en tailandés, sin alineación |
| igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic (base) | 11,9B | No disponible | QAT q4_0 desquantizado | Apache 2.0 | Modelo heretic base, multilingüe |
| Gemma 4 12B instruct (original) | 11,9B | No disponible | Múltiples | Gemma license | Asistente general alineado |
| Otras cuantizaciones GGUF de Gemma 4 12B | 11,9B | Variable | IQ4, Q4_K_M, etc. | Apache 2.0 / Gemma | Uso general |

No se dispone de datos de benchmarks para establecer una comparación de rendimiento cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo está calibrado y orientado exclusivamente a tailandés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Al derivar de una variante "heretic" (abliterada), el modelo carece de las salvaguardas de alineación del instruct original: puede generar contenido sensible, ofensivo o inapropiado sin filtros.
- Riesgo de alucinación inherente a los modelos de 12B, agravado por la cuantización de 4 bits y por el sesgo de dominio (ficción tailandesa) de la imatrix.
- La cuantización IQ4 introduce pérdida de calidad frente al F16; IQ4_NL conserva mejor calidad a costa de velocidad (~1,7 tok/s en CPU), lo que limita su uso interactivo.
- El contexto recomendado es de 16.384 tokens; no se garantiza un comportamiento correcto más allá de esa longitud.
- La licencia Apache 2.0 se declara en la model card, pero el modelo base Gemma 4 puede estar sujeto a la licencia de Gemma de Google; conviene verificar la cadena de licencias antes de un uso comercial.
- No hay benchmarks publicados, por lo que la calidad real del modelo no está validada de forma objetiva.
- El corpus imatrix es privado; no es posible auditar su composición ni reproducir la cuantización.
- El repositorio tiene 0 likes y 481 descargas, lo que sugiere una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bhima68/gemma-4-12B-heretic-thai-IQ4-v3
- Modelo base: https://huggingface.co/igorls/gemma-4-12B-it-qat-q4_0-unquantized-heretic
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
