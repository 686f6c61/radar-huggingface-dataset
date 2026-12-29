# mradermacher/Qwen3.5-9B-Muse-Distilled-GGUF

## Resumen

Qwen3.5-9B-Muse-Distilled-GGUF es la version cuantizada en formato GGUF del modelo Qwen3.5-9B-Muse-Distilled, un modelo de 8.953.803.264 parametros (aproximadamente 9B) obtenido por destilacion a partir de la familia Qwen3.5 y afinado con trazas de agente de codigo del dataset `nphearum/muse-coding-agent-traces`. La cuantizacion la realiza el usuario mradermacher, especializado en publicar conversiones GGUF de modelos abiertos para su uso en herramientas de inferencia local como llama.cpp.

El modelo esta orientado a razonamiento, generacion de codigo, uso de herramientas (tool calling) y flujos de agente, segun las etiquetas declaradas en la model card (distillation, reasoning, code, agent, tool-use). Su relevancia practica radica en que ofrece un modelo de ~9B parametros con licencia Apache 2.0 distribuido en GGUF, lo que permite desplegarlo en GPU de consumo y en entornos sin acceso a infraestructura de datacenter.

El repositorio ocupa 37.7 GB e incluye cuantizaciones estaticas de distintos niveles de compresion (desde Q2_K hasta f16) y suplementos multimodales mmproj en Q8_0 y f16, lo que sugiere soporte de entrada multimodal en el modelo base. No se dispone de datos publicados sobre ventana de contexto, composicion exacta del entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (~8.95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; suplementos mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | en (solo ingles declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers/GGUF) |

## Arquitectura y entrenamiento

El modelo base `nphearum/Qwen3.5-9B-Muse-Distilled` deriva de la familia Qwen3.5 de Alibaba y ha sido sometido a un proceso de destilacion cuyo dataset asociado es `nphearum/muse-coding-agent-traces`, es decir, trazas de ejecucion de agentes de codigo. Las etiquetas de la model card confirman el enfoque en razonamiento, codigo, uso de herramientas y comportamiento de agente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La model card citada pertenece a la cuantizacion realizada por mradermacher, por lo que solo documenta el proceso de conversion (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) y no detalla el entrenamiento del modelo original. Se indican cuantizaciones estaticas, sin cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion. La presencia de ficheros `mmproj` (f16 y Q8_0) indica que el modelo base admite proyeccion multimodal, aunque no hay detalle sobre que modalidades exactamente.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y resolucion de problemas (etiqueta `reasoning`).
- Generacion y asistencia de codigo (etiqueta `code`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Flujos de agente y ejecucion multi-paso (etiqueta `agent`), derivados probablemente del dataset de trazas de agente de codigo.
- Soporte multimodal en el modelo base, evidenciado por los ficheros `mmproj` incluidos en el repositorio (modalidades exactas no disponibles).
- Estilo conversacional (`conversational` en las etiquetas del Hub).
- Compatibilidad con endpoints estandar (`endpoints_compatible`), pensado para servidores tipo OpenAI-compatible.

## Casos de uso

- Asistente de codigo en el IDE: el modelo puede completar y explicar codigo en ingles, integrarse mediante API local con llama.cpp o servidores compatibles y ofrecer respuestas de razonamiento para depurar.
- Automatizacion de agentes de codigo: gracias a las trazas de agente usadas en el afinado, puede encadenar pasos de planificacion, llamada a herramientas y verificacion de resultados en tareas de programacion.
- Tool calling en pipelines internos: puede usarse como planificador que decide que herramienta invocar en flujos de automatizacion, siempre que se le proporcione el esquema de funciones.
- Despliegue local en estaciones de trabajo: la version Q4_K_S (5.5 GB) permite ejecutar el modelo en GPU de consumo, util para prototipos y pruebas sin coste de API.
- Razonamiento tecnico en documentacion: puede generar explicaciones tecnicas y resumenes de fragmentos de codigo o logs en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece hasta 12 variantes de cuantizacion con el suplemento multimodal, lo que permite medir perdida de calidad frente a latencia en distintos entornos.
- Procesamiento de imagenes o entradas multimodales basicas: si se carga el fichero mmproj correspondiente con el GGUF principal, puede aprovechar la proyeccion multimodal del modelo base (aunque no se documenta el caso de uso concreto).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: alrededor de 3-4 GB para Q2_K/Q3_K_S (tamanos no listados explicitamente en la tabla, pero inferiores a 5.5 GB), ~5.5 GB para Q4_K_S y Q4_K_M, ~6-7 GB para Q5/Q6, ~9-10 GB para Q8_0 y ~18 GB para f16. Los suplementos mmproj anaden 0.7-1.0 GB adicionales si se usa el modo multimodal.
- GPU recomendadas: en f16, una GPU con >=24 GB como RTX 3090/4090 o A100; en Q4_K_S, cualquier GPU de consumo con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070) cabe holgadamente.
- Cabe en GPU de consumo: si, en cualquiera con 8 GB o mas usando Q4_K_S; en 8 GB tambien cabe Q5_K_M con cuidado de no superar la ventana de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; TGI y vLLM probablemente soportan GGUF de forma limitada (no confirmado en la informacion proporcionada). El modelo base en transformers se puede servir con text-generation-inference o vLLM si se usan los pesos originales en safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos de benchmarks ni de especificaciones completas (contexto, arquitectura) de este modelo ni de otros comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Muse-Distilled-GGUF | ~8.95B | no disponible | Apache 2.0 | GGUF en Hugging Face (mradermacher) |
| Qwen3.5-9B-Muse-Distilled | ~8.95B | no disponible | Apache 2.0 | pesos originales en Hugging Face (nphearum) |
| Alternativas de 9B open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo ingles declarado; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Contexto y arquitectura interna: no disponibles, lo que impide planificar despliegues con ventanas largas sin medir experimentalmente.
- Destilacion de terceros: al derivar de un dataset de trazas especifico, el modelo puede heredar sesgos del dataset y comportamientos concretos de agente de codigo que no cubran todos los dominios.
- Riesgo de alucinacion: no evaluado ni documentado; al tratarse de un modelo afinado para codigo y agentes, pueden aparecer llamadas a herramientas inexistentes o codigo incorrecto.
- Cuantizaciones: las variantes de baja precision (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_S o superior para uso real.
- Cuantizaciones ponderadas/imatrix: no disponibles en el momento de la publicacion.
- Uso multimodal: los ficheros mmproj existen pero no se documenta como cargarlos en herramientas concretas ni que modalidades soporta con fiabilidad.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base original (Qwen3.5) para cumplir con sus terminos adicionales si los hubiera.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: muy poca validacion comunitaria.
- Produccion: sin benchmarks ni garantias de calidad, conviene una evaluacion interna antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-Muse-Distilled-GGUF
- Modelo base: https://huggingface.co/nphearum/Qwen3.5-9B-Muse-Distilled
- Pagina de conveniencia del autor: https://hf.tst.eu/model#Qwen3.5-9B-Muse-Distilled-GGUF
- Repositorio de peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Dataset: https://huggingface.co/datasets/nphearum/muse-coding-agent-traces
- README de referencia de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
