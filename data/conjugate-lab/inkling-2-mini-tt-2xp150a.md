# conjugate-lab/Inkling-2-Mini-TT-2xP150a

## Resumen

Inkling-2-Mini-TT-2xP150a es un runtime TTNN completo para ejecutar el modelo thinkingmachines/Inkling-2-Mini sobre tarjetas Tenstorrent Blackhole P150a, publicado por el laboratorio comunitario conjugate-lab. No se trata de un checkpoint de pesos al uso, sino de un paquete de codigo que incluye el motor TTNN 0.82, kernels personalizados para el silicio Blackhole, el plugin de configuracion de vLLM y los scripts de exportacion de pesos. El modelo subyacente es un transformer MoE de 26,4B parametros totales con 3,4B activos, 24 capas (con las capas 8 a 15 repetidas, lo que da 48 aplicaciones por token) y un contexto nativo de 1.048.576 tokens.

La relevancia de esta publicacion radica en que demuestra la viabilidad de servir un modelo multimodal de contexto millonario sobre aceleradores no-GPU con paralelismo tensorial (TP=2) y paralelismo de datos (DP=2), alcanzando hasta 32 usuarios concurrentes manteniendo el millon de tokens de contexto por peticion. Incorpora decodificacion especulativa con el drafter de bloque de 3 capas del propio checkpoint, soporte de vision con un ViT de 23 capas ejecutado en dispositivo y tool calling nativo compatible con la API de OpenAI.

La licencia es Apache-2.0 y el despliegue se realiza a traves de vllm-tt-plugin con la API compatible de OpenAI. Es una release comunitaria, no oficial de Thinking Machines Lab ni de Tenstorrent, y requiere hardware Blackhole P150a, por lo que no es ejecutable en GPU convencionales ni en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas (layers 8-15 looped), atencion completa en capas 5/11/17/23 y ventanas deslizantes de 1.024 tokens en el resto |
| Parametros totales | 26,4B (modelo base Inkling-2-Mini) |
| Parametros activos | 3,4B (MoE top-8 sobre 128 expertos por capa) |
| Longitud de contexto | 1.048.576 tokens nativos por peticion |
| Tipos de cuantizacion | BFP8 (variante quality), GPTQ BFP4 hibrido (speed+, capas 0-19) y GPTQ BFP4 completo (speed); KV cache BFP8; ViT BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | TTNN runtime propio (no safetensors ni GGUF); exportacion desde checkpoint HF via reference/export_hf_layers.py; paquete GPTQ BFP4 de Lottolabs para variantes speed |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 24 capas fisicas, de las cuales las capas 8 a 15 se aplican dos veces (48 aplicaciones por token). Cada capa contiene un MoE de 128 expertos con enrutamiento top-8. La atencion es hibrida: capas 5, 11, 17 y 23 usan atencion completa, mientras que el resto emplea ventanas deslizantes de 1.024 tokens. Esta combinacion permite alcanzar un contexto nativo de 1.048.576 tokens con un coste de memoria controlado. El modelo incluye un drafter de bloque de 3 capas (mtp.safetensors) para decodificacion especulativa y una torre de vision de 23 capas ViT con merger 2x2 (318,3M parametros).

El runtime TTNN implementado por conjugate-lab incluye decodificacion completamente trazada con fusion de glue en la capa 0 (PRO=3, MSG, FIN), prefetch de atencion persistente en L1, FusedMoE con balanceo de bancos, argmax fusionado de 32 filas en el LM head, trazas especulativas fusionadas context+draft, FlashPrefill cacheado con CommonArgsProgram, muestreo en dispositivo, scheduling asincrono y prefill troceado y batcheado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento configurable (reasoning_effort).
- Procesamiento multimodal image-text-to-text: ViT de 23 capas en dispositivo Blackhole, API image_url de OpenAI, preprocesado con PIL puro sin torchvision.
- Tool calling nativo compatible con OpenAI mediante el parser --tool-call-parser inkling.
- Decodificacion especulativa con el drafter de bloque del checkpoint, bit-identica a greedy en 7/7 casos.
- Servicio multiusuario: hasta 32 peticiones concurrentes en TP=2 con pool compartido de 1M de contexto por capa de atencion completa.
- Soporte DP=2 con router prefix-sticky y alias virtuales (inkling-fast, inkling-code, inkling-deep) para subagentes paralelos.
- Capacidades multilingues: no disponible.
- Cache de embeddings multimodal LRU de 16 entradas en host y PrefixCache multimodal sin colisiones.

## Casos de uso

- Servicio de subagentes de codigo en local: con DP=2 y los alias inkling-fast, inkling-code e inkling-deep, el modelo puede atender varios subagentes de programacion en paralelo sobre dos tarjetas P150a, con tool calling nativo y contexto de un millon de tokens para mantener el estado del repositorio completo.
- Analisis de documentos extensos con imagenes: la ventana de 1.048.576 tokens y el ViT en dispositivo permiten procesar informes con graficos, tablas escaneadas y texto largo en una sola peticion, usando la API image_url sin dependencias de torchvision.
- Atencion al cliente multiusuario: el pool compartido de contexto de 1M por capa de atencion completa y las 32 peticiones concurrentes en TP=2 permiten gestionar conversaciones multi-turno de muchos usuarios con historial largo en un unico servidor Blackhole.
- Razonamiento matematico y cientifico: la variante quality mantiene una concordancia top-1 de 0,990 en prefill y 1,000 en decodificacion teacher-forced sobre AIME24, adecuada para pipelines de resolucion de problemas con verificacion.
- Despliegue en infraestructura no-GPU: organizaciones con aceleradores Tenstorrent Blackhole pueden servir un modelo multimodal de 26,4B con vLLM y API OpenAI sin depender de A100/H100, reduciendo el coste energetico por token.
- Investigacion en decodificacion especulativa: el runtime incluye trazas fusionadas context+draft y el drafter del checkpoint, lo que permite medir aceleraciones y validar bit-identidad frente a greedy en entornos controlados.
- Procesamiento batch de imagenes y texto: el prefill troceado y batcheado junto con el cache LRU de embeddings permite clasificar o resumir lotes de imagenes con texto asociado en un solo nodo de dos tarjetas.

## Benchmarks y rendimiento

Concordancia con el modelo upstream (teacher forcing en dispositivo contra referencia CPU, umbral top-1 >= 0,90 y top-5 >= 0,98):

| Referencia | quality (TP=2) top-1 / top-5 | speed+ (TP=1) top-1 / top-5 | speed (TP=2) top-1 / top-5 |
|---|---|---|---|
| AIME24 chat, prefill (100 posiciones) | 0,990 / 1,000 | no disponible | 0,980 / 1,000 |
| AIME24 chat, decodificacion teacher-forced (100 tokens) | 1,000 / 1,000 | no disponible | 0,980 / 1,000 |
| Texto natural (libro de dominio publico, 1.500 tokens) | 0,973 / 1,000 | 0,951 / 0,999 | 0,947 / 0,999 |
| Multimodal image_llama.pt (320x320, ViT BF16 TTNN) | 0,962 top-1 / 0,989 top-5 / 24/24 decodificacion exacta | no disponible | no disponible |

Resultados de lm-evaluation-harness 0.4.13 a traves del servidor vLLM (chat template, greedy, reasoning_effort low, hasta 3.072 tokens de salida, 32 peticiones concurrentes, subconjuntos fijos de 256 preguntas): la model card trunca la tabla de resultados en el texto proporcionado, por lo que no se dispone de las cifras completas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- Hardware obligatorio: tarjetas Tenstorrent Blackhole P150a (una o dos). No es ejecutable en GPU NVIDIA/AMD ni en CPU convencional como checkpoint estandar.
- VRAM/memoria: no aplica VRAM; el ViT ocupa 624 MB por tarjeta en BF16 o 342 MB en bf8 opcional. El resto de pesos se distribuye segun la variante de precision y el modo TP/DP.
- Modos de despliegue: mesh 1x2 con TP=2, o replicas independientes TP=1 / DP=2 con router prefix-sticky.
- Software: TTNN 0.82, tt-metal, vllm-tt-plugin, vLLM con API compatible de OpenAI. No compatible con llama.cpp, Ollama ni TGI.
- Concurrencia: hasta 32 peticiones concurrentes en TP=2 manteniendo 1.048.576 tokens de contexto por peticion.
- Vision: 52-311 ms por imagen en el ViT en dispositivo, con PCC >= 0,9995 frente a CPU. Fallback automatico a CPU con 0 MB de DRAM en builds TP=1 de 262K.
- Latencia y throughput globales: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-TT-2xP150a | 26,4B totales / 3,4B activos | 1.048.576 | Apache-2.0 | 2x Blackhole P150a | Runtime TTNN con vision, tool calling y spec decoding |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | 1.048.576 | no disponible en la informacion | GPU convencional | Checkpoint original del que deriva este runtime |
| Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 | 26,4B totales / 3,4B activos | no disponible | Apache-2.0 | Blackhole P150 | Paquete de expertos GPTQ BFP4 usado por las variantes speed y speed+ |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria fuera del ecosistema Tenstorrent en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Blackhole P150a; no es desplegable en GPU, CPU ni formatos GGUF, lo que limita drasticamente su portabilidad.
- Es una release comunitaria no oficial de Thinking Machines Lab ni de Tenstorrent; el soporte y la validacion corren a cargo de conjugate-lab.
- El repositorio no incluye pesos: es necesario descargar el checkpoint upstream y ejecutar la conversion, ademas del paquete GPTQ de Lottolabs para las variantes speed.
- Las variantes speed y speed+ degradan la concordancia (top-1 de 0,947-0,951 en texto natural frente a 0,973 de quality), lo que puede afectar a tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La decodificacion especulativa solo esta disponible en servidores de 1 usuario (TP=2 o DP=2), no en regimen multiusuario.
- La tabla de benchmarks de lm-evaluation-harness aparece truncada en la model card, por lo que las cifras de MMLU, HumanEval o GSM8K no estan verificadas.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del checkpoint base y del paquete GPTQ de terceros antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conjugate-lab/Inkling-2-Mini-TT-2xP150a
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paquete GPTQ BFP4 de Lottolabs: https://huggingface.co/Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150
- Plugin vLLM para Tenstorrent: https://github.com/tenstorrent/vllm-tt-plugin
- Revision de codigo incluida en el repositorio: CODE_REVISION.txt (referenciado en la model card)
- Prompts y benchmarks: carpetas prompts/ y benchmarks/ del repositorio, incluida benchmarks/gemini_optimizations/ y benchmarks/accuracy_vs_reference/
