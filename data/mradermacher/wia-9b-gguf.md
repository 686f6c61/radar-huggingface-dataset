# mradermacher/WIA-9B-GGUF

## Resumen

WIA-9B-GGUF es la distribucion en formato GGUF del modelo WIA-9B, publicado por el autor darwinagent y cuantizado por mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) etiquetado como world model orientado a agentes digitales, con referencias a Qwen3.5 en sus etiquetas, lo que sugiere que parte de una arquitectura de la familia Qwen. El repo esta alojado en Hugging Face bajo la libreria transformers y expone una coleccion de cuantizaciones estaticas listas para su uso con llama.cpp y herramientas derivadas.

El modelo resuelve el problema de ejecutar un world model de casi 9,2 mil millones de parametros en hardware de consumo o en entornos de servidor con VRAM limitada: las cuantizaciones van desde 4,1 GB (Q2_K) hasta 18,5 GB (f16), lo que permite desplegarlo desde portatiles con GPU de 8 GB hasta estaciones con 24 GB o mas. La relevancia actual reside en la combinacion de la etiqueta world-model con digital-agents: el modelo esta pensado para simular entornos y planificar acciones de agentes, no solo para generacion de texto generica.

La informacion publica disponible es escasa: la model card del repo de cuantizacion solo documenta el proceso de cuantizacion y los ficheros ofrecidos, sin detallar arquitectura interna, datos de entrenamiento, contexto ni licencia. Todo dato no presente en la informacion proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3.5 en los tags del Hub; tipo transformer no confirmado en la model card) |
| Parametros totales | 9.197.093.888 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas desde el modelo base en transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los tags del Hub incluyen "qwen3.5", "world-model", "digital-agents" y "wia", y la model card del repo de cuantizacion remite al modelo base darwinagent/WIA-9B, pero no se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida. Tampoco se documentan el numero de capas, la dimension del estado oculto, el tipo de atencion ni el vocabulario.

No hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, fases de preentrenamiento y ajuste), ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La unica informacion operativa del repo es el proceso de cuantizacion: cuantizaciones estaticas con convert_type hf y output_tensor_quantised 1, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags "conversational" y "en".
- Modelado de mundos (world model): el modelo esta etiquetado como tal, lo que sugiere capacidad para simular estados de entorno y transiciones, aunque no se detallan las tareas concretas evaluadas.
- Soporte para agentes digitales, segun la etiqueta "digital-agents".
- Compatibilidad con endpoints (tag "endpoints_compatible" del Hub).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles; no disponible para otros idiomas.
- Capacidades especiales (vision, audio, modo think): no disponible.

## Casos de uso

- Simulacion de entornos para agentes: el modelo puede actuar como world model para predecir el siguiente estado de un entorno en bucles de planificacion de agentes, aprovechando su tamano de 9,2 mil millones de parametros para mantener representaciones mas ricas que modelos de 1-3 mil millones.
- Planificacion de acciones en pipelines de agentes digitales: integrado como modulo de prediccion de consecuencias antes de ejecutar acciones en entornos controlados (navegacion web simulada, escritorios virtuales), lo que encaja con la etiqueta digital-agents.
- Evaluacion de politicas de agentes en entornos sinteticos: usar el modelo para generar rollouts de bajo coste en lugar de ejecutar el entorno real, reduciendo el coste de evaluacion en investigacion de RL.
- Prototipado en hardware de consumo: con las cuantizaciones Q4_K_S (5,6 GB) o Q4_K_M (5,9 GB), el modelo se puede ejecutar en portatiles con GPU de 8 GB mediante llama.cpp, lo que permite pruebas locales de agentes sin infraestructura de servidor.
- Despliegue en servidores con VRAM limitada: con Q8_0 (9,9 GB) o f16 (18,5 GB) se puede servir en GPUs de 16-24 GB para cargas de inferencia conversacional en ingles.
- Integracion en flujos conversacionales en ingles: el tag "conversational" y el idioma declarado permiten usarlo como modelo de dialogo en aplicaciones donde se requiera un modelo de 9B con formato GGUF para despliegue en Ollama o llama.cpp.
- Investigacion academica reproducible: el repo ofrece 12 cuantizaciones con tamanos conocidos, lo que facilita experimentos comparativos de calidad frente a tamano en el rango 4-18 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos; no se incluye KV cache porque la longitud de contexto es no disponible):
  - Q2_K: 4,1 GB.
  - Q3_K_S: 4,5 GB; Q3_K_M: 4,9 GB; Q3_K_L: 5,3 GB.
  - IQ4_XS: 5,5 GB; Q4_K_S: 5,6 GB; Q4_K_M: 5,9 GB.
  - Q5_K_S: 6,6 GB; Q5_K_M: 6,8 GB.
  - Q6_K: 7,7 GB.
  - Q8_0: 9,9 GB.
  - f16: 18,5 GB.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por tamano de pesos, Q4_K_M encaja en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070), Q8_0 en GPUs de 12-16 GB (RTX 4070 Ti Super, RTX 4080) y f16 en GPUs de 24 GB (RTX 4090, A5000) o en A100/H100 para carga concurrente.
- Cabe en GPU consumer: si, desde 8 GB de VRAM con cuantizaciones Q3/Q4; con 24 GB se puede usar f16 o Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para formato GGUF; vLLM, TGI y transformers no estan confirmados para este repo concreto en la informacion disponible (el modelo base declara libreria transformers, pero la distribucion GGUF no detalla backend).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de WIA-9B frente a alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la ficha del modelo base darwinagent/WIA-9B antes de desplegarlo en produccion.
- Idioma restringido: la model card declara solo ingles ("en"); el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto desconocido: no se publica la longitud de contexto, por lo que no se puede dimensionar el KV cache ni garantizar conversaciones de varios turnos largos.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad; como world model y modelo de agentes, los errores de prediccion de estados pueden propagarse en bucles de planificacion.
- Cuantizaciones de baja calidad: el propio autor marca Q3_K_M como "lower quality"; Q2_K y Q3_K_S tienen perdida de calidad esperable en un 9B.
- Cuantizaciones ponderadas (imatrix) no disponibles en el momento de la publicacion, segun la model card.
- Sin benchmarks: no hay evidencia publica de calidad en MMLU, HumanEval, GSM8K ni tareas de agentes, por lo que no se recomienda su adopcion en produccion sin evaluacion propia.
- Modelo recien publicado (creado el 2026-12-20, 0 likes y 1683 descargas en el momento de la consulta): ecosistema y soporte de la comunidad limitados.
- La model card es la del repo de cuantizacion de mradermacher, no la del modelo original; la documentacion funcional reside en darwinagent/WIA-9B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/WIA-9B-GGUF
- Modelo base: https://huggingface.co/darwinagent/WIA-9B
- Pagina de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#WIA-9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
