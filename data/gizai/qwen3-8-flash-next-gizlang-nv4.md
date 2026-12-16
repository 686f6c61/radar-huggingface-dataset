# gizai/Qwen3.8-Flash-Next-Gizlang-NV4

## Resumen

Qwen3.8-Flash-Next-Gizlang-NV4 es un empaquetado del modelo Qwen3.8-Flash-Next (desarrollado originalmente por Qwen y cuantizado por NVIDIA en formato NVFP4) publicado por el usuario gizai bajo el formato propietario GizStack, pensado para ejecutarse con el motor de inferencia `giz serve` de Gizlang. Se trata de un modelo de lenguaje y vision de arquitectura MoE con 125.000 millones de parametros totales, 6.000 millones activos por token, 512 expertos por capa, una tabla de embeddings de n-gramas con hash de 51.000 millones de parametros y un drafter MTP nativo de 4.000 millones para decodificacion especulativa.

El modelo resuelve el problema de desplegar un MoE de gran tamano en una unica GPU de 96 GB (RTX PRO 6000) manteniendo los pesos 100% residentes en VRAM, o en una RTX 5090 de 32 GB mediante tiering automatico de expertos entre VRAM y RAM del host. Su relevancia radica en que ofrece rendimientos de hasta 255 tok/s en solitario y 1.253 tok/s agregados con 32 peticiones concurrentes en una sola GPU, ademas de soportar tool calling, agentes, MCP y APIs compatibles con OpenAI y Anthropic.

Es importante senalar que este repositorio no es un checkpoint estandar NVFP4, FP8 ni GGUF: vLLM, Transformers y llama.cpp no pueden cargarlo, y requiere el ecosistema `giz` (CLI open source Apache-2.0 y motor `@giz/llm` cerrado pero gratuito para uso comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con MTP (Multi-Token Prediction) para decodificacion especulativa; vision-language |
| Parametros totales | 125B (mas 51B en tabla de embeddings de n-gramas con hash y 4B en drafter MTP nativo) |
| Parametros activos | 6B por token, con 512 expertos por capa |
| Longitud de contexto | Configurable en despliegue: hasta 65.536 tokens con `--context 65536` (32K en configuracion tiered con RTX 5090) |
| Tipos de cuantizacion | FP4 (NVFP4), Q4_0 para la tabla de n-gramas, KV cache Q8/Q4 |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue |
| Licencia | NVIDIA Open Model License y Qwen Community License 1.0 (pesos); Apache-2.0 (toolchain `giz`); GizStack Inference Free License (motor `@giz/llm`, cerrado pero gratuito para uso comercial) |
| Formato de pesos | GizStack (formato propietario empaquetado como ramas de repositorio; no compatible con safetensors estandar, GGUF, NVFP4 ni FP8 convencionales) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de tipo Qwen3.8-Flash-Next con 125B de parametros totales y 6B activos por token, distribuidos en 512 expertos por capa. Sobre esa base, el modelo incorpora dos componentes adicionales destacables: una tabla de embeddings de n-gramas con hash de 51B de parametros (mapeada en Q4_0 para acceso desde GPU, 28,8 GB) y un drafter MTP nativo de 4B que habilita decodificacion especulativa sin modelo auxiliar externo. El pipeline es `image-text-to-text`, por lo que acepta entradas de imagen y texto.

Los pesos derivan de `nvidia/Qwen3.8-Flash-Next-NVFP4`, a su vez cuantizado desde `Qwen/Qwen3.8-Flash-Next`. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El empaquetado GizStack reorganiza los pesos en ramas de repositorio (`fp4` como rama `main`) y los prepara para el motor `giz serve`, que aplica tiering automatico de expertos entre VRAM y RAM del host cuando la GPU no puede alojar el modelo completo.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (los benchmarks verifican aritmetica exacta como gate de correccion).
- Vision-language: procesamiento de entradas de imagen y texto (`image-text-to-text`); el flag `--no-vision` permite desactivar la vision en despliegues con restricciones de VRAM.
- Tool calling y function calling con salida estricta validada mediante JSON schema (gate de correccion estricto en las pruebas publicadas).
- Soporte de agentes y razonamiento multi-paso, con benchmarks especificos de 32x agents y 16x agents.
- Compatibilidad con APIs de OpenAI y Anthropic, y soporte de MCP (Model Context Protocol).
- Capacidades multilingues en ingles, chino, coreano y japones.
- Decodificacion especulativa nativa mediante drafter MTP de 4B (hasta 255 tok/s en solitario en RTX PRO 6000).
- Contexto largo verificado con prueba needle-in-a-haystack de 15.000 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto configurable de hasta 65.536 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana; con 32 slots concurrentes en una RTX PRO 6000 alcanza 1.253 tok/s agregados.
- Generacion de codigo en produccion: soporta tool calling y salida JSON estricta, por lo que puede integrarse en pipelines de CI/CD y asistentes de IDE; en RTX PRO 6000 rinde 255,2 tok/s en carga de codigo con TTFT de 74 ms.
- Agentes autonomos multi-paso: la combinacion de MCP, compatibilidad OpenAI/Anthropic y decodificacion especulativa permite ejecutar enjambres de 32 agentes con 356 tok/s agregados y 1.852 tok/s de pico en una sola GPU.
- Analisis de documentos e imagenes: el pipeline image-text-to-text habilita extraccion de informacion de capturas, formularios o graficos combinada con razonamiento textual en un unico modelo.
- Servicio de inferencia self-hosted con privacidad total: el motor `giz serve` no envia datos fuera del equipo ni requiere cuenta, lo que lo hace adecuado para entornos con requisitos de soberania de datos.
- Despliegue en hardware consumer: con una RTX 5090 de 32 GB y 128 GB de RAM del host, el tiering automatico permite servir el modelo a 44-67 tok/s en solitario, suficiente para prototipado y uso personal.
- Procesamiento por lotes de JSON estructurado: la validacion estricta de esquema JSON y los 247,6 tok/s en solitario lo hacen apto para extraccion y transformacion de datos a gran escala.

## Benchmarks y rendimiento

Rendimiento medido en 1x NVIDIA RTX PRO 6000 Blackwell (96 GB GDDR7, 100% VRAM, MTP nativo, `--slots 32 --context 65536 --kv 8 --no-vision --draft mtp`):

| Carga | Concurrencia | tok/s solitario | tok/s agregado | tok/s pico | Prefill tok/s | TTFT (p50) |
|---|---:|---:|---:|---:|---:|---:|
| Codigo | 1 | 255,2 | 255,2 | 255,2 | — | 74 ms |
| JSON | 1 | 247,6 | 247,6 | 247,6 | — | 70 ms |
| Prosa | 1 | 237,4 | 237,4 | 237,4 | — | 138 ms |
| Chat | 1 | 229,6 | 229,6 | 229,6 | — | 64 ms |
| Prefill 2K | 1 | 163,6 | 163,6 | 163,6 | 6.753 | 408 ms (86 ms en caliente) |
| Prefill 16K | 1 | 141,6 | 141,6 | 141,6 | 8.317 | 2.692 ms (137 ms en caliente) |
| Paralelo 4x | 4 | 102,5 | 409,9 | 462 | — | 99 ms |
| Paralelo 8x | 8 | 74,7 | 597,8 | 818 | — | 93 ms |
| Paralelo 16x | 16 | 32,6 | 522,1 | 1.238 | — | 123 ms |
| Paralelo 32x | 32 | 39,2 | 1.253 | 2.608 | — | 208 ms |
| Agentes 32x | 32 | 11,1 | 356,0 | 1.852 | — | 434 ms |

Rendimiento medido en 1x NVIDIA GeForce RTX 5090 (32 GB GDDR7 + 108 GB RAM, tiering automatico, `--slots 16 --context 32768 --kv 4 --no-vision --drafts 0`):

| Carga | Concurrencia | tok/s solitario | tok/s agregado | tok/s pico | TTFT (p50) |
|---|---:|---:|---:|---:|---:|
| Prosa | 1 | 66,9 | 66,9 | 66,9 | 390 ms |
| Codigo | 1 | 54,4 | 54,4 | 54,4 | 385 ms |
| JSON | 1 | 52,8 | 52,8 | 52,8 | 406 ms |
| Chat | 1 | 44,1 | 44,1 | 44,1 | 531 ms |
| Paralelo 4x | 4 | 22,8 | 91,1 | 112 | 658 ms |
| Paralelo 16x | 16 | 5,2 | 83,5 | 115 | 747 ms |
| Agentes 16x | 16 | 4,5 | 71,9 | 115 | 2.995 ms |

Prefill en frio en RTX 5090 tiered: 804 tok/s en prompts de 2,7K (3.425 ms en frio, 112 ms en caliente) y 792 tok/s en prompts de 22,4K (28.256 ms en frio, 120 ms en caliente). Todas las ejecuciones superaron los tres gates de correccion dinamica (aritmetica exacta, JSON schema estricto y needle-in-a-haystack de 15K tokens).

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 96 GB para residencia completa en VRAM (RTX PRO 6000); 32 GB con tiering de expertos a RAM del host (RTX 5090).
- RAM del sistema: minimo 96 GB, recomendado 128 GB.
- Almacenamiento: descarga de 103,3 GB (96,2 GiB).
- GPU verificadas: 1x NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB GDDR7) y 1x NVIDIA GeForce RTX 5090 (32 GB GDDR7). El README menciona compatibilidad con H100 NVL y B200 en el arranque rapido, pero las mediciones publicadas son solo para las dos primeras.
- No cabe en GPUs consumer de menos de 32 GB.
- Despliegue: exclusivamente mediante `giz serve` (CLI `@gizai/cli`, instalable via npm o instaladores nativos para Linux, macOS y Windows). No es compatible con vLLM, Transformers ni llama.cpp.
- Latencia y throughput: ver tablas de benchmarks; TTFT p50 entre 64 y 138 ms en solitario en RTX PRO 6000, y entre 385 y 531 ms en RTX 5090 tiered.
- Consumo: 255-374 W en RTX PRO 6000; 146-176 W en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gizlang-NV4 | 125B totales / 6B activos (MoE) | Hasta 65.536 configurable | 255 tok/s solitario, 1.253 tok/s agregado (RTX PRO 6000) | NVIDIA Open Model License + Qwen Community License 1.0 | Solo via `giz serve` |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | Mismo modelo base | No disponible | No disponible | NVIDIA Open Model License | Checkpoint NVFP4 estandar |
| Qwen/Qwen3.8-Flash-Next | Mismo modelo base | No disponible | No disponible | Qwen Community License 1.0 | Checkpoint original |

No se dispone de datos de rendimiento de los checkpoints base en la informacion proporcionada, por lo que la comparativa cuantitativa se limita al empaquetado GizStack.

## Limitaciones y advertencias

- Formato propietario: los pesos no se cargan en vLLM, Transformers ni llama.cpp; el despliegue depende del motor `@giz/llm`, que es cerrado (aunque gratuito para uso comercial).
- Licencia dual: los pesos estan sujetos a la NVIDIA Open Model License y la Qwen Community License 1.0, con posibles restricciones para uso comercial que deben revisarse en el archivo LICENSE.
- Requisitos de memoria elevados: 96 GB de RAM del sistema como minimo y 103,3 GB de descarga.
- La vision viene desactivada en las configuraciones verificadas (`--no-vision`); no hay datos de rendimiento con vision activa.
- En RTX 5090 con tiering, el throughput cae a 44-67 tok/s en solitario y el TTFT en agentes 16x alcanza 2.995 ms, lo que limita su uso en produccion interactiva.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible; como todo modelo de lenguaje, requiere validacion en dominios sensibles.
- Cobertura de idiomas limitada a ingles, chino, coreano y japones; el rendimiento en castellano no esta documentado.
- El modelo tiene solo 32 descargas y 0 likes en Hugging Face, por lo que el ecosistema de validacion comunitaria es minimo.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-Gizlang-NV4
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentacion de formatos GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del motor de inferencia: https://gizstack.com/license#gizstack-inference
- GizBench (benchmarks): https://bench.gizstack.com/models/qwen3.8-flash-next
