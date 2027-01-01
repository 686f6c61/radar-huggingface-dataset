# mradermacher/SingGuard-RSI-4B-GGUF

## Resumen

SingGuard-RSI-4B-GGUF es la version cuantizada en formato GGUF del modelo SingGuard-RSI-4B, desarrollado originalmente por inclusionAI como un modelo de tipo guardrail especializado en seguridad de agentes y clasificacion de contenido. La cuantizacion la ha realizado mradermacher, un conocido distribuidor de versiones GGUF de modelos open source, y ofrece una amplia variedad de niveles de compresion para facilitar su despliegue en hardware de consumo.

El modelo esta construido sobre un transformer de aproximadamente 4.841 millones de parametros, etiquetado con la arquitectura `qwen3.5` y disenado como "decision model" de tipo "system-1" con caracteristica de "policy-adaptive". Su proposito es actuar como filtro de seguridad en pipelines de agentes, evaluando peticiones y decisiones para evitar usos indebidos, lo que lo hace relevante en un contexto donde los agentes autonomos cada vez necesitan barreras de seguridad ligeras y desplegables localmente.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas. El modelo soporta ingles y chino, y su empaquetado GGUF permite inferencia en CPU y GPU de consumo mediante llama.cpp, Ollama u otros entornos compatibles, lo que reduce la barrera de entrada para equipos que necesitan evaluar politicas de seguridad sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3.5, tipo decision model "system-1") |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se presenta como un transformer etiquetado con la arquitectura `qwen3.5`, orientado a una funcion de "decision model" de tipo "system-1" y con capacidad "policy-adaptive". El termino "system-1" sugiere un paradigma de inferencia rapida y reactiva (en contraposicion a un razonamiento deliberativo de mas pasos), adecuado para filtros de seguridad que deben responder con baja latencia. La caracteristica "policy-adaptive" indica que el modelo puede ajustar su comportamiento de filtrado a politicas configurables definidas por el operador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o fine-tuning supervisado especifico. Tampoco se documentan innovaciones tecnicas concretas mas alla de la propia funcion de guardrail y la adaptabilidad de politicas. Quien necesite estos datos debera consultar la model card del modelo base en inclusionAI/SingGuard-RSI-4B, fuera del alcance de la informacion disponible en esta version cuantizada.

## Capacidades

- Clasificacion de contenido y evaluacion de seguridad (guardrail) sobre peticiones y respuestas.
- Seguridad de agentes: evaluacion de acciones y decisiones en pipelines autonomos multi-paso.
- Adaptacion a politicas: comportamiento configurable segun las reglas de seguridad del operador.
- Modelo de decision "system-1": inferencia reactiva orientada a baja latencia.
- Soporte multilingue limitado a ingles y chino.
- Integracion conversacional (pipeline `conversational` segun metadatos).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Filtrado de entrada en agentes autonomos: el modelo actua como primera barrera antes de que un agente ejecute una accion, clasificando la peticion como segura o no segun la politica configurada, gracias a su diseno "policy-adaptive" y "system-1".
- Moderacion de chat en produccion: despliegue como clasificador previo o posterior a un LLM generativo para detectar contenido inseguro en ingles o chino, con la cuantizacion Q4_K_S o Q4_K_M reduciendo el coste de servicio.
- Guardrail de herramientas (tool calling): validacion de llamadas a funciones propuestas por un agente para evitar invocaciones destructivas o no autorizadas, integrandolo como paso intermedio en el bucle de decision del agente.
- Evaluacion de politicas en entornos de investigacion: comparar configuraciones de politica de seguridad sin depender de APIs externas, usando la version Q8_0 o f16 cuando se requiera maxima fidelidad respecto al modelo base.
- Despliegue en el edge o entornos con datos sensibles: al ejecutarse en local mediante llama.cpp u Ollama, evita enviar contenido potencialmente sensible del usuario a servicios en la nube.
- Pipeline de moderacion multilingue en mercados asiaticos: al cubrir ingles y chino, sirve como filtro de seguridad para productos con audiencia en esos idiomas.
- Generacion de conjuntos de datos etiquetados de seguridad: usar el modelo para etiquetar automaticamente pares peticion-respuesta como seguros o inseguros y entrenar clasificadores o sistemas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): aproximadamente 2.3 GB (Q2_K) hasta 5.3 GB (Q8_0); la version f16 ocupa unos 9.8 GB. Sumar entre 1 y 2 GB extra para la ventana de contexto y buffers de inferencia.
- GPU recomendadas: compatible con cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q3/Q4 (p. ej. RTX 3050, RTX 4060, GTX 1660 Ti). Para Q8_0 o f16, GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070). Para servidores, A100/H100 solo si se busca alto throughput batch; el tamano del modelo no las hace necesarias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 6 GB o mas con cuantizaciones Q4_K_S/Q4_K_M (3.0-3.2 GB). Tambien cabe en CPU (inferencia parcial o total) con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio, text-generation-webui, cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM, TGI.
- Latencia y throughput estimados: no disponible en la informacion. No obstante, por el tamano (~4.8B parametros) y el diseno "system-1", se espera una inferencia rapida en GPU de consumo con Q4_K_M; conviene medirla en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Comentario |
|---|---|---|---|---|---|
| SingGuard-RSI-4B-GGUF | 4.84B | no disponible | Apache 2.0 | en, zh | Guardrail especializado en seguridad de agentes |
| inclusionAI/SingGuard-RSI-4B (base) | 4.84B | no disponible | Apache 2.0 | en, zh | Mismo modelo en safetensors, sin cuantizar |
| Guardrails de proposito general (Llama Guard y similares) | variable | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion directa con alternativas especificas no puede realizarse con rigor porque la informacion disponible no incluye detalles de modelos comparables (ventana de contexto, resultados, tamanos). El unico punto de referencia cierto es el modelo base sin cuantizar.

## Limitaciones y advertencias

- Esta version es una cuantizacion de terceros (mradermacher); diferencias de calidad respecto al modelo base son inevitables, especialmente en cuantizaciones de 2-3 bits.
- La cuantizacion Q3_K_M esta marcada por el autor como "lower quality"; Q4_K_S y Q4_K_M son las recomendadas como equilibrio entre tamano y fidelidad.
- Cobertura linguistica limitada a ingles y chino; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Al ser un modelo de clasificacion de seguridad, sus decisiones pueden incluir falsos positivos y falsos negativos; conviene calibrar la politica y anadir revision humana en dominios sensibles.
- No es un modelo generativo de proposito general: no debe usarse para generacion de texto, codigo o razonamiento abierto.
- Riesgo de deriva de politicas: al ser "policy-adaptive", la calidad del filtrado depende en gran medida de como se configure la politica; un diseno deficiente anula la proteccion.
- Contexto y licencia: la licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base; el contexto maximo no esta documentado, por lo que debe probarse antes de usar prompt extensos.
- El repositorio tiene un tamano total de 44.6 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- No se dispone de datos de benchmarks, sesgos conocidos ni evaluaciones independientes; no desplegar en produccion sin pruebas propias.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/SingGuard-RSI-4B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/SingGuard-RSI-4B
- Pagina resumen de cuantizaciones: https://hf.tst.eu/model#SingGuard-RSI-4B-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
