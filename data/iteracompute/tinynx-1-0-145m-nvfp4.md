# IteraCompute/TinyNX-1.0-145M-NVFP4

## Resumen

TinyNX-1.0-145M-NVFP4 es una cuantizacion de solo pesos en formato NVFP4 (compressed-tensors) del modelo base TinyNX-1.0-145M, publicada por IteraCompute. El checkpoint original es un modelo de generacion de texto orientado a dispositivos edge, con 145 millones de parametros nominales segun el nombre del modelo y una arquitectura bautizada como "tinynx" en la model card. El objetivo de esta variante es reducir el peso del artefacto para poder ejecutarlo en hardware muy limitado.

La cuantizacion comprime los pesos de 0,54 GiB (BF16) a 0,15 GiB, una reduccion del 73,0 %, cuantizando 112 matrices lineales a NVFP4 (perfil W4A16) y preservando en BF16/FP32 los modulos sensibles: embeddings, normas de mixer/FFN y norma final. El autor reporta una SQNR media de reconstruccion de pesos de 20,447 dB (minimo 20,42 dB, equivalente a un RMSE del 9,50 %), sin valores NaN/Inf y con sumas SHA256 verificadas.

Su relevancia radica en el despliegue en el borde: al ocupar 0,15 GiB, el modelo cabe en GPU consumer, iGPU y dispositivos CPU-only, con soporte declarado para vLLM mediante compressed-tensors. La licencia Apache-2.0, heredada del modelo original, facilita su integracion comercial. No obstante, no hay evaluaciones de precision a nivel de tarea publicadas para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "tinynx" (detalles internos no disponibles); cuantizacion de solo pesos con modulos sensibles en BF16/FP32 |
| Parametros totales | 145M (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (W4A16) con compressed-tensors; edicion MXFP4 disponible por separado; se mencionan tambien MXFP4 y FP8 como formatos del ecosistema del modelo base |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1 shard, 0,15 GiB); compatible con vLLM y transformers (custom_code) |

## Arquitectura y entrenamiento

El modelo base TinyNX-1.0-145M es un checkpoint de 145 millones de parametros destinado a edge AI, con arquitectura propia denominada "tinynx" segun las etiquetas y la model card. La model card no detalla la composicion interna de la arquitectura (atencion, mixer, FFN), ni datos sobre volumen de entrenamiento, composicion del corpus o tecnicas de alineacion como RLHF o DPO, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de esta publicacion es la cuantizacion consciente de la arquitectura. Se aplica NVFP4 (formato FP4 de NVIDIA, perfil W4A16) a 112 matrices lineales mediante compressed-tensors, empaquetadas en 0,06 GiB, mientras que 0,08 GiB correspondientes a embeddings, todas las normas de mixer, FFN y norma final se mantienen en BF16/FP32 nativo. El proceso se valido con SQNR de reconstruccion por tensor (20,447 dB de media), comprobaciones de integridad estructural y verificacion de ausencia de NaN/Inf, ademas de sumas SHA256 bit-exactas. La revision del modelo base usado como referencia es la 9c8790343a5fd0cafbcdcd785e3e886512ce6067.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y conversacion de proposito general segun el modelo base; no se detallan capacidades especificas de razonamiento matematico o de codigo.
- La model card menciona modulos de vision y audio preservados, lo que sugiere que el checkpoint original puede incluir componentes multimodales, aunque no se especifican tareas verificadas.
- No se indica soporte de tool calling ni function calling en la informacion disponible.
- No se indica soporte especifico de agentes o razonamiento multi-paso.
- No se indica modo de pensamiento ni otras capacidades especiales.
- Ejecucion en hardware muy limitado (GPU consumer, iGPU y CPU-only) gracias al tamano reducido del artefacto.

## Casos de uso

- Asistentes locales en dispositivos de borde: el modelo cabe en 0,15 GiB de pesos, lo que permite integrarlo en aplicaciones de escritorio o moviles con memoria muy limitada, usando inferencia en CPU o iGPU sin GPU dedicada.
- Autocompletado y generacion de texto de baja latencia en aplicaciones en tiempo real: al ser un modelo de 145M parametros, el coste por token es muy bajo y es adecuado para sugestiones de texto, completado de formularios y respuestas cortas.
- Clasificacion y etiquetado de texto en pipelines masivos: puede usarse como clasificador escaso y barato en servidores CPU para grandes volumenes de documentos en ingles y chino.
- Procesamiento de texto en entornos sin conexion: despliegue con vLLM en entornos air-gapped o dispositivos embebidos donde no se puede depender de APIs externas.
- Prototipado e investigacion de cuantizacion: sirve como referencia practica de un flujo NVFP4 con compressed-tensors para validar tecnicas de cuantizacion consciente de la arquitectura antes de aplicarlas a modelos mayores.
- Revision de codigo y generacion de codigo simple: como modelo base compacto puede ayudar en autocompletado o generacion de plantillas dentro de entornos de desarrollo con recursos restringidos, siempre que se valide la calidad en tareas concretas.

## Benchmarks y rendimiento

La model card no reporta resultados de benchmarks (model-index con lista de resultados vacia). El unico dato cuantitativo es la telemetria de cuantizacion:

| Metrica | BF16 upstream | NVFP4 (compressed-tensors) |
|---|---|---|
| Tamano del artefacto | 0,54 GiB (0,58 GB) | 0,15 GiB (0,16 GB, -73,0 %) |
| Matrices lineales cuantizadas | 0 (BF16) | 112 (0,06 GiB empaquetados) |
| Modulos sensibles en BF16/FP32 | Modelo completo | 0,08 GiB |
| SQNR de reconstruccion de pesos | Referencia | 20,447 dB de media (min 20,42 dB, RMSE eq. 9,50 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,15 GiB de pesos en NVFP4, mas 0,08 GiB de modulos en BF16/FP32; la huella total en memoria es inferior a 1 GiB con las estructuras de cuantizacion y overhead del runtime. El autor apunta a cualquier GPU o dispositivo CPU edge.
- GPU recomendadas: el autor indica "any GPU / CPU Edge Device", sin recomendar modelos concretos; por tamano, es compatible con cualquier GPU consumer actual, iGPU y CPUs modernos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en iGPUs; tambien en CPU-only.
- Opciones de despliegue: vLLM (soportado via compressed-tensors), transformers con custom_code; no se mencionan llama.cpp, Ollama o TGI, y se debe verificar su compatibilidad con el formato NVFP4 antes de usarlos.
- Latencia y throughput: no disponibles; conviene medirlos en el hardware objetivo antes de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyNX-1.0-145M-NVFP4 | 145M (nominal) | No disponible | NVFP4 W4A16, 0,15 GiB | Apache-2.0 | Hugging Face, vLLM via compressed-tensors |
| TinyNX/TinyNX-1.0-145M (base) | 145M (nominal) | No disponible | BF16, 0,54 GiB | Apache-2.0 | Hugging Face, transformers |
| TinyNX-1.0-145M-MXFP4 | 145M (nominal) | No disponible | MXFP4 | Apache-2.0 | Hugging Face (edicion de IteraCompute) |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la telemetria de cuantizacion (SQNR y tamano del artefacto). No se identifican otros modelos comparables de 145M con cuantizacion NVFP4 en la informacion proporcionada.

## Limitaciones y advertencias

- Soslayo de sesgos: no hay informacion sobre sesgos conocidos del modelo base; al estar entrenado solo con datos en ingles y chino, el comportamiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion: es un modelo de 145M parametros, por lo que la fiabilidad factual sera limitada; no se recomiendan tareas donde los hechos precisos sean criticos sin verificacion externa.
- Contexto e idioma: la longitud de contexto no se ha publicado, lo que dificulta evaluar aplicaciones conversacionales multi-turno o documentos largos.
- Licencia: Apache-2.0 permite uso comercial siempre que se conserven avisos de licencia y atribucion; no hay restricciones adicionales conocidas.
- Caveat de produccion: la cuantizacion es de solo pesos y se valido unicamente con SQNR de reconstruccion; el autor recomienda explicitamente ejecutar evaluaciones de tareas en el hardware objetivo antes de desplegar. No hay benchmarks de precision a nivel de tarea.
- Compatibilidad de runtime: requiere soporte de compressed-tensors NVFP4 (vLLM); otros runtimes (llama.cpp, Ollama) pueden no soportar el formato directamente.
- Dato sin verificar: el numero de 145M parametros proviene del nombre del modelo; el recuento de parametros no esta verificado.
- Ecosistema: la model card promociona servicios comerciales de IteraCompute (API, IteraBot) con posibles fuentes de imprecision; no debe confundirse promocion con rendimiento medido.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/TinyNX-1.0-145M-NVFP4
- Modelo base: https://huggingface.co/TinyNX/TinyNX-1.0-145M
- Edicion MXFP4: https://huggingface.co/IteraCompute/TinyNX-1.0-145M-MXFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Plataforma API: https://iteracompute.com/models/
- IteraBot: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
