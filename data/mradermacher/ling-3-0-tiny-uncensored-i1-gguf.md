# mradermacher/Ling-3.0-tiny-Uncensored-i1-GGUF

## Resumen

Ling-3.0-tiny-Uncensored-i1-GGUF es una cuantizacion GGUF del modelo Ling-3.0-tiny-Uncensored, publicada por mradermacher, un conocido creador de cuantizaciones del ecosistema Hugging Face. El modelo base, desarrollado por el usuario hletrd, es una version "abliterated" (sin los mecanismos de rechazo habituales) del modelo Ling-3.0-tiny, lo que da lugar a un modelo descensurado orientado a generacion conversacional sin filtros de seguridad integrados.

El modelo cuenta con aproximadamente 7.890 millones de parametros totales y emplea una arquitectura hibrida denominada "bailing_hybrid" con componentes de mezcla de expertos (MoE), segun las etiquetas de la model card. Esta publicado bajo licencia MIT, lo que permite uso comercial sin restricciones significativas, y esta disponible exclusivamente en ingles.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo artefacto: una arquitectura hibrida MoE de tamano contenido, la eliminacion de los mecanismos de rechazo (abliteration) y una distribucion en multiples cuantizaciones GGUF con calibracion imatrix. Esto lo hace interesante para experimentacion local en hardware de consumo, aunque con las advertencias propias de un modelo descensurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid con componentes MoE (mezcla de expertos) |
| Parametros totales | 7.893.392.800 (~7,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); el modelo base en bfloat16 |
| Tamano del repo | 11,2 GB |
| Modelo base | hletrd/Ling-3.0-tiny-Uncensored |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "bailing_hybrid" y "moe", lo que indica una arquitectura transformer hibrida con capas de mezcla de expertos. No se dispone de informacion detallada sobre el numero de expertos, el ratio de activacion ni la composicion exacta de las capas hibridas. El modelo base se distribuye en bfloat16 y esta marcado como "abliterated" y "uncensored", lo que implica que se ha aplicado una tecnica de abliteration (tipicamente la eliminacion o proyeccion ortogonal de la direccion de rechazo en el espacio de activaciones) para reducir la tendencia del modelo a negarse a responder.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion realizada por mradermacher emplea calibracion imatrix (importance matrix), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas equivalentes. El repositorio incluye el fichero imatrix para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento basico y respuesta a instrucciones, aunque sin datos publicados de benchmarks que lo confirmen.
- Comportamiento descensurado: el proceso de abliteration reduce los rechazos ante peticiones que un modelo alineado rechazaria.
- Arquitectura MoE que, en teoria, permite un coste de inferencia inferior al de un modelo denso del mismo tamano total, aunque se desconoce el numero de parametros activos.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentacion con modelos descensurados en local: el modelo permite investigar el comportamiento de un LLM sin mecanismos de rechazo en un entorno controlado, util para estudiar sesgos y alineacion.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M e IQ4_XS, el modelo puede ejecutarse en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde un modelo alineado rechazaria la peticion.
- Investigacion sobre abliteration: comparar el comportamiento del modelo base alineado frente a esta version descensurada permite evaluar el impacto de la tecnica en calidad y coherencia.
- Prototipado de asistentes conversacionales en ingles: para productos internos o demos donde no se requiera filtrado de contenido y se priorice la fluidez conversacional.
- Fine-tuning posterior: al estar bajo licencia MIT y en formato GGUF, sirve como punto de partida para experimentos de ajuste o para generar variantes cuantizadas propias con el fichero imatrix incluido.
- Evaluacion de cuantizaciones: el repositorio ofrece un abanico amplio de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite medir el degradado de calidad segun la precision, un caso de uso habitual en investigacion de eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para cuantizaciones IQ1/IQ2, 4-5 GB para Q4_K_M, y 6-7 GB para Q6_K (estimacion basada en el tamano de los ficheros GGUF, no en mediciones publicadas).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en bfloat16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-i1-GGUF | ~7,89 mil millones | no disponible | MIT | GGUF | Version descensurada cuantizada con imatrix |
| Ling-3.0-tiny-Uncensored (base) | ~7,89 mil millones | no disponible | MIT | bfloat16 (safetensors) | Modelo original sin cuantizar |
| Qwen3-30B-A3B-abliterated-GGUF | ~30 mil millones (MoE) | no disponible | no disponible | GGUF | Alternativa descensurada MoE de mayor tamano, tambien cuantizada por mradermacher |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo descensurado: la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o peligroso sin filtros. No es apto para despliegues publicos sin moderacion adicional.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad factual, y los modelos descensurados suelen presentar menor adherencia a la verdad.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas sera deficiente.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- Sin datos de benchmarks: no hay evidencia publica de su calidad en tareas estandar (MMLU, HumanEval, GSM8K), lo que dificulta comparaciones rigurosas.
- Licencia MIT: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado.
- Procedencia del modelo base: hletrd es un autor poco documentado, y no se dispone de informacion sobre el entrenamiento original ni sobre la calidad del proceso de abliteration.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ling-3.0-tiny-Uncensored-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
