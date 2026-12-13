# gizai/Qwen3.8-Flash-Next-GizStack

## Resumen

Qwen3.8-Flash-Next-GizStack es un empaquetado del modelo Qwen3.8-Flash-Next (125B parámetros totales, 6B activos por token) realizado por el usuario gizai para su ejecución mediante `giz serve`, la herramienta de inferencia del proyecto Gizlang. El modelo original procede de Qwen y ha sido convertido desde la versión NVFP4 publicada por NVIDIA. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 512 expertos por capa, una tabla de embeddings n-gram con hash de 51B parámetros y un drafter MTP (Multi-Token Prediction) nativo de 4B para decodificación especulativa.

La relevancia de este paquete reside en su enfoque de despliegue: permite ejecutar un modelo de 125B parámetros de forma íntegra en VRAM en una única GPU RTX PRO 6000 de 96 GB, o con tiering automático entre GPU y RAM del host en una RTX 5090 de 32 GB, evitando la necesidad de clústeres de 8× B200. El formato de pesos es propietario (gizstack) y no es compatible con vLLM, Transformers ni llama.cpp.

El modelo soporta entrada image-text-to-text (vision-language), decodificación especulativa nativa, y ofrece APIs compatibles con OpenAI y Anthropic, además de soporte MCP. Está orientado a despliegues locales con requisitos de privacidad (sin envío de datos a servicios externos) y a escenarios de agentes y generación de código de alta concurrencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 512 expertos por capa, MTP drafter nativo, vision-language |
| Parámetros totales | 125B (más 51B de tabla de embeddings n-gram con hash y 4B de drafter MTP) |
| Parámetros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens (configuración verificada con `--context 65536`); 32.768 en configuración tiered de RTX 5090 |
| Tipos de cuantización | FP4 (origen NVFP4), KV cache Q8 y Q4; formato propietario gizstack (no GGUF, no NVFP4 estándar) |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | NVIDIA Open Model License + Qwen Community License 1.0; toolchain giz Apache-2.0; motor de inferencia `@giz/llm` closed source con GizStack Inference Free License (uso comercial permitido) |
| Formato de pesos | gizstack (formato propietario, branches por formato: `fp4` en `main`); safetensors como tag del repo |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura Mixture-of-Experts con 125B parámetros totales y 6B activos por token, distribuidos en 512 expertos por capa. Incorpora una tabla de embeddings n-gram con hash de 51B parámetros y un drafter MTP (Multi-Token Prediction) nativo de 4B que habilita decodificación especulativa sin modelo auxiliar externo. El paquete GizStack convierte los pesos desde el checkpoint NVFP4 de NVIDIA y los reorganiza en su formato propietario, mapeando la tabla n-gram Q4_0 (28,8 GB) para acceso desde GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable del paquete es el tiering automático de expertos entre VRAM y RAM del host fijada (pinned), que permite ejecutar el modelo en GPUs de 32 GB, junto con la decodificación especulativa MTP nativa que alcanza 255 tok/s en solitario en una RTX PRO 6000.

## Capacidades

- Generación de texto, razonamiento y código con decodificación especulativa MTP nativa.
- Procesamiento image-text-to-text (vision-language), aunque las configuraciones verificadas usan `--no-vision`.
- Soporte de tool calling y function calling mediante APIs compatibles con OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso, con soporte MCP (Model Context Protocol).
- Capacidades multilingües: inglés, chino, coreano, japonés y otros idiomas.
- Modo de decodificación especulativa con drafter MTP integrado (hasta 255 tok/s en solitario).
- Ejecución 100% local sin envío de datos a servicios externos.
- Soporte de alta concurrencia: hasta 32 slots paralelos con 1.253 tok/s agregados.

## Casos de uso

- Generación de código en producción: con 255 tok/s en solitario y soporte de tool calling, el modelo puede integrarse en pipelines de CI/CD para autocompletado, revisión de código y generación de tests, manteniendo los datos en infraestructura propia.
- Agentes autónomos multi-paso: el soporte MCP y las APIs compatibles con OpenAI/Anthropic permiten construir agentes que orquestan herramientas externas; la configuración de 32 agentes paralelos alcanza 356 tok/s agregados.
- Atención al cliente automatizada: la ventana de contexto de hasta 65.536 tokens permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia.
- Procesamiento de documentos con visión: la capacidad image-text-to-text permite extraer información de imágenes y documentos escaneados en flujos de digitalización.
- Análisis de código y documentación técnica en múltiples idiomas: el soporte de en, zh, ko y ja facilita la revisión de repositorios y documentación multilingüe.
- Despliegue en infraestructura de gama alta con una sola GPU: una RTX PRO 6000 de 96 GB ejecuta el modelo íntegramente en VRAM con MTP, adecuado para equipos que necesitan un LLM de 125B sin clúster.
- Inferencia con requisitos de privacidad: al ejecutarse 100% local sin envío de datos, es apto para entornos con datos sensibles que no pueden salir de la infraestructura propia.
- Servicio de generación JSON estructurada: la configuración verificada pasa gates de esquema JSON estricto con 247,6 tok/s en solitario, útil para APIs que requieren salidas estructuradas.

## Benchmarks y rendimiento

Rendimiento medido en 1× NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7, 100% VRAM, MTP nativo, `--slots 32 --context 65536 --kv 8 --no-vision --draft mtp`):

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | Prefill tok/s | TTFT p50 |
|---|---:|---:|---:|---:|---:|---:|
| 1× Code | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms |
| 1× JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms |
| 1× Prose | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms |
| 1× Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms |
| 4× Parallel | 4 | 102,5 | 409,9 | 462 | — | 99 ms |
| 8× Parallel | 8 | 74,7 | 597,8 | 818 | — | 93 ms |
| 16× Parallel | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms |
| 32× Parallel | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms |
| 32× Agents | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms |

Rendimiento medido en 1× NVIDIA GeForce RTX 5090 (32 GB GDDR7 + 108 GB RAM, tiering automático, `--slots 16 --context 32768 --kv 4 --no-vision --drafts 0`):

| Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | TTFT p50 |
|---|---:|---:|---:|---:|---:|
| 1× Prose | 1 | 66,9 | 66,9 | 66,9 | 390 ms |
| 1× Code | 1 | 54,4 | 54,4 | 54,4 | 385 ms |
| 1× JSON | 1 | 52,8 | 52,8 | 52,8 | 406 ms |
| 1× Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms |
| 4× Parallel | 4 | 22,8 | 91,1 | 112 | 658 ms |
| 16× Parallel | 16 | 5,2 | 83,5 | 115 | 747 ms |
| 16× Agents | 16 | 4,5 | 71,9 | 115 | 2.995 ms |

Prefill en frío en 1× RTX 5090: 804 tok/s en prompts de 2,7K y 792 tok/s en prompts de 22,4K.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM del sistema: mínimo 96 GB, recomendado 128 GB.
- Descarga: 103,3 GB (96,2 GiB).
- VRAM en RTX PRO 6000 (96 GB): 100% residente en VRAM con MTP nativo; 1,30M de pool KV Q8 y 28,8 GB de tabla n-gram Q4_0 mapeada para GPU.
- VRAM en RTX 5090 (32 GB): tiering automático de expertos entre GPU y RAM del host fijada; requiere 108 GB de RAM del sistema.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), H100 NVL, B200 para ejecución 100% en VRAM; RTX 5090 (32 GB) para modo tiered.
- No cabe en GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: exclusivamente `giz serve` (Gizlang); no compatible con vLLM, Transformers ni llama.cpp.
- Latencia: TTFT p50 de 64-138 ms en RTX PRO 6000 en solitario; 385-531 ms en RTX 5090 tiered.
- Throughput: 255 tok/s en solitario (Code) en RTX PRO 6000; 66,9 tok/s (Prose) en RTX 5090 tiered.
- Consumo: 255-374 W en RTX PRO 6000; 146-176 W en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GizStack | 125B (+51B n-gram +4B MTP) | 6B | 65.536 | NVIDIA Open Model + Qwen Community 1.0 | Hugging Face (formato gizstack) |
| Qwen/Qwen3.8-Flash-Next | 125B | 6B | no disponible | Qwen Community License 1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B | 6B | no disponible | NVIDIA Open Model License | Hugging Face (NVFP4) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento entre estas variantes. La diferencia principal entre ellas es el formato de pesos y el motor de inferencia: el paquete GizStack solo funciona con `giz serve`, mientras que las versiones de Qwen y NVIDIA son compatibles con ecosistemas estándar.

## Limitaciones y advertencias

- El formato gizstack es propietario: no se puede cargar con vLLM, Transformers ni llama.cpp, lo que limita la portabilidad y ata el despliegue a la herramienta `giz serve`.
- El motor de inferencia `@giz/llm` es closed source, aunque gratuito para uso comercial; esto impide auditoría del código de inferencia.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto: la configuración verificada en RTX 5090 tiered se limita a 32.768 tokens; la de 65.536 requiere mayor VRAM o configuración específica.
- Idiomas: soporte declarado para en, zh, ko, ja y multilingual; no se especifica cobertura para español.
- Licencia: sujeta a NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar los términos para uso comercial.
- Requisitos de hardware elevados: mínimo 96 GB de RAM del sistema y 103,3 GB de descarga; no apto para equipos de consumo convencionales.
- Las configuraciones verificadas usan `--no-vision`, por lo que el rendimiento con visión no está validado en los benchmarks publicados.
- El recuento de parámetros no está verificado por el autor del paquete; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- [Hugging Face: gizai/Qwen3.8-Flash-Next-GizStack](https://huggingface.co/gizai/Qwen3.8-Flash-Next-GizStack)
- [Modelo base NVIDIA: nvidia/Qwen3.8-Flash-Next-NVFP4](https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4)
- [Modelo base Qwen: Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- [Repositorio Gizlang](https://github.com/gizai/gizlang)
- [Documentación de formatos GizStack](https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format)
- [Licencia GizStack Inference](https://gizstack.com/license#gizstack-inference)
- [GizBench: benchmarks de Qwen3.8-Flash-Next](https://bench.gizstack.com/models/qwen3.8-flash-next)
