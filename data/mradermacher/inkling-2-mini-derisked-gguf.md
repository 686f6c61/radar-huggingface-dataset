# mradermacher/Inkling-2-Mini-Derisked-GGUF

## Resumen

Inkling-2-Mini-Derisked es un modelo conversacional de 26.070.385.152 parametros (aproximadamente 26 mil millones) desarrollado por Blackfrost-AI. Se distribuye como un modelo base en formato transformers y esta etiquetado por su autor como "loop-transformer", lo que sugiere una arquitectura con capas recurrentes o iterativas en lugar de un transformer puramente feed-forward. El modelo incorpora tecnicas de decodificacion especulativa (speculative-decoding) y multi-token prediction (mtp), orientadas a mejorar la eficiencia de inferencia.

La version aqui descrita es una cuantizacion estatica en formato GGUF realizada por mradermacher, un conocido publicador de cuantizaciones para llama.cpp y ecosistemas compatibles. Esta disponible en un rango amplio de tipos de cuantizacion, desde Q2_K (11,0 GB) hasta Q8_0 (27,9 GB), ademas de un suplemento multimodal (mmproj) que indica soporte de entrada de vision.

El modelo se presenta como una variante "derisked" (con mitigacion de riesgos) del modelo base de Blackfrost-AI, y esta disenado principalmente para uso conversacional en ingles. Su relevancia radica en combinar un tamano moderado con tecnicas de inferencia avanzadas y disponibilidad en GGUF para despliegue local, aunque la documentacion publica sobre arquitectura, entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | loop-transformer (segun etiquetas del autor); detalles no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |

## Arquitectura y entrenamiento

El autor etiqueta el modelo como "loop-transformer", lo que apunta a una variante de transformer en la que determinados bloques se ejecutan de forma iterativa o recurrente, compartiendo parametros entre pasadas. Esta categoria de arquitecturas busca aumentar la profundidad efectiva sin incrementar linealmente el numero de parametros. No obstante, no se dispone de documentacion publica que detalle el numero de capas, la dimension del modelo, el mecanismo de atencion ni como se implementa el bucle.

El modelo incorpora tecnicas de decodificacion especulativa y multi-token prediction (mtp), ambas orientadas a acelerar la generacion mediante la prediccion de varios tokens por paso y la verificacion posterior. La etiqueta "derisked" sugiere que el modelo base ha sido sometido a algun proceso de mitigacion de riesgos (posiblemente alineamiento o filtrado de comportamiento), pero no se especifican los detalles del dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron fases de RLHF o DPO. Tampoco se documenta el proceso de cuantizacion mas alla de que son cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1).

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational".
- Soporte multimodal: la presencia de archivos mmproj (Q8_0 y f16) indica capacidad de procesar entrada de vision junto con texto.
- Decodificacion especulativa y multi-token prediction para acelerar la inferencia.
- Arquitectura de bucle (loop-transformer) que puede ofrecer mayor profundidad efectiva por parametro.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en formato GGUF con llama.cpp u Ollama para mantener conversaciones multi-turno en ingles en hardware de gama alta de consumo, gracias a sus cuantizaciones de 11 a 28 GB.
- Prototipado de aplicaciones de vision-lenguaje: el suplemento mmproj permite alimentar imagenes junto con texto, util para experimentar con descripcion de imagenes o respuesta a preguntas visuales en entornos de desarrollo.
- Investigacion sobre arquitecturas loop-transformer: al ser un modelo abierto en GGUF, sirve para estudiar el comportamiento de arquitecturas con capas recurrentes y compararlas con transformers convencionales del mismo tamano.
- Evaluacion de tecnicas de decodificacion especulativa: las etiquetas indican soporte de speculative-decoding y mtp, lo que permite medir ganancias de throughput en pipelines de inferencia propios.
- Despliegue en estaciones de trabajo con GPU unica: con cuantizaciones Q4_K_M (17,6 GB) o Q5_K_M (20,0 GB) cabe en GPUs de 24 GB como la RTX 4090, lo que facilita pruebas de concepto sin infraestructura de servidor.
- Generacion de texto en ingles para tareas de resumen o redaccion asistida en entornos con requisitos de privacidad, al poder ejecutarse completamente en local sin enviar datos a la nube.
- Base para fine-tuning o experimentacion: el modelo base en transformers (Blackfrost-AI/Inkling-2-Mini-Derisked) puede servir como punto de partida para ajustes especificos, aunque la licencia "other" obliga a revisar los terminos antes de usos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_M: ~13,8 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - Suplemento multimodal mmproj: 0,4 GB (Q8_0) o 0,7 GB (f16)
- GPU recomendadas:
  - RTX 4090 (24 GB): Q4_K_M y Q5_K_M con margen para contexto moderado; Q6_K ajustado.
  - RTX 3090 (24 GB): mismas opciones que la 4090.
  - A100 (40 GB) o H100 (80 GB): todas las cuantizaciones, incluida Q8_0, con contexto amplio.
  - GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB): Q2_K o Q3_K_S con contexto limitado.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas para cuantizaciones de calidad media-alta; en 16 GB solo con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, licencia detallada) que permitan una comparativa rigurosa con alternativas concretas. A modo orientativo por tamano y formato:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-Derisked (este) | ~26 mil millones | no disponible | other | GGUF, transformers |
| Alternativas de ~24-27B en GGUF | ~24-27 mil millones | variable segun modelo | variable | GGUF |

No disponible para una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Documentacion muy escasa: no se detallan arquitectura exacta, contexto maximo, datos de entrenamiento ni proceso de alineamiento, lo que dificulta evaluar su robustez.
- Idioma: los metadatos solo declaran ingles; el rendimiento en castellano u otros idiomas es incierto.
- Licencia "other": los terminos no estan especificados en la informacion disponible; es imprescindible revisar la licencia del modelo base antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no puede estimarse su fiabilidad en tareas factuales.
- La etiqueta "derisked" no viene acompanada de una descripcion del proceso de mitigacion, por lo que no puede verificarse el alcance de dicha mitigacion.
- El soporte multimodal depende de archivos mmproj separados; no se documenta la resolucion de imagen soportada ni el comportamiento en tareas visuales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia; el propio autor marca Q3_K_M como "lower quality".
- No se confirma soporte de tool calling ni de razonamiento multi-paso, lo que limita su uso en pipelines de agentes sin validacion previa.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Inkling-2-Mini-Derisked-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-Derisked-GGUF
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-Derisked-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
