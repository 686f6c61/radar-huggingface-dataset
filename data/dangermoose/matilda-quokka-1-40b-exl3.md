# dangermoose/Matilda-Quokka-1-40B-EXL3

## Resumen

Matilda-Quokka-1-40B-EXL3 es una cuantizacion EXL3 de 5 bits por peso (bpw) del modelo multimodal Maincode/Matilda-Quokka-1-40B, creada por el usuario dangermoose con ExLlamaV3 (version 1.6.7.post1) y una calibracion de 120 x 2048. El resultado es un checkpoint de unos 28 GiB (la rama `main` a 5,0 bpw) que conserva intactos el tower de vision nativo en BF16 y el adaptador `relay` en FP32, lo que permite servir un modelo de 40B con entrada imagen-texto y salida de texto en GPUs de gama profesional con un coste de memoria muy contenido.

El problema que resuelve es el de servir el modelo base en infraestructura de produccion sin renunciar a la fidelidad respecto al BF16 original: segun las mediciones del autor frente al BF16 de Hugging Face, la rama 5,0 bpw presenta una divergencia KL (solo texto del asistente) de 0,00691 nats con un 97,14 % de coincidencia en top-1, mientras que la rama 4,5 bpw sube a 0,01105 nats y un 96,48 %. Ademas, el repo incluye recetas de despliegue sobre NVIDIA HyperFlare con decodificacion especulativa (companero DFlash 2) y cifras de rendimiento en Blackwell PRO 6000.

Es relevante ahora porque el autor publica metricas de fidelidad de cuantizacion medibles, un stack de serving reproducible y resultados de throughput con vision siempre activada (hasta 431,5 tok/s en codigo con TP4), lo que facilita evaluar si la cuantizacion es apta para cargas de produccion. El modelo se publica bajo licencia Apache 2.0 y el repo suma 55,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con vision tower y adaptador denominado `relay`; cuantizacion EXL3 con codebook `mul1`) |
| Parametros totales | 14.482.236.912 segun metadatos del Hub; el nombre y la model card indican un modelo base de 40B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita evaluacion con ventana de 200k + 8k en los benchmarks de serving) |
| Tipos de cuantizacion | EXL3: rama `main` a 5,0 bpw (28 GiB) y rama `4.5bpw` a 4,5 bpw (25 GiB); `head_bits=16`; vision tower en BF16 y adaptador `relay` en FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3; tags `custom_code`, `exl3`, `exllamav3`) |

## Arquitectura y entrenamiento

El repo es una cuantizacion de pesos, no un modelo entrenado desde cero. La arquitectura subyacente es la del modelo base Maincode/Matilda-Quokka-1-40B (commit `485aa9ed`), del que no se dispone en la informacion proporcionada de detalles sobre tipo de transformer, numero de capas, atencion o composicion del dataset de entrenamiento: esos datos figuran en la model card del modelo original, no en esta. Lo que si documenta esta model card es la estructura del proceso de cuantizacion: se aplico ExLlamaV3 1.6.7.post1 con un dataset de calibracion de 120 x 2048, codebook `mul1`, `head_bits=16`, y se dejaron sin cuantizar el tower de vision (`model.visual.*`, BF16 nativo) y el adaptador `model.relay` (FP32) para preservar la calidad multimodal.

El autor reporta fidelidad medida frente al BF16 genuino de Hugging Face (vocabulario de 248.077 tokens, modo `chat/xhigh`, suelo de ruido BF16 de 0,00092 nats): la rama `main` de 5,0 bpw obtiene una KL de 0,00691 nats (0,00901 en continuacion y 0,00481 en prompt), un 97,14 % de coincidencia top-1 y solo 2 de 1.536 tokens con divergencia superior a 0,10 nats; la rama 4,5 bpw obtiene 0,01105 nats de KL, 96,48 % de coincidencia top-1 y 17 de 1.536 tokens por encima de 0,10 nats. La puerta de vision pasa 4/4 en ambos casos (0,00662 nats y 100 % top-1 en la rama `main`).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes: entrada image-text-to-text con tower de vision BF16 intacto y adaptador `relay` en FP32.
- Razonamiento y modo de chat configurable (`chat/xhigh` se usa como referencia en las mediciones de fidelidad).
- Generacion de codigo: el autor reporta throughput especifico para carga de codigo en sus benchmarks de serving.
- Generacion de prosa: el autor reporta throughput especifico para carga de prosa.
- Registro completo del vocabulario de 248.077 tokens en la evaluacion de fidelidad.
- Servido con decodificacion especulativa mediante el drafter companero full-parameter DFlash 2 (`block_size=8`).
- Cache de prefijos en RAM de host (Selene) y en NVMe como L3 persistente.
- Compresion KV sin perdidas en CPU en configuracion TP4.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni uso como agente autonomo.

## Casos de uso

- Descripcion y analisis de imagenes en entornos de documentacion tecnica: el tower de vision se mantiene en BF16 y el adaptador `relay` en FP32, por lo que las capacidades visuales no degradan por la cuantizacion de 5 bpw; adecuado para clasificar capturas, diagramas o capturas de pantalla y generar texto asociado.
- Asistencia conversacional multimodal con historial largo: el stack del autor demuestra servicio con ventana de 200k + 8k tokens y cache de prefijos en RAM y NVMe, lo que permite mantener conversaciones extensas con contexto persistente entre peticiones.
- Generacion de codigo en produccion: las cifras del autor (177,3 tok/s en TP1, 280,3 tok/s en TP2 y 431,5 tok/s en TP4 para carga de codigo con DFlash 2) lo hacen apto para completado de codigo interactivo en equipos con GPU Blackwell PRO 6000.
- Redaccion y asistencia de prosa a gran volumen: el modo especulativo rinde entre 88,4 y 198,2 tok/s en TP1-TP4 con `C=1`, y 316,3 tok/s con concurrencia 4 a 200k + 8k, adecuado para generacion de contenido por lotes.
- Despliegue en servidores con presupuesto de memoria ajustado: la rama `main` ocupa 28 GiB y la rama 4,5 bpw 25 GiB, lo que permite alojar un modelo de 40B en una sola GPU con 28-32 GiB de VRAM libre tras reservar el espacio de KV cache.
- Retencion de conocimiento tras cuantizar: con 0,00691 nats de KL y 97,14 % de top-1 frente al BF16, es razonable usarlo como sustituto del modelo base en tareas de chat `xhigh` cuando no se dispone de VRAM para BF16 completo.
- Inferencia multimodal con vision siempre activada en produccion: la receta `flare run` con `--lossless-kv-compression cpu` en TP4, hasta 64 GB de cache de prefijos en RAM y 192 GB en NVMe, permite servir cargas mixtas imagen-texto manteniendo la vision activa.

## Benchmarks y rendimiento

La unica metrico publicada en la model card es la fidelidad de cuantizacion frente al BF16 de Hugging Face, medida como divergencia KL en texto del asistente y coincidencia top-1:

| Rama | Precision | Tamano | KL (texto del asistente) | Coincidencia top-1 | Tokens con divergencia > 0,10 nats | Puerta de vision |
|---|---|---:|---:|---:|---:|---|
| `main` (recomendada) | 5,0 bpw | 28 GiB | 0,00691 nats (0,00901 C / 0,00481 P) | 97,14 % | 2 de 1.536 (top-1: 2 de 2) | 4/4 apto (0,00662 nats, 100 % top-1) |
| `4.5bpw` | 4,5 bpw | 25 GiB | 0,01105 nats (0,01371 C / 0,00840 P) | 96,48 % | 17 de 1.536 (top-1: 13 de 17) | 4/4 apto |

Nota metodologica: el autor indica un suelo de ruido BF16 de 0,00092 nats sobre un vocabulario de 248.077 tokens en modo `chat/xhigh`.

Rendimiento de serving con el drafter companero DFlash 2 (`block_size=8`, vision siempre activada, GPU NVIDIA Blackwell PRO 6000, `C=1` salvo indicacion):

| Configuracion | Carga | Throughput | Aceleracion |
|---|---|---:|---:|
| 1x TP1 | Codigo | 177,3 tok/s | 3,95x |
| 1x TP1 | Prosa | 88,4 tok/s | 1,99x |
| 2x TP2 | Codigo | 280,3 tok/s | 4,06x |
| 2x TP2 | Prosa | 135,1 tok/s | 1,96x |
| 4x TP4 | Codigo | 431,5 tok/s | 4,13x |
| 4x TP4 | Prosa | 198,2 tok/s | 1,90x |

Contexto de memoria KV reportado: 1,18M tokens vivos en GPU en TP1, 3,05M en TP2 y 6,71M en TP4. En TP4 con contexto de 200k + 8k el autor reporta 278,8 tok/s (codigo) y 159,1 tok/s (prosa) con `C=1`, y 316,3 tok/s (prosa, 1,66x sobre base) con `C=4`.

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM minima para los pesos: 25 GiB en la rama 4,5 bpw y 28 GiB en la rama `main` de 5,0 bpw (modelo mas vision en BF16 y adaptador en FP32, mas espacio para KV cache).
- GPU recomendadas segun los datos del autor: NVIDIA Blackwell PRO 6000, en configuraciones 1x TP1, 2x TP2, 4x TP4 y 4x TP1 DP.
- No se proporciona medicion en GPUs de consumo (RTX 4090, 3090, etc.); con 25-28 GiB solo de pesos, no cabe en GPUs de 24 GB o menos.
- Opciones de despliegue documentadas: ExLlamaV3 y el stack NVIDIA HyperFlare (`ignition export` y `flare run`), que integra kernels HyperFlare/FlashInfer, cache de prefijos en RAM de host (Selene) y en NVMe, compresion KV sin perdidas en CPU y decodificacion especulativa con DFlash 2.
- Latencia y throughput estimados segun el autor: 177,3 tok/s (codigo) y 88,4 tok/s (prosa) en una GPU; 431,5 tok/s (codigo) y 198,2 tok/s (prosa) en cuatro GPUs con `C=1`; 316,3 tok/s en prosa con `C=4` a 200k + 8k.
- Nota de configuracion del autor: `--lossless-kv-compression cpu` es compatible en TP4 (1 cabeza KV por rango) y debe desactivarse en TP1 (4 cabezas KV por rango).
- La model card no documenta soporte en llama.cpp, Ollama ni vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-EXL3 (5,0 bpw) | 14.482.236.912 segun metadatos; base de 40B | no disponible (evaluado a 200k + 8k) | KL 0,00691 nats, 97,14 % top-1 frente a BF16; 431,5 tok/s en TP4 | Apache 2.0 | safetensors EXL3, ExLlamaV3 / HyperFlare |
| Matilda-Quokka-1-40B-EXL3 (4,5 bpw) | mismos | mismo | KL 0,01105 nats, 96,48 % top-1; 25 GiB | Apache 2.0 | safetensors EXL3 |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B nominal | no disponible | referencia de fidelidad; sin cuantizar | no disponible en la informacion | BF16 Hugging Face |
| Otros modelos comparables de 40B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan en la informacion datos de terceros modelos de la misma categoria (40B multimodal cuantizado) que permitan una comparativa externa; la comparativa anterior se limita a las variantes publicadas por el mismo autor del base model.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: 2 de 1.536 tokens superan 0,10 nats en la rama 5,0 bpw y 17 de 1.536 en la 4,5 bpw; para tareas de alta precision numerica conviene validar sobre datos propios.
- El modelo base tiene 40B nominales segun el nombre, pero los metadatos del Hub reportan 14.482.236.912 parametros de pesos completos; esa discrepancia no se explica en la informacion disponible, por lo que hay que tratarla con cautela al dimensionar.
- No se documentan los idiomas soportados; el despliegue multilingue debe evaluarse empiriticamente.
- No se documenta la longitud de contexto maxima oficial; las cifras de 200k + 8k provienen de pruebas de serving con cache de prefijos, no de una ficha de especificaciones.
- Requiere `custom_code` y ExLlamaV3/HyperFlare; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad del despliegue.
- Los benchmarks de throughput se han medido exclusivamente en NVIDIA Blackwell PRO 6000 con el drafter DFlash 2 y configuraciones TP1/TP2/TP4; no hay datos para hardware NVIDIA anterior.
- Los pesos exigen 25-28 GiB como minimo, de modo que no son aptos para GPUs de consumo de 24 GB o inferiores.
- La decodificacion especulativa depende de un drafter companero separado (`Matilda-Quokka-1-40B-DFlash2`, 1,924B) que hay que descargar y servir aparte; sin el, el rendimiento cae al modo no especulativo.
- La licencia del modelo base Maincode/Matilda-Quokka-1-40B no se detalla en esta model card; antes de un uso comercial conviene verificar la del base model ademas de la Apache 2.0 indicada aqui.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay evaluaciones de seguridad, sesgo ni toxicidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-EXL3
- Rama 4,5 bpw: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-EXL3/tree/4.5bpw
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Drafter especulativo DFlash 2: https://huggingface.co/dangermoose/Matilda-Quokka-1-40B-DFlash2
- Informe de serving en NVIDIA Blackwell PRO 6000: https://turquoisebay.ai/share/quokka-exl3-sm120/
- Recetas HyperFlare: https://github.com/hughmadden/hyperflare-recipes/tree/quokka-exl3
- FlashInfer (rama quokka-exl3): https://github.com/hughmadden/flashinfer/tree/quokka-exl3
- HyperFlare Inference (rama quokka-exl3): https://github.com/hughmadden/hyperflare-inference/tree/quokka-exl3
