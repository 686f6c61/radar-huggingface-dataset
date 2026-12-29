# mradermacher/Kintsugi2-35B-A3B-GGUF

## Resumen

Kintsugi2-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por schneewolflabs y publicado bajo licencia Apache 2.0. Esta ficha corresponde a la version cuantizada en formato GGUF que mantiene el usuario mradermacher, pensada para inferencia local con llama.cpp y herramientas compatibles. El modelo parte de una arquitectura de la familia Qwen (etiquetada como "qwen4" en los metadatos) y ha sido sometido a un fine-tuning completo supervisado (SFT) sobre el dataset Kintsugi-v2-Stage1-SFT.

La nomenclatura 35B-A3B indica aproximadamente 35.000 millones de parametros totales y del orden de 3.000 millones de parametros activos por token, un esquema MoE que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, lo que refleja el total almacenado incluyendo capas auxiliares (por ejemplo, el proyector multimodal si lo hubiera), y el repositorio GGUF ocupa 122,6 GB con todos los ficheros.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en varios niveles de precision (Q2_K hasta Q8_0, mas ficheros mmproj multimodales) de un MoE multilingue con soporte de ingles, japones y chino, orientado a tareas conversacionales y de "decensoring" segun los tags del autor. La ventana de contexto y el numero exacto de parametros activos no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) tipo transformer, familia Qwen ("qwen4" en tags) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial 35B; cifra reportada por el Hub sin desglose) |
| Parametros activos | No disponible (la denominacion A3B sugiere ~3.000 millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, mas f16 y mmproj-f16/mmproj-Q8_0 |
| Idiomas soportados | Ingles (en), japones (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de mradermacher); modelo base en safetensors (bfloat16, transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo mixture of experts, heredada de la familia Qwen segun los tags proporcionados. El sufijo A3B de la nomenclatura indica que, aunque el modelo enruta entre un gran numero de expertos, solo una fraccion pequena se activa por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano total. El modelo base se ha entrenado y publicado en bfloat16 y ha sido objeto de un ajuste fino completo supervisado (SFT) distribuido con FSDP, segun los tags del repositorio, sobre el dataset schneewolflabs/Kintsugi-v2-Stage1-SFT.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de las capacidades mencionadas en los tags: japones y decensoring), ni sobre si hubo fases de RLHF o DPO posteriores. Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia arquitectura MoE del modelo base y la disponibilidad de ficheros mmproj que sugieren soporte multimodal en el modelo original. Cualquier detalle adicional sobre el preentrenamiento debe consultarse en la ficha del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, japones y chino.
- Razonamiento y resolucion de tareas generales propias de un modelo de lenguaje de base Qwen ajustado con SFT.
- Capacidad multimodal presumible: el repositorio incluye ficheros mmproj-f16 y mmproj-Q8_0 como "multi-modal supplement", lo que indica soporte de entrada de imagenes en la variante completa.
- Etiquetado como tarea de "decensoring" y especializacion en japones segun los tags del autor.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Chat conversacional multilingue en japones, ingles y chino: util en atencion al cliente o asistentes virtuales que deben alternar entre los tres idiomas con unicidad de modelo, aprovechando la cuantizacion GGUF para desplegar en servidores modestos con llama.cpp.
- Traduccion y localizacion japones-castellano via ingles: el modelo puede actuar como pivote en pipelines documentales donde el japones es idioma fuente y el ingles intermedio, usando cuantizaciones Q4_K_S o Q5_K_M para equilibrar calidad y coste.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, el modelo puede integrarse en flujos de OCR y extraccion de informacion (facturas, tickets, capturas) en idiomas asiaticos, desplegando llama.cpp con soporte multimodal.
- Generacion de codigo y scripts en entornos de desarrollo: aunque no hay benchmarks especificos, la base Qwen y el SFT permiten autocompletado y generacion de codigo en cuadernos locales, ejecutando sobre GPU de consumo con Q4_K_M.
- Moderacion y reescritura de contenido en japones: el tag "decensoring" sugiere que el modelo ha sido ajustado para reducir rechazos excesivos en literatura japonesa; puede emplearse en revisiones editoriales internas donde el filtrado estandar sea demasiado agresivo.
- Investigacion academica sobre modelos MoE cuantizados: al publicarse en varios niveles de cuantizacion, el modelo sirve como caso de estudio para medir degradacion de perplejidad y calidad entre Q2_K y Q8_0 en modelos de ~35B totales con ~3B activos.
- Prototipado de agentes locales: si se confirma tool calling en pruebas propias, el modelo puede desplegarse en entornos offline con Ollama o llama.cpp, sirviendo de backend para automaciones de escritorio sin salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano de fichero, que incluye algo de overhead de runtime): Q2_K ~25,7 GB; Q4_K_S ~35,3 GB; Q8_0 ~60,4 GB. La cuantizacion IQ4_XS y Q3_K/Q4_K_M se mencionan en los tags pero no se listan con tamano en la informacion proporcionada.
- Aunque el modelo activa solo ~3B parametros por token (segun la denominacion A3B), los pesos totales deben residir en memoria, por lo que los requisitos de VRAM se acercan a los de un modelo denso de tamano similar al total de parametros.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q8_0 (60,4 GB) con margen; A100 40 GB o RTX 6000 Ada 48 GB para Q4_K_S/Q4_K_M (35,3 GB); dos RTX 4090 de 24 GB en paralelo para Q4_K_S; RTX 4090 con Q2_K (25,7 GB) apenas cabe en 24 GB, por lo que es aconsejable usar Q3_K_S o inferencia en CPU. Los ficheros mmproj (0,7-1,0 GB) anaden a esos requisitos cuando se usa vision.
- Cabe en GPU de consumo solo en cuantizaciones muy bajas (Q2_K en RTX 3090/4090 de 24 GB con margen minimo); para uso comodo en consumer se recomienda offload a CPU en capas altas o RAM de 64 GB o mas.
- Opciones de despliegue: llama.cpp (motor de referencia para GGUF), Ollama, LM Studio, text-generation-webui y cualquier backend compatible con GGUF; para el modelo base en bfloat16 se podria usar vLLM o TGI, si el soporte de la arquitectura MoE concreta lo permite (no verificado en la informacion).
- Latencia y throughput: no disponibles. En terminos generales, un MoE con ~3B activos sobre Q4_K_S en una RTX 4090 puede alcanzar decenas de tokens por segundo, pero no hay medidas publicadas para este modelo.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la fuente consultada. Se recomienda revisar la ficha del modelo base schneewolflabs/Kintsugi2-35B-A3B para referencias a variantes de la familia Qwen MoE.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kintsugi2-35B-A3B (esta ficha) | 35B-A3B (56.376.690.560 segun Hub) | No disponible | Apache 2.0 | GGUF en repo de mradermacher; base en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los sesgos conocidos no estan documentados; como modelo ajustado con SFT sobre un dataset concreto, puede reproducir sesgos del corpus de entrenamiento en en/ja/zh.
- Riesgo de alucinacion propio de modelos generativos: no hay evaluaciones publicadas de factualidad, por lo que en produccion debe combinarse con validacion externa.
- La ventana de contexto no se especifica en la ficha; no asuma mas alla de lo documentado en la model card del base.
- El tag "decensoring" indica que el modelo puede reducir el filtrado de contenido sensible o NSFW en japones; en entornos corporativos conviene revisar la politica de contenido antes de exponerlo a usuarios finales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda cualquier restriccion de su base schneewolflabs/Kintsugi2-35B-A3B; revisar la ficha del base antes de desplegar.
- Las cuantizaciones Q2_K y Q3_K sacrifican calidad notablemente; para produccion se recomienda Q4_K_S o Q5_K_M como minimo.
- No hay benchmarks publicados ni feedback de la comunidad (0 descargas, 0 likes en el momento de redactar), por lo que su rendimiento real frente a rivales no esta verificado.
- El tamano total de los pesos GGUF (60,4 GB en Q8_0) puede superar las capacidades de muchas tarjetas consumer; planificar despliegue en servidor o con GPU multiples.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Kintsugi2-35B-A3B-GGUF
- Modelo base: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
- Repositorio de cuantizaciones y solicitudes: https://huggingface.co/mradermacher/model_requests
- Visor de cuantizaciones: https://hf.tst.eu/model#Kintsugi2-35B-A3B-GGUF
- Guia de uso de GGUF de referencia: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Paper o blog del modelo: no disponible
