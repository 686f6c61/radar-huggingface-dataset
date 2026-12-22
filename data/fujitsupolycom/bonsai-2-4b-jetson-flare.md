# FujitsuPolycom/Bonsai-2-4B-Jetson-Flare

## Resumen

Bonsai-2-4B-Jetson-Flare es una distribucion optimizada del modelo multimodal `prism-ml/Ternary-Bonsai-2-4B-gguf` preparada por FujitsuPolycom para ejecutarse en NVIDIA Jetson Orin Nano 8 GB y Jetson AGX Orin mediante el runtime `flare` de NVIDIA (Hyperflare inference). El modelo base emplea una arquitectura de tipo Qwen 3.5 con pesos ternarios rotados mediante transformada de Hadamard (formato `PTQ1_0`, 1,75 bits por parametro) y un tronco de vision cuantizado con GPTQ, lo que permite mantener un footprint fijo de 1,51 GiB de VRAM sin offload a disco.

La relevancia de esta variante radica en que demuestra inferencia multimodal (texto e imagen) en hardware de borde con 8 GB de memoria unificada, con decodificacion especulativa `DFlash2` (D=7) y cache KV paginada `K4V8`, alcanzando 89,5 tok/s de decodificacion en modo C=1 y 151,5 tok/s agregados en modo C=4. El repositorio ocupa 1,6 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), base Qwen 3.5, pesos ternarios rotados con Hadamard (PTQ1_0) |
| Parametros totales | ~4B (segun nomenclatura del modelo base); no se detalla el desglose exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 237,3K tokens de KV en `ga10b` con `--memory-limit -200M`; 227,5K en `c4` |
| Tipos de cuantizacion | `PTQ1_0` (1,75 bpp) en tronco ternario; `Q2_K16`/`Q4_A64` GPTQ en torre de vision; `K4V8` en cache KV; `Q4_0` en bloques de decodificacion especulativa `DFlash2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 ficheros `weights/*.safetensors`), compatible con runtime `flare` |

## Arquitectura y entrenamiento

El modelo deriva de `prism-ml/Ternary-Bonsai-2-4B-gguf`, cuantizado a partir de un modelo base de la familia Qwen 3.5 con capacidad multimodal. La innovacion principal es el uso de pesos ternarios rotados con transformada de Hadamard en formato `PTQ1_0` (1,75 bits por parametro), que reduce el tronco a 1,415 GiB residentes en memoria con cabezal de salida y embeddings atados (`token_embd`/`output_head` sin duplicacion). La torre de vision consta de 24 bloques cuantizados con GPTQ (`Q2_K16`/`Q4_A64`) que procesan 2.048 parches y producen 512 caracteristicas.

La distribucion incorpora decodificacion especulativa `DFlash2` con ventana D=7 y vocabulario de 248.320 tokens, sin perdida de calidad (TV=0). Los kernels CUDA y Triton para SM87 estan compilados sin spill (`STACK:0 LOCAL:0`) y ambas ramas (`ga10b` y `c4`) comparten pesos 100% identicos bit a bit. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes (pipeline `image-text-to-text`), con OCR validado (4/4 en pruebas del autor).
- Razonamiento con modo de pensamiento configurable mediante `chat_template_kwargs` (`enable_thinking`).
- Soporte de tool calling / function calling (validado como PASS en las pruebas del autor).
- Capacidad de contexto largo: pruebas NIAH superadas a 42,8K y 85,4K tokens.
- Concurrencia multi-request en la variante `c4` (4 flujos simultaneos con aislamiento entre peticiones, 12/12 en pruebas de 3 oleadas).
- Decodificacion especulativa integrada (`DFlash2`) para acelerar la generacion.
- Servidor compatible con API OpenAI (`/v1/chat/completions`) con nombre de modelo `Ternary-Bonsai-2-4B`.

## Casos de uso

- Asistente multimodal en dispositivo de borde: el modelo puede procesar imagenes y texto en una Jetson Orin Nano 8 GB con 1,51 GiB de VRAM fija, adecuado para robots, drones o terminales industriales sin conexion a la nube.
- OCR y lectura de documentos en campo: la torre de vision cuantizada permite extraer texto de imagenes a 143,5 tok/s de decodificacion en modo `c4`, util para digitalizacion en entornos sin infraestructura cloud.
- Atencion al cliente con contexto largo: la ventana KV de hasta 237,3K tokens permite mantener conversaciones extensas o adjuntar documentacion larga sin truncar el historial.
- Agentes con tool calling: el soporte validado de function calling permite integrar el modelo en pipelines de automatizacion donde deba invocar APIs o herramientas externas.
- Analisis de imagenes en tiempo real en flotas de dispositivos: la variante `c4` con 151,5 tok/s agregados y aislamiento entre peticiones es adecuada para servir a varios usuarios o sensores simultaneamente.
- Prototipado de aplicaciones multimodales en Jetson: el runtime `flare` con API compatible con OpenAI permite sustituir llamadas a la nube por inferencia local durante desarrollo y pruebas.
- Razonamiento multi-paso con modo thinking: la decodificacion especulativa mantiene 65,9% de aceptacion en primer token (d1) con `enable_thinking` activo, util para tareas que requieren cadenas de razonamiento.

## Benchmarks y rendimiento

| Metrica | `ga10b` (C=1) | `c4` (C=4) |
|---|---|---|
| Tiempo de arranque | ~5,5-6,1 s | ~5,5-6,1 s |
| Prefill en frio (2K / 8K / 16K / 40K) | 760,1 / 837,6 / 793,8 / 668,7 tok/s | 760,1 / 837,6 / 793,8 / 668,7 tok/s |
| Decodificacion C=1 (T=1,0) | 89,5 tok/s media (102,5 pico) | 114,5 tok/s media (126,8 pico) |
| Decodificacion agregada C=4 | — | 151,5 tok/s media (153,0 pico, 40,8-46,6 por flujo) |
| KV maxima (`-200M`) | 237,3K tokens | 227,5K tokens |
| NIAH 42,8K | PASS (644,2 tok/s prefill, 47,6 tok/s decode) | — |
| NIAH 85,4K | PASS (494,5 tok/s prefill, 35,9 tok/s decode) | — |
| OCR | 4/4 | 4/4 (143,5 tok/s decode) |
| Tool calling | PASS | PASS |
| Aislamiento entre peticiones | — | 12/12 (0 fugas a 256 tokens) |

Mediciones realizadas en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe local, `jetson-orin-slim`, `flare` stock `651d2b764989`, `--memory-limit -200M`, `cached_tokens=0`, 0 preempciones). La decodificacion especulativa `DFlash2` alcanza d1=65,9%, d2=42,7%, d3=27,7% (2,80 tok/ronda) con thinking activo y 72,9 tok/s medios (82,2 pico) con `enable_thinking=false`. No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 1,51 GiB fijos en GPU, con 0 B de offload a disco. Peso residente total de 1,415 GiB.
- GPU recomendadas: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b) y Jetson AGX Orin 32 GB / 64 GB. No esta pensado para GPUs de escritorio x86.
- Almacenamiento: SSD NVMe local con ~1,45 GiB de descarga y ~1,6 GB de repositorio.
- Runtime: `flare` CLI v0.5.1+ (Hyperflare inference de NVIDIA), disponible para Linux arm64. Requiere Ubuntu 24.04 / JetPack 7.2.2 y paquetes `libibverbs1` e `ibverbs-providers`.
- Memoria del sistema: se recomienda el perfil `jetson-orin-slim` con 7.940 MiB de `MemTotal` en Orin Nano Super a 25 W.
- Latencia y throughput: prefill de 838 tok/s a 8K, decodificacion de 89,5 tok/s (C=1) y 151,5 tok/s agregados (C=4).
- Opciones de despliegue: servidor OpenAI-compatible integrado en `flare`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-2-4B-Jetson-Flare | ~4B (ternario 1,75 bpp) | Hasta 237,3K KV | Multimodal en Jetson Orin | Apache 2.0 | Hugging Face, runtime `flare` |
| prism-ml/Ternary-Bonsai-2-4B-gguf | ~4B (ternario) | no disponible | Modelo base cuantizado GGUF | no disponible | Hugging Face |
| Modelos Qwen 3.5 de ~4B | ~4B | no disponible | Multimodal generalista | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos multimodales de ~4B para borde) no dispone de datos suficientes en la informacion proporcionada para establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo esta especificamente optimizado para Jetson Orin (SM87 / ga10b); no se garantiza funcionamiento en GPUs x86 convencionales.
- Requiere el runtime `flare` de NVIDIA (Hyperflare); no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Es necesario pasar explicitamente `@ga10b` o `@c4` al invocar `flare` hasta que se implemente la autodeteccion NVML en Tegra.
- Los pesos ternarios `PTQ1_0` introducen perdida de precision respecto al modelo original; no se han publicado evaluaciones academicas que cuantifiquen dicha perdida.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion no evaluado en la informacion disponible; como todo LLM, puede generar contenido incorrecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `prism-ml/Ternary-Bonsai-2-4B-gguf` tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar la cadena de licencias antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- La variante `c4` reduce la KV maxima a 227,5K tokens frente a 237,3K de `ga10b`.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Bonsai-2-4B-Jetson-Flare
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Runtime Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Perfil Jetson Orin Slim: https://github.com/local-inference-lab/jetson-orin-slim
- Releases de `flare`: https://github.com/NVIDIA/hyperflare-inference/releases/latest
