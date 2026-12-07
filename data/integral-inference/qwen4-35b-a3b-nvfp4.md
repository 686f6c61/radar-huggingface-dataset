# Integral-Inference/Qwen4-35B-A3B-NVFP4

## Resumen

Integral-Inference/Qwen4-35B-A3B-NVFP4 es una cuantizacion NVFP4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Integral-Inference bajo licencia Apache-2.0. Se trata de un checkpoint de 39.858.509.680 parametros (39,9 mil millones) que reduce el peso en disco a 46,9 GB frente a los 66,9 GB del BF16 original, manteniendo la estructura MoE del modelo base con expertos enrutados cuantizados a 4 bits y el resto de tensores en BF16.

El objetivo del checkpoint es permitir servir un modelo MoE de ~40B parametros en una unica GPU Blackwell con 24 GB de memoria, manteniendo una tasa de coincidencia del 88,2-89,7% en el siguiente token respecto al BF16 y una perplejidad practicamente identica (7,975 frente a 7,969). Incluye ademas un drafter DFlash2 para decodificacion especulativa, lo que eleva el throughput a 3.307 tokens por segundo en MATH-500 con 8 streams en una GB300.

La relevancia actual radica en que combina cuantizacion de precisión ultra-baja (NVFP4) con decodificacion especulativa y un modelo multimodal image-text-to-text, empaquetado para SGLang, lo que permite desplegar un modelo grande en hardware de consumo profesional con perdida de calidad medida y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con capas de atencion lineal y MTP; vision tower incluido |
| Parametros totales | 39.858.509.680 (39,9B) |
| Parametros activos | no disponible (modelo MoE con expertos enrutados; el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de lanzamiento con `--context-length 65536`) |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala FP8 E4M3 por grupo de 16 y escala FP32 por matriz) en expertos enrutados; resto de tensores en BF16; variante W4A16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards principales + `model-fp8-mtp-ple.safetensors`), repo de 46,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con capas de atencion lineal (referenciadas por los flags `--linear-attn-prefill-backend` y `--linear-attn-decode-backend` de SGLang), capa MTP (multi-token prediction) y una torre de vision, dado que el pipeline es image-text-to-text. Esta cuantizacion solo altera las 30.720 matrices de expertos enrutados, que pasan a NVFP4 con grupos de 16; las 1.256 tensores restantes (atencion, routers, expertos compartidos, embeddings, cabeza de salida y torre de vision) permanecen byte a byte identicos al BF16. La tabla n-gram y la capa MTP se copian del checkpoint FP8 de Qwen.

La calibracion se realizo con NVIDIA Model Optimizer (commit `56e8d564`), metodo `local_hessian` con barrido de escalas FP8, capa por capa, usando la salida cuantizada de la capa anterior como entrada de la siguiente. El corpus de calibracion fueron 512 documentos de hasta 4.096 tokens procedentes de Nemotron post-training v1 (codigo, matematicas, STEM, chat, tool calling), conjuntos agenticos y de SWE, programacion competitiva, ciencia, multilingue y cnn_dailymail, renderizados con la plantilla de chat del modelo. Se compararon dos calibraciones (MSE y Hessian local); la Hessian gano por 0,3-0,4 puntos y es la publicada. El checkpoint incluye un drafter DFlash2 en el directorio `dflash2/` para decodificacion especulativa con verificacion por bloques.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (sampling recomendado: temperature=1.0, top_p=0.95, top_k=20).
- Razonamiento matematico: MATH-500 con 89/100 en la variante W4A16.
- Generacion de codigo: HumanEval con 149/164.
- Razonamiento aritmetico: GSM8K con 31/32.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de vision en BF16).
- Tool calling y function calling: soportado via `--tool-call-parser qwen4` en SGLang.
- Razonamiento multi-paso y agentes: parser de razonamiento dedicado (`--reasoning-parser qwen4`).
- Decodificacion especulativa integrada mediante drafter DFlash2 (5,30-5,35 tokens aceptados por paso en MATH-500).
- Capacidades multilingues: no disponibles en la informacion proporcionada (el corpus de calibracion incluye datos multilingues, pero no se detallan idiomas soportados).

## Casos de uso

- Despliegue en una sola GPU Blackwell de 24 GB: el checkpoint ocupa 23,8 GB en W4A4 y 24,6 GB en W4A16, lo que permite servir un MoE de ~40B en una RTX 5090 o similar sin offloading, con ~9 minutos de compilacion inicial.
- Generacion de codigo en produccion: con HumanEval de 149/164 y soporte de tool calling y parser qwen4, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Razonamiento matematico y STEM: MATH-500 de 89/100 y GSM8K de 31/32 lo hacen adecuado para tutoria automatica, verificacion de derivaciones y resolucion de problemas paso a paso con modo thinking.
- Atencion al cliente multimodal: al aceptar image-text-to-text y 65.536 tokens de contexto, puede gestionar conversaciones multi-turno con capturas, facturas o documentacion adjunta.
- Agentes autonomos con tool calling: el parser de razonamiento y el soporte de function calling permiten construir agentes multi-paso que invocan APIs, consultan bases de datos y ejecutan acciones.
- Servicio de alto throughput: con 3.307 tokens/s en MATH-500 con 8 streams en GB300 y decodificacion especulativa DFlash2, es adecuado para backends de inferencia con muchas peticiones concurrentes.
- Procesamiento de documentos escaneados: la torre de vision en BF16 permite extraccion de informacion estructurada de imagenes sin degradacion por cuantizacion.

## Benchmarks y rendimiento

A continuacion se presentan los datos publicados por el autor. Las benchmarks se ejecutaron en modo greedy, con limite de 4.096 tokens y drafter activado.

| Metrica | W4A4 | W4A16 | BF16 | FP8 (Qwen) |
|---|---|---|---|---|
| Coincidencia siguiente token (528.235 posiciones) | 88,2% | 89,7% | referencia | 91,0% |
| Coincidencia donde BF16 esta seguro | 99,0% | 99,2% | referencia | 99,3% |
| Perplejidad (BF16 7,969) | 7,869 | 7,975 | 7,969 | 7,928 |
| GSM8K (32) | 30 | 31 | 32 | no disponible |
| MATH-500 (100) | 88 | 89 | 87 | no disponible |
| HumanEval (164) | 149 | 149 | 152 | no disponible |

Rendimiento en tokens por segundo en una GB300 con drafter:

| Metrica | W4A4 | W4A16 | BF16 |
|---|---|---|---|
| GSM8K, 1 stream | 885 | 773 | 804 |
| MATH-500, 8 streams | 3.272 | 3.307 | 2.641 |
| HumanEval, 8 streams | 3.162 | 3.009 | 2.446 |
| Tokens aceptados por paso, MATH-500 | 5,30 | 5,35 | 5,30 |

Comparativa de calibraciones (evaluadas desde los ficheros con entradas BF16):

| Calibracion | KL respecto a BF16 | Coincidencia siguiente token | Perplejidad (BF16 7,936) |
|---|---|---|---|
| MSE | 0,1741 | 90,06% | 7,745 |
| Hessian local por capas (publicada) | 0,1725 | 90,36% | 7,842 |

## Requisitos de hardware

- VRAM estimada: 23,8 GB en W4A4 y 24,6 GB en W4A16; el BF16 requiere 66,9 GB y el FP8 de Qwen 36,9 GB.
- GPU recomendadas: NVIDIA GB300 (validada por el autor) y cualquier GPU Blackwell con al menos 24 GB libres, como RTX 5090.
- Cabe en GPU de consumo: si, en Blackwell con 24 GB; no cabe en GPUs de generacion anterior con menos de 24 GB sin offloading.
- Opciones de despliegue: SGLang 1.0.1.dev554 o superior con soporte Qwen4 y DFlash2 (unico backend documentado); llama.cpp, Ollama y TGI no aparecen en la informacion disponible.
- Disco: 47 GB de repositorio; compilacion inicial de ~9 minutos (mas 8 minutos si no se usa `--disable-flashinfer-autotune`).
- Throughput: 885 tokens/s en GSM8K con 1 stream (W4A4) y 3.307 tokens/s en MATH-500 con 8 streams (W4A16) en GB300.
- Notas de lanzamiento: `--max-total-tokens` debe acotarse manualmente (500.000 en el ejemplo) porque el pool se dimensiona al total de la tarjeta; `--speculative-draft-attention-backend trtllm_mha` fue ~11% mas rapido a un stream que el backend por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en GPU | Coincidencia vs BF16 | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (W4A4) | 39,9B | 65.536 | 23,8 GB | 88,2% | Apache-2.0 |
| Qwen4-35B-A3B-NVFP4 (W4A16) | 39,9B | 65.536 | 24,6 GB | 89,7% | Apache-2.0 |
| Qwen4-35B-A3B-FP8 | no disponible | no disponible | 36,9 GB | 91,0% | Apache-2.0 |
| Qwen4-35B-A3B BF16 | 39,9B | no disponible | 66,9 GB | referencia | Apache-2.0 |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida medible: la coincidencia con BF16 es del 88,2% (W4A4) y 89,7% (W4A16), inferior al 91,0% del FP8 de Qwen.
- HumanEval baja de 152/164 en BF16 a 149/164 en ambas variantes NVFP4, lo que puede afectar a tareas de codigo de alta precision.
- Requiere GPU Blackwell; no es compatible con generaciones anteriores sin verificar soporte de NVFP4.
- Depende de una build concreta de SGLang (1.0.1.dev554) con soporte Qwen4 y DFlash2; otras versiones pueden no cargar el checkpoint o el drafter.
- La compilacion inicial tarda ~9 minutos (mas 8 sin `--disable-flashinfer-autotune`), lo que afecta a arranques en frio y despliegues efimeros.
- El autor no documenta sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion; deben asumirse los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base y de los datos de calibracion (Nemotron, cnn_dailymail) para usos regulados.
- El repositorio tiene solo 221 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA Model Optimizer: no disponible en la informacion proporcionada
- SGLang: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
