# brandonmusic/DeepSeek-V4.1-Flash-1214-CSF-Flare

## Resumen

DeepSeek-V4.1-Flash-1214-CSF-Flare es un paquete de despliegue firmado para el runtime de inferencia Flare, preparado por el usuario `brandonmusic` a partir del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (licencia MIT). No se trata de un modelo nuevo ni de una cuantizacion adicional: es un empaquetado optimizado para servir el modelo original en configuraciones tensor-parallel de 4 GPU (`TP=4`) sobre NVIDIA SM120 (Blackwell, `gb202`, RTX PRO 6000 con 96 GB de VRAM cada una).

El modelo base es un transformer de tipo Mixture-of-Experts con 40 capas, anchura oculta de 5.120, 64 cabezas de atencion, 384 expertos enrutados mas un experto compartido, enrutamiento top-6 y un vocabulario de 129.280 entradas. Soporta entradas de texto e imagen y una ventana de contexto de 1.048.576 tokens. Los pesos de los expertos conservan su formato nativo MXFP4 con escalas de bloque en Compressed Scale Format (CSF) sin perdida, y el paquete incluye tablas Engram en RAM del host (188,8 GiB) y capas de borrador especulativo MTP.

Su relevancia radica en que ofrece un formato de despliegue de alto rendimiento (runtime nativo en Rust, kernels SM120 precompilados, grafos CUDA capturados) para un modelo de gran escala que no puede cargarse con Transformers, vLLM, SGLang ni llama.cpp en este formato. Es un artefacto muy especializado, orientado a infraestructura concreta de 4 GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion y capas MTP de borrador especulativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (384 expertos enrutados + 1 compartido, top-6 routing) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados con escalas CSF; FP8 en otros pesos; sin cuantizacion adicional |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare propietario (no compatible con safetensors, GGUF, vLLM, SGLang ni llama.cpp) |
| Capas | 40 |
| Anchura oculta | 5.120 |
| Cabezas de atencion | 64 |
| Vocabulario | 129.280 entradas |
| Tamano del repo | 518,5 GB (483 GiB en la revision `gb202`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer con bloques de Mixture-of-Experts: 40 capas, 64 cabezas de atencion, anchura oculta de 5.120, 384 expertos enrutados mas un experto compartido y enrutamiento top-6. Incorpora capas de borrador especulativo MTP (Multi-Token Prediction) que permiten decodificacion especulativa con verificacion adaptativa. Los pesos de los expertos enrutados se mantienen en MXFP4 nativo con escalas de bloque en Compressed Scale Format (CSF), lo que reduce el espacio de almacenamiento sin modificar los pesos respecto al checkpoint original. Ademas, el modelo emplea tablas Engram almacenadas en RAM del host (188,8 GiB), lo que implica un requisito de memoria de sistema considerable.

El paquete Flare anade sobre el checkpoint base: kernels SM120 precompilados, grafos de ejecucion CUDA capturados y metadatos de paquete firmados por el publicador. No se aplica cuantizacion adicional ni modificacion de pesos. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto e imagenes (pipeline image-text-to-text): el modelo procesa entradas multimodales de texto e imagen.
- Contexto muy largo: hasta 1.048.576 tokens por peticion, con capacidad de cache KV en GPU de 70,9 GiB (21.160.832 tokens) en la configuracion `gb202`.
- Tool calling y function calling: validado con BFCL v4 (1.698 casos en 7 categorias) y con una suite de multi-turno y tool-calling de 36/36 pruebas superadas.
- Llamadas a herramientas en paralelo: 15/15 pruebas con llamadas paralelas.
- Razonamiento multi-paso y agentes: soporta rondas de herramienta, recuperacion de errores de herramienta y herramientas personalizadas de texto libre (`apply_patch`).
- API compatible con OpenAI: endpoints `/v1/chat/completions` y `/v1/responses`.
- Decodificacion especulativa MTP con verificacion adaptativa (parametros `--mtp-draft-tokens`, `--mtp-adaptive-verification`).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1.048.576 tokens y a la cache KV en GPU de 21,16 millones de tokens, lo que permite mantener sesiones largas sin truncar.
- Agentes de codigo en produccion: el soporte de tool calling (BFCL v4 con `simple_python` al 92,00%) y de herramientas personalizadas como `apply_patch` lo hace adecuado para pipelines de edicion y revision de codigo automatizada.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o imagenes junto con texto en tareas de extraccion y resumen.
- Asistentes con razonamiento multi-paso: las pruebas de `multi_turn_base` (70,50%) y la recuperacion de errores de herramienta lo orientan a flujos agenticos con varias llamadas encadenadas.
- Servicio de inferencia de alto rendimiento: con 4 GPU Blackwell y el runtime Flare, el paquete ofrece throughput agregado de hasta 3.397,8 tok/s en decodificacion sostenida con concurrencia 64, adecuado para backends de API a gran escala.
- Procesamiento de contexto masivo (RAG de gran volumen): la ventana de 1M tokens permite ingestar corpus extensos o multiples documentos en una sola peticion, con TTFT de 2,16 s a 128k de contexto.
- Despliegue en infraestructura Blackwell dedicada: para organizaciones con 4x RTX PRO 6000 Blackwell, el paquete ofrece un formato listo para servir con grafos CUDA capturados y kernels precompilados.

## Benchmarks y rendimiento

Rendimiento medido con `llm-inference-bench v0.9.2` en 4x RTX PRO 6000 Blackwell (limites de potencia mixtos 300 W / 450 W / 300 W / 450 W), `--mtp-draft-tokens 7` con verificacion adaptativa (`budget=256`, `alpha=1.0`).

Prefill en frio (`C=1`, `--prefill-duration 15`):

| Contexto | Client tok/s | Server tok/s | TTFT (s) |
| --- | ---: | ---: | ---: |
| 8k | 46.051 | 48.236 | 0,18 |
| 32k | 59.726 | 60.800 | 0,55 |
| 64k | 61.047 | 61.746 | 1,07 |
| 128k | 60.724 | 61.198 | 2,16 |

Decodificacion sostenida (`--duration 20`, `--max-tokens 8192`):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 | C=32 | C=64 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0k (agg tok/s) | 421,4 | 683,1 | 920,5 | 1.227,4 | 1.787,2 | 2.481,5 | 3.397,8 |
| 32k (agg tok/s) | 405,6 | — | 907,6 | 1.227,0 | 1.763,1 | — | 3.342,2 |

BFCL v4 function-calling (`temperature=1.0`, 1.698 casos, 0 errores de inferencia):

| Categoria | Resultado |
| --- | ---: |
| simple_python | 92,00% |
| multiple | 90,50% |
| parallel | 89,50% |
| parallel_multiple | 82,00% |
| live_simple | 77,91% |
| multi_turn_base | 70,50% |
| irrelevance | 68,75% |

Suite de multi-turno y tool-calling: 36/36 pruebas superadas, sin errores HTTP 500 ni errores de stream. Llamadas paralelas: 15/15.

## Requisitos de hardware

- VRAM: el paquete `gb202` esta disenado para 4 GPU de 96 GB (384 GB totales de VRAM). El tamano del paquete es de 483 GiB y la cache KV en GPU ocupa 70,9 GiB.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 Blackwell (SM120, `gb202`) con 96 GB de VRAM cada una. No hay soporte declarado para otras GPU.
- Memoria del host: las tablas Engram requieren 188,8 GiB de RAM del sistema.
- Consumer GPU: no cabe en GPU de consumo; el formato Flare y los kernels SM120 estan restringidos a Blackwell `gb202`.
- Opciones de despliegue: exclusivamente el runtime Flare (Rust). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Configuracion de lanzamiento: `TP=4`, `--max-concurrency 64`, `--prefill-chunk 16.384`, `--mtp-draft-tokens 7`, `--embedding-table-storage ram`, `--prefix-cache-memory 64G`.
- Nota de compatibilidad: en Flare `v0.7.3-1` y `v0.7.4` es necesario definir `CUDA_DEVICE_MAX_CONNECTIONS=32`; Flare `v0.7.5+` lo configura automaticamente.
- Latencia y throughput: TTFT de 0,18 s a 8k y 2,16 s a 128k; throughput agregado de hasta 3.397,8 tok/s en decodificacion con concurrencia 64 (ver tabla de benchmarks).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de otros modelos para contrastar. El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` es la referencia natural, pero no se aportan sus especificaciones de rendimiento ni las de alternativas.

## Limitaciones y advertencias

- Formato propietario: el paquete Flare solo es cargable con el runtime Flare; no funciona con Transformers, vLLM, SGLang ni llama.cpp.
- Hardware muy especifico: requiere 4 GPU SM120 Blackwell (`gb202`) de 96 GB y 188,8 GiB de RAM del host para las tablas Engram; no es desplegable en infraestructura convencional.
- Sin datos de entrenamiento: no se documenta el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.
- Idiomas no disponibles: no se especifican los idiomas soportados.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como modelo generativo de gran escala, conviene validar sus salidas en produccion.
- Sesgos conocidos: no disponibles.
- Rendimiento en tool calling: `multi_turn_base` (70,50%) e `irrelevance` (68,75%) son las categorias mas bajas de BFCL v4, lo que sugiere margen de mejora en conversaciones multi-turno y rechazo de llamadas irrelevantes.
- Licencia MIT: permisiva para uso comercial, pero el paquete es una preparacion de terceros (`brandonmusic`) del checkpoint base; conviene revisar `CREDITS.md` y `LICENSE` del repositorio.
- Paquete firmado: los metadatos y hashes se firman con la clave publicada en `publisher.json` del espacio `brandonmusic`; verificar la firma antes de desplegar.
- Descargas y adopcion: el repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1214-CSF-Flare
- Revision `gb202`: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1214-CSF-Flare/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia al issue del runtime Flare: `NVIDIA/hyperflare-inference#961` (mencionada en la model card; no se proporciona URL)
- Archivos del repositorio: `CREDITS.md`, `LICENSE`, `publisher.json`
