# mradermacher/Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF

## Resumen

Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada con el metodo i1 (imatrix) por el usuario mradermacher, del modelo Qwen4-35B-A3B-Swift-Uncensored publicado por JCFrags. Se trata de una variante "uncensored" (sin los filtros de rechazo habituales) de un modelo de la familia Qwen4 con arquitectura MoE de 35B de parametros totales y aproximadamente 3B activos por token, segun indica el propio nombre del modelo.

El repositorio ofrece un amplio conjunto de cuantizaciones (desde IQ1_S hasta Q6_K, pasando por Q2_K, Q3_K, Q4_K, Q5_K, IQ4_XS, etc.), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. El peso total de los parametros en el Hub es de 56.376.690.560 parametros (unos 56,4B), lo que sugiere que el modelo base puede incluir capas adicionales o embeddings de mayor tamano que los 35B del nombre comercial.

Es relevante ahora porque permite ejecutar localmente un modelo MoE de gran tamano con solo unos pocos miles de millones de parametros activos por token, reduciendo el coste computacional de inferencia, y porque la variante "uncensored" atrae a usuarios que necesitan respuestas sin rechazos en dominios creativos o de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo; detalles no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL (small), IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura MoE (Mixture of Experts) con 35B de parametros totales y aproximadamente 3B activos, aunque los metadatos del Hub registran 56,4B de parametros en los pesos. No se dispone de detalles sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension del modelo.

El proceso de cuantizacion se realizo con el metodo i1 de mradermacher, basado en matrices de importancia (imatrix) generadas a partir de un dataset de calibracion, lo que produce cuantizaciones de menor perdida de calidad que las cuantizaciones sin imatrix. El modelo base es Qwen4-35B-A3B-Swift-Uncensored, de JCFrags, que a su vez deriva de la familia Qwen4. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning especifico para eliminar los filtros de seguridad.

## Capacidades

- Generacion de texto conversacional en modo chat (tag `conversational`).
- Razonamiento y generacion de codigo, por su pertenencia a la familia Qwen4 (no verificado en la informacion disponible).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "uncensored": el modelo base ha sido modificado para reducir los rechazos de contenido, segun el nombre del modelo.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion creativa sin restricciones: el caracter "uncensored" permite escribir ficcion, guiones o contenido adulto sin los rechazos tipicos de los modelos alineados, util para autores y guionistas.
- Despliegue local en equipos de consumo: las cuantizaciones Q3_K_M, Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPUs con 8-24 GB de VRAM mediante llama.cpp u Ollama, con un coste de inferencia reducido gracias a los ~3B parametros activos.
- Investigacion sobre alineacion y seguridad: comparar las respuestas de esta variante "uncensored" con las de la version original de Qwen4 permite estudiar el efecto de los filtros de seguridad en el comportamiento del modelo.
- Asistente conversacional en entornos controlados: el tag `conversational` y el formato GGUF lo hacen adecuado para chatbots locales en aplicaciones internas donde no se requiere filtrado de contenido.
- Evaluacion de cuantizaciones: el repositorio incluye mas de 25 variantes de cuantizacion, lo que permite a desarrolladores medir el compromiso entre tamano, velocidad y calidad en su hardware concreto.
- Prototipado de pipelines de inferencia: la compatibilidad con `endpoints_compatible` facilita integrar el modelo en servidores compatibles con la API de endpoints de Hugging Face o en despliegues con llama.cpp server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con Q4_K_M (aproximadamente 4,5-5 bits por peso) el modelo de 56,4B parametros ocupa unos 32-35 GB; con Q2_K o IQ2_XS baja a unos 16-20 GB; con Q6_K supera los 45 GB. El repo completo ocupa 26,0 GB, lo que indica que las cuantizaciones mas grandes no estan todas incluidas o que el tamano real es menor de lo esperado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q3/Q4; GPUs con 16 GB para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q3_K_M o Q4_K_S; en GPUs de 12-16 GB con cuantizaciones IQ2 o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), llama.cpp server compatible con endpoints.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un modelo denso de 35B, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF (este) | 56,4B totales / ~3B activos | no disponible | no disponible | GGUF en HF |
| Qwen4-35B-A3B-Swift-Uncensored (base) | 35B / ~3B activos | no disponible | no disponible | HF (JCFrags) |
| Qwen3-30B-A3B (referencia de la familia) | 30,5B / ~3,3B activos | 32K-128K (segun variante) | Apache 2.0 (segun variante) | HF, GGUF |
| Mixtral 8x7B | 46,7B / ~12,9B activos | 32K | Apache 2.0 | HF, GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los filtros de seguridad, por lo que puede generar contenido inapropiado, ofensivo o peligroso; no es apta para productos orientados al publico general sin una capa de moderacion adicional.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos MoE de este tamano suelen alucinar en tareas de conocimiento factual.
- Licencia no disponible: no se puede confirmar si permite uso comercial; es imprescindible consultar la licencia del modelo base (JCFrags/Qwen4-35B-A3B-Swift-Uncensored) y de la familia Qwen4 antes de desplegarlo en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento correcto en castellano u otros idiomas distintos del ingles.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas.
- Los metadatos del Hub (56,4B parametros) no coinciden con el nombre comercial (35B); conviene verificar el tamano real antes de dimensionar el hardware.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Las cuantizaciones de baja precision (IQ1, IQ2) pueden degradar notablemente la calidad del modelo; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Swift-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/JCFrags/Qwen4-35B-A3B-Swift-Uncensored
- Perfil del autor de la cuantizacion: https://huggingface.co/mradermacher
