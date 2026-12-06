# mradermacher/Dirty-Shirley-v1-9B-Uncensored-TIES-GGUF

## Resumen

Dirty-Shirley-v1-9B-Uncensored-TIES-GGUF es la version cuantizada en formato GGUF del modelo Mantis2024/Dirty-Shirley-v1-9B-Uncensored-TIES, un modelo de lenguaje de aproximadamente 9.240 millones de parametros obtenido mediante tecnicas de fusion de modelos (merge) con el metodo TIES. El trabajo de cuantizacion lo realiza mradermacher, un conocido proveedor de cuantizaciones GGUF de la comunidad, que distribuye hasta once variantes de cuantizacion estatica (desde Q2_K hasta f16) para facilitar su ejecucion en hardware de consumo.

El modelo base es un merge orientado a conversacion y con un ajuste "uncensored", es decir, con las capas de rechazo típicas de los modelos alineados relajadas o eliminadas. La informacion disponible no detalla que modelos se fusionaron para crear la TIES ni el proceso de entrenamiento, por lo que buena parte de las especificaciones tecnicas del modelo original no estan documentadas en esta ficha.

La relevancia de esta publicacion es practica: ofrece un modelo de 9B en formato GGUF listo para usar con llama.cpp y derivados (Ollama, LM Studio, etc.), con cuantizaciones que van de 3,9 GB a 18,6 GB, lo que permite desplegarlo en GPUs de consumo. El numero de descargas (80) y likes (1) indica que es un modelo de nicho con adopcion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de un merge TIES; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Por el nombre y las etiquetas (mergekit, merge), se trata de un modelo resultante de una fusion de pesos con el metodo TIES (Trim, Elect Sign, Merge), que combina varios modelos fine-tuneados descartando parametros redundantes y resolviendo conflictos de signo entre los modelos fuente. Sin embargo, la model card no especifica que modelos se fusionaron, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El sufijo "Uncensored" sugiere que el merge incluye modelos con el alineamiento de seguridad reducido, pero no hay documentacion tecnica que lo confirme. Tampoco se documentan innovaciones como decodificacion especulativa, atencion lineal o modos de razonamiento. La unica informacion tecnica concreta es la del proceso de cuantizacion: cuantizaciones estaticas (no imatrix/weighted), con version de quantize 2 y tensor quantised a 1, generadas a partir del modelo base en formato HF.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Modo "uncensored": presumiblemente responde a peticiones que los modelos alineados rechazarian, aunque no hay documentacion que detalle el alcance.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede usarse con llama.cpp u Ollama para levantar rapidamente un asistente conversacional local sin dependencia de APIs, gracias a las cuantizaciones Q4_K_M (5,9 GB) que caben en GPUs de consumo.
- Experimentacion con modelos sin filtros de seguridad: util en entornos de investigacion controlados para estudiar el comportamiento de modelos "uncensored" y comparar respuestas frente a modelos alineados, siempre con las precauciones legales y eticas correspondientes.
- Generacion creativa de ficcion y roleplay: el ajuste conversacional y la ausencia de rechazos lo hacen adecuado para narrativa interactiva o personajes, ejecutandose en local con la cuantizacion Q5_K_M (6,7 GB).
- Evaluacion de tecnicas de merge: investigadores que estudien el metodo TIES pueden usar este modelo como caso practico para analizar como la fusion afecta al comportamiento conversacional de un modelo de 9B.
- Despliegue en hardware modesto: la cuantizacion Q2_K (3,9 GB) permite ejecutar el modelo en GPUs con 6 GB de VRAM o incluso en CPU, lo que sirve para pruebas de concepto en equipos de gama baja.
- Benchmarking de cuantizaciones: comparar las distintas variantes (de Q2_K a f16) permite medir el impacto de la cuantizacion en la calidad de las respuestas de un modelo conversacional de 9B, usando la tabla de tamanos proporcionada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~3,9 GB; Q3_K_M ~4,9 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,7 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,6 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q8; RTX 4090 para f16 o contextos largos; A100/H100 solo si se necesita throughput alto, no por requisitos de memoria.
- Cabe en GPU de consumo: si, desde una GTX 1060 6 GB (Q2_K/Q3) hasta una RTX 4090 (f16).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, y servidores compatibles con GGUF. El repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles (no documentados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dirty-Shirley-v1-9B-Uncensored-TIES-GGUF | 9,24B | no disponible | no disponible | GGUF | Merge TIES sin documentar, solo ingles |
| Modelos 9B tipo Gemma 2 9B (referencia) | 9,24B | 8K | Gemma license | safetensors, GGUF | Modelo oficial con benchmarks publicados; comparacion orientativa, no verificado en esta ficha |
| Modelos ~8B tipo Llama 3.1 8B (referencia) | 8,03B | 128K | Llama license | safetensors, GGUF | Amplia documentacion y ecosistema; comparacion orientativa |

No se dispone de datos de rendimiento del modelo para una comparacion cuantitativa; la tabla anterior es solo orientativa por tamano y categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura exacta, contexto, dataset ni proceso de entrenamiento del modelo base.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; verificar antes de cualquier despliegue en produccion.
- Modelo "uncensored": puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa y no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no evaluado: no hay benchmarks que cuantifiquen su fiabilidad.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Adopcion muy baja (80 descargas, 1 like): poca validacion por parte de la comunidad y sin garantias de mantenimiento.
- Las cuantizaciones son estaticas (no imatrix), por lo que la calidad en tamanos bajos (Q2_K, Q3_K_S) puede degradarse mas que con cuantizaciones ponderadas.
- El repo ocupa 83,5 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Dirty-Shirley-v1-9B-Uncensored-TIES-GGUF
- Modelo base: https://huggingface.co/Mantis2024/Dirty-Shirley-v1-9B-Uncensored-TIES
- Pagina de descargas del autor: https://hf.tst.eu/model#Dirty-Shirley-v1-9B-Uncensored-TIES-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
