# mradermacher/MeXtract-3B-GGUF

## Resumen

MeXtract-3B-GGUF es la version cuantizada en formato GGUF del modelo IVUL-KAUST/MeXtract-3B, realizada por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 3.085 millones de parametros (3,09B en total) desarrollado originalmente por el grupo IVUL-KAUST y entrenado sobre el dataset MOLE-plus. El modelo esta orientado a tareas de extraccion de informacion conversacional, con soporte declarado para ingles y compatibilidad con el ecosistema transformers y con endpoints de inferencia.

La relevancia de esta ficha radica en que la publicacion en GGUF facilita el despliegue en hardware de consumo mediante llama.cpp, Ollama y derivados, algo que el modelo original en transformers no permite de forma directa. mradermacher publica doce variantes de cuantizacion, desde Q2_K (1,4 GB) hasta f16 (6,3 GB), lo que abarque tanto entornos con poca memoria como escenarios de maxima fidelidad numerica.

El modelo hereda la licencia qwen-research del modelo base, por lo que su uso comercial esta sujeto a restricciones. La informacion disponible no incluye detalles sobre arquitectura interna, ventana de contexto ni datos de entrenamiento mas alla del nombre del dataset, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia qwen, segun licencia qwen-research) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | other (qwen-research) |
| Formato de pesos | GGUF (derivado de transformers) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura concreta del modelo base IVUL-KAUST/MeXtract-3B. La licencia asociada (qwen-research) sugiere que se trata de una adaptacion o derivacion de la familia Qwen, aunque la model card no confirma arquitectura, numero de capas, dimensiones ocultas ni mecanismo de atencion. El recuento de parametros del Hub (3.085.938.688) indica un modelo denso de aproximadamente 3B, sin evidencia de configuracion MoE.

En cuanto al entrenamiento, la unica informacion disponible es el dataset utilizado: IVUL-KAUST/MOLE-plus. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF, DPO o instruction tuning, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica la longitud de contexto nativa ni el metodo de tokenizacion. La unica innovacion documentada en esta publicacion es la propia cuantizacion a GGUF realizada por mradermacher.

## Capacidades

- Generacion de texto en ingles con interfaz conversacional (tag conversational y soporte de mensajes tipo chat).
- Extraccion de informacion: el objetivo declarado del modelo base en el dataset MOLE-plus apunta a tareas de extraccion estructurada a partir de texto, aunque la model card no detalla el esquema de salida.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible), lo que permite desplegarlo mediante APIs compatibles.
- Uso mediante llama.cpp y ecosistemas que consumen GGUF (Ollama, LM Studio, textos de TheBloke como referencia de uso).
- Capacidad multilingue: limitada al ingles segun el campo language.
- Tool calling, function calling y razonamiento multi-paso: no disponible (no se documenta).
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Extraccion de entidades y relaciones en documentos: el modelo puede procesarse en local con variantes Q4_K_M o Q5_K_M para extraer campos estructurados de contratos, facturas o articulos, aprovechando su tamano reducido para procesar lotes en servidores modestos.
- Despliegue en entornos con hardware de consumo: al estar disponible en GGUF desde 1,4 GB (Q2_K), puede ejecutarse en portatiles con GPU integrada o CPU, sirviendo para prototipos y validaciones de extraccion de informacion sin infraestructura cloud.
- Chat conversacional especializado en ingles: con el tag conversational, se puede integrar en asistentes internos de bajo coste que no requieran razonamiento complejo, usando Q4_K_S como equilibrio velocidad/calidad.
- Procesamiento por lotes en pipelines de datos: la compatibilidad con transformers y el formato GGUF permiten insertar el modelo en pipelines de ETL para extraer metadatos de textos, con throughput razonable en una unica GPU de 8 GB.
- Investigacion academica reproducible: el repo incluye doce cuantizaciones, lo que permite a investigadores comparar el efecto de la cuantizacion en tareas de extraccion sin reentrenar.
- Base para fine-tuning y adaptaciones: al estar el modelo original en transformers (IVUL-KAUST/MeXtract-3B), los pesos cuantizados sirven para validar comportamientos tras ajuste fino en tareas de extraccion especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas de MMLU, HumanEval, GSM8K, F1 de extraccion ni comparativas con modelos similares. Tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q2_K; 2-2,5 GB para Q4_K_M; 3-4 GB para Q8_0; 6-7 GB para f16, asumiendo ventana de contexto corta y overhead de runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) puede ejecutar Q4_K_M o Q5_K_M; para Q8_0 o f16 se recomienda RTX 3060 12 GB o superior. En entornos de servidor, A100, H100 o L4 son sobredimensionadas para el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 4 GB de VRAM, usando cuantizaciones Q4 o inferiores; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; el modelo original en transformers puede servirse con TGI o vLLM (sujeto a soporte de la arquitectura, no confirmado).
- Latencia y throughput estimados: no disponible (no se aportan cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MeXtract-3B-GGUF (este) | 3,09B | no disponible | GGUF | qwen-research (other) | Cuantizaciones Q2 a f16, solo ingles |
| IVUL-KAUST/MeXtract-3B | 3,09B | no disponible | safetensors (transformers) | qwen-research | Modelo base, requiere transformers |
| Qwen2.5-3B (referencia de familia) | 3,09B (aprox.) | hasta 32K (segun familia Qwen) | safetensors, GGUF | Apache 2.0 o qwen-research segun version | Familia probable de origen; licencia y contexto no confirmados para este modelo |

La comparativa con otros modelos de 3B del ecosistema (Llama 3.2 3B, Phi-3-mini, Gemma 2 2B) no puede establecerse con datos de benchmark, ya que no se han publicado metricas para MeXtract-3B. La unica comparacion directa disponible es con su propio modelo base en transformers.

## Limitaciones y advertencias

- Licencia restrictiva: hereda qwen-research del modelo base; el uso comercial requiere revisar los terminos especificos de dicha licencia, que no se detallan en la model card.
- Idioma: soporta unicamente ingles, segun el campo language. No hay evidencia de capacidad multilingue.
- Sin datos de arquitectura ni de entrenamiento: imposible auditar la ventana de contexto, la composicion del dataset MOLE-plus ni el proceso de alineacion.
- Riesgo de alucinacion: no se documenta filtrado de salidas ni evaluacion de robustez; en tareas de extraccion conviene validar y estructurar la salida.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S, Q4_K_M y Q8_0. No hay imatrix/weighted quants disponibles en el momento de la publicacion.
- Sin benchmarks publicados: no es posible contrastar su rendimiento con alternativas de la misma categoria.
- Popularidad reducida: 256 descargas y 1 like en el Hub, sin discusion ni validacion de la comunidad documentada.
- No se confirma soporte de tool calling, agentes ni razonamiento multi-paso; no asumir estas capacidades en produccion.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/MeXtract-3B-GGUF
- Modelo base: https://huggingface.co/IVUL-KAUST/MeXtract-3B
- Dataset: IVUL-KAUST/MOLE-plus (referenciado en la model card, sin URL directa en la informacion disponible)
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#MeXtract-3B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
