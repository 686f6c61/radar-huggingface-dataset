# mradermacher/Inkling-2-Mini-LV-GGUF

## Resumen

Inkling-2-Mini-LV es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario svensziglevics y especializado en letón (lv) e inglés (en). La versión aquí documentada es una cuantización estática en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 26.070 millones de parámetros totales, lo que lo sitúa en la categoría de modelos medianos-grandes dentro del ecosistema open source.

La relevancia de esta ficha radica en que se trata de una de las pocas alternativas abiertas con foco explícito en letón, un idioma con escasa representación en el ecosistema de modelos fundacionales. La licencia Apache 2.0 facilita su uso comercial y su integración en productos, y la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 (además de variantes IQ y multi-modales) amplía el abanico de despliegues posibles, desde GPUs de consumo hasta servidores con aceleradores profesionales.

La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card del cuantizador se limita a listar los ficheros GGUF y a remitir al modelo base. Por tanto, varios apartados de esta ficha indican "no disponible" cuando no existen datos verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal); variantes i1 (imatrix) en repo separado |
| Idiomas soportados | Leton (lv) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como MoE (Mixture of Experts), lo que implica que solo una fraccion de los parametros totales se activa por token, reduciendo el coste computacional en inferencia respecto a un modelo denso del mismo tamano. Sin embargo, no se especifica en la informacion disponible el numero de expertos, el numero de parametros activos por token, la estrategia de enrutamiento ni la arquitectura exacta del transformer subyacente.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens procesados, la composicion del corpus (proporcion leton/ingles, fuentes, filtrado), ni sobre si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La model card del cuantizador unicamente indica que se trata de cuantizaciones estaticas del modelo `svensziglevics/Inkling-2-Mini-LV`, generadas con herramientas del ecosistema (se mencionan tilde y unsloth en los tags). El sufijo "LV" y la etiqueta "latvian" confirman la especializacion en leton, pero no se aportan detalles sobre el proceso de adaptacion o entrenamiento especifico para ese idioma.

## Capacidades

- Generacion de texto conversacional en leton e ingles, segun los tags `conversational` y los idiomas declarados.
- Razonamiento y generacion de texto general: al ser un modelo de 26B totales en arquitectura MoE, se espera capacidad para tareas de comprension y generacion, aunque no hay evaluaciones publicadas que lo confirmen.
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (proyeccion multimodal), lo que sugiere soporte de entrada de imagenes en el modelo base; la naturaleza exacta de esta capacidad no esta documentada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a leton e ingles segun la model card; no se declaran otros idiomas.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en leton: el modelo puede gestionar conversaciones multi-turno en leton, un idioma con poca cobertura en modelos abiertos, lo que lo hace adecuado para empresas que operan en el mercado leton y necesitan un asistente local sin depender de APIs propietarias.
- Traduccion leton-ingles: dado que declara ambos idiomas, puede emplearse en pipelines de traduccion automatica o postedicion, especialmente en dominios donde los modelos multilingues genericos rinden peor por falta de datos de leton.
- Generacion de contenido editorial en leton: redaccion de articulos, resumenes y textos de marketing en leton con control de tono, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Procesamiento de documentos con componente visual: gracias a los ficheros `mmproj`, podria emplearse en tareas de extraccion de informacion de imagenes o documentos escaneados, aunque esta capacidad requiere validacion empirica por falta de documentacion.
- Despliegue en infraestructura local o soberana: al estar disponible en GGUF y con licencia permisiva, encaja en escenarios donde los datos no pueden salir de la organizacion (administracion publica, sector legal en Letonia) y se requiere ejecucion on-premise.
- Investigacion en modelos de baja resource para lenguas balticas: sirve como base para fine-tuning o evaluacion comparativa de tecnicas de adaptacion linguistica en leton, dado su tamano manejable y su licencia abierta.
- Prototipado rapido con llama.cpp u Ollama: las cuantizaciones Q4_K_M (17,6 GB) permiten iterar en una estacion de trabajo con GPU de consumo, acelerando el desarrollo de aplicaciones en leton antes de escalar a produccion.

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
  - Añadir ~0,4-0,7 GB si se usa el suplemento multimodal `mmproj`.
- GPU recomendadas:
  - Q4_K_M o inferiores: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) solo con Q2_K/Q3_K_S.
  - Q5_K_M y superiores: A100 40 GB, H100 80 GB, o configuraciones multi-GPU en consumer.
  - Despliegue en CPU: viable con llama.cpp para cuantizaciones bajas, con throughput reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones hasta Q6_K; Q8_0 requiere 32 GB o reparto entre GPU y RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). Para el modelo base en safetensors, vLLM o TGI si la arquitectura MoE esta soportada (no confirmado).
- Latencia y throughput estimados: no disponibles; dependeran del hardware, la cuantizacion y el numero de parametros activos del MoE, que no se ha publicado.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas suficientes para establecer una comparativa rigurosa con alternativas. A continuacion se ofrece una comparacion a nivel de metadatos verificables:

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-LV (este) | ~26,07 B (MoE) | no disponible | lv, en | Apache 2.0 | GGUF, safetensors |
| Modelo base `svensziglevics/Inkling-2-Mini-LV` | ~26,07 B (MoE) | no disponible | lv, en | Apache 2.0 | safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la informacion proporcionada modelos abiertos directamente comparables con foco en leton y tamano similar; la comparativa cuantitativa queda pendiente de benchmarks publicos.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay evaluaciones publicadas de MMLU, HumanEval, GSM8K ni de tareas en leton, por lo que el rendimiento real es desconocido y debe validarse antes de produccion.
- Sesgos desconocidos: al no documentarse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, etnicos o politicos; se recomienda auditoria previa en aplicaciones sensibles.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones de factualidad no puede cuantificarse, y es especialmente relevante en un modelo con cobertura limitada de idiomas.
- Cobertura linguistica restringida: solo letron e ingles declarados; el uso en castellano u otros idiomas probablemente degrade la calidad y no esta soportado oficialmente.
- Capacidad multimodal sin documentar: la presencia de ficheros `mmproj` sugiere vision, pero no hay model card que describa el encoder, la resolucion de entrada ni el rendimiento; tratarla como experimental.
- Detalles de arquitectura MoE no publicados: sin conocer parametros activos ni contexto, es dificil estimar coste real de inferencia y planificar capacidad.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S degradan notablemente la perplejidad (segun la grafica referenciada en la model card); para produccion se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que el modelo base no imponga restricciones adicionales (la model card del cuantizador declara Apache 2.0, consistente con el base).
- Repositorio de 190,5 GB: descargar el conjunto completo de cuantizaciones requiere planificar almacenamiento; conviene bajar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Inkling-2-Mini-LV-GGUF
- Modelo base: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Inkling-2-Mini-LV-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-LV-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
