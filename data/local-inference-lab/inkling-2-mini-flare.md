# local-inference-lab/Inkling-2-Mini-FLARE

## Resumen

Inkling-2-Mini-FLARE es un paquete de inferencia precompilado y firmado para el modelo multimodal Inkling 2 Mini de Thinking Machines, publicado por local-inference-lab bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino una distribucion optimizada del modelo base `thinkingmachines/Inkling-2-Mini` (revision `ed40e7da625f594fc9c4990f5f66be24873c22d7`) preparada especificamente para Flare, el runtime de inferencia en Rust de NVIDIA para sistemas DGX y GPU locales.

El paquete incluye pesos cuantizados (NVFP4/MXFP8 con compresion de escalas CSF por experto), kernels CUDA compilados, grafos de ejecucion CUDA capturados y metadatos firmados. El modelo procesa texto e imagenes (torre de vision de 23 capas en BF16, hasta 4 imagenes concurrentes), admite hasta 1.048.576 tokens de contexto por peticion y soporta decodificacion especulativa DSpark con hasta 7 tokens draft.

Su relevancia radica en que ofrece un despliegue de alto rendimiento sin Python ni compilacion en tiempo de ejecucion, con verificacion de firmas antes de cargar y una API compatible con OpenAI en `/v1` bajo el nombre `inkling-2-mini`. La contrapartida es que el formato es propietario de Flare: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas MoE (kernel fusionado `b12x.moe.situ_moe`); torre de vision de 23 capas en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) por peticion |
| Tipos de cuantizacion | NVFP4, MXFP8; escalas de experto CSF con compresion inline de 16 filas sin scratch |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario Flare (pesos preparados, kernels CUDA compilados, grafos CUDA capturados, metadatos firmados); no compatible con safetensors, GGUF, vLLM, SGLang, llama.cpp ni Transformers |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de tipo image-text-to-text. La arquitectura combina un transformer con capas de mezcla de expertos (MoE) y una torre de vision de 23 capas en BF16 que acepta hasta 4 imagenes concurrentes. En la distribucion FLARE se emplean kernels fusionados `b12x.moe.situ_moe` con compresion de escalas CSF por experto (16 filas inline, sin memoria scratch) y cuantizacion NVFP4/MXFP8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable en esta distribucion es el uso de decodificacion especulativa DSpark con hasta 7 tokens draft, junto con kernels precompilados y grafos de ejecucion capturados que eliminan la compilacion en tiempo de ejecucion. El runtime verifica firmas del editor antes de cargar los pesos.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagenes).
- Procesamiento de hasta 4 imagenes concurrentes mediante torre de vision de 23 capas en BF16.
- Contexto de hasta 1.048.576 tokens por peticion, adecuado para documentos largos y conversaciones extensas.
- Decodificacion especulativa DSpark con hasta 7 tokens draft por paso.
- Servidor con API compatible con OpenAI en `/v1` bajo el nombre de modelo `inkling-2-mini`.
- Modo de razonamiento extendido (la model card menciona ejecuciones de codigo con 16.384 tokens de pensamiento y etiquetas think).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentacion de producto sin truncar. La API compatible con OpenAI facilita la integracion con orquestadores existentes.
- Analisis de documentos largos con imagenes: con 1M tokens de contexto y soporte de hasta 4 imagenes concurrentes, es adecuado para revisar contratos, informes o expedientes que combinan texto extenso y figuras o capturas.
- Generacion de codigo en produccion: la model card reporta ejecuciones de coding con 16.384 tokens de razonamiento y decodificacion especulativa; puede integrarse en pipelines de CI/CD mediante la API `/v1`, aunque no hay datos publicados de tool calling.
- Despliegue en estacion de trabajo local: en una RTX PRO 6000 Blackwell (96 GiB GDDR7) el paquete ocupa 18,52 GiB y alcanza 184,9 tok/s en decodificacion de un solo flujo, lo que permite servir asistencia de codigo o chat interno sin depender de la nube.
- Despliegue en DGX Spark: con 121 GiB de memoria unificada y 4.554 tok/s de prefill en frio, es viable para prototipos y entornos de desarrollo en ARM64 con latencia aceptable.
- Servicio de alto rendimiento con concurrencia: en gb202, con `--max-concurrency 32`, el rendimiento agregado llega a 1.971,1 tok/s, adecuado para servir a varios usuarios simultaneos en una sola GPU.
- Procesamiento por lotes de imagenes y texto: el prefill en frio de 9.146 tokens a 19.916 tok/s en gb202 permite ingerir documentos rapidamente antes de generar respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card indica explicitamente que no se ha ejecutado una evaluacion exhaustiva de precision sobre estos nucleos preparados. Si se publican mediciones de rendimiento del runtime:

| Metrica | gb202 (RTX PRO 6000 Blackwell) | gb10 (DGX Spark) |
|---|---|---|
| Decodificacion c=1 (512 tok prosa) | 184,9 tok/s (32,3 ms TTFT) | no disponible |
| Prefill en frio (9.146 tokens) | 19.916 tok/s (0,46 s TTFT) | 4.554 tok/s (2,01 s TTFT) |
| Decodificacion concurrente c=4 | 531,7 tok/s | 111,4 tok/s |
| Decodificacion concurrente c=8 | 828,9 tok/s | 190,7 tok/s |
| Decodificacion concurrente c=16 | 1.391,2 tok/s | no disponible |
| Decodificacion concurrente c=32 | 1.971,1 tok/s | no disponible |
| Coding con 16.384 tokens de pensamiento (c=1) | 253,23 tok/s (12,74 ms/paso, 3,23 tok/paso) | 69,10 tok/s (51,46 ms/paso, 3,55 tok/paso) |

## Requisitos de hardware

- VRAM: el paquete pesa 18,52 GiB en ambas revisiones (30 archivos de payload, todos los shards <= 2,98 GiB). La KV cache en FP8 en vivo ocupa 73,0 GiB en gb202 (3.655.680 tokens, C=32) y 83,8 GiB en gb10 (4.302.848 tokens, C=16, con reserva de 8G).
- GPU soportadas: NVIDIA RTX PRO 6000 Blackwell (SM120 / GB202, 96 GiB GDDR7) en Linux x86_64 o aarch64; NVIDIA DGX Spark (SM121 / GB10, 121 GiB de memoria unificada) en Linux ARM64.
- No cabe en GPU de consumo convencional: los requisitos minimos son una RTX PRO 6000 Blackwell o un DGX Spark; no hay soporte documentado para RTX 4090, A100 ni H100.
- Despliegue: exclusivamente mediante el runtime Flare (`flare download` y `flare run`), instalado desde `https://ppa.local-inference-lab.ai`. No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: segun las mediciones de la model card, 32,3 ms de TTFT en decodificacion c=1 en gb202, 0,46 s de TTFT en prefill de 9.146 tokens y hasta 1.971,1 tok/s agregados con 32 flujos concurrentes.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni benchmarks del modelo base `thinkingmachines/Inkling-2-Mini` en la informacion proporcionada, por lo que no es posible comparar con alternativas de la misma categoria sin inventar cifras.

| Modelo | Parametros | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| Inkling-2-Mini-FLARE | no disponible | 1.048.576 tokens | Apache 2.0 | Paquete Flare (solo runtime Flare) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Formato propietario: Transformers, vLLM, SGLang y llama.cpp no pueden cargar este paquete; solo funciona con el runtime Flare de NVIDIA.
- Hardware restringido: solo esta preparado para RTX PRO 6000 Blackwell (SM120/GB202) y DGX Spark (SM121/GB10); no hay revisiones para otras GPU.
- Sin evaluacion de precision publicada: la model card indica que no se ha ejecutado una evaluacion exhaustiva de accuracy sobre estos nucleos, por lo que el impacto de la cuantizacion NVFP4/MXFP8 en la calidad no esta medido.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un modelo de lenguaje generativo, debe asumirse el riesgo habitual y validar salidas en produccion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento en castellano.
- Tool calling y capacidades de agente: no documentadas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el runtime Flare y la infraestructura de firma anaden dependencias de despliegue que deben evaluarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente (creado el 3 de diciembre de 2026), sin validacion comunitaria.
- La KV cache en vivo puede consumir mas memoria que los propios pesos (73,0 GiB en gb202, 83,8 GiB en gb10), lo que limita el numero de flujos concurrentes en funcion de la memoria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/Inkling-2-Mini-FLARE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Instalacion del runtime: https://ppa.local-inference-lab.ai
- README de la revision gb202: https://huggingface.co/local-inference-lab/Inkling-2-Mini-FLARE/blob/gb202/README.md
- README de la revision gb10: https://huggingface.co/local-inference-lab/Inkling-2-Mini-FLARE/blob/gb10/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
