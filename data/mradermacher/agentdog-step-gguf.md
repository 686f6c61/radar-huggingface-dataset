# mradermacher/AgentDoG-Step-GGUF

## Resumen

AgentDoG-Step-GGUF es la distribucion cuantizada en formato GGUF del modelo ninty-seven/StepGuard, un guard model especializado en seguridad a nivel de paso para agentes basados en LLM. Lo publica mradermacher, conocido por su catalogo de cuantizaciones GGUF, y deriva del modelo base StepGuard, que fue entrenado sobre el dataset ninty-seven/stepguard_data.

El modelo resuelve un problema concreto: auditar y filtrar cada paso intermedio que ejecuta un agente (llamadas a herramientas, decisiones de planificacion, generacion de acciones) para detectar comportamientos inseguros antes de que lleguen al entorno real. Los metadatos del Hub indican 4.022.468.096 parametros totales, un tamano de 4B que lo situa en la franja de guard models desplegables en GPU de consumo. El repositorio ocupa 36,4 GB e incluye 12 variantes de cuantizacion desde Q2_K (1,8 GB) hasta f16 (8,2 GB).

Su relevancia actual radica en el auge de agentes con tool use: los guard models tradicionales evaluan prompt y respuesta completos, mientras que un modelo de seguridad por pasos permite intervenir en pipelines multi-turno y multi-herramienta. Esta publicacion facilita su uso en entornos locales mediante llama.cpp, Ollama y runners compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de tipo guard, detalles del original no disponibles) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion estatica; el modelo original se distribuye en transformers) |

## Arquitectura y entrenamiento

La model card de esta publicacion no detalla la arquitectura interna del modelo base ninty-seven/StepGuard. Los metadatos indican que el modelo original se publica con la libreria transformers y que el pipeline asignado es conversacional, sin especificar familia de arquitectura, atencion lineal ni tecnicas de decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF, DPO u otras fases de alineamiento.

La unica informacion de entrenamiento disponible es la referencia al dataset ninty-seven/stepguard_data, que da nombre y proposito al modelo: generacion de datos para evaluacion de seguridad a nivel de paso en agentes. Las cuantizaciones de esta publicacion son estaticas, producidas con convert_type hf y output_tensor_quantised: 1, y el autor indica que no planea publicar variantes ponderadas o imatrix salvo peticion expresa en la seccion de discusiones.

## Capacidades

- Evaluacion de seguridad a nivel de paso en trayectorias de agentes LLM (guard model), incluyendo etiquetado de tags agent-safety y step-level-safety.
- Auditoria de llamadas a herramientas y de decisiones intermedias dentro de flujos multi-turno (tool-use).
- Generacion de texto conversacional como salida del guard (formato conversacional, pipeline transformers).
- Uso como componente de guardrails en sistemas de agentes.
- Compatible con endpoints (tag endpoints_compatible) para despliegue en infraestructura tipo servidor.
- Capacidades de razonamiento general, codigo, matematicas, vision, audio o thinking mode no estan documentadas en la informacion disponible.

## Casos de uso

- Supervisor de agentes en produccion: interceptar cada accion propuesta por el agente (p. ej. ejecutar un comando shell o enviar una peticion HTTP) y usar el guard para clasificar el paso como seguro o inseguro antes de ejecutarlo.
- Integracion en pipelines de tool calling: validar los argumentos generados para una herramienta antes de llamarla, reduciendo ejecuciones no deseadas frente a guard models que solo evaluan el prompt inicial.
- Proteccion de entornos de desarrollo con agentes de codigo: auditar pasos intermedios de agentes que modifican archivos o ejecutan tests, como capa adicional a sandboxes y politicas de permisos.
- Auditoria post-hoc de trazas: procesar registros de conversaciones y decisiones de agentes para localizar el paso concreto donde se produjo un comportamiento peligroso, tarea que el enfoque a nivel de paso facilita respecto a clasificadores de trayectoria completa.
- Investigacion en seguridad de agentes: emplear el modelo junto al dataset ninty-seven/stepguard_data para construir evaluaciones comparativas de tasas de deteccion por paso.
- Despliegue local como guardrail en entornos sin GPU de datacenter: las variantes Q4_K_S (2,5 GB) y Q4_K_M (2,6 GB) caben en GPUs de consumo, permitiendo ejecutar el guard en la misma maquina que el orquestador de agentes.
- Filtrado en sistemas de atencion al cliente automatizados: validar decisiones del agente que consultan APIs internas o bases de datos para detectar accesos no autorizados a nivel de paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de esta publicacion cuantizada no incluye metricas de evaluacion, y los datos del modelo base ninty-seven/StepGuard tampoco se proporcionan en la informacion recibida. Existen referencias en la model card a graficas comparativas de perplejidad entre tipos de cuantizacion (enlaces a nethype.de y a un gist de Artefact2), pero son graficas genericas sobre calidad de cuantizacion para modelos GGUF en general, no resultados del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 2 GB con Q2_K (1,8 GB de pesos) hasta unos 10 GB con f16 (8,2 GB de pesos); Q4_K_S y Q4_K_M requieren alrededor de 3-4 GB de VRAM considerando overhead de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles sin requisitos especiales documentados. La cuantizacion f16 puede ejecutarse en GPU con 12-16 GB o mas.
- Cabe en consumer GPU: si, desde tarjetas de 4-6 GB en cuantizaciones Q2_K a Q4_K_M; Q8_0 (4,4 GB) y f16 (8,2 GB) requieren GPUs de gama media-alta o superiores.
- Opciones de despliegue: llama.cpp y cualquier runtime GGUF (Ollama, koboldcpp, LM Studio); compatible con endpoints (tag endpoints_compatible); otras opciones como vLLM o TGI no estan documentadas para formato GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible. El autor marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", sin cifras medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (guard models de seguridad de agentes a nivel de paso), ni entorno de evaluacion con el que contrastar parametros o rendimiento. Como referencia estructural, esta publicacion es comparable a cualquier cuantizacion GGUF de un modelo de 4B publicada por el mismo autor, pero no se dispone de alternativas concretas documentadas en esta busqueda.

## Limitaciones y advertencias

- Solo idioma ingles documentado: no se garantiza el comportamiento en castellano ni en otros idiomas.
- Es una cuantizacion, no el modelo original: las variantes Q2_K y Q3_K_M degradan calidad respecto a Q4_K_M o superiores; la propia model card marca Q3_K_M como "lower quality" y f16 como "overkill".
- No se documentan sesgos conocidos, tasas de alucinacion ni metricas de falsos positivos/falsos negativos del guard, lo que impide evaluar su fiabilidad en produccion a partir de la informacion disponible.
- No se especifica la longitud de contexto soportada; los agentes con trayectorias largas pueden superar la ventana util del modelo y quedar sin cubrir.
- Limites de licencia: apache-2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia, pero la licencia del modelo base ninty-seven/StepGuard debe verificarse por separado en su ficha, ya que la informacion aqui proporcionada solo muestra la licencia de esta publicacion cuantizada.
- No hay cuantizaciones ponderadas o imatrix disponibles para esta publicacion segun la model card; la calidad relativa frente a esas variantes no puede medirse aqui.
- Sin likes y con 321 descargas en el momento de la consulta, se trata de un artefacto reciente y poco validado por la comunidad.
- No se debe interpretar el guard como sustituto de sandboxes, permisos por principio de minimo privilegio u otras contramedidas: es una capa adicional en la defensa en profundidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AgentDoG-Step-GGUF
- Modelo base: https://huggingface.co/ninty-seven/StepGuard
- Dataset: https://huggingface.co/datasets/ninty-seven/stepguard_data
- Pagina de overview y lista de descargas del autor: https://hf.tst.eu/model#AgentDoG-Step-GGUF
- Paginas de solicitud de cuantizaciones del autor: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del patrocinador del autor: https://www.nethype.de/
