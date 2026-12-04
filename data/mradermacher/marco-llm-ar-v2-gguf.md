# mradermacher/Marco-LLM-AR-V2-GGUF

## Resumen

Marco-LLM-AR-V2-GGUF es la distribucion en formato GGUF del modelo Marco-LLM-AR-V2, un modelo de lenguaje de aproximadamente 7.600 millones de parametros (7,615.616.512 segun los pesos en safetensors del modelo base) especializado en arabe. Lo publica el usuario mradermacher, que actua unicamente como cuantizador: el modelo original lo desarrolla ATH-MaaS (ATH-MaaS/Marco-LLM-AR-V2). El repositorio ofrece una bateria completa de cuantizaciones estaticas (de Q2_K a f16) pensadas para ejecucion local con llama.cpp y herramientas compatibles.

La relevancia de esta ficha esta en que permite desplegar un modelo de 7B centrado en arabe en hardware de consumo, algo poco habitual dentro del ecosistema de modelos abiertos, dominado por el ingles y el chino. Al estar cuantizado en GGUF, se puede ejecutar en CPU, en GPUs modestas o en entornos embebidos mediante llama.cpp, Ollama o interfaces compatibles con la API de endpoints.

No se dispone de informacion publica sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los resultados de benchmarks en la informacion proporcionada. Esta ficha se limita a los datos verificables del repositorio y advierte explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el pipeline de transformers; no confirmado) |
| Parametros totales | 7.615.616.512 (aprox. 7,6B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El repositorio es una conversion a GGUF del modelo ATH-MaaS/Marco-LLM-AR-V2, y la model card del cuantizador no incluye detalles sobre el tipo de transformer, el numero de capas, la atencion (estandar, GQA, linear), ni si emplea mezcla de expertos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones.

Lo unico verificable es que el modelo base se distribuye con la libreria transformers y que el cuantizador ha generado cuantizaciones estaticas (marcadas como `quantize_version: 2` y `output_tensor_quantised: 1` en los metadatos del README), ademas de una variante con cuantizacion ponderada/imatrix publicada en un repositorio separado (Marco-LLM-AR-V2-i1-GGUF). No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto en arabe: el modelo esta etiquetado con el idioma `ar` y la tarea `conversational`, por lo que se orienta a dialogo y generacion de texto en arabe.
- Conversacion multi-turno: la etiqueta `conversational` sugiere soporte de chat, aunque no se detalla el formato de plantilla.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a traves de infraestructura compatible con la API de Hugging Face.
- Ejecucion local: al estar en GGUF, funciona con llama.cpp y derivados (Ollama, LM Studio, etc.).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: solo se declara arabe; no se confirma soporte de otros idiomas.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno en arabe dialectal o estandar (MSA) en un chatbot de soporte, desplegado en local para cumplir requisitos de soberania de datos. Es adecuado por su especializacion linguistica y su tamano manejable.
- Traduccion y localizacion de contenido al arabe: util para preprocesar o redactar textos en arabe en pipelines de localizacion, con la ventaja de que la cuantizacion Q4_K_M (4,8 GB) cabe en una GPU de consumo.
- Procesamiento de documentos en entornos con recursos limitados: al poder ejecutarse en CPU con llama.cpp, sirve para resumir o clasificar texto arabe en servidores sin GPU.
- Asistentes conversacionales embebidos: integrable en aplicaciones de escritorio o moviles mediante llama.cpp u Ollama, con cuantizaciones Q2_K (3,1 GB) para dispositivos con poca memoria.
- Investigacion en PLN arabe: como punto de partida para experimentos de ajuste fino o evaluacion de modelos abiertos en arabe, gracias a la licencia Apache 2.0.
- Generacion de datos sinteticos en arabe: para aumentar corpus de entrenamiento o evaluacion en tareas de PLN arabe, ejecutando el modelo en lote sobre hardware modesto.
- Prototipado rapido de aplicaciones de chat: con la variante Q4_K_S o Q4_K_M y un servidor compatible con la API de endpoints, se puede montar un prototipo en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del archivo GGUF y el overhead de contexto):
  - Q2_K: ~3,1 GB de pesos; ~4-5 GB de VRAM con contexto moderado.
  - Q4_K_M: ~4,8 GB de pesos; ~6-7 GB de VRAM.
  - Q5_K_M: ~5,5 GB de pesos; ~7-8 GB de VRAM.
  - Q8_0: ~8,2 GB de pesos; ~10-11 GB de VRAM.
  - f16: ~15,3 GB de pesos; ~17-18 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 para f16 y despliegues de produccion con alta concurrencia. Las cuantizaciones Q4 caben en GPUs de 8 GB.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de 8-12 GB; Q2_K y Q3 permiten ejecucion en CPU o GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de endpoints; el modelo base en safetensors puede servirse con vLLM o TGI, aunque el repositorio GGUF esta pensado para llama.cpp.
- Latencia y throughput: no disponibles. Dependen en gran medida del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de contexto para comparar con rigor. La siguiente tabla recoge solo atributos verificables de modelos abiertos de tamano similar y orientacion multilingue o arabe; los campos no confirmados se marcan como no disponibles.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Marco-LLM-AR-V2 (este) | ~7,6B | no disponible | arabe | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-7B-Instruct | 7,6B | 128K (segun model card oficial) | multilingue (incluye arabe) | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B Instruct | 8B | 128K (segun model card oficial) | multilingue (arabe limitado) | Llama 3.1 Community License | safetensors, GGUF |
| Mistral 7B Instruct | 7,3B | 32K (segun model card oficial) | principalmente ingles | Apache 2.0 | safetensors, GGUF |

Nota: los datos de los modelos comparativos provienen de sus model cards publicas y no de la informacion de este repositorio; se incluyen solo como referencia de categoria. No hay benchmarks comparativos disponibles para Marco-LLM-AR-V2.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser un modelo entrenado principalmente en arabe, puede reflejar sesgos culturales y dialectales del corpus de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion publicada de fidelidad.
- Limitaciones de contexto e idioma: solo se declara arabe; no se confirma el soporte de otros idiomas ni la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (ATH-MaaS/Marco-LLM-AR-V2) por si impone condiciones adicionales; el repositorio GGUF no las detalla.
- Calidad de las cuantizaciones: las cuantizaciones de 2 y 3 bits pierden calidad de forma notable; el propio cuantizador recomienda Q4_K_S o Q4_K_M para uso general y Q8_0 cuando la calidad es prioritaria.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones en arabe, por lo que la idoneidad para produccion no esta respaldada por metricas.
- Modelo base poco documentado: la falta de informacion sobre arquitectura, contexto y entrenamiento dificulta la integracion en produccion y la reproduccion de resultados.
- Repositorio de cuantizacion: el autor del GGUF no es el autor del modelo; los problemas de calidad deben contrastarse con el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Marco-LLM-AR-V2-GGUF
- Modelo base: https://huggingface.co/ATH-MaaS/Marco-LLM-AR-V2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Marco-LLM-AR-V2-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Marco-LLM-AR-V2-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
