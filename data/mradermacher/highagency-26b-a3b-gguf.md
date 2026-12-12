# mradermacher/HighAgency-26B-A3B-GGUF

## Resumen

HighAgency-26B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenAsym y orientado especificamente a tareas de agente personal y uso de herramientas (tool use). La version aqui descrita es una cuantizacion estatica en formato GGUF publicada por mradermacher, un mantenedor habitual de cuantizaciones para llama.cpp, que distribuye el modelo en multiples niveles de compresion (desde Q2_K hasta Q8_0) junto con un suplemento multimodal.

El modelo cuenta con 26.070.385.152 parametros totales (segun los pesos en safetensors del modelo base) y una arquitectura MoE, lo que sugiere que solo una fraccion de esos parametros se activa por token, aunque el dato exacto de parametros activos no esta disponible en la informacion proporcionada. La denominacion "A3B" en el nombre apunta a un diseno con aproximadamente 3 mil millones de parametros activos, pero esta cifra no aparece confirmada de forma explicita en la documentacion disponible.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de agente de 26B parametros en hardware de consumo mediante cuantizacion GGUF, con licencia Apache 2.0, lo que lo hace atractivo para prototipado de agentes locales y despliegues que requieren privacidad de datos. El modelo esta etiquetado como especializado en agentes, agentes personales y uso de herramientas, y solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetas adicionales: inkling2, strata, basalt, dflash2 |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B, sin confirmacion explicita) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 (suplemento multimodal) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 190,5 GB |
| Precisión de origen | etiquetas nvfp4, mxfp8 en el modelo base |
| Compatibilidad | endpoints_compatible, transformers, llama.cpp (via GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts. Las etiquetas de la model card incluyen terminos tecnicos como "inkling2", "strata", "basalt" y "dflash2", que probablemente designan componentes o variantes arquitectonicas internas del autor (OpenAsym), aunque no se dispone de documentacion publica que explique su funcionamiento en la informacion proporcionada. La presencia de las etiquetas "nvfp4" y "mxfp8" indica que el modelo base fue entrenado o distribuido con formatos de precision reducida (FP4 y FP8 con escalado en bloque), lo que es coherente con un diseno optimizado para eficiencia en inferencia.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco hay informacion sobre innovaciones como decodificacion especulativa o mecanismos de atencion lineal. La cuantizacion publicada por mradermacher es estatica (no imatrix); las versiones con imatrix estan disponibles en un repositorio separado (sufijo i1-GGUF).

## Capacidades

- Generacion de texto conversacional en ingles, con orientacion a dialogos multi-turno.
- Uso de herramientas (tool calling / function calling), segun las etiquetas "tool-use" y "agent".
- Comportamiento orientado a agentes: planificacion multi-paso y ejecucion de tareas encadenadas.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes o vision, aunque no se detalla la naturaleza exacta del modulo multimodal.
- Orientacion a "personal-agent": asistencia personal, automatizacion de tareas y gestion de flujos.
- No se documentan capacidades especificas de razonamiento matematico avanzado, generacion de codigo o modo de pensamiento (thinking mode) en la informacion disponible.

## Casos de uso

- Agente personal local: el modelo puede gestionar conversaciones multi-turno y ejecutar acciones mediante tool calling en un entorno de escritorio, manteniendo los datos del usuario en local gracias a su despliegue en GGUF con llama.cpp u Ollama.
- Automatizacion de tareas con herramientas: integracion en pipelines donde el modelo decide que funcion invocar (APIs, busquedas, operaciones de fichero) y encadena varios pasos, adecuado por su etiqueta "tool-use" y su naturaleza MoE de 26B con coste de inferencia reducido por token activo.
- Asistente de atencion al cliente en ingles: gestion de conversaciones multi-turno con contexto conversacional; la ventana de contexto no esta documentada, por lo que habria que validarla antes de produccion.
- Prototipado de agentes en hardware de consumo: las cuantizaciones Q4_K_M (17,6 GB) y Q5_K_M (20,0 GB) permiten ejecutar el modelo en GPUs consumer de 24 GB, lo que facilita el desarrollo de agentes sin infraestructura cloud.
- Procesamiento de documentos con componente visual: gracias a los ficheros mmproj, puede emplearse en tareas que combinen texto e imagenes, como extraccion de informacion de capturas o formularios, siempre que se valide la calidad del modulo multimodal.
- Entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en local, encaja en sectores regulados (sanidad, legal, finanzas) donde no se permite enviar datos a APIs externas.
- Evaluacion comparativa de agentes: util como base para experimentos de investigacion sobre planificacion multi-paso y uso de herramientas, dado su tamano manejable y su licencia permisiva.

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
- GPU recomendadas: para Q8_0 o Q6_K, GPU de 32 GB o mas (A100 40 GB, H100, RTX 5090 de 32 GB). Para Q4_K_M y Q5_K_M, GPU de 24 GB (RTX 4090, RTX 3090, A10G de 24 GB). Para Q3_K_M o IQ4_XS, GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB).
- Cabe en GPU consumer: si, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q3_K_M o IQ4_XS; en GPUs de 12 GB solo con Q2_K y asumiendo perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de endpoints (el tag "endpoints_compatible" lo indica). Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura MoE concreta esta implementado.
- Latencia y throughput: no disponibles. Al ser MoE, el throughput por token deberia ser superior al de un modelo denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HighAgency-26B-A3B (este) | 26,07B (MoE, activos no disponibles) | no disponible | Apache 2.0 | GGUF, safetensors | Orientado a agentes y tool use; solo ingles |
| Qwen3-30B-A3B | 30B (MoE, ~3B activos) | no disponible en esta ficha | Apache 2.0 | GGUF, safetensors | Referencia de la misma categoria MoE; mradermacher publica cuantizaciones equivalentes |
| Modelos densos de ~24-32B | 24-32B | variable | variable | GGUF, safetensors | Mayor coste por token al no ser MoE; comparables en VRAM con cuantizacion Q4 |

La comparacion con Qwen3-30B-A3B es la mas directa por tamano, arquitectura MoE y disponibilidad de cuantizaciones del mismo mantenedor, pero no se dispone de datos de rendimiento de HighAgency-26B-A3B para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto no esta especificada, lo que impide planificar despliegues con ventanas largas sin validacion previa.
- No hay benchmarks publicados: el rendimiento real en razonamiento, codigo o matematicas es desconocido y debe evaluarse empiricamente.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas de agente con tool calling, una llamada erronea puede tener efectos reales (escritura de ficheros, peticiones a APIs), por lo que se recomienda sandboxing y validacion de acciones.
- La cuantizacion Q2_K y Q3_K_S degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 190,5 GB; la descarga completa no es necesaria, pero conviene seleccionar solo el fichero de cuantizacion deseado.
- Aunque la licencia es Apache 2.0, el modelo base podria tener terminos adicionales no reflejados en esta ficha; conviene revisar la model card de OpenAsym/HighAgency-26B-A3B antes de uso comercial.
- Las etiquetas arquitectonicas propietarias (inkling2, strata, basalt, dflash2) no estan documentadas publicamente, lo que dificulta evaluar su comportamiento interno y su compatibilidad con herramientas de inferencia.
- El modulo multimodal (mmproj) no tiene documentacion sobre el tipo de entradas ni su calidad; validar antes de usar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/HighAgency-26B-A3B-GGUF
- Modelo base: https://huggingface.co/OpenAsym/HighAgency-26B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/HighAgency-26B-A3B-i1-GGUF
- Pagina de descargas del mantenedor: https://hf.tst.eu/model#HighAgency-26B-A3B-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- GitHub del mantenedor: https://github.com/mradermacher
