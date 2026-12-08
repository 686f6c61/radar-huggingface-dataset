# mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Rebel-Lite, un modelo de lenguaje de tipo mezcla de expertos (MoE) derivado de la familia Qwen4 de Alibaba. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, que genera versiones estaticas en distintos niveles de cuantizacion a partir de los pesos originales de richardyoung. El modelo base incorpora las etiquetas heretic, uncensored, decensored y abliterated, lo que indica que ha sido modificado para eliminar los mecanismos de rechazo y alineacion de seguridad del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una variante "abliterated" de un modelo MoE de gran tamano, un tipo de artefacto que circula en la comunidad de investigacion sobre alineacion y seguridad; por otro, ofrece una via practica de despliegue en hardware de consumo gracias a las cuantizaciones GGUF, que reducen un modelo de 56.376.690.560 parametros totales (segun safetensors) a ficheros de entre 25,7 GB y 60,4 GB.

El nombre comercial sugiere 35B de parametros totales y 3B activos por token, aunque el dato real de safetensors del repositorio cuantizado asciende a 56,38 mil millones de parametros totales, discrepancia que conviene tener en cuenta. La licencia declarada es Apache 2.0 y el unico idioma soportado oficialmente es el ingles. No se dispone de informacion sobre la longitud de contexto ni sobre resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun etiqueta moe; detalles no disponibles |
| Parametros totales | 56.376.690.560 (safetensors del repo cuantizado); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | 3B segun el nombre del modelo (A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no describe la arquitectura interna ni el proceso de entrenamiento. Las etiquetas indican que se trata de un modelo MoE (mezcla de expertos) y que deriva de la familia Qwen4, pero no se especifican el numero de expertos, la estrategia de enrutamiento, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documenta el proceso de "abliteration" aplicado por richardyoung para eliminar los rechazos del modelo original.

El unico dato tecnico verificable sobre el entrenamiento es el origen: el modelo base richardyoung/Qwen4-35B-A3B-Rebel-Lite, a su vez derivado de Qwen/Qwen4-35B-A3B. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (no ponderadas ni imatrix, segun indica el propio autor), lo que implica que no se han generado variantes IQ ni quants con matriz de importancia en el momento de la publicacion. El repositorio incluye ademas ficheros mmproj (Q8_0 y f16), lo que sugiere soporte multimodal en el modelo base, aunque no se detalla que modalidades cubre.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta conversational.
- Razonamiento y respuesta multi-turno, propio de un modelo de la familia Qwen4.
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj, suplemento multi-modal en formato GGUF, aunque la model card no detalla que modalidades (vision, audio) cubre.
- Comportamiento "uncensored" y "abliterated": el modelo ha sido modificado para reducir o eliminar los rechazos de seguridad del modelo original.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta language.
- Modo de razonamiento extendido (thinking): no confirmado; si el modelo base lo soporta, se usarian etiquetas think, pero no hay evidencia en la documentacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran tamano tras eliminar los rechazos, comparando respuestas con el modelo original Qwen4-35B-A3B en tareas sensibles dentro de un entorno controlado.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (36,7 GB) y Q3_K_M (29,6 GB) permiten ejecutar el modelo en equipos con 24-48 GB de VRAM o con descarga parcial a RAM, algo inviable con los pesos en safetensors.
- Generacion de texto creativo sin restricciones de contenido: escritura de ficcion, guiones o narrativa que requiera un modelo sin los filtros de rechazo habituales, siempre con revision humana posterior.
- Experimentacion con modelos MoE en pipelines de investigacion: el formato GGUF y las multiples cuantizaciones facilitan comparar el efecto de la cuantizacion en la calidad de salida de un MoE.
- Evaluacion de robustez y red teaming: util para probar defensas y clasificadores de contenido frente a un modelo que no rechaza peticiones, midiendo la eficacia de las capas de seguridad externas.
- Prototipado de asistentes conversacionales en ingles: con Q4_K_S (35,3 GB, marcado como "fast, recommended" por el autor) se puede montar un chatbot local para pruebas de concepto sin depender de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 25,7 GB (Q2_K) y 60,4 GB (Q8_0) solo para los pesos; hay que anadir el espacio para el contexto KV y los ficheros mmproj (0,7-1,0 GB) si se usa la parte multimodal.
- Cuantizaciones recomendadas por el autor: Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) como "fast, recommended"; Q6_K (51,8 GB) como "very good quality"; Q8_0 (60,4 GB) como "fast, best quality".
- GPU recomendadas: no especificadas en la model card. Por tamano, Q4_K_M requiere al menos 48 GB de VRAM para caber completo (A6000, A100 80GB, H100) o descarga parcial a RAM del sistema con llama.cpp.
- GPU de consumo: Q2_K (25,7 GB) y Q3_K_S (27,9 GB) pueden caber en GPUs de 24 GB solo con descarga parcial; en RTX 4090 (24 GB) no cabe completo ningun quant sin offloading. En RTX 3090/4090 con 24 GB habria que usar Q2_K con offloading parcial o RAM.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python) son los entornos naturales para GGUF; vLLM y TGI no estan confirmados para este repositorio concreto.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos (segun el nombre), el throughput por token deberia ser notablemente superior al de un denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Lite-GGUF (este) | 56,38B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles |
| Qwen4-35B-A3B (original) | 35B (segun nombre) | no disponible | Apache 2.0 | safetensors | Modelo base con alineacion intacta |
| richardyoung/Qwen4-35B-A3B-Rebel-Lite | 56,38B totales | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva este GGUF |
| Otras variantes abliterated de la comunidad | variable | no disponible | variable | GGUF/safetensors | No disponible comparacion concreta |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se ha modificado para eliminar los rechazos de seguridad, por lo que puede generar contenido danino, ilegal o sensible sin filtros. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas, lo que limita su uso en entornos hispanohablantes.
- Riesgo elevado de alucinacion: no hay datos de evaluacion que permitan acotarlo; la ausencia de benchmarks impide estimar su fiabilidad.
- Discrepancia de parametros: el nombre indica 35B pero safetensors reporta 56,38B totales; conviene verificar el modelo base antes de dimensionar hardware.
- Cuantizaciones estaticas sin imatrix: el autor indica que no hay quants ponderados ni con matriz de importancia, lo que puede reducir la calidad en niveles bajos (Q2_K, Q3_K_S) frente a alternativas IQ.
- Licencia Apache 2.0 heredada del modelo original: permite uso comercial, pero el modelo base modificado puede arrastrar obligaciones o riesgos reputacionales; revisar la licencia original de Qwen4-35B-A3B.
- Contexto desconocido: sin dato de longitud de contexto no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad, lo que aumenta el riesgo de pesos defectuosos o comportamiento anomalo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo original Qwen4-35B-A3B (referencia de licencia): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Lite-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
