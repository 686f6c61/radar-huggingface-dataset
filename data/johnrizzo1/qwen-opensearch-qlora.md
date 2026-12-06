# johnrizzo1/qwen-opensearch-qlora

## Resumen

`johnrizzo1/qwen-opensearch-qlora` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario johnrizzo1. Su proposito concreto es traducir consultas en lenguaje natural a consultas validas en JSON DSL de OpenSearch, un caso de uso de "text-to-DSL" orientado a motores de busqueda y observabilidad. El adaptador esta pensado para integrarse en un agente (`OpenSearchAgent`) que recupera el modelo desde Hugging Face y ejecuta la traduccion contra indices de muestra de e-commerce, vuelos, logs web y trazas/logs de OpenTelemetry.

El modelo no es un LLM generalista nuevo ni un entrenamiento desde cero: es un ajuste fino de bajo rango sobre un transformer denso de 1.500 millones de parametros, con cuantizacion NF4 en el entrenamiento (rango 16, alpha 32). El repositorio pesa 2,1 GB y contiene unicamente los pesos del adaptador en formato safetensors, por lo que requiere descargar el modelo base por separado para la inferencia.

Su relevancia actual radica en la especializacion: en lugar de competir en benchmarks generales, resuelve una tarea acotada (generacion de DSL de busqueda "grounded" sobre esquemas de indices concretos) con un modelo pequeno que puede desplegarse en hardware modesto. La licencia Apache 2.0 facilita su uso comercial, aunque la model card no documenta metricas de evaluacion ni composicion detallada del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-1.5B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA); inferencia segun el modelo base (fp16 en el ejemplo) |
| Idiomas soportados | no disponibles (la model card no los documenta) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 2,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Metodo de ajuste | QLoRA, rango 16, alpha 32, cuantizacion NF4 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. El ajuste se realizo con QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 durante el entrenamiento y se entrenan matrices de bajo rango con rango 16 y alpha 32. El repositorio solo contiene los pesos del adaptador (no los del base), lo que explica su tamano de 2,1 GB y obliga a cargar el base por separado con `PeftModel.from_pretrained`.

La tarea de entrenamiento es text-to-DSL: dado un enunciado en lenguaje natural, generar una consulta JSON DSL de OpenSearch valida y anclada a los esquemas de indices objetivo. La model card menciona cinco indices de destino: `opensearch_dashboards_sample_data_ecommerce`, `opensearch_dashboards_sample_data_flights`, `opensearch_dashboards_sample_data_logs`, `otel-v1-apm-span-sample` y `ss4o_logs-otel-sample`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset (etiquetado como `custom`), ni si se aplicaron etapas de RLHF/DPO posteriores. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de consultas OpenSearch JSON DSL a partir de lenguaje natural, con anclaje a esquemas de indices concretos.
- Traduccion de intenciones de busqueda sobre datos de e-commerce, vuelos, logs web y trazas/logs de OpenTelemetry.
- Integracion con un agente (`OpenSearchAgent`) que recupera el modelo desde Hugging Face y ejecuta la consulta.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling / function calling: heredado del base, no verificado especificamente en el adaptador.
- Capacidades multilingues: no documentadas para el adaptador; dependen del modelo base.
- Capacidad especial: especializacion en text-to-DSL para OpenSearch/Elasticsearch.

## Casos de uso

- Busqueda en lenguaje natural sobre logs de acceso web: el modelo traduce peticiones como "eventos con respuesta HTTP 200 y extension .deb" a una consulta DSL valida sobre el indice `opensearch_dashboards_sample_data_logs`, eliminando la necesidad de que el usuario conozca la sintaxis DSL.
- Asistente de observabilidad sobre trazas APM: un operador describe un filtro ("trazas con latencia superior a X ms en el servicio Y") y el adaptador genera la consulta sobre `otel-v1-apm-span-sample`, agilizando la investigacion de incidentes.
- Exploracion de datos de e-commerce: analistas sin conocimiento de DSL pueden consultar pedidos, clientes y productos mediante frases en lenguaje natural sobre `opensearch_dashboards_sample_data_ecommerce`.
- Automatizacion de dashboards y alertas: el adaptador puede alimentar un pipeline que genere consultas guardadas o reglas de alerta a partir de descripciones textuales, reduciendo el trabajo manual de configuracion.
- Integracion en un agente de operaciones (AIOps): al combinarse con `OpenSearchAgent`, permite flujos multi-paso donde el agente interpreta la intencion, genera la consulta, la ejecuta y resume resultados.
- Prototipado rapido de interfaces de busqueda: gracias a su tamano (1,5B) y licencia Apache 2.0, puede desplegarse en entornos de desarrollo para validar experiencias de busqueda conversacional antes de invertir en modelos mayores.
- Generacion de consultas sobre logs OTel: traduccion de peticiones de diagnostico a DSL sobre `ss4o_logs-otel-sample`, util para equipos de plataforma que centralizan logs en OpenSearch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB de pesos, mas overhead de activaciones y cache KV; en 4 bits (NF4) puede bajar a ~1-1,5 GB de pesos. El adaptador anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; GPUs consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas.
- Opciones de despliegue: transformers + peft (documentado en la model card), vLLM (previa fusion del adaptador con el base), llama.cpp/Ollama (requiere conversion a GGUF tras fusion), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| johnrizzo1/qwen-opensearch-qlora | 1,5B (base) + LoRA | no disponible | Text-to-OpenSearch DSL | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en esta ficha | Generalista | apache-2.0 | Hugging Face |
| Alternativas text-to-DSL especializadas | no disponible | no disponible | Text-to-DSL | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en los cinco indices de muestra documentados; su comportamiento sobre otros esquemas o indices no esta validado.
- No se documentan sesgos conocidos, pero al heredar el modelo base Qwen2.5-1.5B-Instruct puede reproducir sesgos presentes en el.
- Riesgo de alucinacion: el modelo puede generar campos o sintaxis DSL inexistentes para un esquema dado; se recomienda validar las consultas contra el mapeo real del indice antes de ejecutarlas.
- No se documentan los idiomas soportados; el rendimiento multilingue depende del base y no esta verificado para la tarea de text-to-DSL.
- La longitud de contexto no se confirma en la model card; conviene verificar la del modelo base antes de disenar prompts largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-1.5B-Instruct.
- Al ser un adaptador PEFT, requiere descargar el modelo base por separado; no es un modelo autonomo.
- No hay metricas de evaluacion publicadas (precision de DSL valido, exactitud de campos), lo que dificulta estimar su fiabilidad en produccion.
- El repositorio tiene pocas descargas (73) y un solo like, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnrizzo1/qwen-opensearch-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
