# mradermacher/Ichnia-GGUF

## Resumen

Ichnia-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Ichnia, desarrollado por AQ-MedAI y cuantizado por mradermacher. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) con 35.505.251.456 parametros totales, orientado a tareas de deep research, tool calling y agentes conversacionales. Esta publicado bajo licencia Apache 2.0 y soporta ingles y chino.

La relevancia de esta ficha radica en que las cuantizaciones GGUF permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio), algo inviable con los pesos completos en precision original. El repositorio ofrece 12 variantes de cuantizacion estatica, desde Q2_K (13,4 GB) hasta Q8_0 (37,9 GB), ademas de dos ficheros mmproj (proyector multimodal) en Q8_0 y f16.

El modelo esta disenado explicitamente para flujos agente y llamadas a herramientas, lo que lo hace candidato para pipelines de investigacion automatizada y orquestacion multi-paso. No obstante, la informacion publica disponible sobre el modelo base es limitada: no se detallan datos de entrenamiento, longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del repositorio |
| Parametros totales | 35.505.251.456 (aproximadamente 35,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y mmproj GGUF para el proyector multimodal |
| Tamano del repositorio | 244,7 GB |
| Modelo base | AQ-MedAI/Ichnia |
| Dataset de entrenamiento | AQ-MedAI/Ichnia-base-dataset |
| Libreria | transformers (repo original); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base Ichnia emplea una arquitectura de mezcla de expertos (mixture-of-experts, MoE), tal como indican las etiquetas del repositorio. Con 35,5 mil millones de parametros totales, el numero de parametros activos por token no esta publicado, por lo que no es posible estimar el coste computacional real por inferencia ni el ahorro frente a un modelo denso equivalente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la referencia a AQ-MedAI/Ichnia-base-dataset) ni sobre si se aplicaron tecnicas de RLHF, DPO o similar.

Las cuantizaciones son estaticas, generadas por mradermacher con la herramienta de conversion estandar de llama.cpp. El autor indica que no ha publicado cuantizaciones con imatrix o ponderadas en el momento de la ficha, aunque deja abierta la posibilidad de solicitarlas. La presencia de ficheros mmproj (proyector multimodal) sugiere que el modelo base incorpora capacidades de vision, aunque la model card no detalla el componente visual ni la resolucion de imagen soportada.

## Capacidades

- Generacion de texto conversacional y multi-turno, segun los tags "conversational" y "endpoints_compatible".
- Soporte de tool calling y function calling, explicitamente etiquetado en el repositorio.
- Capacidades de agente y razonamiento multi-paso, orientadas a flujos de deep research.
- Capacidad multimodal indicada por la presencia de ficheros mmproj (proyector de vision), sin detalle de resolucion o tipo de entrada.
- Multilingue limitado a ingles y chino.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion automatizada (deep research): el modelo puede orquestar busquedas y sintetizar resultados en pipelines de investigacion, dado su entrenamiento orientado a agentes y tool calling. La cuantizacion Q4_K_M (21,8 GB) permite desplegarlo en una unica GPU de 24 GB.
- Atencion al cliente multi-turno: su naturaleza conversacional y el soporte de tool calling permiten conectar el modelo a sistemas de ticketing o CRM para resolver consultas con llamadas a funciones (consulta de pedidos, estado de cuentas). La ventana de contexto no esta publicada, por lo que habria que validarla antes de produccion.
- Agentes de automatizacion de tareas: integrado en frameworks tipo LangChain o similar, el modelo puede planificar pasos, invocar herramientas y mantener estado en flujos multi-paso, aprovechando la etiqueta "agents".
- Generacion y revision de codigo asistida: aunque no hay benchmarks publicados de HumanEval, el soporte de tool calling permite integrarlo en pipelines de CI/CD para invocar linters, ejecutar tests o consultar documentacion mediante llamadas a funciones.
- Analisis de documentos con componente visual: los ficheros mmproj habilitan entrada de imagenes, util para extraer informacion de capturas, diagramas o documentos escaneados en combinacion con el modelo de texto.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q2_K (13,4 GB) y Q3_K_S (15,7 GB) permiten ejecutar el modelo en GPUs de 16 GB o incluso en CPU con suficiente RAM, habilitando prototipado local sin infraestructura de datacenter.
- Asistentes bilingues ingles-chino: para productos dirigidos a mercados angloparlantes y sinofonos, el modelo cubre ambos idiomas de forma nativa sin necesidad de modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos + overhead de contexto, orientativo):
  - Q2_K: 13,4 GB de pesos; aproximadamente 15-16 GB de VRAM con contexto moderado.
  - Q3_K_S: 15,7 GB; aproximadamente 17-18 GB.
  - Q4_K_S / Q4_K_M: 20,5-21,8 GB; aproximadamente 22-24 GB.
  - Q5_K_M: 25,5 GB; aproximadamente 27-28 GB.
  - Q6_K: 29,3 GB; aproximadamente 31-32 GB.
  - Q8_0: 37,9 GB; aproximadamente 40-42 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A6000 (48 GB); para Q8_0, A100 40/80 GB o H100. Las cuantizaciones Q2_K y Q3_K_S caben en GPUs de 16 GB como RTX 4080 o Tesla T4 (16 GB), con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o inferiores; en RTX 4080 (16 GB) solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de llama.cpp. No se recomienda vLLM ni TGI para GGUF, ya que estos priorizan safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la cuantizacion y el numero de parametros activos (no publicado). Al ser MoE, el throughput podria ser superior al de un modelo denso de 35,5B, pero no hay datos para confirmarlo.
- Nota: el repo original en transformers (AQ-MedAI/Ichnia) requeriria los pesos completos en safetensors, con un requisito de VRAM muy superior (del orden de 70 GB en bf16).

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar Ichnia con alternativas concretas de la misma categoria (MoE de ~35B orientados a agentes y tool calling), ya que no hay benchmarks publicados ni especificaciones detalladas del modelo base. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ichnia (GGUF) | 35,5B (MoE) | no disponible | Apache 2.0 | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datos en ingles y chino, es esperable un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinacion: no cuantificado; al ser un modelo orientado a agentes y deep research, la verificacion de hechos en produccion es recomendable.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada, lo que impide garantizar ventanas largas. El soporte multilingue se limita a ingles y chino; no hay evidencia de rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base es de AQ-MedAI y conviene revisar la licencia del repo original por si anade condiciones.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card (Q3_K_M marcada como "lower quality"). Las cuantizaciones estaticas sin imatrix pueden degradar mas que las ponderadas en tareas sensibles. No hay garantias de comportamiento en tool calling tras cuantizar a baja precision; se recomienda validar con pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria.
- El tamano del repositorio (244,7 GB) implica que descargar todas las variantes es costoso; conviene seleccionar una unica cuantizacion.
- La fecha de creacion (2026-12-23) y la ausencia de documentacion detallada del modelo base sugieren un lanzamiento reciente o poco documentado; procede precaucion antes de adoptarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ichnia-GGUF
- Modelo base: https://huggingface.co/AQ-MedAI/Ichnia
- Dataset de entrenamiento: https://huggingface.co/datasets/AQ-MedAI/Ichnia-base-dataset
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ichnia-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
