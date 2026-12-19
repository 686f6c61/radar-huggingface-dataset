# mradermacher/Inex12Mergerix-7B-GGUF

## Resumen

Inex12Mergerix-7B-GGUF es la version cuantizada en formato GGUF de Inex12Mergerix-7B, un modelo de lenguaje de 7.241.732.096 parametros (~7,24 mil millones) obtenido mediante fusion de modelos (merge) con las herramientas mergekit y lazymergekit, bajo el flujo de trabajo de automerger. El repositorio lo publica mradermacher, autor especializado en generar cuantizaciones estaticas GGUF de modelos existentes para facilitar su despliegue en entornos con recursos limitados.

El modelo base es automerger/Inex12Mergerix-7B y esta etiquetado como modelo solo para ingles (`en`), con licencia Apache 2.0. Al tratarse de una fusion de modelos, no existe una model card tecnica detallada del autor original en la informacion disponible: no se documentan datos de entrenamiento, arquitectura interna ni resultados de benchmarks. La relevancia de esta ficha radica en que permite ejecutar el modelo en CPU, GPU consumer y entornos de inferencia local mediante llama.cpp, Ollama o similares, con 12 variantes de cuantizacion que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fusion de modelos via mergekit/lazymergekit; detalles internos no disponibles) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors esta en automerger/Inex12Mergerix-7B |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion (model merge) generada con mergekit y lazymergekit, dentro del ecosistema automerger. No se dispone en la informacion proporcionada de la composicion del merge (modelos padres, pesos de interpolacion, metodo de fusion como SLERP, TIES, DARE o passthrough), ni del numero de tokens de entrenamiento, ni de si hubo fases de RLHF o DPO. El repositorio es una cuantizacion estatica del modelo base, realizada por mradermacher con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`.

No se han documentado innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.) en la informacion disponible. El autor de la cuantizacion indica que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion y que podrian solicitarse mediante una discusion en la comunidad del repositorio.

## Capacidades

- Generacion de texto en ingles: es la capacidad base esperada de un modelo de 7B, aunque no hay evaluacion publicada en la informacion disponible.
- Razonamiento y matematicas: no disponible (sin benchmarks ni documentacion).
- Generacion de codigo: no disponible (sin documentacion especifica).
- Soporte de tool calling / function calling: no disponible; no se documenta plantilla de chat ni formato de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_S (4,2 GB) y Q4_K_M (4,5 GB) permiten ejecutar el modelo en CPU con llama.cpp o Ollama, con un consumo de RAM inferior al de los pesos en f16 (14,6 GB), lo que resulta adecuado para prototipado y pruebas en portatiles.
- Despliegue en GPU consumer: las variantes Q4_K_M y Q5_K_M caben en GPUs con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 o RTX 3070), lo que facilita experimentar con un modelo de 7B fusionado sin infraestructura de centro de datos.
- Evaluacion comparativa de merges: al ser una fusion, el modelo puede usarse en experimentos para medir el efecto del merge frente a los modelos padres en tareas de generacion en ingles; los distintos niveles de cuantizacion permiten analizar la degradacion por cuantizacion (Q2_K frente a Q8_0).
- Generacion de texto en ingles para tareas generales de redaccion o resumen: con una ventana de contexto no documentada, su uso en produccion requeriria primero validar el comportamiento en tareas de contexto corto y medio.
- Integracion en pipelines de inferencia con vLLM o TGI: el modelo base en safetensors (automerger/Inex12Mergerix-7B) es compatible con transformers y puede servirse con frameworks de alto rendimiento; la version GGUF cubre el caso de llama.cpp.
- Base para fine-tuning o adaptacion posterior: al estar bajo licencia Apache 2.0, el modelo puede modificarse y redistribuirse, lo que lo hace util como punto de partida para ajustes especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,8 GB; Q3_K_S ~3,3 GB; Q4_K_S ~4,2 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. A estos valores hay que sumar el coste del contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: para Q4_K_M, GPUs consumer con 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 3070); para Q5_K_M o Q6_K, GPUs con 8-12 GB (RTX 4070, RTX 3060 de 12 GB); para Q8_0, GPUs con 12-16 GB (RTX 4080, RTX 4090); para f16, GPUs con 24 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en la mayoria de cuantizaciones (Q2_K a Q6_K) en GPUs de 8 GB o mas; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes compatibles con GGUF; el modelo base en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas objetivas. Las alternativas de 7B en ingles bajo licencia permisiva son numerosas (por ejemplo, Mistral-7B, Llama-3-8B o Qwen2.5-7B), pero no se incluyen aqui porque no hay datos verificados en la fuente para comparar rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inex12Mergerix-7B-GGUF | ~7,24 B | No disponible | Apache 2.0 | GGUF (12 cuantizaciones) + safetensors en el modelo base |
| Alternativas de 7B comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una fusion de modelos en ingles, es previsible que herede los sesgos de los modelos padres, pero no hay informacion al respecto.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni model card tecnica del autor original, no puede cuantificarse.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles (`en`); la longitud de contexto no esta documentada, lo que impide garantizar su uso en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia de los modelos padres del merge, que no se detallan en la informacion disponible.
- Caveats para produccion: no hay model card tecnica del modelo base (automerger/Inex12Mergerix-7B) en la fuente; no se documentan plantilla de chat, formato de prompts ni soporte de tool calling; las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicacion.
- El repositorio tiene un tamano de 63,9 GB porque incluye las 12 variantes GGUF; descargar solo el archivo de la cuantizacion deseada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inex12Mergerix-7B-GGUF
- Modelo base: https://huggingface.co/automerger/Inex12Mergerix-7B
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Inex12Mergerix-7B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web de nethype GmbH: https://www.nethype.de/
- Perfil de @nicoboss: https://huggingface.co/nicoboss
