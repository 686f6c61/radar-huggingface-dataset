# mradermacher/jqweave-1.5b-real-v2-GGUF

## Resumen

jqweave-1.5b-real-v2-GGUF es la distribucion en formato GGUF del modelo asterbraid/jqweave-1.5b-real-v2, un modelo de lenguaje especializado en la generacion de expresiones jq y transformaciones JSON. El modelo base fue desarrollado por asterbraid y cuantizado por mradermacher, un conocido autor de cuantizaciones GGUF en Hugging Face. Su proposito es resolver la tarea de text-to-code aplicada a jq, el procesador de JSON de linea de comandos, permitiendo generar filtros jq correctos a partir de instrucciones en lenguaje natural.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y esta construido sobre una base de la familia Qwen, segun indican las etiquetas de la model card. Su caracteristica diferencial es que ha sido entrenado con datos verificados por ejecucion (execution-verified), lo que significa que las expresiones jq generadas se validaron ejecutandolas realmente contra datos JSON, reduciendo la tasa de filtros sintacticamente invalidos o semanticamente incorrectos.

Es relevante para desarrolladores que trabajan con pipelines de procesamiento JSON y necesitan automatizar la escritura de filtros jq, una sintaxis notoriamente criptica. Al estar disponible en GGUF con cuantizaciones desde Q2_K (0,8 GB) hasta f16 (3,2 GB), puede ejecutarse en hardware de consumo, lo que lo hace accesible para integraciones locales y herramientas de desarrollo sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Qwen, segun etiquetas) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 1,5 mil millones de parametros, presumiblemente derivado de la arquitectura Qwen segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas ni mecanismos de atencion en la informacion proporcionada. La model card del repositorio GGUF no incluye detalles arquitectonicos mas alla de la referencia al modelo base.

En cuanto al entrenamiento, la model card indica que se utilizaron dos datasets: asterbraid/jqweave-data y asterbraid/jqweave-real-train-data. La etiqueta execution-verified sugiere que el proceso de entrenamiento incorporo verificacion por ejecucion de las expresiones jq generadas, un enfoque similar al usado en modelos de generacion de codigo con feedback de ejecucion. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si se emplearon innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de expresiones jq a partir de instrucciones en lenguaje natural (text-to-jq).
- Generacion y transformacion de JSON mediante filtros jq.
- Generacion de codigo especializada en el dominio de procesamiento de JSON.
- Capacidad conversacional (etiqueta conversational en el repositorio).
- Entrenamiento verificado por ejecucion, orientado a reducir errores sintacticos en los filtros generados.
- Modelo pequeno optimizado para ejecucion local.
- Soporte exclusivo del idioma ingles.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de pipelines de datos JSON: el modelo genera filtros jq a partir de descripciones en lenguaje natural, permitiendo a equipos de datos construir transformaciones sin dominar la sintaxis de jq. Su entrenamiento verificado por ejecucion reduce la necesidad de depuracion manual.
- Herramientas de desarrollo integradas en el editor: se puede integrar en un plugin de IDE que traduzca una descripcion como "extrae todos los campos name de los objetos dentro del array items" a un filtro jq funcional, agilizando el trabajo de desarrolladores backend.
- Procesamiento de logs y respuestas de API: util para generar filtros que extraigan campos concretos de respuestas JSON de APIs o ficheros de log, tarea comun en scripts de monitorizacion y observabilidad.
- Educacion y aprendizaje de jq: el modelo puede actuar como asistente que explica o genera equivalentes jq de operaciones descritas en lenguaje natural, ayudando a quienes aprenden esta herramienta.
- Normalizacion de datos en ETL: generacion de transformaciones jq para aplanar, filtrar o remodelar estructuras JSON antes de cargarlas en un almacen de datos, ejecutable localmente sin enviar datos sensibles a servicios externos.
- Integracion en CLI y scripts de shell: al ser un modelo pequeno en GGUF, puede ejecutarse junto a herramientas de linea de comandos para sugerir filtros jq en tiempo real dentro de un flujo de trabajo de terminal.
- Prototipado rapido en entornos con recursos limitados: su tamano (desde 0,8 GB en Q2_K) permite desplegarlo en portatiles y equipos sin GPU dedicada para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB con Q2_K, 1,0-1,1 GB con Q4_K_S/Q4_K_M, 1,4 GB con Q6_K, 1,7 GB con Q8_0 y 3,2 GB con f16 (los tamanos de fichero son orientativos; la VRAM necesaria incluye overhead del runtime y la cache KV, que depende del contexto).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM puede ejecutar las cuantizaciones Q4; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para f16 se recomienda al menos 4-6 GB de VRAM.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU gracias al formato GGUF.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, aunque el repositorio aqui descrito es exclusivamente GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| jqweave-1.5b-real-v2 | 1,54 B | no disponible | Generacion de jq/JSON | apache-2.0 | GGUF, safetensors |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K (tipico de la familia) | Codigo general | apache-2.0 | safetensors, GGUF |
| DeepSeek-Coder-1.3B | 1,3 B | 16 K (tipico) | Codigo general | deepseek license | safetensors, GGUF |

La comparativa se ofrece a nivel de categoria (modelos pequenos de generacion de codigo); no se dispone de datos de rendimiento comparativo para jqweave-1.5b-real-v2. Los datos de contexto de los modelos alternativos son orientativos segun sus familias y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo solo soporta ingles; las instrucciones en castellano pueden degradar la calidad de las expresiones jq generadas.
- Es un modelo altamente especializado en jq y JSON; su rendimiento en tareas generales de codigo o conversacion sera limitado en comparacion con modelos de proposito general del mismo tamano.
- Riesgo de alucinacion: puede generar filtros jq sintacticamente validos pero semanticamente incorrectos, especialmente con estructuras JSON complejas o instrucciones ambiguas. Se recomienda validar la salida ejecutandola contra datos reales.
- No se dispone de informacion sobre sesgos especificos, pero al entrenarse principalmente con datos en ingles puede heredar sesgos de ese corpus.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base asterbraid/jqweave-1.5b-real-v2, ya que el repositorio GGUF es una cuantizacion y la licencia del autor original prevalece.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de casos con documentos JSON extensos.
- El modelo tiene muy pocas descargas (26) y un solo like en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la precision en la generacion de sintaxis jq; se recomienda Q4_K_M o superior para uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/jqweave-1.5b-real-v2-GGUF
- Modelo base: https://huggingface.co/asterbraid/jqweave-1.5b-real-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#jqweave-1.5b-real-v2-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
