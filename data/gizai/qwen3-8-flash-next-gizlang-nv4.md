# gizai/Qwen3.8-Flash-Next-Gizlang-NV4

## Resumen

Qwen3.8-Flash-Next-Gizlang-NV4 es una conversión cuantizada en 4 bits del modelo Qwen3.8-Flash-Next, publicada por el usuario gizai bajo el identificador `gizai/Qwen3.8-Flash-Next-Gizlang-NV4`. Se trata de un modelo MoE de gran escala (125 000 millones de parámetros totales, 6 000 millones activos por token) con capacidad de visión y texto, pensado para ejecutarse en el motor local Vok, un runtime de IA de código abierto con licencia Apache-2.0. La conversión parte de la versión NVFP4 de NVIDIA (`nvidia/Qwen3.8-Flash-Next-NVFP4`), derivada a su vez del modelo original de Qwen.

La relevancia de esta ficha radica en su formato de pesos: utiliza el layout propietario de Vok (safetensors con expertos enrutados y capas lineales en FP4, más n-gramas con hash Q4_0), lo que impide cargarlo directamente con `transformers`, vLLM, SGLang o llama.cpp. El repositorio ocupa 103,3 GB y ofrece dos modos de despliegue: 96 GB de VRAM en GPU única o 32 GB de VRAM más 128 GB de RAM mediante tiering automático de expertos entre GPU y RAM del host. El modelo admite decodificación especulativa con MTP integrado y un drafter opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con MTP para decodificacion especulativa; vision-language |
| Parametros totales | 125 000 millones |
| Parametros activos | 6 000 millones |
| Longitud de contexto | 65 536 tokens (configurable; 32 768 en modo tiered) |
| Tipos de cuantizacion | FP4 (expertos enrutados y lineales), Q4_0 (n-gramas hasheados), Q8 (KV cache opcional) |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (pesos); Apache-2.0 (runtime Vok) |
| Formato de pesos | safetensors con layout Vok (no directamente cargable por transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una arquitectura MoE con 125 000 millones de parámetros totales de los que 6 000 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. Incorpora un modulo MTP (multi-token prediction) que actúa como drafter integrado para decodificación especulativa: el modelo propone varios tokens futuros y luego los verifica, acelerando la generación. La parte de visión se sirve desde un fichero separado (`visual.safetensors`) cargado bajo demanda y puede desactivarse con `--no-vision`.

Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La conversión desde el modelo original de Qwen pasa por la versión NVFP4 de NVIDIA antes de aplicar el formato de pesos propio de Vok, que combina expertos enrutados y capas lineales en FP4 con n-gramas hasheados Q4_0 para ciertas componentes.

## Capacidades

- Generacion de texto y razonamiento en modelos de lenguaje de gran escala.
- Comprension de imagenes (pipeline `image-text-to-text`), con carga opcional del modulo de vision.
- Capacidad multilingue: ingles, chino, coreano, japones y soporte multilingue general.
- Compatibilidad con la API de OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y la API nativa de Anthropic (`/v1/messages`), lo que permite conectar Claude Code mediante `vok connect claude`.
- Soporte de MCP (Model Context Protocol) a traves del endpoint `/mcp`.
- Decodificacion especulativa con MTP integrado para reducir la latencia de generacion.
- Endpoint local de monitorizacion (`/monitor`) y liberacion de VRAM (`/v1/sleep`, `/v1/wake` en Linux CUDA).
- Modo solo texto (`--no-vision`) para ahorrar memoria y acelerar la inferencia.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo soporta hasta 65 536 tokens de ventana, suficiente para mantener conversaciones multi-turno con historial extenso, y expone una API compatible con OpenAI y Anthropic para integracion directa en backends existentes.
- Generacion de codigo asistida en local: al ser compatible con Claude Code mediante `vok connect claude`, puede usarse como backend de un asistente de programacion sin depender de servicios en la nube, siempre que se disponga de hardware con 96 GB de VRAM o el modo tiered.
- Analisis de imagenes con preguntas en lenguaje natural: el pipeline `image-text-to-text` permite extraer descripciones, responder preguntas sobre capturas o documentos escaneados, o resumir contenido visual sin salir del entorno local.
- Despliegue en estaciones de trabajo con GPU consumer alta gama: el modo `32 GB VRAM + 128 GB RAM` con `--drafts 0` permite ejecutar el modelo en una RTX 5090 usando el tiering automatico de expertos entre GPU y memoria del host, reduciendo el coste frente a GPUs de 96 GB.
- Agentes autonomos con paso multiple y MCP: el soporte de MCP y de function calling en los endpoints OpenAI y Anthropic habilita pipelines de agentes que invocan herramientas externas, leen ficheros o consultan servicios locales.
- Chat interactivo en linea de comandos: `vok chat vok-sh/Qwen3.8-Flash-Next-Vok` ofrece una sesion interactiva sin levantar un servidor, util para pruebas y uso personal en estaciones locales.
- Procesamiento de documentos en entornos con requisitos de privacidad: al ejecutarse integramente en local con pesos propios y sin llamadas a servicios externos, encaja en flujos donde los datos no pueden salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de velocidad medidadas por VokBench:

| GPU | Un chat, prosa (tok/s) | Un chat, codigo (tok/s) | Medido |
|---|---:|---:|---|
| RTX PRO 6000 Blackwell Server Edition | 237,4 | 255,2 | 2026-12-13 |
| RTX 5090 | 94,6 | no disponible en el extracto | 2026-12-13 |

## Requisitos de hardware

- VRAM estimada: 96 GB para mantener el modelo 100 % residente con MTP; o bien 32 GB de VRAM más 128 GB de RAM del host (mínimo 96 GB de RAM) en modo tiered automatico. El repositorio ocupa 103,3 GB (96,2 GiB): 72,09 GB de modelo, 28,80 GB de n-gramas Q4_0, 1,51 GB de MTP y 898 MB de vision.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition para el modo residente; RTX 5090 para el modo tiered. En la lista de GPUs probadas aparecen tambien RTX 4090, H100 y Strix Halo (medidas para Vok, no necesariamente con este modelo concreto).
- Cabe en GPU consumer: si, por ejemplo RTX 5090 en modo tiered, y RTX 4090 esta entre las GPUs medidas para el motor Vok. Las GPUs de la serie RTX 20, GTX y RX 6000 son mas lentas.
- Opciones de despliegue: Vok >= 0.4.6 (unico runtime compatible; el formato de pesos no es directamente cargable por transformers, vLLM, SGLang ni llama.cpp). Instalacion mediante `curl -fsSL https://vok.sh/install | sh -s -- --profile ai` en Linux, `irm https://vok.sh/install.ps1 | iex` en Windows x64, y soporte para macOS (Apple Silicon e Intel).
- Latencia y throughput: 237,4 tok/s en prosa y 255,2 tok/s en codigo sobre una RTX PRO 6000 Blackwell Server Edition con un chat activo; 94,6 tok/s en prosa sobre RTX 5090.
- Flags relevantes de memoria: `--slots`, `--context`, `--kv`, `--drafts 0`, `--no-vision`.
- Sistemas operativos: Linux, Windows x64 y macOS con drivers recientes (AMD requiere ROCm en Linux o HIP SDK en Windows). Linux Alpine e Intel Mac solo usan CPU. No soportado aun en Intel Arc ni Windows on ARM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gizlang-NV4 | 125B totales / 6B activos | 65 536 | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face, formato Vok | Solo ejecutable con Vok >= 0.4.6; no cargable por transformers, vLLM, SGLang ni llama.cpp |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible en la informacion | no disponible | no disponible | Hugging Face | Modelo base directo de la conversion; requiere hardware NVIDIA con soporte NVFP4 |
| Qwen/Qwen3.8-Flash-Next | no disponible en la informacion | no disponible | no disponible | Hugging Face | Modelo base original en precision completa; su tamano de pesos no se detalla |

No se dispone de benchmarks de calidad comparativos entre estos tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos es exclusivo de Vok (`vok >= 0.4.6`): no se puede cargar con `transformers`, vLLM, SGLang ni llama.cpp, lo que limita la integracion en pipelines existentes.
- Los datos de entrenamiento originales del modelo base no estan documentados en la informacion disponible, por lo que no se pueden evaluar sesgos, composicion del dataset ni procedimientos de seguridad (RLHF/DPO).
- El recuento de parametros no esta verificado (según nota de Hugging Face), de modo que el tamano de 125B/6B debe tratarse como dato del autor y no como medicion independiente.
- La licencia es una combinacion de NVIDIA Open Model License y Qwen Community License 1.0, con posibles restricciones para uso comercial que deben revisarse antes de produccion.
- El riesgo de alucinacion no se cuantifica en la informacion disponible; como cualquier modelo de lenguajes de gran tamano, puede generar contenido plausible pero incorrecto.
- El rendimiento en GPU es sensible a la memoria disponible: si el modelo no cabe en VRAM, hay que ajustar `--slots`, `--context`, `--kv`, `--drafts 0` o `--no-vision`, lo que degrada throughput o calidad de despliegue.
- La vision se carga bajo demanda y puede desactivarse, pero requiere el fichero `visual.safetensors` y memoria adicional.
- No hay resultados publicados de benchmarks de calidad, por lo que no es posible compararlo con otros modelos de la misma categoria con datos objetivos.
- Las GPUs mas antiguas (RTX 20, GTX, RX 6000) y las opciones CPU-only son significativamente mas lentas; Intel Arc y Windows on ARM no estan soportados.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-Gizlang-NV4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Version NVFP4 de base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Repositorio Vok: https://github.com/vok-sh/vok
- Documentacion del formato de pesos Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalador Vok: https://vok.sh/install
- Paquetes Vok: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
- Run VokBench en RTX PRO 6000 (prosa): https://bench.vok.sh/runs/run-01a26fae0624c2e98e29
- Run VokBench en RTX PRO 6000 (codigo): https://bench.vok.sh/runs/run-01a26fae0624e144a3fe
- VokBench LLM: https://bench.vok.sh/llm
- Issue Intel Arc: https://github.com/vok-sh/vok/issues/14
- Plantilla de bug report: https://github.com/vok-sh/vok/issues/new?template=bug.yml
