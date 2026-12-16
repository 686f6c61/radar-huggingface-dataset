# gizai/Qwen3.8-Flash-Next-gizstack

## Resumen

Qwen3.8-Flash-Next-GizStack es un empaquetado del modelo MoE multimodal Qwen3.8-Flash-Next (125B parámetros totales, 6B activos por token) realizado por el usuario gizai para su propio runtime de inferencia, `giz serve`, distribuido a través de la herramienta de código abierto Gizlang (Apache-2.0). No es un checkpoint estándar en formato NVFP4, FP8 ni GGUF: emplea un formato propietario denominado gizstack, con pesos organizados como ramas del repositorio, y no puede cargarse con vLLM, Transformers ni llama.cpp.

El modelo base es `nvidia/Qwen3.8-Flash-Next-NVFP4`, derivado a su vez de `Qwen/Qwen3.8-Flash-Next`, y conserva las licencias NVIDIA Open Model License y Qwen Community License 1.0. Incluye una tabla de embeddings de n-gramas con hash de 51B parámetros y un drafter MTP nativo de 4B para decodificación especulativa. Su relevancia radica en que permite ejecutar un MoE de 125B con capacidades de visión y lenguaje en una única GPU de 96 GB (RTX PRO 6000) con decodificación especulativa nativa, o incluso en una RTX 5090 de 32 GB mediante tiering automático de expertos entre VRAM y RAM del host.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 512 expertos por capa, más tabla de embeddings de n-gramas con hash de 51B y drafter MTP de 4B |
| Parámetros totales | 125B (según model card; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `--context 65536`; también soporta 32.768) |
| Tipos de cuantización | FP4 (formato gizstack propietario); KV cache en Q8 o Q4; tabla de n-gramas en Q4_0 |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 (el modelo); Apache-2.0 (herramienta giz); GizStack Inference Free License, closed source (motor `@giz/llm`) |
| Formato de pesos | gizstack (formato propietario, ramas del repo: `fp4` en `main`); no compatible con safetensors estándar, GGUF, NVFP4 ni FP8 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 512 expertos por capa y 6B parámetros activos por token sobre un total de 125B. Incorpora dos componentes adicionales destacables: una tabla de embeddings de n-gramas con hash de 51B parámetros (mapeada en Q4_0, 28,8 GB, para acceso desde GPU) y un drafter MTP (Multi-Token Prediction) nativo de 4B que habilita decodificación especulativa sin modelo auxiliar externo. El modelo es multimodal (pipeline `image-text-to-text`), con soporte de visión aunque las configuraciones de benchmark lo desactivan con `--no-vision`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. Los pesos se convierten desde `nvidia/Qwen3.8-Flash-Next-NVFP4`, que a su vez deriva de `Qwen/Qwen3.8-Flash-Next`; el empaquetado gizstack reorganiza y cuantiza esos pesos para el runtime `giz serve`.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento y generación de código (validado con gates de corrección en aritmética exacta y esquemas JSON estrictos).
- Capacidades de visión y lenguaje (pipeline image-text-to-text), aunque desactivables con `--no-vision`.
- Decodificación especulativa nativa mediante MTP (drafter de 4B integrado).
- Soporte multilingüe: inglés, chino, coreano, japonés y otros idiomas.
- Compatibilidad con APIs OpenAI y Anthropic (tags `openai-compatible`, `anthropic-compatible`).
- Soporte de MCP (Model Context Protocol) para integración con herramientas y agentes.
- Modo agente y razonamiento multi-paso (benchmarks con 32 agentes concurrentes).
- Ejecución con tiering automático de expertos entre VRAM y RAM del host.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para historiales largos y documentación de producto, con TTFT de 64 ms en chat sobre RTX PRO 6000.
- Generación de código en producción: soporta tool calling vía APIs compatibles con OpenAI y Anthropic, y puede integrarse en pipelines de CI/CD con 255 tok/s en solitario y 1.253 tok/s agregados a 32 hilos de concurrencia.
- Agentes autónomos multi-paso: el soporte de MCP y la compatibilidad con APIs de agentes permiten desplegar 32 agentes concurrentes con 356 tok/s agregados y 1.852 tok/s de pico en una sola RTX PRO 6000.
- Procesamiento de documentos largos con visión: el pipeline image-text-to-text y el contexto de 65K permiten analizar documentos escaneados o capturas con texto extenso, aunque la visión debe habilitarse explícitamente.
- Servicio de inferencia JSON estructurado: los gates de corrección validan esquemas JSON estrictos, con 247,6 tok/s en solitario y TTFT de 70 ms, adecuado para extracción de datos y APIs de back-office.
- Despliegue en estación de trabajo con GPU consumer: con una RTX 5090 de 32 GB y 128 GB de RAM, el tiering automático permite servir el modelo a 44-67 tok/s en solitario, viable para prototipos y entornos de desarrollo.
- Razonamiento multilingüe: cubre inglés, chino, coreano y japonés, útil para soporte y análisis de contenido en esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia del runtime gizstack:

| Hardware | Workload | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | TTFT p50 |
|---|---|---:|---:|---:|---:|---:|
| RTX PRO 6000 (96 GB) | Code | 1 | 255,2 | 255,2 | 255,2 | 74 ms |
| RTX PRO 6000 (96 GB) | JSON | 1 | 247,6 | 247,6 | 247,6 | 70 ms |
| RTX PRO 6000 (96 GB) | Prose | 1 | 237,4 | 237,4 | 237,4 | 138 ms |
| RTX PRO 6000 (96 GB) | Chat | 1 | 229,6 | 229,6 | 229,6 | 64 ms |
| RTX PRO 6000 (96 GB) | 32× Parallel | 32 | 39,2 | 1.253 | 2.608 | 208 ms |
| RTX PRO 6000 (96 GB) | 32× Agents | 32 | 11,1 | 356,0 | 1.852 | 434 ms |
| RTX 5090 (32 GB, tiered) | Prose | 1 | 66,9 | 66,9 | 66,9 | 390 ms |
| RTX 5090 (32 GB, tiered) | Code | 1 | 54,4 | 54,4 | 54,4 | 385 ms |
| RTX 5090 (32 GB, tiered) | Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms |
| RTX 5090 (32 GB, tiered) | 16× Parallel | 16 | 5,2 | 83,5 | 115 | 747 ms |

Prefill en RTX PRO 6000: 6.753 tok/s en prompts de 2K y 8.317 tok/s en prompts de 16K. Prefill en RTX 5090 (tiered): 804 tok/s en prompts de 2,7K y 792 tok/s en prompts de 22,4K. Todos los runs superaron tres gates de corrección dinámica: aritmética exacta, esquema JSON estricto y needle-in-a-haystack de 15K tokens.

## Requisitos de hardware

- VRAM: 100% residente en una GPU de 96 GB (RTX PRO 6000 Blackwell, H100 NVL o B200). Con tiering automático de expertos entre VRAM y RAM del host, funciona en una RTX 5090 de 32 GB.
- RAM del sistema: mínimo 96 GB, recomendado 128 GB. Descarga de 103,3 GB (96,2 GiB).
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition (96 GB, verificado), RTX 5090 (32 GB, verificado con tiering), H100 NVL y B200 (mencionadas como compatibles).
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con tiering, a costa de latencia (TTFT de 385-531 ms en solitario).
- Opciones de despliegue: exclusivamente `giz serve` (CLI `@gizai/cli`, instalable vía npm o instaladores nativos para Linux, macOS y Windows). No compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. En RTX PRO 6000, TTFT de 64-138 ms en solitario y 255 tok/s de pico; en RTX 5090, TTFT de 385-531 ms y 44-67 tok/s en solitario.
- Consumo: 146-374 W según carga en RTX PRO 6000; 146-176 W en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack | 125B totales / 6B activos | 65.536 | NVIDIA Open Model License + Qwen Community License 1.0 | Solo `giz serve` (gizstack) | Hugging Face, 32 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales / 6B activos | no disponible | Qwen Community License 1.0 | Transformers, vLLM y otros | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales / 6B activos | no disponible | NVIDIA Open Model License | vLLM y runtimes compatibles con NVFP4 | Hugging Face |

La diferencia principal frente a los dos anteriores es el formato de pesos: gizstack ofrece decodificación especulativa MTP nativa y tiering automático, pero queda atado al runtime propietario `@giz/llm`. No se dispone de datos de benchmarks académicos para comparar rendimiento de calidad entre las tres variantes.

## Limitaciones y advertencias

- Formato propietario: los pesos gizstack no cargan en vLLM, Transformers ni llama.cpp; el despliegue depende del runtime `@giz/llm`, que es gratuito pero de código cerrado (GizStack Inference Free License).
- Licencias restrictivas: el modelo hereda NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar sus términos para uso comercial.
- Descarga y requisitos elevados: 103,3 GB de descarga y mínimo 96 GB de RAM del sistema.
- Rendimiento en GPU consumer: en RTX 5090 el throughput cae a 44-67 tok/s en solitario y 5,2 tok/s por hilo a 16 concurrentes, con TTFT de hasta 3 segundos en cargas de agentes.
- Visión desactivada en las configuraciones de benchmark: las mediciones publicadas usan `--no-vision`, por lo que el rendimiento con visión habilitada no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de alucinación; los gates de corrección solo cubren aritmética, JSON y needle-in-a-haystack.
- Sesgos: no se dispone de información sobre sesgos conocidos en la documentación proporcionada.
- Cobertura de idiomas limitada: inglés, chino, coreano y japonés; el español no figura entre los idiomas declarados.
- Recuento de parámetros no verificado: el tamaño de 125B proviene de la model card y el recuento del repo no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-gizstack
- Rama fp4: https://huggingface.co/gizai/Qwen3.8-Flash-Next-GizStack/tree/fp4
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentación de formatos gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- GizBench (benchmarks en vivo): https://bench.gizstack.com/models/qwen3.8-flash-next
