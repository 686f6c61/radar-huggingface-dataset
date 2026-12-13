# gizai/Qwen3.8-Flash-Next-Gizlang-NV4

## Resumen

Qwen3.8-Flash-Next-Gizlang-NV4 es un empaquetado del modelo Qwen3.8-Flash-Next de Qwen (Alibaba) en formato NVFP4, convertido por el usuario gizai para su uso con la herramienta de inferencia `giz serve` de Gizlang. Se trata de un modelo de lenguaje y visión de arquitectura Mixture of Experts (MoE) con 125B parámetros totales y 6B activos por token, distribuidos en 512 expertos por capa, complementado con una tabla de embeddings de n-gramas hasheados de 51B parámetros y un módulo MTP (Multi-Token Prediction) de 4B. El objetivo del empaquetado es permitir ejecutar un modelo de este tamaño en una única GPU de consumo (RTX 5090 de 32 GB) mediante tiering automático de expertos entre VRAM y RAM del sistema, en lugar de requerir un clúster de 8× B200.

El modelo resuelve el problema de despliegue local de modelos MoE de gran escala con capacidades multimodales (image-text-to-text) y compatibilidad con APIs de OpenAI y Anthropic, incluyendo soporte MCP. Es relevante porque combina un modelo base de frontera con un runtime que prioriza la privacidad (cero telemetría, funcionamiento 100% offline) y la accesibilidad en hardware de consumo.

La ficha se basa exclusivamente en la información pública disponible en el repositorio de Hugging Face y la model card del autor. Muchos detalles técnicos del modelo base (datos de entrenamiento, benchmarks estándar, tipos de cuantización adicionales) no están disponibles en la información proporcionada y se indican como tal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 512 expertos por capa, más tabla de embeddings de n-gramas hasheados y módulo MTP |
| Parámetros totales | 71.152.096.320 (según safetensors); la model card declara 125B totales incluyendo la tabla de n-gramas y el módulo MTP |
| Parámetros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens (configuración verificada con `--context 65536`); 32.768 en la configuración por defecto verificada |
| Tipos de cuantización | NVFP4 (4 bits, formato NVIDIA); tabla de n-gramas en Q4_0; KV cache configurable (`--kv 4` u `--kv 8`) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | NVIDIA Open Model License (modelo); Qwen Community License 1.0 (base); toolchain Apache-2.0; motor de inferencia `@giz/llm` con GizInfer Free License (closed source, uso comercial permitido) |
| Formato de pesos | safetensors (conversión NVFP4); repositorio de 103,3 GB (96,2 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 512 expertos por capa y 6B parámetros activos por token sobre un total declarado de 125B. Incluye una innovación poco habitual: una tabla de embeddings de n-gramas hasheados de 51B parámetros, que actúa como memoria léxica o de secuencias, y un módulo MTP (Multi-Token Prediction) de 4B orientado a decodificación especulativa. El checkpoint empaquetado deriva de `nvidia/Qwen3.8-Flash-Next-NVFP4`, a su vez basado en `Qwen/Qwen3.8-Flash-Next`, y los pesos se han convertido a formato NVFP4 para su uso con el motor GizInfer.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El módulo MTP incluido (`mtp/model.safetensors`, 1,51 GB) permite decodificación especulativa nativa, aunque la model card indica que su uso (`--draft mtp`) es experimental y que las ejecuciones verificadas emplean decodificación autoregresiva pura (`--drafts 0`). La innovación principal del empaquetado es el tiering automático de expertos entre VRAM y RAM del host fijada (pinned host RAM), que permite servir el modelo en una sola RTX 5090.

## Capacidades

- Generación de texto conversacional y de prosa, con velocidades medidas de 66,9 tok/s en un solo flujo sobre RTX 5090.
- Generación de código, con 54,4 tok/s medidos en carga de código.
- Generación de JSON estructurado, con 52,8 tok/s y validación `exact_pass=1` en JSON estricto.
- Razonamiento aritmético verificado (`exact_pass=1` en pruebas aritméticas).
- Recuperación en contexto largo: needle-in-a-haystack de 15K tokens con `exact_pass=1`; prefill medido sobre prompts de 22,4K tokens.
- Capacidades de visión (pipeline image-text-to-text), aunque la configuración verificada usa `--no-vision`; el soporte multimodal está presente en el modelo base.
- Compatibilidad con APIs OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`), lo que permite integrarlo con Claude Code y otras herramientas.
- Soporte MCP (Model Context Protocol) según las etiquetas del repositorio.
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Concurrencia multi-slot: hasta 16 slots en RTX 5090 y 32 slots en GPUs de 96 GB+.
- Funcionamiento 100% offline, sin telemetría ni llamadas externas una vez cacheado el modelo.

## Casos de uso

- Asistente de código local con Claude Code: mediante el endpoint nativo Anthropic `/v1/messages`, se puede apuntar `ANTHROPIC_BASE_URL` al servidor local y usar el modelo con 54,4 tok/s en cargas de código, manteniendo el código en la máquina sin enviar datos a terceros.
- Generación de JSON estructurado en pipelines: la validación `exact_pass=1` en JSON estricto y la velocidad de 52,8 tok/s lo hacen adecuado para extracción de datos, formateo de respuestas de API y generación de configuraciones en producción local.
- Atención al cliente automatizada en local: con 16 slots concurrentes y 32K-64K de contexto, puede gestionar conversaciones multi-turno con historial largo en una sola RTX 5090, sin costes de API ni fuga de datos.
- Procesamiento de documentos largos: la ventana de 65.536 tokens y el rendimiento verificado en needle-in-a-haystack de 15K tokens permiten resumir y consultar contratos, informes o documentación técnica extensa.
- Agentes multi-paso con MCP: el soporte de MCP y la concurrencia de 16 agentes (71,9 tok/s agregados) permiten orquestar flujos de agentes que llaman a herramientas locales de forma privada.
- Análisis de imágenes en local: el pipeline image-text-to-text del modelo base permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas, aunque la configuración verificada desactiva visión y su rendimiento multimodal no está medido en la información disponible.
- Despliegue en entornos air-gapped: el funcionamiento offline con cero llamadas externas lo hace apto para organizaciones con requisitos de confidencialidad estrictos (sanidad, defensa, banca) que no pueden usar APIs en la nube.

## Benchmarks y rendimiento

Rendimiento medido en 1× NVIDIA GeForce RTX 5090 (32 GB GDDR7) + AMD EPYC 9655 de 47 núcleos + 108 GB de RAM, Ubuntu 24.04, CUDA sm_120, con `--slots 16 --context 32768 --kv 4 --no-vision --drafts 0`:

| Carga | Concurrencia | tok/s individual | tok/s agregado | tok/s pico | TTFT (p50) | Potencia |
|---|---:|---:|---:|---:|---:|---:|
| Prosa | 1 | 66,9 | 66,9 | 66,9 | 390 ms | 174 W |
| Código | 1 | 54,4 | 54,4 | 54,4 | 385 ms | 146 W |
| JSON | 1 | 52,8 | 52,8 | 52,8 | 406 ms | 176 W |
| Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms | 163 W |
| Paralelo 4× | 4 | 22,8 | 91,1 | 112 | 658 ms | 170 W |
| Paralelo 8× | 8 | 8,8 | 70,8 | 112 | 557 ms | 150 W |
| Paralelo 16× | 16 | 5,2 | 83,5 | 115 | 747 ms | 153 W |
| Agentes 16× | 16 | 4,5 | 71,9 | 115 | 2.995 ms | 146 W |

Prefill en frío (RTX 5090, pool KV de 248K a `--context 65536 --kv 4`): 804 tok/s en prompts de 2,7K tokens (3.425 ms en frío → 112 ms en caliente) y 792 tok/s en prompts de 22,4K tokens (28.256 ms en frío → 120 ms en caliente).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB en RTX 5090 con tiering de expertos a RAM del host; GPUs de 96 GB+ (RTX PRO 6000, H100 NVL, B200) permiten 32 slots y `--kv 8` sin tiering.
- RAM del sistema: 96 GB mínimo, 128 GB recomendado.
- Almacenamiento: 103,3 GB (96,2 GiB) de descarga.
- GPU verificada: 1× NVIDIA GeForce RTX 5090 (32 GB GDDR7); también soportado en GPUs de 96 GB+.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con 128 GB de RAM; no se indica compatibilidad con GPUs de menos de 32 GB.
- Despliegue: `giz serve` (Gizlang), instalable vía `npm install -g @gizai/cli` o instaladores nativos para Linux, macOS y Windows. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: TTFT p50 entre 385 y 747 ms en cargas individuales y paralelas; 2.995 ms en carga de agentes 16×.
- Throughput: hasta 115 tok/s pico agregado; 66,9 tok/s en un solo flujo de prosa.
- Consumo: entre 146 y 176 W medidos en RTX 5090.
- Prefill: 804 tok/s en prompts de 2,7K tokens y 792 tok/s en prompts de 22,4K tokens (en frío).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gizlang-NV4 | 125B (71,15B en safetensors) | 6B | 65.536 | NVIDIA Open Model License / Qwen Community 1.0 | Hugging Face, runtime Gizlang propietario |
| Qwen/Qwen3.8-Flash-Next (base) | 125B | 6B | no disponible | Qwen Community License 1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B | 6B | no disponible | NVIDIA Open Model License | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de la misma categoría, ni de especificaciones detalladas de alternativas como DeepSeek, Mixtral u otros MoE de escala similar. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La decodificación especulativa nativa con MTP (`--draft mtp`) es experimental; se recomienda `--drafts 0` para precisión en producción.
- El motor de inferencia `@giz/llm` es software propietario de código cerrado (GizInfer Free License), aunque gratuito para uso comercial; esto limita la auditabilidad del runtime.
- La licencia NVIDIA Open Model License y la Qwen Community License 1.0 imponen restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Requiere 96 GB+ de RAM del sistema, lo que excluye muchos equipos de consumo pese a caber en una RTX 5090.
- La configuración verificada desactiva la visión (`--no-vision`); el rendimiento multimodal no está medido en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas soportados limitados a en, zh, ko, ja y multilingüe; el rendimiento en castellano no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.
- El empaquetado depende de la herramienta `giz` y su ecosistema; no hay soporte documentado para vLLM, llama.cpp u otros runtimes estándar.
- El TTFT en cargas de agentes 16× (2.995 ms) puede ser elevado para aplicaciones interactivas sensibles a latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-Gizlang-NV4
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Toolchain Gizlang (GitHub): https://github.com/gizai/gizlang
- Licencia GizInfer: https://gizstack.com/license#gizinfer
- Instalador: https://gizstack.com/install
- GizBench (benchmarks en vivo): https://bench.gizstack.com/models/qwen3.8-flash-next
- Gráfica de rendimiento: https://gizstack.com/gizbench/qwen3.8-flash-next.svg
