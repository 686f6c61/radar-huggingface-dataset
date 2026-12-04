# mradermacher/Qwensploit-V2-27B-heretic-GGUF

## Resumen

Qwensploit-V2-27B-heretic-GGUF es la version cuantizada en formato GGUF del modelo Qwensploit-V2-27B-heretic, un modelo de lenguaje de 27.320.697.856 parametros (~27,3B) derivado de la familia Qwen 3.8 y especializado en ciberseguridad. El autor de los pesos originales es dsdsdewe, mientras que esta publicacion corresponde al cuantizador mradermacher, conocido por producir versiones GGUF de modelos abiertos para su uso en llama.cpp y herramientas compatibles.

El modelo se distribuye con la etiqueta "heretic", que en la practica indica que ha sido sometido a un proceso de ablation orientado a reducir los rechazos (reduced-refusals) ante peticiones que un modelo alineado convencionalmente rechazaria. Esta orientacion lo hace relevante para tareas de investigacion en seguridad ofensiva y defensiva, analisis de vulnerabilidades y generacion de contenido tecnico sensible, pero tambien plantea consideraciones eticas y legales importantes.

La relevancia actual del modelo radica en su tamano intermedio (27B), que permite desplegarlo en hardware de gama alta de consumo con cuantizaciones agresivas, y en su especializacion en un dominio (ciberseguridad) donde los modelos generalistas suelen mostrar rechazos excesivos. El repositorio incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de suplementos multimodales (mmproj) que sugieren capacidades de vision heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.8, segun tags del autor) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles, segun model card) |
| Licencia | other / see-base-models (ver enlace de licencia en la model card) |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la referencia a Qwen 3.8 en los tags. Se trata de un transformer de aproximadamente 27,3B parametros, sin indicios de que sea un modelo de mezcla de expertos (MoE), dado que no se especifican parametros activos. El modelo base dsdsdewe/Qwensploit-V2-27B-heretic incorpora tecnicas de ablation ("heretic") para reducir la tasa de rechazos, un proceso que tipicamente consiste en identificar y modular las direcciones de activacion asociadas a comportamientos de negativa, sin reentrenar el modelo desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La presencia de suplementos mmproj en el repositorio GGUF indica que el modelo base conserva capacidades multimodales (vision), probablemente heredadas de la variante Qwen 3.8 multimodal. La especializacion en ciberseguridad sugiere un ajuste fino sobre datos del dominio, aunque no se documenta su alcance ni procedencia.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno (tag conversational).
- Capacidades de ciberseguridad: analisis de vulnerabilidades, generacion de payloads, explicacion de tecnicas de explotacion y contenido tecnico ofensivo/defensivo, segun la especializacion declarada.
- Reduccion de rechazos (reduced-refusals) gracias al proceso de ablation "heretic", lo que permite abordar peticiones que modelos alineados rechazarian.
- Capacidades multimodales (vision) inferidas de la presencia de ficheros mmproj en el repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Investigacion en seguridad ofensiva: el modelo puede generar y explicar tecnicas de explotacion, payloads y vectores de ataque en entornos controlados de laboratorio, aprovechando su ajuste especifico y la reduccion de rechazos para tareas de red teaming autorizado.
- Analisis de vulnerabilidades y revision de codigo: puede asistir en la identificacion de patrones inseguros en fragmentos de codigo y proponer mitigaciones, integrandose en pipelines de revision de seguridad.
- Formacion y concienciacion en ciberseguridad: genera escenarios de ataque simulados y explicaciones didacticas para programas de entrenamiento interno, con la ventaja de no bloquear contenido tecnico legitimo.
- Redaccion de informes tecnicos de seguridad: sintetiza hallazgos, describe cadenas de explotacion y documenta procedimientos, con capacidad conversacional para refinar el contenido de forma iterativa.
- Pruebas de robustez de sistemas de moderacion: al ser un modelo con rechazos reducidos, sirve para evaluar la eficacia de filtros y clasificadores de contenido en entornos de investigacion.
- Despliegue local en estaciones de trabajo de seguridad: las cuantizaciones Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta, facilitando su uso en entornos air-gapped donde no se puede enviar codigo o datos a APIs externas.
- Analisis de documentos tecnicos con vision (si se carga el mmproj): extraccion de informacion de capturas, diagramas de red o documentacion escaneada en flujos de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero como referencia aproximada, mas overhead de contexto):
  - Q2_K: ~11,3 GB
  - Q3_K_M: ~13,8 GB
  - Q4_K_M: ~17,1 GB
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~22,5 GB
  - Q8_0: ~29,1 GB
- GPU recomendadas: para Q4_K_M y superiores, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A100 40GB, H100). Para Q2_K/Q3_K, GPUs de 16 GB pueden ser suficientes con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K/Q3_K y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. El tag endpoints_compatible sugiere integracion con infraestructuras de inferencia estandar. Para el modelo base en safetensors, vLLM o TGI serian las opciones naturales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwensploit-V2-27B-heretic (este) | ~27,3B | no disponible | Ciberseguridad, rechazos reducidos | other / see-base-models | GGUF, safetensors |
| Qwen 3.8 (base de referencia) | no disponible | no disponible | Generalista | no disponible | no disponible |
| Modelos de ciberseguridad abiertos de ~30B | no disponible | no disponible | Ciberseguridad | variable | variable |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La reduccion de rechazos ("heretic") implica que el modelo puede generar contenido sensible, ofensivo o potencialmente peligroso en el ambito de ciberseguridad; su uso debe restringirse a entornos autorizados y con supervision.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion tecnica incorrecta, especialmente en detalles de exploits o procedimientos, con consecuencias graves si se aplica sin validacion.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia: "other / see-base-models" con enlace a la licencia del modelo base; es imprescindible revisar los terminos antes de cualquier uso comercial, ya que pueden imponer restricciones adicionales.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta sin verificacion empirica.
- El modelo base y sus derivados pueden arrastrar sesgos del corpus de entrenamiento original de Qwen, no documentados en esta ficha.
- La especializacion en ciberseguridad y la ablation de rechazos pueden degradar el rendimiento en tareas generales respecto al modelo base sin modificar.
- No hay informacion sobre el proceso de cuantizacion mas alla de los tipos estaticos; las cuantizaciones IQ (imatrix) estan en un repositorio separado (i1-GGUF) y pueden ofrecer mejor calidad por tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwensploit-V2-27B-heretic-GGUF
- Modelo base: https://huggingface.co/dsdsdewe/Qwensploit-V2-27B-heretic
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Qwensploit-V2-27B-heretic-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwensploit-V2-27B-heretic-GGUF
- Enlace de licencia referenciado: https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
