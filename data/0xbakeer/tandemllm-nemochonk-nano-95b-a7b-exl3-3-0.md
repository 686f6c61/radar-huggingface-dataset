# 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0

## Resumen

TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0 es un paquete de cuantizacion uniforme a 3.0 bits por peso en formato EXL3 (trellis calibrado con Hessiana) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario 0xBakeer. Esta disenado para ejecutarse con TandemEngine (v0.23.0 o superior) sobre NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) y es el pack mas rapido y compacto de una coleccion de tres variantes EXL3.

El modelo base es un MoE de 95B de parametros totales con 7B activos (95B-A7B), con arquitectura que incluye una torre de vision Pixtral de 30 capas y prediccion multi-token (MTP) secuencial. El paquete es autocontenido: incluye el tronco no-experto, embeddings, normas, routers, capa MTP, torre de vision, cabeza de salida a 5 bits EXL3 y una cabeza draft NVFP4 de 48k para decodificacion especulativa, sin dependencia de descargar el modelo base completo.

Su relevancia radica en que permite servir un modelo multimodal de ~95B con 64k de contexto en una unica maquina de escritorio con memoria unificada, alcanzando 214.1 tok/s agregados con 8 streams concurrentes y 81.4 tok/s en modo greedy individual, con un uso de GPU de 41.1 GB en carga y 46.3 GB de pico a 64k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con torre de vision Pixtral de 30 capas y capa MTP; cuantizacion EXL3 trellis |
| Parametros totales | 95B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 7B (A7B, segun nombre del modelo base) |
| Longitud de contexto | 64k validado con needles 4/4; configuracion de servidor hasta 1.048.576 tokens (`--max-len 1048576`) |
| Tipos de cuantizacion | EXL3 3.0 bits (28 capas MoE enrutadas), EXL3 H2 4 y 6 bits (tronco, 313 proyecciones), EXL3 5 bits (cabeza de salida), NVFP4 (cabeza draft 48k) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`, `exl3_h2_full.safetensors`, `lm_head_5b.safetensors`, `draft_head_48k.safetensors`, y 28 shards en `experts_exl3/shards_30/`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 95B de parametros totales y 7B activos, orientado a tareas de imagen-texto a texto (pipeline `image-text-to-text`). La torre de vision es Pixtral de 30 capas, incluida en el repositorio junto con el tronco no-experto, embeddings, normas, routers y la capa MTP. La cuantizacion se aplica de forma diferenciada: las 28 capas MoE enrutadas se cuantizan a 3.0 bits por peso en formato EXL3 trellis calibrado con Hessiana, mientras que 313 proyecciones del tronco usan EXL3 H2 a 4 y 6 bits, la cabeza de salida usa EXL3 a 5 bits y la cabeza draft de 48.152 tokens usa NVFP4.

La innovacion principal es el empaquetado autocontenido con decodificacion especulativa mediante MTP secuencial: el draft head NVFP4 permite verificar 32 tokens por paso (`Verify M=32` con 42.7 ms de latencia en este tier). El autor no proporciona detalles sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base; esa informacion no esta disponible en la model card. El repositorio incluye `quality/sha256.txt` con digests SHA-256 de todos los pesos y ficheros JSON para verificar integridad.

## Capacidades

- Generacion de texto en modo thinking (activado en los benchmarks del autor).
- Razonamiento multi-paso y modo de pensamiento extendido.
- Generacion de codigo (evaluado en los benchmarks con tarea de codigo).
- Capacidades multimodales de imagen a texto mediante la torre Pixtral de 30 capas.
- Decodificacion especulativa con MTP secuencial y cabeza draft NVFP4 de 48k.
- Ventana de contexto larga con recall validado de 4/4 needles a 64k tokens.
- Servido concurrente con hasta 8 streams paralelos (`--parallel 8`).
- Soporte de tool calling y agentes: no disponible de forma explicita en la model card.

## Casos de uso

- Servicio multimodal en escritorio con GPU unica: ejecutar el modelo con `--vision on` y `--max-len 131072` sobre una DGX Spark GB10 para tareas de descripcion de imagenes, OCR y respuesta a preguntas visuales, aprovechando que el pack completo cabe en 41.1 GB de memoria GPU.
- Atencion al cliente multi-turno con contexto largo: el modelo mantiene 64k tokens de contexto con recall 4/4 needles, adecuado para conversaciones largas con historial extenso y documentos adjuntos.
- Generacion de codigo asistida con thinking mode: usar el modo de razonamiento activado para tareas de programacion, con 78.8 tok/s en tarea de codigo en modo greedy, integrable en pipelines de desarrollo.
- Procesamiento por lotes de alto rendimiento: con 8 streams concurrentes se alcanzan 214.1 tok/s agregados, adecuado para clasificacion, resumen o extraccion sobre grandes volumenes de texto e imagenes.
- Analisis de documentos extensos: la configuracion de servidor admite `--max-len 1048576` con `--kv-pool on` y `--default-max-tokens 32768`, util para resumen y extraccion sobre documentos muy largos.
- Inferencia en entornos con memoria unificada limitada: al cargar en 41.1 GB y dejar mas de 75 GB libres en una maquina de 128 GB, permite co-alojar otros servicios o modelos en el mismo nodo.
- Evaluacion comparativa de cuantizaciones: el pack forma parte de una coleccion de tres tiers (calidad, equilibrado, maxima velocidad) que permite medir el compromiso calidad/velocidad con KL medio de 0.0489 frente a 0.0182 del tier de calidad.

## Benchmarks y rendimiento

Medidos en una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada, 121.6 GiB utilizables) con TandemEngine v0.23.0, HTTP en puerto 8000, `--max-len 131072 --parallel 8 --drafter mtp --vision on`, thinking activado, `T=1.0`, `top_p=1.0`, `min_p=0.005`, prosa de 256 tokens salvo indicacion.

| Metrica | Valor (tier 3.0) |
|---|---|
| Carga en GPU / pico a 64k | 41.1 GB / 46.3 GB |
| Plain M=1 | 51.4 tok/s |
| Verify M=32 | 42.7 ms |
| x1 Prosa / Greedy / Codigo | 74.9 / 81.4 / 78.8 tok/s |
| x2 | 109.9 tok/s |
| x3 | 137.5 tok/s |
| x4 Prosa / Greedy | 159.3 / 163.2 tok/s |
| x8 Wall / Steady | 214.1 tok/s |
| Prefill 8k / 32k / 64k | 2.982 / 3.028 / 2.971 tok/s |
| KL medio (prosa / codigo / think / multi) | 0.0489 (0.0469 / 0.0628 / 0.0492 / 0.0367) |
| Needles a 64k | 4/4 |
| `self_check` bit-exact | 35/35 |

Comparativa con los otros tiers de la coleccion del mismo autor:

| Tier | Carga / pico 64k | x1 Greedy | x8 Wall | KL medio | Needles 64k |
|---|---|---|---|---|---|
| Calidad (`exl3-h2-mxfp4`) | ~54.0 GB | 70.5 tok/s | 180.6 tok/s | 0.0182 | 4/4 |
| Equilibrado (`exl3-hybrid-3.14`) | 42.7 / 47.9 GB | 77.0 tok/s | 208.4 tok/s | 0.0437 | 4/4 |
| Maxima velocidad (`exl3-3.0`, este) | 41.1 / 46.3 GB | 81.4 tok/s | 214.1 tok/s | 0.0489 | 4/4 |

## Requisitos de hardware

- VRAM estimada: 41.1 GB de carga en GPU y 46.3 GB de pico a 64k de contexto, segun mediciones del autor en DGX Spark GB10 con memoria unificada.
- GPU recomendada: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), unica plataforma validada en la model card. No hay datos de otras GPU.
- Cabe en GPU consumer: no disponible; el autor no reporta pruebas en RTX 4090 u otras consumer. El tamano del repo es de 44.3 GB, por lo que requiere al menos ~45 GB de memoria disponible.
- Opciones de despliegue: TandemEngine v0.23.0 o superior (libreria `tandemengine`, script `ops/use-profile.sh nemochonk-exl3-3.0` o `python -m server.app --model ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 81.4 tok/s greedy individual, 74.9 tok/s en prosa muestreada, 214.1 tok/s agregados con 8 streams, prefill de 2.971 a 3.028 tok/s hasta 64k, verificacion M=32 en 42.7 ms.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada. La unica comparativa disponible es interna a la coleccion del mismo autor:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0 (este) | 95B totales / 7B activos | 64k validado; hasta 1M configurable | 81.4 tok/s greedy, 214.1 tok/s x8, KL 0.0489 | Apache-2.0 | Hugging Face, 0 descargas |
| TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14 | 95B / 7B | 64k validado | 77.0 tok/s greedy, 208.4 tok/s x8, KL 0.0437 | Apache-2.0 | Hugging Face |
| TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4 | 95B / 7B | 64k validado | 70.5 tok/s greedy, 180.6 tok/s x8, KL 0.0182 | Apache-2.0 | Hugging Face, overlay de 3.27 GB sobre el base |

## Limitaciones y advertencias

- El recuento de parametros (95B totales, 7B activos) procede del nombre del modelo base y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo solo se ha validado en TandemEngine v0.23.0+ sobre DGX Spark GB10; no hay soporte documentado para otros motores de inferencia ni para GPU consumer.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no existe validacion independiente de la comunidad.
- Los idiomas soportados no estan disponibles en la model card.
- La cuantizacion a 3.0 bits introduce degradacion medible: el KL medio es 0.0489 frente a 0.0182 del tier de calidad, con mayor degradacion en codigo (0.0628).
- No se documentan sesgos conocidos ni tasas de alucinacion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un preview y conviene verificar sus terminos por separado.
- El contexto maximo configurable (1.048.576 tokens) no esta validado con needles mas alla de 64k; el recall documentado es 4/4 a 64k.
- La dependencia de EXL3 trellis y NVFP4 implica que el pack no es portable a motores que no implementen estos formatos.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion EXL3 para TandemLLM: https://huggingface.co/collections/0xBakeer/nemochonk-nano-95b-a7b-exl3-for-tandemllm-6b255072b7c63ab4a5b0a106
- Tier equilibrado: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14
- Tier de calidad (overlay MXFP4): https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4
- Repositorio TandemEngine: https://github.com/TandemLLM/TandemEngine
