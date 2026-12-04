# mradermacher/OFL-27B-Uncensored-i1-GGUF

## Resumen

OFL-27B-Uncensored-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base OFL-27B-Uncensored, desarrollado por OpenferenceLabs y convertido por el usuario mradermacher. Se trata de una version "uncensored" (sin los filtros de rechazo tipicos de los modelos alineados) de un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones), orientada a generacion de texto conversacional sin restricciones de contenido. La ficha del modelo en Hugging Face no proporciona informacion sobre la arquitectura interna, los datos de entrenamiento ni los idiomas soportados.

El valor principal de este repositorio reside en que ofrece el modelo en multiples niveles de cuantizacion (desde IQ1_S hasta Q6_K, pasando por Q4_0, Q4_1 y variantes K-quant e I-quant), lo que permite ejecutarlo en hardware muy diverso. Las cuantizaciones se han generado con pesos ponderados mediante imatrix, una tecnica que mejora la calidad de los formatos de baja precision al calibrar la cuantizacion con un dataset representativo.

No obstante, la informacion publica disponible es muy limitada: no se indica la licencia, los idiomas, la longitud de contexto ni los resultados de benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base fue creado el 4 de diciembre de 2026. Cualquier uso en produccion requiere verificar directamente la model card del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: OFL-27B-Uncensored) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base OFL-27B-Uncensored en la documentacion proporcionada. El dato de parametros totales (27.320.697.856) proviene de los pesos en safetensors del modelo base, pero no se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado.

Lo unico documentado tecnicamente es el proceso de cuantizacion: el autor ha generado las cuantizaciones con `quantize_version: 2` y `output_tensor_quantised: 1`, usando pesos ponderados mediante imatrix (importancia matrix), lo que tipicamente mejora la fidelidad de las cuantizaciones de baja precision (especialmente las series IQ1, IQ2 e IQ3). El prefijo "i1" en el nombre del repositorio hace referencia a este tipo de cuantizacion con imatrix. No se documenta ninguna innovacion arquitectonica adicional.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" sugiere un modelo ajustado para dialogos multi-turno, aunque no se detalla el formato de prompt.
- Modo "uncensored": el modelo base esta disenado sin los filtros de rechazo habituales, lo que implica menor tendencia a negarse a responder, con los riesgos asociados.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede desplegarse mediante la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion creativa sin restricciones: el modelo puede emplearse para escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, dado su caracter "uncensored". Es adecuado porque evita los rechazos tipicos de modelos alineados, aunque requiere supervision editorial.
- Investigacion sobre alineacion y seguridad: util para estudiar el comportamiento de modelos sin filtros, comparando respuestas frente a versiones alineadas. Su tamano de 27 B permite experimentos en una sola GPU de 80 GB en cuantizaciones medias.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M o Q4_0 permiten ejecutar el modelo en GPUs consumer con 16-24 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipado local.
- Chatbot de personaje o rol: el formato conversacional y la ausencia de filtros lo hacen apto para asistentes de rol con personalidad definida, donde la coherencia multi-turno es clave.
- Generacion de datos sinteticos: puede usarse para producir datasets de texto diverso, incluyendo contenido que otros modelos rechazarian, para tareas de aumento de datos.
- Experimentacion con cuantizacion extrema: las variantes IQ1_S e IQ2_XXS permiten estudiar la degradacion de calidad en regimenes de muy baja precision sobre un modelo de 27 B, util para investigacion en compresion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): IQ1_S ~5-6 GB; IQ2_XXS ~7-8 GB; Q3_K_M ~12-13 GB; Q4_K_M ~16-17 GB; Q5_K_M ~19-20 GB; Q6_K ~22-23 GB; Q4_0 ~15-16 GB.
- GPU recomendadas: para cuantizaciones altas (Q5/Q6), una RTX 4090 (24 GB) o A100/H100 (40-80 GB); para cuantizaciones medias (Q4), una RTX 4080/4090 o RTX 3090 (24 GB); para cuantizaciones bajas (IQ1/IQ2), GPUs de 8-12 GB.
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones Q4 e inferiores con 16-24 GB de VRAM. Las variantes IQ1 e IQ2 caben en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y endpoints compatibles de Hugging Face. vLLM y TGI no soportan GGUF de forma nativa (requieren conversion o el modelo base en safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OFL-27B-Uncensored-i1-GGUF | ~27,3 B | no disponible | no disponible | GGUF | Cuantizaciones imatrix, sin benchmarks |
| Modelo base OFL-27B-Uncensored | ~27,3 B | no disponible | no disponible | safetensors | Fuente de las cuantizaciones |
| Alternativas de 27 B uncensored | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (por ejemplo, otros modelos de ~27 B sin censura como Dolphin o variantes de Mistral). Se recomienda consultar la model card del modelo base para obtener datos verificables.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia, por lo que el uso comercial es incierto y requiere consultar al autor del modelo base.
- Modelo "uncensored": puede generar contenido ofensivo, ilegal o danino; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; los modelos conversacionales de este tamano pueden inventar datos con facilidad.
- Idiomas no especificados: se desconoce si el modelo soporta castellano con calidad suficiente; probablemente este optimizado para ingles.
- Contexto desconocido: sin dato de longitud de contexto, no se puede garantizar el manejo de documentos largos.
- Sin benchmarks: no hay evidencia publica de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Cuantizaciones extremas (IQ1, IQ2): la calidad se degrada notablemente; no recomendadas para produccion.
- Repositorio sin traccion (0 descargas, 0 likes): no hay validacion de la comunidad ni informes de errores.
- Fecha de creacion futura (2026): verificar la integridad y procedencia de los archivos antes de usarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OFL-27B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
