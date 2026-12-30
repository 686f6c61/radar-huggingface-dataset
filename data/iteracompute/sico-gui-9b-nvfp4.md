# IteraCompute/Sico-GUI-9B-NVFP4

## Resumen

Sico-GUI-9B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo microsoft/Sico-GUI-9B, un agente vision-language de 9B parametros especializado en interfaces graficas (GUI) y computer-use, construido sobre la arquitectura Qwen3.5. La cuantizacion ha sido realizada por IteraCompute y reduce el peso del checkpoint original de 17,53 GiB en BF16 a 8,27 GiB, una reduccion del 52,8%, manteniendo en BF16 nativo el encoder visual (modulos `visual.*`), las puertas recurrentes DeltaNet, los embeddings, `lm_head` y las normalizaciones.

El modelo resuelve el problema de desplegar un agente GUI multimodal en hardware de consumo o en GPUs de 12-16 GB, donde el checkpoint BF16 original no cabe. La cuantizacion emplea `compressed-tensors` con escalado de dos niveles: formato E2M1 con grupo de 16, escala de bloque FP8 E4M3 y escala global FP32, aplicado a 200 matrices lineales del LLM (3,62 GiB empaquetados), mientras que 4,65 GiB permanecen protegidos en BF16.

Es relevante ahora porque permite ejecutar agentes de computer-use de 9B en una unica GPU de gama media-alta, con soporte para vLLM y transformers, y con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con encoder visual y puertas recurrentes DeltaNet (vision-language) |
| Parametros totales | 9B (segun nombre del modelo y model card; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, W4A16): E2M1 grupo 16, escala de bloque FP8 E4M3, escala global FP32; modulos criticos en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 8,27 GiB), compatible con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-9B es un agente GUI vision-language de 9B parametros sobre Qwen3.5, con un encoder visual (`visual.*`) y mecanismos de estado recurrente DeltaNet. La version NVFP4 de IteraCompute no reentrena el modelo: cuantiza 200 matrices lineales del LLM a NVFP4 con escalado de dos niveles (grupo de 16, escala de bloque FP8 E4M3 y escala global FP32), dejando en BF16 nativo el encoder visual, las puertas DeltaNet, `embed_tokens`, `lm_head` y las normalizaciones. El proceso de cuantizacion se aplica como W4A16, es decir, pesos en 4 bits y activaciones en 16 bits.

La reconstruccion de pesos medida frente al upstream BF16 (revision `8c59be47`) alcanza un SQNR medio de 20,469 dB (minimo 20,44 dB, RMSE equivalente del 9,47%) sobre 1.160 tensores de salida. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Comprension de capturas de pantalla y elementos de interfaz grafica para tareas de GUI grounding.
- Computer-use y automatizacion de agentes GUI: identificacion de controles, generacion de acciones sobre interfaces.
- Soporte conversacional multi-turno (tag `conversational`).
- Capacidades multilingues limitadas a ingles y chino.
- Compatible con endpoints y con despliegue en vLLM mediante `compressed-tensors`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, modo thinking, audio o vision adicionales mas alla de la entrada de imagen.

## Casos de uso

- Automatizacion de escritorio y agentes computer-use: el modelo puede interpretar capturas de pantalla y generar acciones sobre la interfaz, con un peso de 8,27 GiB que cabe en una GPU de 12-16 GB, lo que permite ejecutarlo en estaciones de trabajo locales.
- Testing automatizado de interfaces: integrado en pipelines de QA para recorrer flujos de UI, detectar elementos y validar estados visuales sin depender de selectores fragiles.
- Asistentes de accesibilidad: interpretacion de pantallas y generacion de descripciones o instrucciones en ingles y chino para usuarios con discapacidad visual.
- Automatizacion de procesos administrativos sobre aplicaciones legacy: agentes que operan formularios y aplicaciones sin API, usando el modelo como planificador visual.
- Despliegue en entornos con VRAM limitada: sustitucion del checkpoint BF16 de 17,53 GiB por la version NVFP4 de 8,27 GiB en servidores con una sola GPU de 12-16 GB, manteniendo el encoder visual en BF16.
- Investigacion en agentes GUI: punto de partida ligero para experimentar con tecnicas de grounding y planificacion visual sin requerir hardware de datacenter.
- Servicio conversacional multimodal en ingles y chino: atencion al cliente con entrada de imagen (capturas, documentos) en despliegues vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada vacia (`results: []`). El unico dato de calidad reportado es el SQNR de reconstruccion de pesos: 20,469 dB de media (minimo 20,44 dB) sobre 1.160 tensores, medido frente a microsoft/Sico-GUI-9B en la revision `8c59be47`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 8,27 GiB en disco; con overhead de activaciones y contexto se recomienda una GPU de 12-16 GB.
- GPU recomendadas: Blackwell con soporte W4A16/Marlin para el maximo rendimiento NVFP4; el modelo declara como objetivo minimo una GPU de 12-16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB (por ejemplo, RTX 4070 Ti Super, RTX 4080, RTX 4090) segun el propio autor.
- Opciones de despliegue: vLLM (soporte `compressed-tensors`) y transformers. No se menciona soporte GGUF, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sico-GUI-9B-NVFP4 (este) | 9B | No disponible | NVFP4 W4A16, 8,27 GiB | MIT | Cuantizacion de microsoft/Sico-GUI-9B por IteraCompute |
| microsoft/Sico-GUI-9B (BF16) | 9B | No disponible | BF16, 17,53 GiB | MIT | Modelo base sin cuantizar; requiere GPU de 24 GB |
| IteraCompute/Sico-GUI-9B-MXFP4 | 9B | No disponible | OCP MXFP4 | MIT | Edicion alternativa MXFP4 del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El SQNR de 20,469 dB mide fidelidad de reconstruccion de pesos, no precision end-to-end en tareas de GUI grounding o computer-use; el propio autor recomienda validar la precision en el runtime objetivo (vLLM o transformers).
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni de tareas GUI, por lo que el rendimiento real en produccion es desconocido.
- Idiomas limitados a ingles y chino; no se garantiza soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar tareas que requieran ventanas largas.
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision numerica; los modulos criticos se protegen en BF16, pero las 200 matrices lineales cuantizadas pueden introducir errores.
- Riesgo de alucinacion inherente a modelos de 9B en tareas de grounding visual; no hay datos de evaluacion que lo cuantifiquen.
- La licencia MIT permite uso comercial, pero el modelo base es de Microsoft y se hereda su licencia; conviene revisar los terminos del upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion de la comunidad.
- La model card incluye contenido promocional de la plataforma de pago de IteraCompute (con una comision del 8% en recargas); no afecta al modelo, pero conviene separar informacion tecnica de marketing.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Sico-GUI-9B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Edicion MXFP4: https://huggingface.co/IteraCompute/Sico-GUI-9B-MXFP4
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- IteraBot Releases: https://github.com/IteraCompute/IteraBot-Releases
