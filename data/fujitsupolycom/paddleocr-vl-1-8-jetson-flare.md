# FujitsuPolycom/PaddleOCR-VL-1.8-Jetson-Flare

## Resumen

PaddleOCR-VL-1.8-Jetson-Flare es una distribucion cuantizada y empaquetada del modelo vision-language PaddleOCR-VL-1.8 de PaddlePaddle, preparada por FujitsuPolycom para ejecutarse en GPU integradas NVIDIA Jetson Orin (arquitectura SM87 / ga10b) mediante el runtime Hyperflare (`flare`). El modelo base es un pipeline image-text-to-text especializado en OCR y parsing de documentos, con 905,6 millones de parametros activos, y esta version lo reduce a pesos Q4_0 de 490,1 MiB residentes en memoria.

La relevancia de este paquete es su huella de memoria: 706 MiB de VRAM fija con una cache KV paginada en FP8 de 9,0 KiB por token, lo que permite ejecutarlo en solitario con contexto completo de 32.768 tokens o como sidecar OCR conviviendo con un segundo LLM en un Jetson Orin Nano de 8 GB. Segun la model card, alcanza 215 tok/s de decodificacion y una precision OCR del 98,3-98,8% en las pruebas publicadas por el autor.

El modelo cubre tareas de OCR general, reconocimiento de tablas, formulas, graficos, spotting y sellos, exponiendo una API compatible con OpenAI a traves del servidor `flare`. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal: torre de vision NaViT de 27 capas, proyector espacial mlp_AR y decoder ERNIE-4.5-0.3B de 18 capas |
| Parametros totales | no disponible (905,6M parametros activos indicados en la model card) |
| Parametros activos | 905,6M |
| Longitud de contexto | 32.768 tokens KV en modo solo (8.832 tokens KV en modo sidecar co-residente) |
| Tipos de cuantizacion | Q4_0 para pesos (490,1 MiB residentes); cache KV en FP8 paginada (9,0 KiB/tok) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario de Hyperflare (`flare`), no safetensors ni GGUF; exportado desde el checkpoint `7ce6ff8e4aac` de PaddleOCR-VL-1.8 |

## Arquitectura y entrenamiento

El modelo combina una torre de vision NaViT de 27 capas con un proyector espacial `mlp_AR` y un decoder ERNIE-4.5-0.3B de 18 capas. En esta distribucion se han podado la cabeza de vision (`head`) y el `packing_position_embedding`, y se ha integrado un preprocesado de imagen nativo Helios con `PATCH_MERGE` y `BRACKETED` que acepta entradas entre 112.896 y 1.003.520 pixeles en las resoluciones `vision512`, `1024`, `2048` y `5120`.

La parte de inferencia en GPU SM87 se apoya en nueve kernels CUDA sin spill (`STACK:0 LOCAL:0`) que calculan interpolacion bilineal de posiciones 27x27, RoPE 2D split-half NeoX para vision y MRoPE 3D contiguo `[16, 24, 24]` con decodificacion con estado (`mrope_delta`). La cache KV es paginada en FP8 con 9,0 KiB por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base PaddleOCR-VL-1.8 y no se reproducen aqui.

## Capacidades

- OCR de texto general a partir de imagenes, con prefijo de tarea `OCR:`.
- Reconocimiento de tablas con salida en formato OTSL (`Table Recognition:`).
- Reconocimiento de formulas matematicas (`Formula Recognition:`).
- Reconocimiento de graficos (`Chart Recognition:`).
- Deteccion y lectura de texto localizado (`Spotting:`).
- Reconocimiento de sellos (`Seal Recognition:`).
- Procesamiento multimodal imagen-texto mediante pipeline `image-text-to-text`.
- Servidor compatible con la API `/v1/chat/completions` de OpenAI, con imagenes en base64.
- Modo de convivencia con un segundo LLM en la misma GPU (sidecar OCR).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso en la informacion disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Digitalizacion de documentos en el borde (edge): ejecutar OCR sobre facturas, albaranes o formularios directamente en un Jetson Orin Nano sin enviar imagenes a la nube, usando el prefijo `OCR:` y el endpoint local en el puerto 8000.
- Extraccion de tablas de informes financieros o tecnicos: con `Table Recognition:` el modelo devuelve la tabla en formato OTSL, adecuado para pipelines que necesiten reconstruir la estructura de filas y columnas.
- Lectura de formulas en articulos cientificos o libros tecnicos: el prefijo `Formula Recognition:` convierte expresiones manuscritas o impresas en notacion estructurada.
- Digitalizacion de graficos en informes: `Chart Recognition:` permite extraer la informacion de ejes, series y etiquetas de graficos incluidos en PDF o capturas.
- Sidecar OCR junto a un LLM generalista: con `--memory-limit 1500M` el modelo ocupa unos 1,34 GiB y deja unos 6,0 GiB libres para un segundo modelo, de modo que un asistente puede delegar la lectura de imagenes al sidecar y razonar sobre el texto extraido.
- Procesamiento por lotes de documentos escaneados en un dispositivo autonomo: el modo solo con 32.768 tokens de contexto y 215 tok/s permite encadenar paginas completas en una sola peticion sin fragmentar el documento.
- Verificacion de sellos y firmas en tramites administrativos: el prefijo `Seal Recognition:` esta orientado a detectar y describir sellos en documentos oficiales.
- Lectura de texto en imagenes de camara con perspectiva o baja calidad: la model card reporta 98,3-98,8% de precision en imagenes de camaras de rack inclinadas y bitmaps 5x7.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son los siguientes, medidos en un Jetson Orin Nano Super de 8 GB (SM87, 8 SMs, NVMe local, `jetson-orin-slim`, `flare` `651d2b764989`, arranque en frio de 2,3 s, `VmSwap = 0 kB`):

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (modo solo) | 214,7-215,2 tok/s |
| Throughput en modo solo | 0,46-0,63 paginas/s |
| TTFT en modo sidecar | 967-1.191 ms (653-888 tokens; 412 ms en 4 cuadrantes) |
| Precision OCR 4 cuadrantes | 4/4 (100%) |
| Precision OTSL en tablas | 8/8 (100%) |
| Precision de caracteres clave | 98,3-98,8% en bitmaps 5x7 y camaras de rack inclinadas |
| VRAM fija | 706 MiB (0 B de offload a disco) |
| Arranque en frio | 2,3 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 706 MiB fijos en modo solo con Q4_0 y cache KV FP8; unos 1,34 GiB cargados en modo sidecar con limite de memoria de 1500M.
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b), preferiblemente en modo Super de 25 W con `jetson-orin-slim` (7.940 MiB de `MemTotal`); tambien funciona en AGX Orin de 32 GB o 64 GB con JetPack estandar.
- No esta pensado para GPU de escritorio x86 (A100, H100, RTX 4090): los kernels estan compilados para SM87 y el runtime es `flare` para arm64.
- Almacenamiento: NVMe local con unos 512 MiB de descarga y 0 B de offload a disco en tiempo de ejecucion.
- Despliegue: CLI `flare` v0.5.1 o superior (`651d2b764989` o posterior), con `--memory-limit -200M` en modo solo o `--memory-limit 1500M` en modo sidecar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,3 s de arranque, 215 tok/s de decodificacion y 0,46-0,63 paginas/s en modo solo; TTFT de 967-1.191 ms en modo sidecar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-Jetson-Flare | 905,6M activos (Q4_0) | 32.768 tokens KV en modo solo | OCR y parsing de documentos en Jetson | Apache 2.0 | Hugging Face, runtime `flare` |
| PaddleOCR-VL-1.8 (base) | no disponible en la informacion | no disponible | OCR y parsing de documentos | Apache 2.0 | Hugging Face |
| Bonsai-2-9B | no disponible | 87.424 tokens KV (segun la model card) | LLM generalista co-residente | no disponible | Usado en la prueba de co-residencia del autor |

No se dispone de datos de benchmarks comparativos frente a otros modelos de OCR en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en tareas OCR y parsing de documentos; no es un LLM generalista y su decoder es de 18 capas (ERNIE-4.5-0.3B), por lo que el razonamiento abierto queda fuera de su ambito.
- Los kernels CUDA estan compilados para SM87 (Jetson Orin); no funcionan en GPU x86 ni en otras arquitecturas sin recompilacion.
- El runtime `flare` es necesario para cargar el paquete; no se ofrece GGUF ni safetensors, lo que limita la portabilidad a otras herramientas.
- Hasta que la autodeteccion de GPU Tegra NVML llegue a `flare`, es necesario pasar `@ga10b` explicitamente.
- La model card no documenta sesgos conocidos, idiomas soportados ni tasas de alucinacion; al ser un modelo de OCR, los errores se manifiestan como transcripciones incorrectas de caracteres, especialmente en imagenes de baja resolucion o con ruido.
- El modo sidecar reduce el contexto KV a 8.832 tokens, insuficiente para documentos muy largos en una sola peticion.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar los terminos del runtime `flare` y del empaquetado de FujitsuPolycom antes de distribuirlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FujitsuPolycom/PaddleOCR-VL-1.8-Jetson-Flare
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Perfil de Local Inference Lab: https://huggingface.co/local-inference-lab
- Repositorio `jetson-orin-slim`: https://github.com/local-inference-lab/jetson-orin-slim
- Perfil de FujitsuPolycom: https://github.com/FujitsuPolycom
