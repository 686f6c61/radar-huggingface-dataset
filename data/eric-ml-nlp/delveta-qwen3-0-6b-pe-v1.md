# eric-ml-nlp/Delveta-Qwen3-0.6B-PE-v1

## Resumen

Delveta-Qwen3-0.6B-PE-v1 es un modelo compacto de 0,6 mil millones de parametros desarrollado por eric-ml-nlp, especializado en extraccion de parametros (tambien llamada slot-filling o argument extraction) para sistemas de tool calling. A partir de una capacidad ya seleccionada aguas arriba (por ejemplo, `cap-add-term`) y una consulta de usuario, el modelo genera una unica llamada a herramienta cuyo campo `arguments` es un objeto JSON plano con los slots que esa capacidad necesita. No es un modelo de chat general ni un enrutador de capacidades: la seleccion de la funcion queda fuera de su alcance.

El modelo parte de iromu/Qwen3-0.6B-tools (raiz Qwen/Qwen3-0.6B) y se ha afinado mediante LoRA SFT sobre un adaptador, fusionando despues los pesos. La arquitectura subyacente es un transformer denso con 28 capas, dimension oculta de 1024 y vocabulario de 151.936 tokens con embeddings atados, lo que lo situa en el rango de modelos desplegables en GPU de consumo. Su relevancia actual radica en la especializacion: en lugar de competir en capacidades generales, resuelve una tarea acotada y critica en pipelines de agentes con un coste de inferencia minimo.

La licencia Apache-2.0 y la disponibilidad de pesos en safetensors (FP16 y FP32), ONNX y GGUF facilitan su integracion tanto en servidores como en entornos locales. El checkpoint publicado corresponde al paso 1400 de entrenamiento, seleccionado por su `exact_match` en validacion (0,9504), no al paso final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 28 capas, hidden 1024, embeddings atados |
| Parametros totales | 596.049.920 (0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | safetensors FP16 y FP32; ONNX; GGUF (cuantizaciones GGUF concretas no disponibles) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16, FP32), ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 28 capas, dimension oculta de 1024, vocabulario de 151.936 tokens y embeddings atados, del que se entrenan 0,6 B de parametros. Sobre la base iromu/Qwen3-0.6B-tools (revision `10e61428cfbcc907c84d52a6b9d7505903aedd12`) se aplico un ajuste supervisado con LoRA (PEFT): r = 8, alpha = 16, dropout = 0.0, bias = none, con adaptadores en `q_proj`, `k_proj`, `v_proj` y `o_proj`. Los parametros entrenables fueron 2.293.760, con 3 epocas, 1932 pasos de optimizador completados, batch efectivo de 16 (8 × 2), longitud maxima de secuencia de 1024 tokens, learning rate 2e-4 con schedule coseno y warmup del 3 %, precision bf16 y gradient checkpointing. El entrenamiento se ejecuto en una unica NVIDIA L4 (24 GB) en aproximadamente 4794 segundos (unos 80 minutos), con perdida final de entrenamiento de 0,005787 y perdida de evaluacion final de 0,009731. Tras el SFT, los pesos base congelados se fusionaron con el adaptador.

La innovacion tecnica no reside en la arquitectura, sino en el contrato de llamada: se pasa exactamente una funcion con nombre igual al identificador de capacidad, el esquema expone solo los slots de esa capacidad, se usa `tool_choice = "required"` y la respuesta se lee de `message.tool_calls`, sin fallback a contenido libre. La seleccion del checkpoint se hizo sobre el split de validacion (1290 filas) con la metrica `exact_match`, con desempate por menor numero de `required_missing`, mayor `field_accuracy` y menor paso; el paso 1400 obtuvo 0,9504 frente a 0,9496 del paso final 1932.

## Capacidades

- Extraccion de parametros y slot-filling: genera un unico `tool_call` con argumentos en JSON plano a partir de una capacidad fijada y una consulta.
- Tool calling / function calling nativo con contrato compatible con la API de OpenAI (`messages`, `tools`, `tool_choice = "required"`).
- Cumplimiento estricto del esquema: en validacion, `parse_rate` de 1,0 y `illegal_slot` de 0,0 en las 1290 filas.
- Relleno de slots opcionales y requeridos segun el esquema de la capacidad, con capacidad de omitir slots no presentes en la consulta.
- Multilingue limitado a chino e ingles, segun los tags del modelo.
- No realiza seleccion de capacidad ni enrutamiento; no es un modelo de chat general.
- No dispone de modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Enrutamiento en pipelines de agentes: un matcher o router decide la capacidad y Delveta PE rellena los argumentos de la funcion, reduciendo la carga del modelo principal y el coste por llamada.
- Extraccion de entidades en busquedas web: dado `cap-web-search` y una consulta como "busca articulos sobre benchmarks offline en recuperacion de informacion", el modelo produce `{"query": "...", "domain": "..."}` listo para invocar la API de busqueda.
- Busqueda RAG con filtros: con la capacidad `cap-rag-search`, extrae terminos, filtros de dominio y limites a partir de lenguaje natural, lo que permite construir consultas estructuradas contra un indice vectorial.
- Gestion de carpetas y terminos en herramientas internas: capacidades como `cap-create-folder` o `cap-add-term` se resuelven con extraccion determinista de nombres y rutas, adecuada para asistentes de productividad.
- Traduccion asistida por herramientas: la capacidad `cap-translate` extrae texto origen, idioma destino y opciones; conviene revisar los casos con slots requeridos vacios, ya que es la capacidad con menor `exact_match` (0,7163).
- Despliegue en el borde o en local: al ocupar 1,19 GB en FP16, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama, sirviendo como extractor de slots de baja latencia.
- Preprocesado en sistemas de atencion al cliente: convierte mensajes de usuario en argumentos estructurados para acciones como abrir tickets o consultar pedidos, con un modelo pequeno que cabe junto al modelo conversacional principal.
- Evaluacion y generacion de datos sinteticos de tool calling: su contrato estricto y su alta tasa de parseo lo hacen util para validar esquemas de funciones antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Los datos disponibles son metricas de validacion (1290 filas) del checkpoint 1400, no de test ni del benchmark Formal-500, que no fueron evaluados en esta release.

| Capability | n | exact_match | field_accuracy | required_accuracy | required_missing | illegal_slot | parse_rate |
|---|---:|---:|---:|---:|---:|---:|---:|
| cap-add-term | 203 | 1,0 | 1,0 | 1,0 | 0,0369 | 0,0 | 1,0 |
| cap-create-folder | 221 | 1,0 | 1,0 | 1,0 | 0,0090 | 0,0 | 1,0 |
| cap-rag-search | 203 | 0,9951 | 0,9958 | 0,9951 | 0,0197 | 0,0 | 1,0 |
| cap-social-search | 253 | 0,9842 | 0,9853 | 0,9842 | 0,0 | 0,0 | 1,0 |
| cap-translate | 208 | 0,7163 | 0,8058 | 0,9808 | 0,4856 | 0,0 | 1,0 |
| cap-web-search | 202 | 1,0 | 1,0 | 1,0 | 0,0396 | 0,0 | 1,0 |
| overall | 1290 | 0,9504 | 0,9600 | 0,9940 | 0,0871 | 0,0 | 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP16 y 2,4 GB en FP32 solo para pesos; con cache KV y overhead de runtime, el consumo practico ronda 2-3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una NVIDIA L4 (24 GB), y para inferencia bastan GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas e incluso en CPU mediante cuantizacion GGUF.
- Opciones de despliegue: transformers, ONNX Runtime, llama.cpp, Ollama y servidores compatibles con la API de OpenAI (endpoints_compatible segun los tags). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delveta-Qwen3-0.6B-PE-v1 | 0,6 B | no disponible (entrenamiento 1024) | Extraccion de slots / tool calling | Apache-2.0 | Hugging Face (safetensors, ONNX, GGUF) |
| Qwen3-0.6B (base) | 0,6 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| iromu/Qwen3-0.6B-tools | 0,6 B | no disponible | Tool calling afinado | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada; la comparacion se limita a parametros, licencia y enfoque.

## Limitaciones y advertencias

- Ambito restringido: solo extrae parametros; no selecciona la capacidad ni mantiene conversacion general. Usarlo como chat o router produce resultados fuera de contrato.
- Las metricas son de validacion, no de test ni de produccion; el split de test y el benchmark Formal-500 no se evaluaron en esta release.
- La capacidad `cap-translate` es claramente mas debil (exact_match 0,7163) y concentra los errores por slots requeridos sin rellenar (tasa de `required_missing` de aproximadamente 0,49).
- Tasa global de `required_missing` de 0,0871: en torno al 8,7 % de las filas de validacion dejan sin rellenar algun slot requerido, lo que exige validacion posterior en produccion.
- Un nombre de funcion incorrecto o argumentos que no sean un objeto JSON se consideran fallo duro de extraccion; no hay fallback a contenido, por lo que el pipeline debe manejar esos errores.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en valores de slots cuando la consulta es ambigua o incompleta, especialmente en capacidades con muchos slots opcionales.
- No se han documentado sesgos especificos; al derivar de Qwen3, puede heredar sesgos del corpus base.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de atribucion y verificar la licencia del modelo base y del adaptador intermedio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eric-ml-nlp/Delveta-Qwen3-0.6B-PE-v1
- Modelo base: https://huggingface.co/iromu/Qwen3-0.6B-tools
- Modelo raiz upstream: https://huggingface.co/Qwen/Qwen3-0.6B
- Configuracion de entrenamiento: https://huggingface.co/eric-ml-nlp/Delveta-Qwen3-0.6B-PE-v1/blob/main/training/config.yaml
- Seleccion de checkpoint: https://huggingface.co/eric-ml-nlp/Delveta-Qwen3-0.6B-PE-v1/blob/main/reports/selection.json
- Metricas de validacion: https://huggingface.co/eric-ml-nlp/Delveta-Qwen3-0.6B-PE-v1/blob/main/reports/validation_metrics.json
