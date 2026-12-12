# mradermacher/Gemma-4-20B-A4B-it-Uncensored-GGUF

## Resumen

Gemma-4-20B-A4B-it-Uncensored-GGUF es la distribucion en formato GGUF del modelo Nitral-AI/Gemma-4-20B-A4B-it-Uncensored, una variante sin censura del modelo Gemma 4 de Google con arquitectura de mezcla de expertos (MoE). El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones estaticas e imatrix en Hugging Face. El modelo conserva la capacidad multimodal (vision) del original y esta pensado para inferencia local en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha es doble: por un lado, ofrece un modelo MoE de aproximadamente 19.500 millones de parametros totales con licencia Apache 2.0, lo que facilita su uso comercial; por otro, incorpora tecnicas de poda de expertos (REAP) y de eliminacion de rechazos (heretic) que lo alejan del comportamiento alineado del Gemma original. El resultado es un modelo conversacional en ingles, con vision, que puede desplegarse en GPUs de consumo en cuantizaciones de 4 bits.

El repositorio pesa 143,8 GB e incluye 11 cuantizaciones GGUF mas dos ficheros mmproj para el codificador visual. La fecha de creacion es el 9 de diciembre de 2026 y acumula 1899 descargas. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), poda de expertos mediante REAP |
| Parametros totales | 19.520.941.406 (aprox. 19,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Modelo base | Nitral-AI/Gemma-4-20B-A4B-it-Uncensored |
| Tamano del repositorio | 143,8 GB |
| Vision | si, mediante ficheros mmproj |

## Arquitectura y entrenamiento

El modelo base es una variante de Gemma 4 con arquitectura de mezcla de expertos. El sufijo A4B indica que se activan aproximadamente 4.000 millones de parametros por token sobre un total de 19.500 millones, aunque el numero exacto de parametros activos no se detalla en la informacion disponible. Sobre esa base, el autor original aplico poda de expertos con la tecnica REAP (Router-weighted Expert Activation Pruning), que elimina expertos redundantes guiados por la activacion de sus routers, y un proceso de "heretic" orientado a reducir los rechazos del modelo alineado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en esta variante. El modelo conserva el codificador visual del Gemma original, distribuido por separado en los ficheros mmproj. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type: hf, quantize_version: 2), que genera cuantizaciones estaticas; las variantes ponderadas con imatrix se publican en un repositorio aparte.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat instruct (sufijo -it).
- Razonamiento y respuesta multi-turno.
- Procesamiento de imagenes: el modelo es multimodal y requiere cargar el fichero mmproj junto con los pesos principales.
- Ejecucion local en CPU y GPU mediante llama.cpp y frontends compatibles (Ollama, LM Studio, koboldcpp).
- Comportamiento sin censura: el proceso heretic reduce los rechazos del modelo alineado original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la cuantizacion Q4_K_M (13,1 GB) el modelo cabe en una GPU de 16 GB o en una de 24 GB con margen para contexto, lo que permite desplegar un MoE de 19,5 B en hardware de consumo.
- Prototipado de asistentes conversacionales: el formato instruct y la licencia Apache 2.0 permiten integrar el modelo en demos y productos internos sin las restricciones de la licencia Gemma original.
- Procesamiento de documentos con imagenes: gracias al codificador visual (mmproj) puede describir capturas, diagramas o formularios escaneados en flujos de extraccion de informacion.
- Investigacion sobre alineacion y seguridad: al estar "uncensored", sirve para estudiar el comportamiento de modelos sin rechazos y comparar con la version alineada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local mediante llama.cpp, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Evaluacion de tecnicas de poda: el uso de REAP y heretic lo convierte en un caso de estudio para medir el impacto de la poda de expertos en calidad y velocidad.
- Generacion de texto creativo sin filtros: util para escritura de ficcion o guiones donde los rechazos del modelo base resultan un obstaculo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K 8,4 GB; Q3_K_S 9,6 GB; Q3_K_M 10,4 GB; Q3_K_L 10,9 GB; IQ4_XS 11,0 GB; Q4_K_S 12,1 GB; Q4_K_M 13,1 GB; Q5_K_S 14,0 GB; Q5_K_M 14,9 GB; Q6_K 17,6 GB; Q8_0 20,9 GB.
- Codificador visual adicional: 0,9 GB (mmproj Q8_0) o 1,3 GB (mmproj f16).
- GPU recomendadas: RTX 4090 (24 GB) para Q6_K y Q8_0; RTX 4080 o 4070 Ti Super (16 GB) para Q4_K_M y Q5_K_M; RTX 4060 Ti de 16 GB o GPUs de 12 GB para Q4_K_S e IQ4_XS.
- Cabe en GPU de consumo: si, desde 12 GB en cuantizaciones de 4 bits y desde 8-10 GB en cuantizaciones de 2-3 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4B-it-Uncensored-GGUF (este) | 19,5 B totales (MoE) | no disponible | Apache 2.0 | GGUF | Vision, sin censura, poda REAP |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B totales (MoE, 3 B activos) | no disponible | no disponible | GGUF | Alternativa MoE abliterated de otro autor |
| Gemma 4 original (familia) | no disponible | no disponible | licencia Gemma | safetensors, GGUF | Version alineada con rechazos |
| Qwen3.8-9B-Distill-uncensored-heretic (via mradermacher) | 9 B | no disponible | no disponible | GGUF | Alternativa densa mas pequena y sin censura |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo "uncensored": el proceso heretic elimina parte de los rechazos, por lo que puede generar contenido inapropiado, ofensivo o inseguro sin filtros. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar datos; la ausencia de benchmarks publicados impide cuantificar su fiabilidad.
- Idioma: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que dificulta planificar casos de uso con documentos largos.
- Parametros activos: no se detalla el numero exacto de parametros activos por token, dato relevante para estimar latencia.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que la variante base (Nitral-AI) mantiene esa licencia y que la poda REAP no introduce restricciones adicionales.
- Produccion: al ser una cuantizacion estatica, las versiones de baja precision (Q2_K, Q3_K_S) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- Fecha: el repositorio se creo en diciembre de 2026; su mantenimiento y actualizaciones futuras no estan garantizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-20B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4B-it-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-4-20B-A4B-it-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-20B-A4B-it-Uncensored-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
- Perfil de mradermacher en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
