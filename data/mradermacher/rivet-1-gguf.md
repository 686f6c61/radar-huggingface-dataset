# mradermacher/rivet-1-GGUF

## Resumen

rivet-1 es un modelo de lenguaje multimodal desarrollado originalmente por el usuario philbert440 y cuantizado a formato GGUF por mradermacher. Con 56.376.690.560 parametros totales (aproximadamente 56,4 mil millones), esta disenado especificamente como "memory-worker" dentro de un ecosistema de agentes denominado rivethub, con capacidades declaradas de gestion de memoria de agente, indice de decisiones y procesamiento multimodal. La model card lo etiqueta como parte de la familia qwen4-moe, lo que sugiere una arquitectura de mezcla de expertos heredada de esa linea, aunque no se especifican los parametros activos ni la configuracion exacta de los expertos.

La relevancia de esta ficha radica en que el repositorio cuantizado acumula mas de 1170 descargas, lo que indica interes practico, pero la documentacion tecnica disponible es extremadamente escasa: la model card del cuantizador se limita a listar los ficheros GGUF generados y enlazar al modelo base, sin aportar informacion sobre arquitectura, entrenamiento, benchmarks ni casos de uso. El modelo base original (philbert440/rivet-1) no aporta metadatos adicionales en la informacion proporcionada.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y esta orientado a tareas conversacionales y de agente en ingles. El repositorio completo ocupa 413 GB, con cuantizaciones que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), mas los ficheros mmproj para el componente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como qwen4-moe en los tags; se infiere mezcla de expertos, sin confirmar) |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (segun el campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 413,0 GB |
| Modelo base | philbert440/rivet-1 |
| Cuantizador | mradermacher |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo mas alla de los tags de la model card, que incluyen "qwen4-moe", lo que sugiere que el modelo base podria emplear una arquitectura de mezcla de expertos inspirada o derivada de la familia Qwen. Sin embargo, no se confirma el numero de expertos, la estrategia de enrutamiento ni los parametros activos por token. Tampoco se detalla si emplea atencion estandar o alguna variante (atencion lineal, decodificacion especulativa, etc.).

Respecto al entrenamiento, la informacion proporcionada no incluye el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Los tags "agent-memory", "memory-worker", "decision-index" y "halo" sugieren un entrenamiento orientado a tareas de agente y gestion de memoria, pero no hay documentacion que lo respalde con datos concretos. El componente multimodal se distribuye como ficheros mmproj separados (Q8_0 y f16), lo que confirma soporte de entrada visual, aunque no se especifica el codificador de vision empleado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal: los ficheros mmproj indican soporte de entrada de imagenes junto con texto.
- Orientacion a tareas de agente: los tags "agent-memory", "memory-worker" y "decision-index" apuntan a funciones de gestion de memoria persistente y toma de decisiones multi-paso dentro de un pipeline de agente.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante infraestructura de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: declarado implicitamente por los tags, sin detalles tecnicos.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking explicito: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Memoria persistente de agentes: el modelo esta etiquetado como "memory-worker", por lo que se usaria como componente que resume, indexa y recupera el estado de conversaciones largas en un sistema de agente multi-sesion, manteniendo coherencia entre interacciones.
- Indice de decisiones en flujos automatizados: con el tag "decision-index", encajaria en pipelines donde el agente debe registrar y justificar decisiones previas para reutilizarlas en tareas posteriores, por ejemplo en orquestacion de workflows.
- Asistente conversacional multimodal: gracias a los ficheros mmproj, puede procesar capturas de pantalla o imagenes junto con texto en un chatbot de soporte tecnico que requiera interpretar interfaces o documentos escaneados.
- Analisis de documentos con imagenes: en entornos de back office, el modelo podria extraer informacion de facturas o formularios escaneados y mantener contexto entre documentos dentro de una misma sesion.
- Prototipado de agentes con despliegue local: las cuantizaciones Q4_K_M (36,7 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU consumer, facilitando pruebas de agentes sin depender de API externas.
- Investigacion sobre memoria en LLMs: al estar orientado a "agent-memory", sirve como banco de pruebas para estudiar como los modelos de ~56B gestionan contexto persistente y recuperacion de informacion en tareas de largo horizonte.
- Despliegue en infraestructura propia con licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales internos sin obligacion de liberar el codigo, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero GGUF mas overhead de contexto y cache KV):
  - Q2_K: ~26-28 GB.
  - Q3_K_M: ~30-32 GB.
  - IQ4_XS: ~32-34 GB.
  - Q4_K_M: ~37-40 GB.
  - Q5_K_M: ~42-45 GB.
  - Q6_K: ~52-55 GB.
  - Q8_0: ~61-65 GB.
- GPU recomendadas:
  - Q4_K_M en una sola GPU: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) con margen ajustado.
  - Q8_0: A100 80 GB o H100 80 GB.
  - Configuraciones multi-GPU consumer (2x RTX 4090 de 24 GB) para cuantizaciones Q3-Q4 con reparto de capas.
- Cabe en GPU consumer: si, en configuraciones multi-GPU; una sola RTX 4090 (24 GB) no es suficiente ni para Q2_K (25,7 GB de fichero).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requeririan los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Se comparan alternativas de tamano similar con licencia permisiva y soporte GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| rivet-1 (este) | ~56,4 B | No disponible | Apache 2.0 | Si | Multimodal, orientado a agent-memory; sin benchmarks publicos |
| Qwen2.5-72B | 72 B | 128K (version base) | Apache 2.0 (mayoria de variantes) | Si | Mayor tamano; benchmarks publicos extensos |
| Llama 3.3 70B | 70 B | 128K | Llama 3.3 Community License | Si | Licencia con restricciones para >700M usuarios |
| Mistral Large / Mixtral 8x7B | 8x7B (MoE) | 32K-128K | Apache 2.0 (Mixtral) | Si | MoE con parametros activos reducidos |

La comparacion directa de rendimiento no es posible sin benchmarks publicados de rivet-1. La principal ventaja estructural del modelo es su licencia Apache 2.0 combinada con capacidades multimodales y orientacion a agentes; su principal desventaja es la ausencia total de documentacion tecnica y evaluaciones.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay datos publicos de MMLU, HumanEval, GSM8K ni evaluaciones de agente, lo que impide validar las capacidades declaradas en los tags.
- Documentacion tecnica minima: la model card del cuantizador no describe arquitectura, contexto, datos de entrenamiento ni limitaciones; el modelo base tampoco aporta metadatos en la informacion disponible.
- Riesgo de alucinacion: sin evaluaciones publicadas, no puede estimarse la tasa de alucinacion en tareas de memoria o decision, que son precisamente las mas sensibles a errores factuales.
- Idiomas: solo se declara ingles; el rendimiento en castellano es desconocido y probablemente limitado.
- Contexto: se desconoce la longitud de ventana, lo que impide garantizar el soporte de conversaciones largas que sugiere el tag "agent-memory".
- Parametros activos desconocidos: si es un MoE, se desconoce cuantos parametros se activan por token, lo que afecta a las estimaciones de latencia y coste.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un modelo derivado del base philbert440/rivet-1, conviene verificar que el modelo base no imponga restricciones adicionales (no documentadas en la informacion disponible).
- Fecha de creacion futura: el repositorio figura creado el 2026-12-10, dato anomalo que sugiere metadatos incorrectos o un entorno de publicacion no estandar; conviene tratarlo con cautela.
- Sin likes ni validacion de la comunidad: 0 likes frente a 1171 descargas indica adopcion sin validacion social, lo que refuerza la necesidad de evaluacion propia antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/rivet-1-GGUF
- Modelo base: https://huggingface.co/philbert440/rivet-1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/rivet-1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#rivet-1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
