# mradermacher/Zenex-extract-9b-GGUF

## Resumen

Zenex-extract-9b-GGUF es la version cuantizada en formato GGUF del modelo zrypton/Zenex-extract-9b, un modelo de lenguaje de aproximadamente 8.950 millones de parametros especializado en extraccion estructurada de informacion y generacion de salidas conformes a esquemas JSON. La cuantizacion ha sido realizada por mradermacher, un conocido mantenedor de repositorios GGUF en Hugging Face, y se distribuye bajo licencia Apache 2.0.

El modelo base esta etiquetado con el identificador de arquitectura qwen3_5_text, lo que sugiere que deriva de la familia Qwen 3.5, y ha sido sometido a un proceso de ajuste fino con LoRA que posteriormente se fusiono en los pesos (lora-merged) en precision bf16. Su proposito principal es la extraccion de datos estructurados ("system-one-extraction"), una tarea cada vez mas demandada en pipelines de datos, agentes y automatizacion documental donde se requiere que la salida del modelo sea directamente parseable por sistemas downstream.

El repositorio ofrece un amplio abanico de cuantizaciones GGUF (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores con aceleradores profesionales. Con casi 2000 descargas en el momento de la consulta, es un modelo con traccion moderada dentro del ecosistema de modelos especializados en extraccion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5_text), ajuste LoRA fusionado en bf16 |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer de la familia Qwen 3.5, segun la etiqueta qwen3_5_text presente en los metadatos. El autor del modelo base (zrypton) aplico un ajuste fino con LoRA sobre el modelo preentrenado, y posteriormente fusiono los adaptadores en los pesos base, generando una version bf16 lista para inferencia sin necesidad de cargar adaptadores adicionales. La cuantizacion GGUF realizada por mradermacher se genero a partir de esa version fusionada.

El dataset de entrenamiento declarado es interfaze-ai/sob, un conjunto de datos orientado a la extraccion estructurada. Las etiquetas del modelo indican especializacion en structured-extraction, json-schema y system-one-extraction, lo que apunta a un entrenamiento orientado a producir salidas JSON validas y conformes a esquemas predefinidos. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay datos publicos sobre innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en ingles con foco en extraccion de informacion estructurada.
- Produccion de salidas conformes a esquemas JSON (json-schema), lo que facilita la integracion con sistemas que requieren respuestas parseables.
- Extraccion de datos de tipo "system-one-extraction": transformacion de texto no estructurado en registros estructurados.
- Soporte de inferencia conversacional (etiqueta conversational en los metadatos).
- Compatibilidad con vLLM segun las etiquetas del modelo.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles.

## Casos de uso

- Extraccion de datos de documentos: el modelo puede convertir texto libre (contratos, facturas, informes) en JSON estructurado conforme a un esquema, lo que permite alimentar bases de datos y pipelines ETL sin intervencion manual.
- Generacion de respuestas API conformes a esquema: en arquitecturas de microservicios, el modelo puede actuar como capa de traduccion entre lenguaje natural y payloads JSON validados, reduciendo errores de parseo en sistemas downstream.
- Enriquecimiento de datasets: dado un corpus de texto no estructurado, el modelo extrae entidades y atributos en formato tabular, acelerando la creacion de conjuntos de datos etiquetados.
- Automatizacion de formularios: integrado en un flujo conversacional, el modelo puede recoger informacion del usuario y devolverla como un objeto JSON listo para persistir, gracias a su soporte conversacional y a la conformidad con esquemas.
- Pipelines de agentes con salidas verificables: al producir JSON estricto, el modelo reduce la necesidad de post-procesado y validacion en cadenas de agentes donde cada paso debe devolver datos estructurados.
- Clasificacion y etiquetado estructurado: el modelo puede asignar categorias y campos definidos por un esquema a grandes volumenes de texto, util en moderacion de contenido o triaje de tickets.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (5,5 GB) y Q4_K_M (5,8 GB) permiten ejecutar el modelo en GPUs de consumo, habilitando casos de extraccion estructurada en local sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,0 GB con Q2_K, 5,5-5,8 GB con Q4_K_S/Q4_K_M, 7,5 GB con Q6_K, 9,6 GB con Q8_0 y 18,0 GB con f16 (mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o despliegues de alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M; con 12 GB se puede usar Q6_K o Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (el modelo base incluye la etiqueta vllm), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenex-extract-9b-GGUF | ~8,95B | No disponible | Extraccion estructurada / JSON schema | Apache 2.0 | GGUF en HF |
| Qwen 3.5 (base, 9B aprox.) | ~9B | No disponible | Proposito general | Apache 2.0 (segun familia Qwen) | HF |
| Modelos de extraccion estructurada de 7-9B | No disponible | No disponible | Extraccion JSON | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparacion se limita a la categoria y a la licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en ingles y sobre un dataset especifico (interfaze-ai/sob), puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: presente como en cualquier LLM; en tareas de extraccion estructurada puede inventar campos o valores si el esquema no se respeta, por lo que se recomienda validacion posterior con un parser JSON.
- Limitaciones de contexto o idioma: solo ingles declarado; no se especifica la longitud de contexto, lo que impide garantizar el rendimiento en documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base y el dataset de entrenamiento pueden tener condiciones adicionales no reflejadas en esta ficha.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas como de menor calidad; para produccion se recomienda Q4_K_M o superior. No hay benchmarks publicados que respalden el rendimiento en tareas de extraccion, por lo que conviene evaluar con datos propios antes de desplegar.
- El modelo esta especializado en extraccion estructurada; su rendimiento en tareas generales de razonamiento o codigo no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zenex-extract-9b-GGUF
- Modelo base: https://huggingface.co/zrypton/Zenex-extract-9b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Zenex-extract-9b-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
