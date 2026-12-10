# blaj/Qwen2.5-VL-7B-Instruct-abliterated-int8-ov

## Resumen

Qwen2.5-VL-7B-Instruct-abliterated-int8-ov es una conversion a formato OpenVINO IR con cuantizacion int8 del modelo vision-lenguaje huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated, que a su vez es una version "abliterated" (decensurada, con el comportamiento de rechazo reducido) de Qwen2.5-VL-7B-Instruct de Alibaba. La publica el usuario blaj en Hugging Face y esta pensada para inferencia sobre hardware Intel, en particular GPUs integradas Arc y CPU, mediante OpenVINO y OpenVINO Model Server (OVMS).

El modelo mantiene la arquitectura completa de Qwen2.5-VL: torre de vision, merger vision-lenguaje, embeddings de texto y un decoder transformer de 28 capas con dimension oculta 3584. La exportacion es de tipo "decomposed VLM", con grafos separados para vision, merger y embeddings de texto, y cuantizacion int8 asimetrica por canal aplicada al grafo del modelo de lenguaje. El repositorio ocupa 9,5 GB.

Su relevancia practica es acotada pero concreta: permite desplegar un VLM de 7B en equipos sin GPU dedicada de gran VRAM, a costa de un throughput modesto (13 tok/s en una Arc 130V/140V iGPU). No incorpora metadatos de localizadores de estados ocultos, por lo que no sirve como objetivo de decodificacion especulativa tipo DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (transformer decoder-only con torre de vision), 28 capas de texto, hidden 3584 |
| Parametros totales | 7B (aproximado, segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int8 asimetrica por canal (esta build); existe build hermana int4 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (grafos decomposed: vision / merger / text-embedding / LM / tokenizer / detokenizer) |

## Arquitectura y entrenamiento

La build es una conversion, no un entrenamiento nuevo. El modelo subyacente es Qwen2.5-VL-7B-Instruct, un VLM con torre de vision conectada a un decoder de lenguaje mediante un merger, y sobre el que huihui-ai aplico tecnicas de abliteration para reducir el comportamiento de rechazo. La exportacion a OpenVINO se hizo en dos etapas: primero `optimum-cli export openvino --task image-text-to-text --weight-format fp16` y despues `nncf.compress_weights` sobre el IR del modelo de lenguaje para obtener int8 asimetrico por canal.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada. La model card solo documenta el proceso de conversion (optimum-intel 2.2.0, OpenVINO 2026.4.0) y una restriccion tecnica relevante: el exportador `qwen2_5_vl` exige transformers 5.0 y rechaza versiones posteriores por un control de version (`MAX_TRANSFORMERS_VERSION = "5.0"`). El grafo de texto tiene mas de dos entradas, por lo que debe cargarse con `VLMPipeline` o servirse con OVMS, que despacha automaticamente; `LLMPipeline` no es valido.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Comprension de imagenes: la exportacion incluye torre de vision, merger y grafos de embedding completos.
- Conversacion multi-turno (modelo Instruct).
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-VL-7B-Instruct.
- Comportamiento de rechazo reducido por la abliteration (respuestas menos restrictivas).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos escaneados en equipos de sobremesa con iGPU Intel: el modelo puede extraer texto y describir el contenido de imagenes sin GPU dedicada, aprovechando la cuantizacion int8 y el backend OpenVINO GPU.
- Asistente visual en el borde (edge): despliegue con OVMS sobre un portatil con Core Ultra y Arc integrada para tareas de descripcion de imagenes o respuesta a preguntas sobre capturas, con 13 tok/s medidos en hardware de referencia.
- Moderacion y analisis de contenido sin filtros predefinidos: la variante abliterated resulta util en entornos de investigacion donde se necesita estudiar respuestas no censuradas, siempre con evaluacion previa de las salidas.
- Prototipado rapido de aplicaciones VLM en CPU: al ser OpenVINO IR, se puede ejecutar en CPU Intel sin CUDA, lo que simplifica entornos de desarrollo y CI.
- Servicio interno de baja concurrencia: con `nireq: 8` y `NUM_STREAMS: 2` en OVMS se puede atender un flujo moderado de peticiones imagen-texto en una sola maquina.
- Evaluacion comparativa de cuantizaciones: al existir build int4 e int8 del mismo modelo, sirve para medir el compromiso precision/throughput en hardware Intel antes de elegir una variante para produccion.
- Investigacion sobre alineacion y rechazo: permite estudiar como cambia el comportamiento del modelo tras la abliteration en tareas visuales.

## Benchmarks y rendimiento

La model card incluye una medicion de throughput en Intel Core Ultra 7 258V (Arc 130V/140V iGPU), 30 GB de RAM, OVMS 2026.4.0 sobre GPU, decodificacion greedy, 128 tokens nuevos maximos y media de 3 ejecuciones:

| Build | tok/s |
|---|---|
| int4 | 22,6 |
| int8 (esta build) | 13,0 |

El autor indica que la decodificacion esta limitada por ancho de banda de memoria, por lo que el throughput escala con el tamano del modelo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio pesa 9,5 GB; en int8 se necesita espacio suficiente para los grafos decomposed, por lo que se recomienda al menos 10-12 GB de memoria disponible entre RAM y memoria compartida de la iGPU.
- GPU recomendadas: GPUs integradas Intel Arc (130V/140V y superiores) y GPUs discretas Intel Arc; el backend OpenVINO tambien permite ejecucion en CPU.
- Consumer GPU: si, en iGPU Intel Arc y en CPU Intel modernas; no esta pensado para CUDA/NVIDIA.
- Despliegue: OpenVINO Model Server (OVMS) con `target_device: "GPU"`, o `VLMPipeline` de OpenVINO GenAI. No usar `LLMPipeline` por el numero de entradas del grafo de texto.
- Latencia y throughput: 13 tok/s en la configuracion de referencia (Core Ultra 7 258V, OVMS 2026.4.0, greedy, 128 tokens nuevos).
- Requisitos de software: transformers 5.0 exacto para reexportar, optimum-intel 2.2.0 y OpenVINO 2026.4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| blaj/Qwen2.5-VL-7B-Instruct-abliterated-int8-ov (este) | 7B | OpenVINO IR int8 | no disponible | apache-2.0 | 13 tok/s en Arc iGPU |
| blaj/Qwen2.5-VL-7B-Instruct-abliterated-int4-ov | 7B | OpenVINO IR int4 | no disponible | apache-2.0 | 22,6 tok/s en Arc iGPU, menor precision |
| huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated | 7B | safetensors (fp16/bf16) | no disponible | apache-2.0 | Modelo base sin cuantizar, requiere mas memoria |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | safetensors | no disponible | apache-2.0 | Version original con comportamiento de rechazo estandar |

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo esta reducido de forma deliberada; hay que evaluar las salidas antes de cualquier despliegue en produccion.
- Cuantizacion int8: puede degradar la precision respecto a fp16; el autor recomienda reexportar con un group size menor o en fp16 si se busca maxima exactitud.
- Sin metadatos de localizadores de estados ocultos: no puede usarse como objetivo DFlash ni tiene emparejamiento con modelo draft.
- Restriccion de version: el exportador exige transformers 5.0 y falla con versiones posteriores.
- Carga incorrecta con `LLMPipeline`: el grafo de texto tiene mas de dos entradas; es obligatorio usar `VLMPipeline` u OVMS.
- Throughput dependiente del hardware y de la distribucion de prompts; las cifras de 13 tok/s corresponden a un equipo concreto.
- Idiomas soportados no documentados en la ficha; verificar el comportamiento multilingue antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de 7B, no cuantificado en la informacion disponible.
- Sesgos: no documentados en la informacion proporcionada; la abliteration puede amplificar respuestas no deseadas en dominios sensibles.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante decensurada recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/Qwen2.5-VL-7B-Instruct-abliterated-int8-ov
- Modelo base: https://huggingface.co/huihui-ai/Qwen2.5-VL-7B-Instruct-abliterated
- Build int4 hermana: https://huggingface.co/blaj/Qwen2.5-VL-7B-Instruct-abliterated-int4-ov
- Guia de conversion a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
