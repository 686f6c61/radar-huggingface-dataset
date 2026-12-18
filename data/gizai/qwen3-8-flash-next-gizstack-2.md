# gizai/Qwen3.8-Flash-Next-GizStack

## Resumen

Qwen3.8-Flash-Next-GizStack es un empaquetado del modelo Qwen3.8-Flash-Next (125B parámetros totales, 6B activos por token, arquitectura MoE con 512 expertos por capa) distribuido por el usuario `gizai` en formato propietario GizStack, pensado para su ejecución con la herramienta `giz serve` de Gizlang. No es un checkpoint estándar NVFP4, FP8 ni GGUF: vLLM, Transformers y llama.cpp no pueden cargarlo. Los pesos se convierten a partir de `nvidia/Qwen3.8-Flash-Next-NVFP4`, que a su vez deriva de `Qwen/Qwen3.8-Flash-Next`.

El paquete incorpora un cabezal de embeddings de n-gramas con hash de 51B parámetros y un drafter MTP nativo de 4B para decodificación especulativa. Su propuesta principal es ejecutar el modelo 100% residente en VRAM en una única GPU RTX PRO 6000 de 96 GB, o escalar hacia abajo a una RTX 5090 de 32 GB mediante tiering automático de expertos entre GPU y RAM del host fijada (pinned). El repositorio ocupa 103,3 GB y requiere al menos 96 GB de RAM de sistema (128 GB recomendados).

La relevancia actual reside en que permite servir un MoE de 125B con decodificación especulativa nativa en hardware de estación de trabajo, sin necesidad de un clúster de 8× B200, y con soporte de visión, tool calling y compatibilidad con APIs de OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con 512 expertos por capa, más tabla de embeddings de n-gramas con hash y drafter MTP |
| Parametros totales | 125B (más 51B de tabla de embeddings n-gramas y 4B de drafter MTP) |
| Parametros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens (configurado con `--context 65536`); 32.768 en la configuración verificada para RTX 5090 |
| Tipos de cuantizacion | FP4 (formato GizStack, rama `fp4`/`main`); KV cache en Q8 o Q4 según configuración; tabla n-gramas en Q4_0 |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), multilingüe |
| Licencia | NVIDIA Open Model License y Qwen Community License 1.0 (los pesos); GizStack Inference Free License (motor de inferencia, gratuito para uso comercial pero de código cerrado); `giz` toolchain Apache-2.0 |
| Formato de pesos | GizStack (formato propietario de Gizlang, no estándar; ramas por formato: `fp4` en `main`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 125B parámetros totales y 6B activos por token, distribuidos en 512 expertos por capa. Adicionalmente incorpora una tabla de embeddings de n-gramas con hash de 51B parámetros (mapeada en Q4_0 para acceso desde GPU) y un drafter MTP (multi-token prediction) nativo de 4B que habilita decodificación especulativa sin un modelo draft separado. El modelo base es multimodal (image-text-to-text), con soporte de visión que puede desactivarse mediante `--no-vision`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paquete GizStack no reentrena el modelo: convierte los pesos desde `nvidia/Qwen3.8-Flash-Next-NVFP4` al formato propietario GizStack y añade la infraestructura de inferencia (decodificación especulativa MTP, tiering de expertos GPU/RAM, KV cache configurable, soporte de APIs compatibles con OpenAI y Anthropic, y MCP).

## Capacidades

- Generación de texto, razonamiento y conversación multi-turno.
- Capacidad de visión (image-text-to-text), desactivable con `--no-vision` para liberar VRAM.
- Soporte de tool calling y function calling (compatibilidad declarada con APIs de OpenAI y Anthropic).
- Soporte de agentes y razonamiento multi-paso (MCP, flujos de agentes con concurrencia).
- Capacidades multilingües: inglés, chino, coreano, japonés y multilingüe general.
- Decodificación especulativa nativa mediante drafter MTP de 4B.
- Compatibilidad con protocolo MCP (Model Context Protocol).
- Modo de concurrencia alta: hasta 32 slots en RTX PRO 6000 y 16 en RTX 5090.
- KV cache configurable en Q8 o Q4.

## Casos de uso

- **Servicio de chat y asistencia en producción con API compatible con OpenAI/Anthropic**: el modelo puede exponerse mediante `giz serve` con 32 slots y 65.536 tokens de contexto en una RTX PRO 6000, gestionando conversaciones multi-turno con TTFT de 64-138 ms en carga individual y 208 ms a 32 concurrentes.
- **Generación de código en pipelines de CI/CD**: con tool calling y compatibilidad con APIs estándar, puede integrarse como backend de agentes de código; en la configuración verificada rinde 255 tok/s en carga de código individual (RTX PRO 6000) y 54 tok/s en RTX 5090 con tiering.
- **Agentes autónomos multi-paso**: el soporte de MCP y de APIs compatibles con Anthropic/OpenAI permite orquestar agentes con llamadas a herramientas; la carga de 32 agentes concurrentes alcanza 356 tok/s agregados y 1.852 tok/s pico en RTX PRO 6000.
- **Procesamiento de documentos con visión**: al ser un modelo image-text-to-text, puede extraer información de imágenes y documentos; la visión se puede desactivar cuando no se necesita para ahorrar VRAM.
- **Atención al cliente automatizada multilingüe**: con soporte de inglés, chino, coreano, japonés y multilingüe general, y ventana de hasta 65.536 tokens, puede mantener conversaciones largas con historial extenso.
- **Generación estructurada (JSON)**: la carga de JSON verificada rinde 247,6 tok/s en RTX PRO 6000 y 52,8 tok/s en RTX 5090, con validación de esquema JSON estricto en las pruebas de corrección.
- **Despliegue en estación de trabajo con una sola GPU consumer de gama alta**: mediante tiering automático de expertos entre VRAM y RAM del host, un MoE de 125B puede servirse en una RTX 5090 de 32 GB con 128 GB de RAM de sistema, a 44-67 tok/s en carga individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones de inferencia (GizBench) en hardware verificado:

**1× NVIDIA RTX PRO 6000 (96 GB GDDR7), 100% VRAM + MTP, `--slots 32 --context 65536 --kv 8`**

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Código | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms | 296 W |
| JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms | 284 W |
| Prosa | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms | 299 W |
| Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms | 304 W |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms en caliente) | 255 W |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms en caliente) | 297 W |
| Paralelo 4× | 4 | 102,5 | 409,9 | 462 | — | 99 ms | 365 W |
| Paralelo 8× | 8 | 74,7 | 597,8 | 818 | — | 93 ms | 329 W |
| Paralelo 16× | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms | 327 W |
| Paralelo 32× | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms | 374 W |
| Agentes 32× | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms | 298 W |

**1× NVIDIA RTX 5090 (32 GB GDDR7 + 108 GB RAM), tiering GPU/RAM, `--slots 16 --context 32768 --kv 4`**

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | TTFT p50 | Potencia |
|---|---:|---:|---:|---:|---:|---:|
| Prosa | 1 | 66,9 | 66,9 | 66,9 | 390 ms | 174 W |
| Código | 1 | 54,4 | 54,4 | 54,4 | 385 ms | 146 W |
| JSON | 1 | 52,8 | 52,8 | 52,8 | 406 ms | 176 W |
| Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms | 163 W |
| Paralelo 4× | 4 | 22,8 | 91,1 | 112 | 658 ms | 170 W |
| Paralelo 16× | 16 | 5,2 | 83,5 | 115 | 747 ms | 153 W |
| Agentes 16× | 16 | 4,5 | 71,9 | 115 | 2.995 ms | 146 W |

Prefill en frío en RTX 5090 con tiering: 804 tok/s en prompts de 2,7K (3.425 ms en frío, 112 ms en caliente) y 792 tok/s en prompts de 22,4K (28.256 ms en frío, 120 ms en caliente). Todas las ejecuciones superaron tres puertas de corrección dinámica (`exact_pass=1`): aritmética exacta, esquema JSON estricto y needle-in-a-haystack de 15K tokens.

## Requisitos de hardware

- **VRAM**: 96 GB para ejecución 100% en VRAM (RTX PRO 6000, H100 NVL, B200 según la documentación); 32 GB con tiering automático GPU + RAM del host fijada (RTX 5090).
- **RAM de sistema**: mínimo 96 GB, recomendado 128 GB.
- **Almacenamiento**: 103,3 GB (96,2 GiB) de descarga.
- **GPU recomendadas**: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7) verificada; NVIDIA GeForce RTX 5090 (32 GB GDDR7) verificada con tiering; la documentación menciona H100 NVL y B200 como opciones de 96 GB.
- **¿Cabe en GPU consumer?**: sí, en RTX 5090 de 32 GB mediante tiering de expertos, con 44-67 tok/s en carga individual.
- **Opciones de despliegue**: exclusivamente `giz serve` de Gizlang (`npm install -g @gizai/cli` o instaladores nativos para Linux, macOS y Windows). vLLM, Transformers y llama.cpp no son compatibles con este formato.
- **Latencia y throughput**: TTFT p50 de 64-138 ms en RTX PRO 6000 (carga individual) y 385-531 ms en RTX 5090; throughput de hasta 255 tok/s individual y 2.608 tok/s pico en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack | 125B totales, 6B activos (MoE) | hasta 65.536 | NVIDIA Open Model License + Qwen Community License 1.0 | GizStack (solo `giz serve`) |
| Qwen/Qwen3.8-Flash-Next | 125B totales, 6B activos (MoE) | no disponible | Qwen Community License 1.0 | safetensors estándar |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales, 6B activos (MoE) | no disponible | NVIDIA Open Model License | NVFP4 (checkpoint estándar) |

Los tres modelos comparten arquitectura y pesos base; las diferencias son el formato de empaquetado, el motor de inferencia y las mediciones de rendimiento específicas del paquete GizStack. No se dispone de datos de benchmarks académicos para comparar el rendimiento de calidad entre ellos.

## Limitaciones y advertencias

- **Formato propietario**: no es un checkpoint NVFP4, FP8 ni GGUF estándar; vLLM, Transformers y llama.cpp no pueden cargarlo. El despliegue queda ligado a `giz serve`.
- **Motor de inferencia de código cerrado**: aunque el toolchain `giz` es Apache-2.0, el motor `@giz/llm` es gratuito para uso comercial pero de código cerrado (GizStack Inference Free License), lo que limita la auditoría y la portabilidad.
- **Requisitos de memoria elevados**: mínimo 96 GB de RAM de sistema; 103,3 GB de descarga; 96 GB de VRAM para ejecución completa sin tiering.
- **Licencias duales**: los pesos están sujetos a NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar ambas para uso comercial.
- **Sesgos y alucinaciones**: no se proporciona información específica sobre sesgos conocidos ni tasas de alucinación del modelo base.
- **Cobertura de idiomas**: la model card lista inglés, chino, coreano, japonés y multilingüe; el rendimiento en otros idiomas no está documentado.
- **Concurrencia degradada en tiering**: en RTX 5090 con tiering, la concurrencia 16× cae a 5,2 tok/s por slot y el TTFT de agentes alcanza 2.995 ms p50.
- **Visión desactivada en las configuraciones verificadas**: las mediciones de rendimiento se realizaron con `--no-vision`; el coste de activar la visión no está documentado.
- **Poca adopción**: 45 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- [Hugging Face: gizai/Qwen3.8-Flash-Next-GizStack](https://huggingface.co/gizai/Qwen3.8-Flash-Next-GizStack)
- [Rama fp4](https://huggingface.co/gizai/Qwen3.8-Flash-Next-GizStack/tree/fp4)
- [Modelo base: nvidia/Qwen3.8-Flash-Next-NVFP4](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4)
- [Modelo base: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Documentación del formato GizStack](https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format)
- [Licencia GizStack Inference](https://gizstack.com/license#gizstack-inference)
- [Repositorio Gizlang](https://github.com/gizai/gizlang)
- [GizBench: Qwen3.8-Flash-Next](https://bench.gizstack.com/models/qwen3.8-flash-next)
- [Gráfica de rendimiento GizStack](https://gizstack.com/gizbench/qwen3.8-flash-next.svg)
