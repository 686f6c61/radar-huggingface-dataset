# hletrd/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-4B realizada por hletrd (Xylolabs) especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de 5.295 millones de parametros con capacidades de entrada imagen-texto y salida de texto, orientado a agentes multimodales nativos.

La contribucion de esta version no es el modelo en si, sino el proceso de cuantizacion en formato block-floating-point (BFP4 y BFP8) compatible con el runtime tt-metal/ttnn de Tenstorrent. Se ofrecen dos carpetas: `bfp4/` (3.281 GB empaquetado, KL medio de 0.04447 frente a BF16) y `bfp8/` (5.065 GB, KL medio de 0.00084), ambas con atencion, DeltaNet y MLP en el formato BFP correspondiente y el resto de capas en bf16/float32.

Es relevante para quienes despliegan inferencia en hardware Tenstorrent, ya que permite ejecutar un modelo de 4B con vision sobre NPUs de bajo consumo sin depender de GPU NVIDIA, manteniendo una divergencia de distribucion controlada (limite de KL 1.5x el de la referencia Q4_K_M de llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y atencion (multimodal, entrada imagen-texto) |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), BF16, Q4_K_M (referencia llama.cpp) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quant4.json` / `model.safetensors.index.json` para el mapeo de formatos) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer con capas de atencion hibridas con DeltaNet (mecanismo de atencion lineal recurrente) combinadas con atencion estandar, y capacidad de procesamiento de imagen y texto. Esta version cuantizada aplica block-floating-point de 4 y 8 bits a las capas de atencion, DeltaNet y MLP, dejando el resto en bf16/float32. El proceso de cuantizacion se realizo con la herramienta `tensix-bfp-gptq` de Xylolabs, basada en GPTQ adaptado al formato BFP de Tensix.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada. La evaluacion de calidad de la cuantizacion cubre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un limite de KL medio de 1.5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de plantilla de chat para conversaciones multi-turno.
- Capacidades de agente multimodal nativo (segun el titulo del paper del modelo base, "Towards Native Multimodal Agents").
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Compatibilidad con el stack tt-forge y transformers para carga en CPU/GPU.
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano; no se detalla la lista completa de idiomas.
- No se documentan explicitamente tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar inferencia de un modelo multimodal 4B sobre NPUs Wormhole o Blackhole en entornos con restricciones de consumo energetico, usando la carpeta `bfp4/` para minimizar huella de memoria (3.281 GB).
- Prototipado de agentes multimodales en edge: usar la capacidad image-text-to-text para tareas de comprension de documentos o imagenes en dispositivos con NPU Tensix, aprovechando la plantilla de chat.
- Evaluacion de calidad de cuantizacion: comparar `bfp4/` frente a `bfp8/` y Q4_K_M usando los valores de KL publicados para decidir el formato segun tolerancia a divergencia.
- Investigacion en cuantizacion BFP: usar el repo y las herramientas `pack_tensix.py` y `verify_grid.py` como referencia para reproducir el pipeline de cuantizacion GPTQ a BFP.
- Integracion en pipelines tt-forge: desplegar el modelo como parte de una aplicacion Tenstorrent que requiera inferencia local de vision-lenguaje sin GPU.
- Desarrollo y test de demos tt-metal: ejecutar el demo `text_demo.py` sobre tt-metal v0.81.1 para validar el modelo en Blackhole con contexto de 128 tokens.
- Servicio de chat ligero en ingles o coreano: usar el modelo con la plantilla de chat para asistencia conversacional, dado que la evaluacion KL cubre esos idiomas.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 3.281 | 5.065 | 8.41 | 2.783 |
| KL medio a BF16 | 0.04447 | 0.00084 | 0 | 0.03981 |

La evaluacion KL cubre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test, Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: `bfp4/` ocupa 3.281 GB empaquetado; `bfp8/` 5.065 GB; BF16 8.41 GB; Q4_K_M 2.783 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal v0.81.1.
- GPU: no se especifican GPU recomendadas; la carga via transformers con `device_map="auto"` permite ejecucion en GPU o CPU con suficiente memoria.
- Cabe en GPU consumer: si, dado el tamano de 3-8 GB, aunque el objetivo principal es NPU Tensix.
- Opciones de despliegue: tt-metal/ttnn (nativo), transformers (carga BF16), llama.cpp (referencia Q4_K_M), tt-forge.
- Latencia y throughput: no disponibles. El demo de validacion usa contexto de 128 tokens (`traced_128`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tensix-BFP4 (este) | 5.295M | no disponible | BFP4/BFP8 safetensors | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-4B (base) | 5.295M | no disponible | BF16 safetensors | Apache 2.0 | GPU/CPU |
| Qwen3.5-4B Q4_K_M (llama.cpp) | 5.295M | no disponible | GGUF Q4_K_M | Apache 2.0 | CPU/GPU |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la unica metrica publicada es la divergencia KL frente a BF16.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de distribucion medible (KL medio 0.04447), superior a la de Q4_K_M (0.03981); puede degradar calidad en tareas sensibles.
- El modelo esta optimizado para NPU Tensix; su uso en GPU/CPU via transformers es posible pero no es el objetivo del autor.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La evaluacion de calidad solo cubre ingles y coreano; el rendimiento en castellano no esta verificado.
- No se especifica la longitud de contexto soportada.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados.
- Requiere tt-metal v0.81.1 y seguir su `INSTALLING.md` para el despliegue en Tensix.
- El repo tiene 176 descargas y 0 likes; es un artefacto reciente (creado en noviembre de 2026) con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repo de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.5
