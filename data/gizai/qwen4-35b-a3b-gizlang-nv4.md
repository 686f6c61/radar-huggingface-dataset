# gizai/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una cuantizacion en formato NVFP4 (4 bits, punto flotante) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario gizai. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto, razonamiento y comprension de imagenes y video. Esta version concreta empaqueta los pesos en safetensors preconvertidos a NVFP4 para el motor propietario GizInfer (herramienta `giz`), con un tamano de descarga de 34,15 GB.

La relevancia de esta ficha radica en que ilustra un patron de distribucion cada vez mas comun: un modelo abierto (Apache-2.0) reempaquetado por un tercero para un runtime cerrado, con decodificacion especulativa integrada (DFlash 2 y MTP nativo), guardas contra filtraciones de caracteres chinos y APIs compatibles con OpenAI, Anthropic y MCP. El modelo base declara soporte para ingles, chino, coreano, japones y otros idiomas, ademas de vision y tool calling.

Conviene senalar una discrepancia importante: la model card anuncia 35B de parametros totales y 3B activos, pero el recuento real de safetensors del repositorio es de 20.212.075.520 parametros (unos 20,2B), coherente con un empaquetado NVFP4 que reduce el almacenamiento. El dato de parametros activos (3B) no puede verificarse con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); etiqueta `qwen4_moe` |
| Parametros totales | 35B segun model card; 20.212.075.520 segun safetensors del repo |
| Parametros activos | ~3B por token (segun model card; no verificado) |
| Longitud de contexto | Hasta 262K tokens (mencionado en pruebas NIAH sobre H100); contexto configurable via `--context` |
| Tipos de cuantizacion | NVFP4 (4 bits) preempaquetado; KV cache seleccionable en 16, 8, 4, 2 y nv4 bits |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue (segun tags) |
| Licencia | Apache-2.0 (pesos); `@giz/llm` es software propietario con licencia gratuita de uso |
| Formato de pesos | Safetensors NVFP4; no cargable directamente en vLLM, Transformers ni llama.cpp |
| Tamano del repositorio | 34,1 GB (31,8 GiB) |
| Pipeline | image-text-to-text (multimodal vision-language) |
| Decodificacion especulativa | DFlash 2 (396 MB) y MTP nativo de Qwen4 (503 MB) |
| Runtime | GizInfer (`giz serve`, `@giz/llm`), CLI `giz` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas de mezcla de expertos (MoE), en la que cada token activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones. Esta configuracion busca un equilibrio entre capacidad y coste de inferencia: el modelo ocupa el espacio de un modelo de 35B pero computa como uno de 3B por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

La innovacion principal de esta publicacion no reside en el entrenamiento sino en el empaquetado y el runtime. El autor preconvierte los pesos a NVFP4 para GizInfer, elimina la necesidad de conversion en el cliente y anade dos decodificadores especulativos lossless (DFlash 2 y MTP nativo) que aceleran la generacion sin alterar la distribucion de salida. Tambien incorpora una guarda de script (`--script-guard`) activada por defecto que elimina filtraciones de caracteres chinos en respuestas no chinas, y un gestor de memoria que permite ejecutar el modelo desde portatiles con 8 GB de VRAM hasta configuraciones multi-GPU, con liberacion instantanea de VRAM y cache de prefijo en RAM y disco. El formato NVFP4 es propietario del stack GizInfer y no es portable a otros motores de inferencia convencionales.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262K tokens en pruebas NIAH).
- Razonamiento con modo de pensamiento configurable (`--think=medium` y etiquetas think).
- Comprension de imagenes y video multifotograma (pipeline image-text-to-text).
- Tool calling y function calling, con endpoints compatibles con OpenAI y Anthropic (incluido Claude Code).
- Soporte de agentes y razonamiento multi-paso mediante MCP (Model Context Protocol).
- Capacidades multilingues en ingles, chino, coreano y japones, con guarda anti-filtracion de caracteres chinos.
- Decodificacion especulativa integrada (DFlash 2 y MTP) para acelerar la generacion.
- Informe de capacidades via `/v1/models` y consola local `/monitor` con estadisticas de prefill, decode, VRAM y expertos.
- Ejecucion offline verificable y sin telemetria.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262K tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Asistencia de codigo en produccion: al soportar tool calling y endpoints compatibles con OpenAI y Anthropic, puede integrarse en pipelines de CI/CD o en asistentes tipo Claude Code para revision de codigo y generacion de parches.
- Analisis de imagenes y video: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de fotogramas y videos multifotograma en tareas de inspeccion visual o documentacion.
- Agentes autonomos multi-paso: mediante MCP y razonamiento con modo de pensamiento, el modelo puede orquestar herramientas externas en flujos de automatizacion de tareas.
- Despliegue en hardware de consumo: con presets para RTX 4060 Laptop (8 GB), RTX 4070 Ti SUPER (16 GB) y RTX 4090 (24 GB), es viable ejecutar el modelo localmente en estaciones de trabajo sin GPU de datacenter.
- Servicio de inferencia de alta concurrencia: en una RTX 5090 alcanza 439,1 tok/s en solitario y 9.170 tok/s con 32 peticiones concurrentes, adecuado para prototipos de API internos.
- Procesamiento multilingue en ingles, chino, coreano y japones: la guarda de script evita filtraciones de caracteres chinos en respuestas en otros idiomas, util en soporte regionalizado.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son de velocidad (GizBench), no de calidad:

| Metrica | Valor |
|---|---|
| Throughput en RTX 5090 (1 stream) | 439,1 tok/s |
| Throughput en RTX 5090 (32 concurrentes) | 9.170 tok/s |
| Throughput en portatil con 8 GB (RTX 4060 Laptop) | 114,5 tok/s |
| NIAH 77K con cache caliente | 251 ms |
| NIAH 262K | Sobre H100 (sin cifra de latencia) |
| Guarda de script (Radeon 8060S, NVFP4) | 6/11 → 0/11 filtraciones; 15/15 en total |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: 32 GB o mas recomendados; la descarga ocupa 34,15 GB (31,8 GiB).
- VRAM estimada: el modelo completo no cabe en GPUs de consumo; el runtime gestiona automaticamente el reparto VRAM/RAM. Presets oficiales:
  - 8 GB (RTX 4060 Laptop): `--slots 2 --context 8192 --kv 4 --rows 512 --reserve 0`.
  - 16 GB (RTX 4070 Ti SUPER, 5080): `--slots 32 --kv 4`.
  - 24 GB (RTX 4090): `--slots 4 --kv 8`, modelo 100 % residente en VRAM.
  - 32 GB (RTX 5090): `--slots 64 --kv 8`.
- GPUs recomendadas: RTX 5090, RTX 4090, RTX 4070 Ti SUPER, RTX 5080, RTX 4060 Laptop; AMD Strix Halo con ROCm UMA; Apple Silicon (M4 Pro 48 GB, Metal); configuraciones multi-GPU (por ejemplo, 2 tarjetas de 16 GB con `--device gpu:0,1`).
- Opciones de despliegue: exclusivamente GizInfer (`giz serve`). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114,5 tok/s en portatil de 8 GB, 439,1 tok/s en RTX 5090 en un solo stream y 9.170 tok/s con 32 concurrentes; NIAH 77K en 251 ms con cache caliente.

## Comparativa con modelos similares

La informacion disponible no incluye datos de calidad comparables con otros modelos de la misma categoria. La model card menciona que GizBench compara el rendimiento con Basalt, llama.cpp, vLLM, SGLang, Strata y MLX, pero no aporta cifras de esos motores ni de modelos alternativos. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Runtime | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B (3B activos, segun card) | Hasta 262K | Apache-2.0 (pesos) | GizInfer (propietario) | Safetensors NVFP4 |
| Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | Apache-2.0 | vLLM, Transformers, llama.cpp, etc. | Safetensors BF16/FP16 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El formato NVFP4 esta atado al runtime GizInfer: no se puede cargar en vLLM, Transformers, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y crea dependencia de un stack propietario.
- `@giz/llm` es software cerrado (aunque gratuito en las versiones actuales); la licencia de la herramienta puede cambiar en el futuro.
- Discrepancia entre los 35B declarados en la model card y los 20,2B reales en safetensors; conviene verificar el dato antes de planificar recursos.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La guarda de script mitiga filtraciones de caracteres chinos, pero no se documentan evaluaciones de sesgo ni de calidad multilingue mas alla de ese caso.
- El contexto maximo de 262K se ha probado en H100; en GPUs de consumo el contexto practical queda limitado por la VRAM y el preset de KV cache.
- Uso comercial: los pesos son Apache-2.0, pero el runtime tiene su propia licencia (GizInfer Free License) que debe revisarse para produccion.
- Requiere al menos 32 GB de RAM del sistema; por debajo se recomienda un modelo menor como Qwen3.5-9B-Gizlang-Q4.
- El modelo base es Qwen4, por lo que hereda los sesgos y limitaciones de su dataset de entrenamiento, no documentados en el material disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentacion de GizInfer: https://gizstack.com/inference
- GizBench del modelo: https://bench.gizstack.com/models/qwen4-35b-a3b
- Licencia GizInfer: https://gizstack.com/license#gizinfer
- Instalacion: https://gizstack.com/install
- Paquetes y verificacion offline: https://gizstack.com/packages
- Releases: https://github.com/gizai/gizlang/releases/latest
- Demo en video (1.0x en RTX 5090, RTX 4070 Ti SUPER, Strix Halo y RTX 4060 Laptop): https://youtu.be/SxB13uQ-HUg
- Modelo alternativo para menos de 32 GB de RAM: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4
