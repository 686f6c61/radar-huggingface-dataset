# DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf

## Resumen

Gemma-4-31B-it-ik-IQ4_NT.gguf es una cuantización en formato GGUF del modelo instructivo google/gemma-4-31B-it, publicada por el usuario DZgas el 29 de diciembre de 2026. El modelo base cuenta con 30.708.958.476 parámetros (aproximadamente 30,7 mil millones) y está pensado para inferencia conversacional en entornos con recursos limitados. La cuantización reduce el peso del modelo a aproximadamente 18 GB en disco (el repositorio ocupa 19,3 GB), lo que lo hace viable en GPUs de consumo de gama alta o en configuraciones de memoria unificada de 24 GB o más.

La ficha técnica destaca por su enfoque en la preservación de la calidad mediante cuantización mixta: se emplea IQ5_K para los embeddings del token, IQ6_K para todas las capas de atención (global y local) e IQ4_NT para las capas feed-forward (FFN). El autor reporta que este esquema se calibró mediante el algoritmo `estimate-imatrix` de ik_llama.cpp, que según sus pruebas reduce el sesgo hacia idiomas distintos del inglés respecto al imatrix convencional.

Es relevante ahora porque ofrece una alternativa práctica para ejecutar un modelo de 31B con licencia Apache 2.0 en hardware local, con guías explícitas sobre qué capas son más sensibles a la cuantización y qué configuración de cuantización evita la degradación severa en contexto largo y en idiomas no ingleses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers con atención global y local (según notas de cuantización del autor; detalles completos no disponibles) |
| Parametros totales | 30.708.958.476 (aproximadamente 30,7B) |
| Parametros activos | no disponible (no indicado como MoE) |
| Longitud de contexto | no disponible en la ficha; el autor menciona "contexto" y advierte que el contexto largo es afectado por cuantizaciones Q3-Q4 |
| Tipos de cuantizacion | IQ4_NT (FFN), IQ6_K (atención), IQ5_K (embeddings del token); formatos alternativos publicados por el autor: IQ5_K (22 GB), IQ3_NT (13 GB) |
| Idiomas soportados | no disponibles en la metadata; el autor advierte que los idiomas no ingleses son más sensibles a la cuantización |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con ik_llama.cpp, requiere compilación manual) |

## Arquitectura y entrenamiento

La arquitectura del modelo base google/gemma-4-31B-it corresponde a la familia Gemma 4 de Google, con mecanismos de atención global y local (las notas del autor distinguen explícitamente entre "global attention" y "local attention"). No se dispone de detalles sobre el número de capas, dimensiones ocultas, tamaño de ventana de contexto ni datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

La cuantización de esta ficha se realizó con ik_llama.cpp (versión indicada: 25.12.2026) mediante `estimate-imatrix`, con un tiempo de cuantización reportado de 33.293.742,51 ms (9 h 15 min). El autor documenta un análisis de sensibilidad por capa: las capas de atención global son las más sensibles, seguidas de la atención local; los embeddings del token toleran bien hasta IQ4_NT; y las capas FFN (up, gate y down) tienen una importancia similar entre sí. Se recomienda no bajar la atención ni los embeddings del token por debajo de Q3, ya que el modelo se vuelve inutilizable. También se recomienda explícitamente no aplicar cuantización al KV cache y usar f16 para el contexto.

## Capacidades

- Generación de texto conversacional en formato instructivo (modelo con sufijo `-it`).
- Soporte de contexto largo, aunque el autor advierte que las cuantizaciones Q3-Q4 dañan especialmente el contexto largo.
- Capacidad multilingüe: el uso de `estimate-imatrix` se presenta como seguro para idiomas no ingleses, aunque no se enumeran los idiomas soportados.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Ejecución mediante ik_llama.cpp, con requisito mínimo de instrucciones AVX2 en CPU.
- No se dispone de información sobre tool calling, function calling, agentes, visión, audio u otras capacidades especiales en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos de trabajo con GPU de 24 GB o memoria unificada: el modelo cabe en 18 GB de pesos, dejando margen para el KV cache en f16 y el contexto, lo que permite mantener conversaciones multi-turno sin depender de la nube.
- Inferencia soberana o en entornos con requisitos de privacidad: al ejecutarse con ik_llama.cpp de forma local y con licencia Apache 2.0, se puede desplegar en estaciones de trabajo aisladas sin enviar datos a servicios externos.
- Evaluación de cuantizaciones y calibración con `estimate-imatrix`: el repositorio documenta un esquema de cuantización mixta por capa, útil como referencia para desarrolladores que quieran reproducir o comparar configuraciones IQ4_NT, IQ5_K e IQ6_K.
- Generación de texto en lengua no inglesa con menor sesgo de cuantización: el autor indica que `estimate-imatrix` evita el sesgo de idioma del imatrix convencional, por lo que es adecuado para tareas de redacción o resumen en idiomas distintos del inglés.
- Integración en pipelines experimentales de IA open source: la variante IQ5_K (22 GB) y la IQ3_NT (13 GB) publicadas por el mismo autor permiten elegir el equilibrio entre calidad y huella de memoria según el hardware disponible.
- Procesamiento de documentos con contexto largo en entornos de sobremesa: el margen de 24 GB o más permite ampliar el contexto en f16, aunque el autor advierte que conviene evitar cuantizar el KV cache para no perder calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB para los pesos en IQ4_NT; con KV cache en f16 y contexto adicional, se recomienda un total de 24 GB o más.
- GPUs recomendadas: no se indican modelos concretos en la información; por capacidad de memoria, encaja en GPUs de 24 GB (por ejemplo, RTX 4090 o RTX 3090 en configuración de 24 GB) y en aceleradores de memoria unificada de 24 GB o superior.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la variante IQ4_NT (18 GB), siempre que se reserve memoria para el contexto; el autor menciona explícitamente "trabajar con 24 GB + mtp + contexto".
- Opciones de despliegue: ik_llama.cpp (requiere compilación manual, por ejemplo en Windows mediante msys2-ucrt64); no se mencionan otras herramientas como vLLM, Ollama o TGI.
- Requisitos de CPU: AVX2 como mínimo según el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf | 30,7B | no disponible | Apache 2.0 | GGUF (18 GB) | Publicado en Hugging Face, 1.859 descargas |
| DZgas/gemma-4-31B-it-ik-IQ5_K.gguf | 30,7B (base) | no disponible | Apache 2.0 | GGUF (22 GB) | Publicado en Hugging Face |
| DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf | 30,7B (base) | no disponible | Apache 2.0 | GGUF (13 GB) | Publicado en Hugging Face |
| google/gemma-4-31B-it | 30,7B (base) | no disponible | Apache 2.0 | no disponible | Modelo base original en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; las diferencias se limitan al tamaño y a la asignación de tipos de cuantización por capa.

## Limitaciones y advertencias

- Las cuantizaciones Q3-Q4 dañan especialmente el contexto largo y los idiomas no ingleses, según las pruebas del autor.
- No se recomienda cuantizar el KV cache; debe usarse f16 para el contexto.
- No bajar la atención global ni la local por debajo de Q3: el modelo se vuelve inutilizable.
- No bajar `token_embd` por debajo de Q3: el modelo deja de reconocer palabras en general.
- Bajar la atención de IQ6_K a IQ5_K produce una caída perceptible de calidad en texto; no compensa subir la FFN para compensarlo.
- La ejecución requiere compilar ik_llama.cpp manualmente y una CPU con AVX2 como mínimo.
- Riesgo de alucinación: no se documenta en la información proporcionada.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Idiomas soportados: no disponibles; el autor solo advierte sobre el comportamiento de la cuantización en idiomas no ingleses.
- Licencia Apache 2.0: no se indican restricciones adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ4_NT.gguf
- Variante IQ5_K: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ5_K.gguf
- Variante IQ3_NT: https://huggingface.co/DZgas/gemma-4-31B-it-ik-IQ3_NT.gguf
- Modelo base: google/gemma-4-31B-it (referenciado en la metadata del Hub; no se proporciona URL directa)
