# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo MiniCPM5-15B-A2.5B-Uncensored-Abliterated, publicado por el usuario mradermacher en Hugging Face. El modelo base procede de master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated y, por el nombre, deriva de la familia MiniCPM5 con una variante de 15.000 millones de parametros totales y aproximadamente 2.500 millones de parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) dispersa. El sufijo "Uncensored-Abliterated" indica que se ha aplicado una tecnica de eliminacion de rechazos (abliteration) para reducir las negativas del modelo ante solicitudes que el modelo original rechazaria.

La relevancia de esta publicacion es practica: se trata de una conversion a GGUF con multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de F16 e IQ4_XS), lo que permite ejecutar un modelo de 15.000 millones de parametros en hardware de consumo mediante llama.cpp u Ollama. El repositorio ocupa 73,3 GB e incluye todos los ficheros de cuantizacion generados, no un unico peso.

No se dispone de informacion sobre la model card original del modelo base, su licencia, idiomas soportados ni resultados de benchmarks. La fecha de creacion del repositorio es el 12 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) inferida del nombre; no confirmada en la informacion disponible |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | 2,5 B (inferido del sufijo A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, convert_type hf, quantize_version 2) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El nombre MiniCPM5-15B-A2.5B indica 15.000 millones de parametros totales con 2.500 millones activos por token, patron tipico de un transformer con capas MoE de enrutamiento disperso. El repositorio confirma el recuento total de parametros (15.002.556.640) a partir de los pesos en safetensors del modelo original.

El proceso de publicacion de este repositorio es una conversion a GGUF con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se aportan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre la tecnica concreta de abliteration aplicada al modelo base. Tampoco se especifica si el modelo base incorpora innovaciones como atencion lineal, decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica un ajuste orientado a dialogo multi-turno.
- Eliminacion de rechazos: la variante "Uncensored-Abliterated" busca reducir las negativas del modelo ante solicitudes que el modelo alineado rechazaria; el alcance real de esta modificacion no esta documentado.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Ejecucion local mediante llama.cpp y derivados (Ollama, LM Studio) gracias al formato GGUF.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local en estaciones de trabajo: con 15.000 millones de parametros totales y 2.500 millones activos, las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en una GPU de consumo con 12-16 GB de VRAM, o incluso en CPU con suficiente RAM, usando llama.cpp.
- Experimentacion con modelos sin censura: investigadores que estudian el comportamiento de modelos con abliteration pueden comparar las respuestas de esta variante frente al modelo base alineado en tareas de analisis de sesgos y rechazos.
- Prototipado de asistentes conversacionales: la etiqueta "conversational" y el formato GGUF lo hacen adecuado para integrar un chatbot local en aplicaciones de escritorio o entornos sin conectividad.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece doce niveles de cuantizacion distintos del mismo modelo, lo que permite medir el impacto de la precision en la calidad de las respuestas sobre un mismo conjunto de prompts.
- Servicio de inferencia ligero: al tener solo 2.500 millones de parametros activos, el coste computacional por token es bajo comparado con un modelo denso de 15.000 millones, lo que facilita su despliegue en entornos con recursos limitados.
- Filtrado y generacion de contenido en pipelines internos: para tareas de redaccion o resumen donde las restricciones de contenido del modelo alineado resulten un obstaculo, aunque con la advertencia de que la ausencia de filtros incrementa el riesgo de contenido inapropiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-11 GB para Q4_K_M, 11-13 GB para Q5_K_M, 16-17 GB para Q8_0 y unos 30 GB para F16 (estimaciones a partir del recuento de parametros; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o F16 parcial; RTX 4080, 4070 Ti o 3090 para cuantizaciones Q4-Q6; A100 o H100 para servicio en produccion con F16 y lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas usando Q4_K_M o inferiores; las cuantizaciones Q2_K y Q3_K permiten bajar a 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con la API de OpenAI; tambien vLLM si se dispone de los pesos originales en safetensors.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con 2,5 B activos, el throughput por token deberia ser considerablemente mayor que el de un modelo denso de 15 B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (este) | 15,0 B | 2,5 B | no disponible | no disponible | GGUF |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30 B | 3 B | no disponible | no disponible | GGUF |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | 9 B | denso | no disponible | no disponible | GGUF |

La comparativa se limita a otros trabajos del mismo publicador encontrados en la busqueda web; no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo del modelo, lo que incrementa el riesgo de generar contenido danino, ofensivo o ilegal sin filtro previo.
- No se especifica la licencia del modelo base ni de esta cuantizacion; no se puede confirmar el uso comercial sin verificar la licencia original de MiniCPM5 y la del modelo derivado de master-is-six.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue; el uso en produccion multilingue requeriria evaluacion propia.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de veracidad ni benchmarks.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- Al ser una cuantizacion estatica, las versiones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia y la calidad del razonamiento.
- La fecha de creacion (diciembre de 2026) y la ausencia de documentacion adicional impiden verificar la procedencia exacta de los pesos originales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
