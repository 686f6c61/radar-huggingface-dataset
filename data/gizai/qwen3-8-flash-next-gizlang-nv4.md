# gizai/Qwen3.8-Flash-Next-Gizlang-NV4

## Resumen

Qwen3.8-Flash-Next-Gizlang-NV4 es un empaquetado en formato GizStack del modelo Qwen3.8-Flash-Next, realizado por el usuario gizai a partir de los pesos NVFP4 de NVIDIA y de los pesos originales de Qwen. Se trata de un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con 125.000 millones de parametros totales, 6.000 millones activos por token, 512 expertos por capa, una tabla de embeddings de n-gramas con hash de 51.000 millones de parametros y un drafter MTP nativo de 4.000 millones. Su pipeline es image-text-to-text y esta orientado a conversacion, agentes y uso multilingue.

El modelo no es un checkpoint estandar: el formato GizStack requiere el motor propietario `@giz/llm` y no puede cargarse con vLLM, Transformers ni llama.cpp. Su interes radica en que permite ejecutar un MoE de 125B en una sola GPU de 96 GB (RTX PRO 6000) con decodificacion especulativa MTP nativa, o incluso en una RTX 5090 de 32 GB mediante tiering automatico de expertos entre VRAM y RAM del host, con velocidades medidas de 255 tok/s en solitario y 1.253 tok/s agregados a 32 hilos en la RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 512 expertos por capa, MTP nativo y tabla de embeddings de n-gramas con hash |
| Parametros totales | 125B (mas 51B de tabla de n-gramas y 4B de drafter MTP) |
| Parametros activos | 6B por token |
| Longitud de contexto | Hasta 65.536 tokens (configuracion verificada con `--context 65536`); 32.768 en configuracion tiered |
| Tipos de cuantizacion | FP4 (NVFP4) y 8-bit; empaquetado GizStack con tabla Q4_0 |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | NVIDIA Open Model License y Qwen Community License 1.0 (el motor `@giz/llm` es gratuito pero de codigo cerrado) |
| Formato de pesos | GizStack (no compatible con safetensors estandar, GGUF, NVFP4 ni FP8) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 512 expertos por capa y 6.000 millones de parametros activos por token sobre un total de 125.000 millones. Incorpora una tabla de embeddings de n-gramas con hash de 51.000 millones de parametros, mapeada en Q4_0 (28,8 GB) para acceso desde GPU, y un drafter MTP nativo de 4.000 millones de parametros que habilita decodificacion especulativa. La cuantizacion de referencia es NVFP4 (FP4 de NVIDIA), con soporte adicional de 8-bit.

Los pesos derivan de `nvidia/Qwen3.8-Flash-Next-NVFP4`, a su vez basado en `Qwen/Qwen3.8-Flash-Next`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal del empaquetado es el tiering automatico de expertos entre VRAM y RAM fijada del host, que permite ejecutar el modelo en GPUs de 32 GB con penalizacion de latencia controlada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino, coreano, japones y otros idiomas.
- Vision-lenguaje (pipeline image-text-to-text), aunque las configuraciones verificadas de despliegue usan `--no-vision`.
- Razonamiento y generacion de codigo (workloads de codigo, JSON y prosa medidos en GizBench).
- Soporte de tool calling y function calling mediante interfaces compatibles con OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso, con integracion MCP (Model Context Protocol).
- Decodificacion especulativa nativa mediante MTP.
- Cumplimiento estricto de esquemas JSON y aritmetica exacta verificados en las pruebas de correccion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para historiales largos y documentacion de producto, con TTFT de 64 ms en chat en la RTX PRO 6000.
- Generacion de codigo en produccion: soporta tool calling y esquemas JSON estrictos, por lo que puede integrarse en pipelines de CI/CD como generador de parches o validador de salidas estructuradas.
- Agentes autonomos con MCP: la compatibilidad con OpenAI y Anthropic permite conectarlo a orquestadores existentes y exponer herramientas mediante MCP para tareas multi-paso.
- Procesamiento de documentos con vision: el pipeline image-text-to-text permite extraer informacion de imagenes y documentos, aunque las configuraciones verificadas desactivan la vision.
- Analisis de codigo y JSON a gran escala: con 1.253 tok/s agregados a 32 hilos en la RTX PRO 6000, es adecuado para procesamiento por lotes de repositorios o registros estructurados.
- Despliegue en estaciones de trabajo con una sola GPU: el tiering automatico permite servir el modelo en una RTX 5090 de 32 GB con 128 GB de RAM, util para prototipado y entornos de desarrollo sin cluster.
- Asistentes multilingues: cubre ingles, chino, coreano y japones, adecuado para productos con usuarios en esos mercados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia de GizBench en hardware verificado:

| Workload | GPU | Concurrencia | Solo tok/s | Agregado tok/s | TTFT p50 |
|---|---|---:|---:|---:|---:|
| Code | RTX PRO 6000 96 GB | 1 | 255,2 | 255,2 | 74 ms |
| JSON | RTX PRO 6000 96 GB | 1 | 247,6 | 247,6 | 70 ms |
| Prose | RTX PRO 6000 96 GB | 1 | 237,4 | 237,4 | 138 ms |
| Chat | RTX PRO 6000 96 GB | 1 | 229,6 | 229,6 | 64 ms |
| Parallel | RTX PRO 6000 96 GB | 32 | 39,2 | 1.253 | 208 ms |
| Agents | RTX PRO 6000 96 GB | 32 | 11,1 | 356,0 | 434 ms |
| Prose | RTX 5090 32 GB (tiered) | 1 | 66,9 | 66,9 | 390 ms |
| Code | RTX 5090 32 GB (tiered) | 1 | 54,4 | 54,4 | 385 ms |
| Parallel | RTX 5090 32 GB (tiered) | 16 | 5,2 | 83,5 | 747 ms |

Prefill medido: 6.753 tok/s en prompts de 2K y 8.317 tok/s en prompts de 16K en la RTX PRO 6000; 804 tok/s en prompts de 2,7K y 792 tok/s en prompts de 22,4K en la RTX 5090 con tiering. Todas las ejecuciones superaron tres puertas de correccion dinamica: aritmetica exacta, esquema JSON estricto y needle-in-a-haystack de 15K tokens.

## Requisitos de hardware

- VRAM: 96 GB para ejecucion 100% residente en VRAM (RTX PRO 6000); 32 GB con tiering automatico de expertos a RAM del host (RTX 5090).
- RAM del sistema: 96 GB minimo, 128 GB recomendado; la configuracion verificada en RTX 5090 uso 108 GB de RAM.
- Almacenamiento: descarga de 103,3 GB (96,2 GiB).
- GPUs recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB), H100 NVL, B200; RTX 5090 (32 GB) con tiering.
- Despliegue: exclusivamente mediante `giz serve` del CLI `@gizai/cli` (instalable via `npm install -g @gizai/cli` o instaladores nativos). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 255 tok/s en solitario y 1.253 tok/s agregados a 32 hilos en RTX PRO 6000; 66,9 tok/s en solitario y 83,5 tok/s agregados a 16 hilos en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gizlang-NV4 | 125B totales, 6B activos | 65.536 | NVIDIA Open Model License + Qwen Community License 1.0 | GizStack, solo `giz serve` |
| Qwen/Qwen3.8-Flash-Next (base) | 125B totales, 6B activos | no disponible | Qwen Community License 1.0 | Pesos originales, ecosistema estandar |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | 125B totales, 6B activos | no disponible | NVIDIA Open Model License | NVFP4, compatible con vLLM |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El formato GizStack no es estandar: vLLM, Transformers y llama.cpp no pueden cargarlo, lo que limita la portabilidad y obliga a usar el motor `@giz/llm`, que es gratuito pero de codigo cerrado.
- La licencia combina NVIDIA Open Model License y Qwen Community License 1.0; es necesario revisar ambas para uso comercial.
- Las configuraciones verificadas desactivan la vision (`--no-vision`), por lo que el rendimiento con imagenes no esta validado en los datos disponibles.
- El tiering en RTX 5090 reduce drasticamente el throughput (66,9 tok/s en solitario frente a 255,2 tok/s en RTX PRO 6000) y aumenta el TTFT a 390 ms.
- Requiere al menos 96 GB de RAM del sistema y 103,3 GB de descarga, lo que excluye equipos de gama media.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones academicas independientes.
- El modelo tiene solo 45 descargas y 0 likes, por lo que la validacion comunitaria es minima.
- Los datos de rendimiento proceden del propio autor (GizBench) y no de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-Gizlang-NV4
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentacion de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- GizBench: https://bench.gizstack.com/models/qwen3.8-flash-next
- Licencia GizStack Inference: https://gizstack.com/license#gizstack-inference
