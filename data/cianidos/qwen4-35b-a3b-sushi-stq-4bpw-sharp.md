# Cianidos/Qwen4-35B-A3B-Sushi-STQ-4bpw-Sharp

## Resumen

Qwen4-35B-A3B-Sushi-STQ-4bpw-Sharp es una cuantizacion de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada para el motor de inferencia Sushi sobre Apple Silicon. El autor de esta build es Cianidos, que parte del pack base de beamster y le superpone la plantilla de chat y la configuracion del tokenizer del proyecto Sharp, orientadas a reducir relleno y aumentar la densidad informativa por token en tareas de conocimiento y codigo. Los pesos, el indice y el vocabulario son los del pack base; solo cambian `chat_template.jinja` y `tokenizer_config.json`.

El modelo base es un MoE de tipo `qwen4_moe` con 30.937.951.635 parametros totales segun los safetensors del repo (el nombre comercial habla de 35B, con 3B activos por token). Esta build aplica cuantizacion STQ con trellis: `PAIR1 K4.0` para los expertos enrutados (40 capas x 256 expertos), `SPEC1 K6.0` para el tronco denso y `lm_head`, 8-bit affine para embeddings y proyecciones auxiliares, y BF16 para la torre de vision y las normas. Incluye ademas una capa MTP de borrador para decodificacion especulativa y una tabla n-gram PLE de 128 shards en BF16 que reside solo en SSD.

La relevancia de esta ficha es acotada pero concreta: es una de las pocas builds publicadas que permite ejecutar un MoE de ~31B parametros con contexto de hasta 1.048.576 tokens en hardware Apple Silicon, con un coste en VRAM de 18,41 GiB en pesos residentes y 38,23 GiB para la ventana completa de 1M con `kv-quant=8`, `mtp` y vision activados. La licencia Apache-2.0 facilita su uso comercial, aunque conviene verificar la licencia del modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con torre de vision, capa MTP y adaptador de razonamiento en bucle opcional |
| Parametros totales | 30.937.951.635 (segun safetensors del repo) |
| Parametros activos | 3B (indicado en el nombre del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (probado con `kv-quant=8`, `mtp=on`, `vision=on`) |
| Tipos de cuantizacion | STQ `PAIR1 K4.0` (expertos enrutados y MTP), STQ `SPEC1 K6.0` (tronco y `lm_head`), 8-bit affine (embeddings, HC, puertas GDN, proyecciones PLE, MTP denso), BF16/F32 (vision, routers, normas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (`qwen4_moe`) de 40 capas y 256 expertos enrutados por capa, complementado con un tronco denso, un `lm_head` y una torre de vision en BF16. La build incorpora una capa MTP (multi-token prediction) con un borrador QSA+MoE hiperconectado, usada para decodificacion especulativa, y una tabla n-gram PLE de 128 shards en BF16 que se lee desde SSD mediante mmap o pread fragmentado, sin ocupar VRAM. Tambien incluye un adaptador de razonamiento en bucle (`sliderforthewin/Looped-Qwen4-35B-A3B` v1.0, Open-Channel v4 `delta_rms_match`, LoRAs de capa cero, 22,8 MiB) empaquetado bajo `loop/` y desactivado por defecto.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO) ni sobre el proceso de alineacion. Lo unico documentado es el pipeline de cuantizacion: STQ con trellis y alineacion KL end-to-end para los expertos, y cuantizacion especifica para el tronco. La calidad reportada frente a la referencia BF16 es de KLD medio 0,049943 con 93,68% de acuerdo top-1 en el fixture `8cat`, y KLD 0,035642 (0,036890 completo) con 94,34% de acuerdo top-1 en `code8-prose8`.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: la torre visual se conserva en BF16 sin cuantizar, por lo que el modelo mantiene entrada multimodal de imagenes.
- Razonamiento en bucle opcional: el adaptador Looped permite iterar capas hasta `--loop-depth` con control LoopCD-Hidden, aunque esta desactivado por defecto.
- Decodificacion especulativa mediante la capa MTP, que acelera la generacion a costa de memoria adicional.
- Plantilla de chat Sharp: orientada a respuestas mas densas en informacion y con menos relleno, especialmente en tareas de conocimiento y codigo.
- Capacidades de codigo: el fixture `code8-prose8` y la orientacion de Sharp sugieren un uso previsto en generacion y asistencia de codigo, aunque no hay benchmarks publicados que lo cuantifiquen.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el pack esta pensado para Sushi en Apple Silicon y el template Sharp prioriza densidad informativa en codigo; se usaria con `sushi serve --model <pack-dir> --mtp --kv-quant 8` para autocompletado y generacion en un flujo de trabajo de desarrollo sin salir del equipo.
- Analisis de documentos largos con contexto de 1M: con la ventana completa activada (38,23 GiB de VRAM en M5 Max 128 GB) se pueden procesar libros, expedientes o bases de codigo completas en una sola pasada, algo inviable en modelos densos de tamano similar.
- Procesamiento de imagenes y texto combinados: la torre de vision en BF16 permite tareas de descripcion, extraccion de datos de capturas o analisis de diagramas junto a texto, en un unico modelo.
- Razonamiento iterativo con el adaptador Looped: para problemas que se benefician de refinamiento multi-paso se puede activar `--loop --loop-depth 3` con `--loopcd-omega 0.15 --loopcd-ref first`, a coste de latencia.
- Despliegue en estaciones de trabajo Apple de gama alta: con 18,41 GiB de pesos residentes cabe en un M5 Max de 128 GB y deja margen para KV cache y vision; util para prototipado e inferencia privada sin GPU dedicada.
- Evaluacion y experimentacion con cuantizacion STQ: el repo documenta KLD y throughput, por lo que sirve como referencia para comparar tecnicas de cuantizacion trellis frente a alternativas GGUF o AWQ en el mismo modelo base.
- Generacion de codigo en produccion con tool calling: no disponible en la informacion proporcionada; no se puede confirmar soporte de function calling.

## Benchmarks y rendimiento

Calidad frente a la referencia BF16 (medida con `sushi kld compare`, `--kv-quant off --qwen-gdn 32 --no-mtp --ctx-size 8192`):

| Fixture | KLD medio (hasta EOS) | Acuerdo top-1 |
|---|---:|---:|
| `8cat` (16x512) | 0,049943 | 93,68% |
| `code8-prose8` (16x512) | 0,035642 (0,036890 completo) | 94,34% |

Throughput en Apple Silicon M5 Max 128 GB con `--mtp --kv-quant 8 --mtp-head-kv-quant`:

| Contexto | Prefill (tok/s) | TTFT | Decode (tok/s, MTP) |
|---|---:|---:|---:|
| 4k | 4.677 | 0,91 s | 204,7 |
| 8k | 4.386 | 1,01 s | 211,6 |
| 16k | 3.958 | 2,14 s | 177,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos residentes en GPU: 18,41 GiB (15,15 GiB expertos enrutados + 2,27 GiB tronco/`lm_head`/`embed_tokens` + 442,4 MiB MTP + 576,1 MiB vision).
- Factura total del modelo: 21,30 GiB incluyendo arenas, scratch y margenes.
- Contexto completo de 1M tokens con `kv-quant=8`, `mtp=on` y `vision=on`: 38,23 GiB de VRAM total.
- Tamano en disco: 56,82 GiB (18,67 GiB de pesos + 38,15 GiB de shards n-gram BF16 solo en SSD).
- GPU recomendadas: Apple Silicon de gama alta; el benchmark se realizo en M5 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090, y el motor Sushi esta orientado a Apple Silicon, por lo que no se puede confirmar funcionamiento en GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX/Sushi no esta pensado para GPU dedicadas.
- Opciones de despliegue: Sushi (`sushi serve`), con flags `--mtp`, `--kv-quant 8`, `--mtp-head-kv-quant`, `--loop`, `--loop-depth`, `--loopcd-omega`, `--loopcd-ref`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; TTFT entre 0,91 s y 2,14 s en el rango 4k-16k, y decodificacion de 177-212 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-4bpw-Sharp (esta ficha) | 30,94B (3B activos, segun nombre) | 1.048.576 | STQ 4bpw / 6bpw / 8-bit affine | Apache-2.0 | Apple Silicon (Sushi/MLX) |
| Qwen4-35B-A3B (base) | 35B (3B activos, segun nombre) | No disponible | BF16 | No disponible | Multiples |
| Qwen4-35B-A3B-Sushi-STQ-4bpw (pack base de beamster) | 30,94B | 1.048.576 | STQ 4bpw / 6bpw / 8-bit affine | Apache-2.0 | Apple Silicon (Sushi/MLX) |
| Looped-Qwen4-35B-A3B (adaptador) | Adaptador de 22,8 MiB sobre el base | No disponible | LoRA | No disponible | Multiples |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria (por ejemplo, otros MoE de ~30B con 3B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4bpw introduce perdida de calidad medible: KLD 0,049943 y 93,68% de acuerdo top-1 en `8cat`, y KLD 0,035642 en `code8-prose8`. Para tareas sensibles a la fidelidad exacta conviene comparar con el modelo base en BF16.
- El modelo solo se ha validado con el motor Sushi sobre Apple Silicon; no hay garantia de funcionamiento en otros runtimes ni en GPU NVIDIA.
- La tabla n-gram PLE ocupa 38,15 GiB en disco y requiere lectura desde SSD; el rendimiento depende de la velocidad del almacenamiento.
- El adaptador Looped esta desactivado por defecto; activarlo cambia el comportamiento del modelo y anade latencia.
- El template Sharp modifica el estilo de respuesta (mas denso, menos relleno); puede no ser adecuado para casos que requieran explicaciones extensas o conversacionales.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; aplica el riesgo habitual de los modelos generativos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Licencia Apache-2.0 en este repo, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por separado antes de uso comercial.
- El numero de parametros reportado por los safetensors (30,94B) difiere del 35B del nombre comercial; tomar el dato de safetensors como referencia tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cianidos/Qwen4-35B-A3B-Sushi-STQ-4bpw-Sharp
- Pack base: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Plantillas Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Motor Sushi: https://github.com/beamivalice/sushi
