# gizai/Qwen3.8-Flash-Next-gizstack

## Resumen

Qwen3.8-Flash-Next-gizstack es un empaquetado del modelo Qwen3.8-Flash-Next (125B parámetros totales, 6B activos por token en una arquitectura MoE con 512 expertos por capa, más una tabla de embeddings de n-gramas hasheados de 51B y un drafter MTP nativo de 4B) realizado por gizai para su runtime propietario `giz serve`, parte del ecosistema Gizlang/GizStack. No es un checkpoint estándar en formato NVFP4, FP8 o GGUF: vLLM, Transformers y llama.cpp no pueden cargarlo. Los pesos se convierten desde nvidia/Qwen3.8-Flash-Next-NVFP4, a su vez derivado de Qwen/Qwen3.8-Flash-Next.

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware de una sola GPU consumer o workstation, mediante tiering automático de expertos entre VRAM y RAM del host, en lugar de requerir un clúster de 8× B200. Según la model card, funciona 100% residente en VRAM en una RTX PRO 6000 de 96 GB con decodificación especulativa MTP nativa (255 tok/s en solitario, 1.253 tok/s agregados a 32 hilos paralelos), y escala hacia abajo a una RTX 5090 de 32 GB con 128 GB de RAM del sistema.

Es relevante ahora porque combina un modelo base multimodal de última generación con un formato de pesos optimizado para inferencia local de alta concurrencia, e incluye compatibilidad con APIs de OpenAI y Anthropic, además de MCP. La licencia es la NVIDIA Open Model License combinada con la Qwen Community License 1.0, y el motor de inferencia `@giz/llm` es gratuito pero de código cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos por capa, MTP (multi-token prediction) nativo y tabla de embeddings de n-gramas hasheados |
| Parametros totales | 125B (más 51B de tabla de embeddings n-gramas y 4B de drafter MTP) |
| Parametros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens en configuraciones verificadas (32.768 en RTX 5090 tiered) |
| Tipos de cuantizacion | FP4 (formato propietario gizstack, no compatible con NVFP4 estándar); KV cache Q8 o Q4 según configuración |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0 |
| Formato de pesos | gizstack (rama `fp4` como `main`); no compatible con safetensors estándar, GGUF ni NVFP4 de vLLM/Transformers/llama.cpp |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 512 expertos por capa y 6B parámetros activos por token sobre un total de 125B. Incorpora un drafter MTP (multi-token prediction) nativo de 4B que habilita decodificación especulativa sin modelo auxiliar externo, y una tabla de embeddings de n-gramas hasheados de 51B parámetros que se mapea en formato Q4_0 (28,8 GB) para acceso desde GPU. El modelo base es multimodal (pipeline image-text-to-text), con soporte de visión que puede desactivarse mediante el flag `--no-vision` en el runtime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. Los pesos de este paquete se convierten desde nvidia/Qwen3.8-Flash-Next-NVFP4, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. La innovación técnica destacable es el formato gizstack con tiering automático de expertos entre VRAM y RAM del host fijada (pinned), que permite ejecutar el modelo en GPUs de 32 GB con 128 GB de RAM del sistema, además de la decodificación especulativa MTP nativa integrada en el runtime.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 65.536 tokens en configuraciones verificadas.
- Razonamiento y generación de código: los benchmarks de GizBench incluyen cargas de trabajo de código con 255 tok/s en solitario en RTX PRO 6000.
- Generación de JSON estricto validada mediante gates de corrección dinámicos (schema JSON estricto).
- Aritmética exacta validada mediante gates de corrección (exact arithmetic).
- Recuperación en contexto largo: needle-in-a-haystack de 15K tokens superado en los runs verificados.
- Capacidades de visión (image-text-to-text), desactivables con `--no-vision`.
- Soporte de tool calling y function calling a través de la compatibilidad con APIs de OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso: los benchmarks incluyen cargas "32× Agents" y "16× Agents".
- Compatibilidad con MCP (Model Context Protocol).
- Multilingüe: inglés, chino, coreano, japonés y otros idiomas.
- Decodificación especulativa MTP nativa para acelerar la generación.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, suficiente para historiales largos y documentación de producto, con TTFT p50 de 64 ms en chat sobre RTX PRO 6000.
- Generación de código en producción: soporta tool calling y salida JSON estricta validada, lo que permite integrarlo en pipelines de CI/CD y asistentes de código con 255 tok/s en solitario.
- Agentes autónomos multi-paso: la compatibilidad con MCP y APIs de OpenAI/Anthropic permite conectarlo a herramientas externas; los benchmarks reportan 356 tok/s agregados en carga de 32 agentes concurrentes.
- Extracción de datos estructurados: la validación de schema JSON estricto y la aritmética exacta lo hacen adecuado para pipelines de parsing de documentos y generación de informes con formato fijo.
- Procesamiento de documentos con visión: al ser image-text-to-text, puede extraer información de imágenes y documentos escaneados, con la opción de desactivar visión para ahorrar VRAM.
- Despliegue en estación de trabajo única: con una RTX 5090 de 32 GB y 128 GB de RAM se obtienen 66,9 tok/s en prosa y 91,1 tok/s agregados a 4 hilos paralelos, viable para equipos de desarrollo sin clúster.
- Servicio de inferencia de alta concurrencia: en RTX PRO 6000 alcanza 1.253 tok/s agregados a 32 hilos paralelos y 2.608 tok/s de pico, adecuado para servir a múltiples usuarios simultáneos.
- Búsqueda semántica y RAG sobre corpus largos: el gate de needle-in-a-haystack de 15K tokens y el contexto de 65K permiten recuperación sobre documentos extensos.

## Benchmarks y rendimiento

Rendimiento medido en 1× NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, 100% VRAM residente + MTP nativo), `--slots 32 --context 65536 --kv 8 --no-vision --draft mtp`:

| Carga | Concurrencia | tok/s solitario | tok/s agregado | tok/s pico | Prefill tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Code | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| Prose | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms en caliente) | 255 W |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms en caliente) | 297 W |
| 4× Parallel | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| 8× Parallel | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| 16× Parallel | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms | 327 W |
| 32× Parallel (warm swarm) | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms | 374 W |
| 32× Agents | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms | 298 W |

Rendimiento medido en 1× NVIDIA GeForce RTX 5090 (32 GB GDDR7 + 108 GB RAM, tiering automático VRAM + RAM del host), `--slots 16 --context 32768 --kv 4 --no-vision --drafts 0`:

| Carga | Concurrencia | tok/s solitario | tok/s agregado | tok/s pico | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|
| Prose | 1 | 66,9 | 66,9 | 66,9 | 390 ms | 174 W |
| Code | 1 | 54,4 | 54,4 | 54,4 | 385 ms | 146 W |
| JSON | 1 | 52,8 | 52,8 | 52,8 | 406 ms | 176 W |
| Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms | 163 W |
| 4× Parallel | 4 | 22,8 | 91,1 | 112 | 658 ms | 170 W |
| 16× Parallel | 16 | 5,2 | 83,5 | 115 | 747 ms | 153 W |
| 16× Agents | 16 | 4,5 | 71,9 | 115 | 2.995 ms | 146 W |

Prefill en frío en RTX 5090 tiered: 804 tok/s en prompts de 2,7K (3.425 ms en frío → 112 ms en caliente) y 792 tok/s en prompts de 22,4K (28.256 ms en frío → 120 ms en caliente). Todos los runs superaron tres gates de corrección dinámicos: aritmética exacta, schema JSON estricto y needle-in-a-haystack de 15K tokens. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 96 GB para ejecución 100% residente en VRAM (RTX PRO 6000); 32 GB con tiering automático a RAM del host (RTX 5090).
- RAM del sistema: mínimo 96 GB, recomendado 128 GB.
- Descarga: 103,3 GB (96,2 GiB).
- GPUs verificadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) y NVIDIA GeForce RTX 5090 (32 GB). La model card menciona también H100 NVL y B200 como opciones de 96 GB, pero sin mediciones verificadas en la información disponible.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con tiering a RAM del host.
- Despliegue: exclusivamente mediante `giz serve` del runtime GizStack (`@giz/llm`, código cerrado, gratuito para uso comercial). No es compatible con vLLM, Transformers ni llama.cpp.
- Instalación: `npm install -g @gizai/cli` o instaladores nativos para Linux, macOS y Windows.
- Throughput: 255 tok/s en solitario y 1.253 tok/s agregados a 32 hilos en RTX PRO 6000; 66,9 tok/s en solitario en RTX 5090 tiered.
- Prefill: 8.317 tok/s en RTX PRO 6000 (16K); 804 tok/s en RTX 5090 tiered (2,7K).
- Potencia observada: 255-374 W en RTX PRO 6000; 146-176 W en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-gizstack | 125B (+51B n-gramas, +4B MTP) | 6B | 65.536 (verificado) | NVIDIA Open Model License + Qwen Community License 1.0 | gizstack, solo `giz serve` | Hugging Face (gizai) |
| Qwen/Qwen3.8-Flash-Next | 125B (según model card) | 6B | no disponible | Qwen Community License 1.0 | safetensors estándar | Hugging Face (Qwen) |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B (según model card) | 6B | no disponible | NVIDIA Open Model License | NVFP4, vLLM/TensorRT-LLM | Hugging Face (nvidia) |

La comparativa se limita a los modelos base y de cuantización de los que deriva este paquete, ya que no se dispone de datos de rendimiento de alternativas de la misma categoría en la información proporcionada. La ventaja diferencial de la versión gizstack es el tiering a RAM del host para GPUs de 32 GB y la decodificación especulativa MTP integrada; la desventaja es el bloqueo al runtime propietario `giz serve`.

## Limitaciones y advertencias

- Formato propietario: los pesos gizstack no cargan en vLLM, Transformers ni llama.cpp; el despliegue queda atado al runtime `giz serve` de GizStack.
- El motor de inferencia `@giz/llm` es de código cerrado (GizStack Inference Free License), aunque gratuito para uso comercial; solo la herramienta `giz` es Apache-2.0.
- Licencia combinada: NVIDIA Open Model License más Qwen Community License 1.0; es necesario revisar ambas para uso comercial y redistribución.
- Requisito de RAM del sistema elevado: mínimo 96 GB, recomendado 128 GB, incluso con GPU de 96 GB para el mapeo de la tabla de n-gramas.
- En RTX 5090 con tiering, el rendimiento cae notablemente: 5,2 tok/s en solitario a 16 hilos paralelos y TTFT de hasta 2.995 ms en cargas de agentes.
- El prefill en frío en RTX 5090 es lento para prompts largos: 28.256 ms para 22,4K tokens.
- Idiomas soportados limitados a en, zh, ko, ja y multilingüe; no se confirma soporte nativo de español.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación académica independiente en la información disponible.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La visión está desactivada en las configuraciones verificadas (`--no-vision`); su rendimiento con visión activa no está medido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-gizstack
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentación de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
- Benchmarks GizBench: https://bench.gizstack.com/models/qwen3.8-flash-next
- Gráfica de rendimiento: https://gizstack.com/gizbench/qwen3.8-flash-next.svg
