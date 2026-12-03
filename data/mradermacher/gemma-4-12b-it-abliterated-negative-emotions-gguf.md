# mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF

## Resumen

`mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF` es una distribucion en formato GGUF de un modelo derivado de la familia Gemma 4 de Google, publicada por el usuario mradermacher. El modelo de origen, `andreafanfani/gemma-4-12B-it-abliterated-negative-emotions`, aplica dos transformaciones sobre una base Gemma 4 de 12B instruida: un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y un ajuste de personalidad orientado a suprimir emociones negativas en las respuestas. El resultado es un modelo conversacional de aproximadamente 11.907 millones de parametros con pesos cuantizados listos para inferencia local.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo de cuantizacion estatica completa (desde Q2_K hasta Q8_0, mas cuantizaciones IQ disponibles en un repositorio hermano) realizada con la herramienta de mradermacher, ampliamente utilizada en el ecosistema llama.cpp. Por otro, ilustra una tendencia creciente de modificaciones de "steering" de personalidad y emociones sobre modelos abiertos, con implicaciones tecnicas y eticas que conviene evaluar antes de un uso en produccion.

El modelo esta etiquetado como compatible con endpoints, con licencia Apache 2.0 en el repositorio, aunque la model card enlaza a la licencia oficial de Gemma 4 de Google, lo que introduce una ambiguedad juridica relevante. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), segun modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; cuantizaciones ponderadas/imatrix en repositorio i1 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 en el repositorio; la model card enlaza a la licencia oficial de Gemma 4 |
| Formato de pesos | GGUF (mas mmproj en f16 y Q8_0 para el componente multimodal) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer decoder-only de la familia Gemma 4, con 11.907 millones de parametros totales segun los pesos safetensors del modelo base. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto nativa en la informacion proporcionada. La presencia de archivos `mmproj` (multi-modal supplement) en f16 y Q8_0 sugiere que el modelo base incorpora un proyector multimodal, presumiblemente para entrada de imagenes, aunque no se detalla su funcionamiento.

El entrenamiento del modelo de origen combina tres elementos: una base Gemma 4 de 12B instruida (con el ajuste instruccional original de Google, cuyos detalles de RLHF o DPO no se documentan aqui), un proceso de abliteration que elimina direcciones de activacion asociadas al rechazo de peticiones, y un ajuste adicional de "emotion steering" o "personality steering" orientado a reducir la expresion de emociones negativas. La model card etiqueta el modelo como "reproducible" y "heretic", terminos que en la comunidad hacen referencia a la eliminacion de comportamientos de rechazo. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni la metodologia exacta de steering.

La aportacion tecnica de este repositorio concreto es la cuantizacion estatica mediante la herramienta de mradermacher, que genera variantes desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), incluyendo cuantizaciones IQ4_XS (6,8 GB) y la serie K completa. Las cuantizaciones ponderadas con imatrix se publican por separado en el repositorio `-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, heredada de la base Gemma 4 instruida.
- Razonamiento general y respuesta a instrucciones; el nivel exacto no esta documentado.
- Procesamiento multimodal potencial gracias a los archivos mmproj incluidos, aunque la naturaleza exacta de la modalidad (vision u otra) no se detalla.
- Comportamiento de "abliterated": menor tendencia a rechazar peticiones que el modelo base original.
- Steering de personalidad orientado a suprimir emociones negativas en las respuestas.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en plataformas de inferencia gestionada.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Experimentacion en investigacion sobre steering de personalidad: el modelo permite estudiar como el ajuste de emociones negativas afecta a la calidad y coherencia de las respuestas conversacionales, comparandolo con la base Gemma 4 sin modificar.
- Despliegue local en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (7,5 GB) cabe en GPUs con 8-12 GB de VRAM y permite ejecutar un modelo de 12B con latencia aceptable mediante llama.cpp u Ollama.
- Generacion de texto creativo con tono controlado: el ajuste de emociones negativas puede ser util para producir narrativa o dialogos con un registro mas neutro o positivo, aunque requiere validacion manual de la calidad.
- Prototipado rapido de asistentes conversacionales en ingles: la disponibilidad de cuantizaciones pequenas (Q2_K, 4,9 GB) permite iterar en maquinas modestas antes de escalar a un modelo mayor.
- Evaluacion comparativa de tecnicas de abliteration: investigadores pueden medir la degradacion de capacidades (razonamiento, coherencia) frente al modelo original usando distintos niveles de cuantizacion.
- Analisis de robustez y seguridad: el modelo sirve como caso de estudio para auditar como la eliminacion de rechazos y el steering emocional afectan a la probabilidad de generar contenido inapropiado, en entornos controlados de red teaming.
- Inferencia en CPU o sistemas con poca VRAM: las variantes Q2_K y Q3_K_S (4,9-5,6 GB) permiten ejecucion en CPU con llama.cpp, util para pruebas offline o entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto): Q2_K ~5-6 GB; Q3_K_S ~6-7 GB; Q4_K_S ~8 GB; Q4_K_M ~8,5-9 GB; Q5_K_M ~9,5-10 GB; Q6_K ~11 GB; Q8_0 ~14 GB.
- El componente multimodal anade 0,2-0,3 GB adicionales si se usa el proyector mmproj.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080, RTX 4090 (24 GB) para las variantes altas; A100 o H100 para despliegue con throughput alto y contexto largo.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB (con contexto reducido) hasta Q8_0 en GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`). vLLM y TGI requeririan conversion a safetensors del modelo base, no del GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| gemma-4-12B-it-abliterated-negative-emotions (este, GGUF) | 11,9B | no disponible | en | apache-2.0 / Gemma 4 | GGUF | Abliterated + steering emocional |
| andreafanfani/gemma-4-12B-it-abliterated-negative-emotions | 11,9B | no disponible | en | no disponible | safetensors | Modelo base sin cuantizar |
| Gemma 4 12B IT (original de Google) | ~12B | no disponible | multilingue | Gemma 4 license | safetensors | Base instruida sin modificaciones |
| mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF | 11,9B | no disponible | en | apache-2.0 / Gemma 4 | GGUF (imatrix) | Misma base, cuantizaciones ponderadas |

La comparativa con otros modelos de 12B de la misma categoria (por ejemplo, variantes abliterated de Llama o Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration degrada sistematicamente la coherencia y las capacidades de razonamiento respecto al modelo original; no se han publicado evaluaciones cuantitativas de esta degradacion.
- El steering de emociones negativas puede producir respuestas artificialmente neutras o evasivas, con perdida de matices en tareas que requieren juicio critico o advertencias de seguridad.
- Riesgo elevado de alucinacion y de generar contenido inapropiado al haberse reducido los mecanismos de rechazo; no se recomienda su uso sin filtros externos en aplicaciones de cara al publico.
- Soporte unicamente en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Ambiguedad de licencia: el repositorio declara apache-2.0, pero la model card enlaza a la licencia oficial de Gemma 4 de Google, que impone restricciones de uso adicionales. Verificar la licencia aplicable antes de un uso comercial.
- No se documenta la longitud de contexto nativa; las cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad de forma notable y pueden agravar los problemas de coherencia.
- El modelo base incorpora un proyector multimodal, pero no se especifica que modalidades soporta ni con que calidad; el uso multimodal debe validarse empiricamente.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta una evaluacion objetiva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Modelo base (safetensors): https://huggingface.co/andreafanfani/gemma-4-12B-it-abliterated-negative-emotions
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/gemma-4-12B-it-abliterated-negative-emotions-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-12B-it-abliterated-negative-emotions-GGUF
- Licencia oficial de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
