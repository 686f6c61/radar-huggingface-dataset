# mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Swift-Qwen4-35B-A3B-Abliterated, un modelo de lenguaje de tipo Mixture of Experts (MoE) derivado de la familia Qwen4. La cuantizacion la realiza mradermacher, un autor conocido en Hugging Face por publicar conversiones GGUF de modelos populares para su uso en llama.cpp y entornos de inferencia local. El modelo base, alojado por andrewting, ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo (refusal-removal), lo que produce una variante sin censura orientada a casos de uso donde se requiere una generacion sin restricciones de contenido.

El modelo cuenta con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que lo situa en la categoria de MoE de gran tamano con un coste de inferencia relativamente bajo por token generado. El repositorio GGUF ocupa 826 GB e incluye un amplio abanico de cuantizaciones estaticas, desde Q2_K hasta Q8_0, ademas de ficheros multimodales mmproj que sugieren soporte de vision. La licencia es Apache 2.0 y el modelo esta etiquetado para razonamiento y conversacion en ingles.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo MoE de ultima generacion, sin censura y empaquetado en GGUF para despliegue local, con datos concretos sobre tamanos de cuantizacion, requisitos de hardware y caveats importantes derivados de la ablitation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas, ficheros multiparte) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 35B parametros totales con 3B activos por token, lo que implica que en cada paso de inferencia solo se activa una fraccion pequena de los parametros, reduciendo el coste computacional respecto a un modelo denso de 35B. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta si el modelo base Qwen4 emplea innovaciones como atencion lineal o decodificacion especulativa.

La caracteristica diferencial de esta variante es la "abliteration", una tecnica de modificacion de pesos que busca eliminar la direccion de rechazo en el espacio de activaciones para que el modelo deje de negarse a responder a peticiones que normalmente rechazaria. El repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica que el modelo base incorpora un componente multimodal (vision) que se conserva en la conversion GGUF. La cuantizacion se ha realizado con la herramienta de mradermacher en modo estatico, sin cuantizaciones ponderadas/imatrix en este repositorio (estas se ofrecen en un repositorio i1-GGUF separado).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y capacidades de "thinking mode" (etiquetas think), segun las etiquetas del modelo.
- Capacidades multimodales (vision) inferidas de la presencia de ficheros mmproj.
- Generacion sin censura gracias a la ablitation (refusal-removal), orientada a contenido que los modelos alineados rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE sin mecanismos de rechazo, comparando sus respuestas con las de la version alineada para analizar sesgos y riesgos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde las politicas de contenido de modelos alineados limitan la expresividad, aprovechando los 3B parametros activos para una generacion rapida.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (70,5 GB) y Q4_K_M (73,3 GB) permiten ejecutar el modelo en equipos con 96 GB de VRAM o en configuraciones con memoria unificada, usando llama.cpp.
- Analisis de documentos con vision: los ficheros mmproj permiten procesar imagenes junto con texto en tareas de extraccion de informacion o descripcion, aunque la calidad multimodal no esta documentada.
- Evaluacion comparativa de cuantizaciones: el amplio rango de cuantizaciones (de Q2_K a Q8_0) permite medir el impacto de la cuantizacion en la perplejidad y la calidad de generacion en un modelo MoE de gran tamano.
- Prototipado de asistentes conversacionales en ingles: la ventana de contexto no esta documentada, pero el modelo esta etiquetado como conversacional y puede integrarse en pipelines de chat mediante llama.cpp o servidores compatibles con la API de OpenAI (endpoints_compatible).
- Investigacion sobre tecnicas de ablitation: el modelo sirve como referencia para validar metodologias de eliminacion de rechazo en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, sin contar overhead de contexto ni cache KV):
  - Q2_K: ~51,3 GB
  - Q3_K_S: ~55,7 GB
  - Q3_K_M: ~59,1 GB
  - Q3_K_L: ~61,9 GB
  - IQ4_XS: ~63,5 GB
  - Q4_K_S: ~70,5 GB (recomendada por el autor como rapida)
  - Q4_K_M: ~73,3 GB (recomendada por el autor como rapida)
  - Q5_K_S: ~81,5 GB
  - Q5_K_M: ~83,1 GB
  - Q6_K: ~103,6 GB
  - Q8_0: ~120,8 GB
  - mmproj-Q8_0: ~1,3 GB; mmproj-f16: ~1,9 GB (complemento multimodal)
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de las cuantizaciones, se requiere al menos una GPU con 80 GB (A100/H100) para Q4_K_M o configuraciones multi-GPU; las cuantizaciones Q2_K y Q3_K podrian caber en GPUs de 64 GB o en memoria unificada de Apple Silicon de 64-96 GB.
- Cabe en consumer GPU: no en GPUs de consumo convencionales (24 GB o menos) con las cuantizaciones disponibles; las cuantizaciones mas bajas (Q2_K, 51,3 GB) superan la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si se importa el GGUF), servidores compatibles con la API de OpenAI (etiqueta endpoints_compatible), y cualquier runtime que soporte GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales. No se han identificado en la informacion proporcionada modelos comparables concretos con los que contrastar parametros, contexto, rendimiento y licencia.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Abliterated-GGUF | 35B (sin verificar) | 3B (sin verificar) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La ablitation elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado; no es apta para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de lenguaje, puede inventar hechos, especialmente en dominios especializados.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar este dato en el modelo base.
- Los recuentos de parametros (35B totales, 3B activos) provienen del nombre del modelo y no estan verificados; no deben usarse para inferir tamanos de pesos ni VRAM de forma precisa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la ablitation pueden conllevar obligaciones o riesgos adicionales no documentados; se recomienda revisar la licencia del modelo base andrewting/Swift-Qwen4-35B-A3B-Abliterated.
- El repositorio ocupa 826 GB y los ficheros GGUF son multiparte; es necesario concatenar las partes antes de usar el modelo, lo que anade complejidad operativa.
- La calidad de las cuantizaciones bajas (Q2_K, Q3_K_M etiquetada como "lower quality") puede degradar notablemente el rendimiento; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio rapido/calidad.
- No hay informacion sobre soporte de tool calling, agentes ni contexto multi-turno; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-Abliterated-i1-GGUF
- Pagina de descarga y vision general: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-Abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
