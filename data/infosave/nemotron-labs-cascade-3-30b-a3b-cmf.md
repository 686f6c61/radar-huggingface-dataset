# infosave/Nemotron-Labs-Cascade-3-30B-A3B-cmf

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-cmf es una cuantización en formato CMF del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario infosave. El modelo base es un híbrido de Mamba-2, atención y mezcla de expertos (MoE) con 31,58B parámetros totales y aproximadamente 3B activos por token, construido sobre Nemotron 3 Nano 30B-A3B Base. Esta variante redistribuye los pesos en ficheros CMF únicos para `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python, con soporte para GPU vía Vulkan, DX12 y Metal, y ejecución en CPU.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de ~30B en hardware de consumo: en un MacBook Air M4 con 24 GB el fichero de 4 bits decodifica a 31–32 tok/s en GPU (23–25 en CPU), y en una NVIDIA L4 sobre Vulkan se miden 50,5 tok/s. El modelo razona antes de responder por defecto (plantilla ChatML con etiquetas think) y expone una API HTTP compatible con OpenAI, incluyendo la Responses API para agentes con function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + atención + mixture of experts (Nemotron-H) |
| Parametros totales | 31,58B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4tp (4 bits), q8_2f (8 bits) en formato CMF |
| Idiomas soportados | en, zh, ru |
| Licencia | openmdw-1.1 (etiquetada como "other" en HF) |
| Formato de pesos | CMF (ficheros únicos para cortiq) |
| Tamano del repositorio | 49,2 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Libreria | cortiq |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba-2 (atención lineal de estado espacial) con capas de atención clásica y una mezcla de expertos, siguiendo la familia Nemotron-H de NVIDIA. Con 31,58B parámetros totales y ~3B activos por token, el coste computacional por token se acerca al de un modelo denso de 3B, lo que explica el throughput observado en hardware modesto. La cuantización CMF de infosave reorganiza los pesos para que los expertos se lean en su sitio desde el fichero, sin copiarlos a memoria, lo que reduce la huella de VRAM/RAM y acelera la carga.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base se describe como un modelo que "razona antes de responder salvo que se le pida lo contrario", lo que sugiere un entrenamiento orientado a razonamiento con modo thinking activado por defecto mediante plantilla ChatML.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) activado por defecto; `--no-think` o `enable_thinking: false` fuerza respuesta directa.
- Generación de código: los ejemplos de la model card incluyen funciones Python (merge_intervals, palíndromos).
- Soporte de tool calling / function calling en la API de chat (`tools` con funciones) y en la Responses API (`type: function`).
- Soporte de agentes multi-paso mediante `POST /v1/responses`, con `previous_response_id` y `conversation` para mantener el estado del diálogo.
- Streaming de respuestas en chat completions y en la Responses API.
- Separación del razonamiento (`reasoning_content`) respecto de la respuesta final.
- Capacidades multilingües limitadas a inglés, chino y ruso según los metadatos.
- Servidor HTTP compatible con OpenAI con interfaz web (`/`, `/test`, `/settings`) y endpoint `/health`.
- Ejecución en GPU (Vulkan, DX12, Metal) y en CPU sin GPU.

## Casos de uso

- Asistente de código en local: el modelo genera funciones Python y otros lenguajes con modo thinking opcional; al ejecutarse en un MacBook Air M4 a 31–32 tok/s permite un bucle de edición interactivo sin depender de la nube.
- Agentes con function calling: la Responses API mantiene el estado entre llamadas (`previous_response_id`), de modo que un agente que consulta APIs externas (por ejemplo, clima) puede orquestarse con unas pocas líneas de Python usando el SDK de OpenAI apuntando a `http://127.0.0.1:8080/v1`.
- Atención al cliente automatizada multi-turno: el servidor conserva el diálogo por `conversation` y separa el razonamiento de la respuesta, lo que facilita registrar solo la respuesta final hacia el usuario.
- Despliegue en estaciones de trabajo sin GPU dedicada: la ejecución en CPU (23–25 tok/s en M4) permite servir el modelo en portátiles o servidores pequeños con 24 GB de RAM.
- Prototipado de pipelines de razonamiento: el modo thinking por defecto y la exposición de `reasoning_content` permiten inspeccionar la cadena de razonamiento en tareas de matemáticas o lógica antes de integrar la respuesta.
- Servicio HTTP interno compatible con OpenAI: cualquier cliente que use el SDK oficial (Python, Node, etc.) puede apuntar a `cortiq serve` y sustituir un endpoint en la nube por uno local sin cambiar el código.
- Evaluación de cuantizaciones: el repositorio incluye variantes q4tp y q8_2f, útiles para comparar calidad y velocidad en el mismo hardware antes de fijar una configuración de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de decodificación:

| Escenario | Throughput |
|---|---|
| MacBook Air M4 24 GB, q4tp, GPU (Metal) | 31–32 tok/s |
| MacBook Air M4 24 GB, q4tp, CPU | 23–25 tok/s |
| NVIDIA L4, q4tp, Vulkan (primera medición) | 50,5 tok/s |
| Carga inicial en M4 (construcción del frame GPU) | 5–15 s |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 49,2 GB (incluye q4tp y q8_2f); el fichero q4tp cabe en 24 GB de memoria unificada en Apple silicon, con los expertos leídos en su sitio desde el fichero.
- GPU recomendadas: NVIDIA L4 (50,5 tok/s medidos sobre Vulkan); Apple M4 con 24 GB (31–32 tok/s en Metal). No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, al menos en Apple silicon M4 con 24 GB; no se confirma para RTX 4090.
- Opciones de despliegue: `cortiq` (CLI y servidor `cortiq serve`), con binarios precompilados para macOS, Linux y Windows desde la versión 0.9.60; backend GPU vía Vulkan, DX12 o Metal, y CPU sin GPU. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el arranque requiere 5–15 s en M4 para construir el frame GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-cmf (esta ficha) | 31,58B | ~3B | no disponible | openmdw-1.1 | CMF / cortiq (Rust) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B | ~3B | no disponible | openmdw-1.1 | pesos originales NVIDIA |
| Nemotron 3 Nano 30B-A3B Base | 30B (aprox.) | ~3B | no disponible | no disponible | BF16 |

La comparativa se limita al propio modelo base y a su ancestro Nemotron 3 Nano 30B-A3B Base, ambos citados en la model card; no se dispone de datos de benchmarks ni de contexto para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés, chino y ruso; el castellano no figura entre los idiomas declarados.
- La licencia openmdw-1.1 se etiqueta como "other" en Hugging Face; conviene revisar los términos del modelo base antes de uso comercial.
- El modo thinking está activado por defecto: sin `--no-think` o `enable_thinking: false` hay que aumentar `--max-tokens`, lo que incrementa latencia y consumo.
- La Responses API solo acepta funciones definidas por el usuario en `tools`, no las herramientas alojadas de OpenAI.
- El runtime es específico (`cortiq`, Rust) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la integración con stacks existentes.
- No hay datos publicados de benchmarks de calidad, sesgos ni tasas de alucinación en la información disponible.
- La longitud de contexto no está especificada, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Nemotron-Labs-Cascade-3-30B-A3B-cmf
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Nemotron 3 Nano 30B-A3B Base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Repositorio CMF: https://github.com/infosave2007/cmf
- Documentación del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Releases de cortiq: https://github.com/infosave2007/cmf/releases/latest
- crates.io (cortiq-core): https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
