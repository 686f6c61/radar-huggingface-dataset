# gizai/Qwen3.8-27B-Gizlang-NV4

## Resumen

Qwen3.8-27B-Gizlang-NV4 es una cuantización en 4 bits (NVFP4) del modelo Qwen3.8-27B de Qwen, adaptada para su ejecución en el motor de inferencia local Vok. El autor del repositorio es el usuario de Hugging Face `gizai` y el modelo conserva la licencia Apache-2.0 del modelo base. Resuelve el problema de ejecutar un modelo de 27.000 millones de parámetros con capacidad de visión y contexto largo en GPUs de consumo o de gama profesional con 24 GB de VRAM, reduciendo el peso total a 19,55 GB de descarga.

La arquitectura emplea DeltaNet (mencionada en las etiquetas y en la model card como `deltanet`), cuantización NVFP4 calibrada con ModelOpt en capas lineales y la cabeza de salida, y un drafter especulativo DFlash-2 de 5 capas incluido en el paquete. Admite modalidad imagen-texto mediante un fichero `visual.safetensors` cargado bajo demanda, con soporte multilingüe (inglés, chino, coreano, japonés y otros idiomas). Es relevante ahora porque demuestra que un modelo de 27B con visión y contexto extensible hasta 1M posiciones con sharding multi-GPU puede servirse localmente con interfaces compatibles con OpenAI, Anthropic y MCP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeltaNet (transformer con atención DeltaNet), con drafter especulativo DFlash-2 de 5 capas |
| Parámetros totales | 16.118.562.816 (según metadatos del Hub; repo etiquetado como 27B) |
| Parámetros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | Hasta 262.144 posiciones en una RTX 5090 (32 GB, KV NVFP4); hasta 32.768 en 24 GB; hasta 1.048.576 con sharding multi-GPU |
| Tipos de cuantización | NVFP4 (FP4 calibrado con ModelOpt) en lineales y cabeza; KV configurable con `--kv nv4|4|8|16` |
| Idiomas soportados | inglés (en), chino (zh), coreano (ko), japonés (ja) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio de Vok (no directamente cargable por `transformers`, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y pasa por nvidia/Qwen3.8-27B-NVFP4 antes de la conversión al formato de Vok. La cuantización NVFP4 se aplica a las capas lineales y a la cabeza de salida, calibrada con ModelOpt, y el formato admiten KV en 4, 8 y 16 bits o NVFP4. Se incluye además un drafter especulativo de bloques DFlash-2 de 5 capas (fichero de 1,21 GB) que propone tokens que el modelo principal verifica, configurable con `--draft block` y desactivable con `--drafts 0`. El componente de visión se distribuye por separado (`visual.safetensors`, 921,5 MB) y se carga bajo demanda.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card tampoco documenta innovaciones de entrenamiento más allá de la arquitectura DeltaNet, la cuantización NVFP4 y la decodificación especulativa con DFlash-2.

## Capacidades

- Generación de texto conversacional en múltiples idiomas (inglés, chino, coreano, japonés y otros).
- Razonamiento y matemáticas (la model card incluye un ejemplo de demostración matemática en la petición de ejemplo).
- Generación de código, con medición específica de rendimiento en código en los benchmarks de velocidad.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), con carga opcional del componente de visión.
- Servidor de inferencia con API compatible con OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/completions`) y con Anthropic (`/v1/messages`, incluido soporte para Claude Code mediante `vok connect claude`).
- Soporte de MCP (Model Context Protocol) mediante el endpoint `/mcp`.
- Contexto largo escalable hasta 1.048.576 posiciones con sharding en varios GPU.
- Gestión de memoria en caliente: liberación y recuperación de VRAM mediante `POST /v1/sleep` y `/v1/wake` en Linux CUDA, o `/api/models/unload` en cualquier sistema operativo.

## Casos de uso

- Atención al cliente multi-turno: el modelo soporta conversaciones largas con ventanas de hasta 262.144 tokens en una RTX 5090 y hasta 1M con sharding, suficiente para mantener historial extenso de un cliente sin truncar.
- Análisis de documentos con imágenes: al combinar la modalidad visión y texto, puede procesar capturas de pantalla, escaneos o diagramas y responder preguntas sobre ellos, con el componente visual cargado bajo demanda.
- Asistente de código integrado en IDE o CI/CD: el servidor expone API compatible con OpenAI y Anthropic, y la model card documenta su uso con Claude Code mediante `vok connect claude`, lo que permite integrarlo en flujos de desarrollo existentes.
- Agentes con herramientas: el endpoint MCP permite conectar herramientas externas y ejecutar razonamiento multi-paso en local sin depender de servicios en la nube.
- Despliegue local en estaciones de trabajo: con 24 GB de VRAM (RTX 4090) y `--kv 4` se puede servir con 4 slots y 32.768 tokens de contexto, útil para equipos con GPU de gama profesional o consumer.
- Servicio de inferencia de alta concurrencia en 32 GB: en una RTX 5090 con KV NVFP4 el modelo admite 8 slots y 742.176 posiciones totales de KV, adecuado para servir a varios usuarios simultáneamente.
- Procesamiento por lotes en hardware AMD (ROCm): soportado en GPUs AMD con HIP, incluido Strix Halo con 32 GiB o más, útil para entornos sin GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay datos de velocidad publicados por el autor en VokBench:

| GPU | Un chat, prosa | Un chat, código | Medido |
|---|---:|---:|---|
| RTX 5090 | 233,7 tokens/s | no disponible | Vok 0.6.6, 2026-12-29 |

## Requisitos de hardware

- VRAM mínima: 24 GB con KV en 4 bits. En una tarjeta de 32 GB se pueden mantener 742.176 posiciones NVFP4 de KV distribuidas en 8 slots.
- GPU verificadas por el autor: RTX 5090, RTX 4090, RTX PRO 6000, H100 y Strix Halo. En uso diario sin ejecución pública: RTX 3090, RTX 4070 Ti SUPER y RTX 4080. Reportadas por usuarios: RTX 5080, GTX 1080 Ti, RX 9070 XT, RX 6800, RTX 5060 Ti, RTX 3080 Ti, RTX 3060, A10, DGX Spark y M4 Pro.
- Configuraciones de ejemplo: RTX 5090 (32 GB) con 8 slots, contexto 262.144 y `--kv nv4`; RTX 4090 (24 GB) con 4 slots, contexto 32.768 y `--kv 4`; AMD ROCm con 4 slots, contexto 32.768 y `--drafts 3`; multi-GPU con sharding en pipeline para contexto de 1.048.576.
- Entorno de ejecución: motor `vok` en versión mínima 0.4.6, disponible para Linux x86-64 y ARM64, macOS Apple Silicon e Intel, y Windows x64. AMD requiere ROCm en Linux o HIP SDK en Windows. Intel Arc y Windows on ARM no están soportados todavía.
- Opciones de despliegue: solo el motor Vok (`vok serve`, `vok pull`, `vok chat`). El formato de pesos no es cargable directamente por transformers, vLLM, SGLang ni llama.cpp.
- Rendimiento estimado: 233,7 tokens por segundo en RTX 5090 para un chat en modo prosa (Vok 0.6.6, 29-12-2026). No hay datos de latencia ni throughput para otras GPUs en la información disponible.
- En caso de falta de memoria: reducir `--slots`, `--context` o `--kv`, o añadir `--drafts 0 --no-vision`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gizai/Qwen3.8-27B-Gizlang-NV4 | 16.118.562.816 (repo etiquetado como 27B) | Hasta 262.144 en 32 GB; hasta 1.048.576 con sharding | 233,7 tokens/s en RTX 5090 (prosa) | Apache-2.0 | Solo motor Vok; 234 descargas; creado el 07-12-2026 |
| Qwen/Qwen3.8-27B (base) | 27B (etiqueta del repo) | no disponible | no disponible | Apache-2.0 | No disponible en la información proporcionada |
| nvidia/Qwen3.8-27B-NVFP4 | no disponible | no disponible | no disponible | no disponible | Referenciado como base de cuantización |
| incoai/Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Referenciado como drafter |

La información disponible no permite comparar con modelos ajenos a la cadena de conversión.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato de pesos de Vok no se puede cargar directamente con transformers, vLLM, SGLang ni llama.cpp; el despliegue exige el motor Vok en versión 0.4.6 o superior.
- La ventana de contexto efectiva depende de la VRAM y de la configuración de KV; en 24 GB se limita a 32.768 posiciones con 4 slots.
- El componente de visión consume 921,5 MB adicionales; desactivarlo con `--no-vision` libera VRAM pero elimina la capacidad multimodal.
- Risk de alucinación: no hay documentación en la información disponible sobre tasas de alucinación ni evaluaciones de fiabilidad.
- Idiomas: la información solo garantiza inglés, chino, coreano y japonés; no hay datos de rendimiento en español.
- Licencia Apache-2.0 en pesos, drafter, toolchain y `@vok/llm`; la documentación indica que permite uso comercial, aunque conviene verificar el fichero LICENSE del repositorio antes de producción.
- La arquitectura de referencia es DeltaNet y el formato es experimental en el ecosistema (tags `fp4-attention`, `dflash2`, `speculative-decoding`); no hay comparativas de calidad publicadas frente a los modelos originales.
- Se advierte en la model card de que las tarjetas RTX 20, GTX y RX 6000 son más lentas; Intel Arc y Windows on ARM no están soportados todavía.
- La cuantización NVFP4 puede introducir degradación de calidad respecto al modelo base sin cuantizar; no se han publicado evaluaciones que cuantifiquen esa degradación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gizai/Qwen3.8-27B-Gizlang-NV4
- Rama FP4 del repo: https://huggingface.co/vok-sh/Qwen3.8-27B-Vok-NV4/tree/fp4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Drafter DFlash-2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Motor Vok (GitHub): https://github.com/vok-sh/vok
- Documentación de formatos de pesos de Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Instalación de Vok: https://vok.sh/install
- Paquetes offline con SHA-256: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest
- Benchmark VokBench del modelo: https://bench.vok.sh/models/qwen3.8-27b
- Ejecución de benchmark en RTX 5090: https://bench.vok.sh/runs/run-01a2c11113081918ec7a
- Benchmarks LLM de VokBench: https://bench.vok.sh/llm
- Issue de soporte Intel Arc: https://github.com/vok-sh/vok/issues/14
- Plantilla para reportar errores: https://github.com/vok-sh/vok/issues/new?template=bug.yml
