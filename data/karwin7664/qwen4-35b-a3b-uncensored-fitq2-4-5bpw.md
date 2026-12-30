# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-4.5bpw

## Resumen
Este repositorio aloja una cuantizacion FITQ 2.0 (`v2.0.1`) del checkpoint `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una variante sin censura del modelo Qwen4-35B-A3B con arquitectura MoE (Qwen 4 MoE, 35B totales y 3B activos segun la nomenclatura). La cuantizacion reduce el bitrate efectivo a 4,50 bits por peso mediante redondeo trellis bilateral `H_out`, rebajando el peso en GPU a 19,75 GiB (21,21 GB) frente a los 57,93 GiB en disco del paquete completo.

El modelo resuelve el problema de desplegar un MoE multimodal (texto e imagen) y una tabla "Engram" de BF16 sin perdida en GPUs de 24 GB o mas, manteniendo 48-64 GB+ de RAM de host. El autor reporta una evaluacion de retencion frente al modelo BF16 original (`fitq eval`): 0,02213 KL media, 95,66 % de acuerdo top-1 y 99,90 % top-5 sobre 94.347 tokens, con un delta de perplejidad de +0,06 %.

Es relevante por su propuesta de cuantizacion especifica para GPUs NVIDIA de distintas generaciones (sm_61..sm_121a) a traves del ecosistema CUDAXceed, y por ser uno de los pocos checkpoints Qwen4 MoE con soporte FITQ 2.0 nativo en v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4 MoE, etiqueta `qwen4_moe`), multimodal texto-imagen |
| Parametros totales | 26.761.120.904 (metadatos Hub); nomenclatura 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no disponible detalle por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 trellis 4,50 bpw (`fq6` para vision y MTP drafter); tabla BF16 "Engram" en host |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (19 shards, libreria `trellis`) |

Datos adicionales del autor: textos GPU 18,83 GiB (20,22 GB); GPU total 19,75 GiB (21,21 GB), incluyendo 0,32 GiB para vision (`fq6`) y 0,61 GiB para el drafter MTP (`fq6`); tabla BF16 lossless de 38,15 GiB en RAM con `--table exact`; 57,93 GiB en disco.

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion del modelo base `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un MoE de la familia Qwen 4 (etiqueta `qwen4_moe`) afinado sin censura. La arquitectura es MoE con activacion dispersa (3B activos sobre 35B nominales), con componente visual y un drafter MTP (multi-token prediction) para decodificacion especulativa, ademas de una tabla "Engram" que el autor mantiene en precisión BF16 en RAM.

La cuantizacion se realiza con FITQ 2.0 (`v2.0.1`) de `Morrowmake/fitq`, un cuantizador trellis de 15 codigos con redondeo bilateral `H_out`. El autor informa de evaluacion directa contra el BF16 original sobre 94.347 tokens retenidos: 0,02213 KL media (0,02129 KL macro de dominio), 95,66 % de acuerdo top-1, 99,90 % top-5 y +0,06 % de perplejidad relativa. No hay datos de corpus de entrenamiento original (tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento con arquitectura MoE dispersa.
- Procesamiento de imagen y texto de forma conjunta (`pipeline_tag: image-text-to-text`).
- Decodificacion especulativa mediante drafter MTP cuantizado en `fq6`.
- Capacidades deducidas de su origen Qwen4 (codigo, matematicas, tool calling), pero **no verificadas** en la model card de esta cuantizacion: no se listan capacidades funcionales explicitas.
- Sin listado explicito de tool calling, agentes, capacidades multilingues ni "thinking mode" en la informacion disponible.

## Casos de uso
- Despliegue de un MoE multimodal en GPUs de 24 GB: el paquete ocupa 19,75 GiB en GPU, lo que permite ejecutar el modelo completo en una RTX 4090, L40S o A6000 con tabla "Engram" en RAM de host (48-64 GB+).
- Inferencia local de investigacion sin filtros de seguridad: al ser un fine-tune "uncensored" del Qwen4-35B-A3B, sirve para estudios sobre comportamiento en dominios con contenido delicado.
- Evaluacion de cuantizacion: el checkpoint incluye evaluacion de retencion frente al BF16 (KL, acuerdo top-1/top-5, delta de perplejidad), útil como referencia para comparar metodos trellis frente a GPTQ/AWQ/GGUF.
- Procesamiento de documentos con imagenes: el pipeline `image-text-to-text` y el modulo de vision en `fq6` permiten analizar capturas, graficos o PDFs escaneados con respuestas en texto.
- Generacion acelerada con MTP: el drafter cuantizado permite usar decodificacion especulativa para reducir latencia en generacion de texto largo.
- Entornos con varias generaciones de NVIDIA: el ecosistema CUDAXceed cubre desde sm_61 hasta sm_121a (A100, H100, RTX 40, RTX 50, B200), útil para granjas heterogéneas; su soporte nativo FITQ 2.0 esta previsto para v1.1.
- Servicio de chat de baja latencia: al activar solo 3B de parametros por token, el coste de computo es menor que en un denso de 35B, siempre que la GPU tenga 24 GB disponibles.

## Benchmarks y rendimiento
La model card solo publica la evaluacion de retencion frente al BF16 original. No hay resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica de retencion (frente a BF16) | Valor |
|---|---|
| Tokens evaluados (held-out) | 94.347 |
| KL media | 0,02213 |
| KL macro de dominio | 0,02129 |
| Acuerdo top-1 | 95,66 % |
| Acuerdo top-5 | 99,90 % |
| Delta de perplejidad relativa | +0,06 % |
| Bitrate efectivo trellis | 4,50 bpw |

## Requisitos de hardware
- VRAM: 19,75 GiB (21,21 GB) de pesos en GPU; el autor recomienda 24 GB+ de VRAM.
- RAM de host: 48-64 GB+ para la tabla "Engram" BF16 (`--table exact`, 38,15 GiB); almacenamiento 57,93 GiB.
- GPUs recomendadas: RTX 4090, RTX 6000 Ada, L40S, A6000; para datacenter A100, H100/H200, B200/B300. El ecosistema CUDAXceed lista soporte Theven/Volta/Turing/Ampere/Ada/Hopper/Blackwell (sm_61..sm_121a).
- Cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) siempre que el host tenga la RAM indicada; en 16 GB no cabe con el conjunto completo.
- Despliegue: motor CUDAXceed y sus forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed), soporte nativo FITQ 2.0 previsto para v1.1. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Este checkpoint (FITQ2 4,5 bpw) | 35B MoE / 3B activos | no disponible | FITQ 2.0 trellis 4,5 bpw | Apache-2.0 | Publicado, 2.116 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE | no disponible | BF16 original | Apache-2.0 | Base del checkpoint |
| Qwen4-35B-A3B (oficial) | 35B MoE | no disponible | BF16 / GGUF (segun distribucion oficial) | no verificado en esta informacion | Modelo original |
| Otros MoE de rango similar (p. ej. Mixtral 8x7B, Qwen3-30B-A3B) | 30-47B MoE | no disponible | GGUF, GPTQ, AWQ, etc. | Mixtral: Apache-2.0; Qwen3: Apache-2.0 | Referencia de categoria |

No se dispone de datos de rendimiento comparativo con benchmarks de tarea en la informacion proporcionada; la comparativa se limita a tamano, formato y licencia.

## Limitaciones y advertencias
- Al ser un fine-tune "uncensored", el modelo puede generar contenido sensible que los modelos oficiales rechazarian; no debe exponerse sin filtros en aplicaciones publicas.
- Riesgo de alucinacion no evaluado en la informacion disponible; la cuantizacion a 4,5 bpw introduce una degradacion medida (KL 0,02213), pequeña pero no nula.
- No se listan idiomas soportados, longitud de contexto ni capacidades de tool calling; hay que verificarlos en el modelo base antes de usarlo en produccion.
- Soporte de inferencia dependiente de CUDAXceed y sus forks; FITQ 2.0 nativo solo previsto en v1.1. No se documenta compatibilidad con motores habituales (vLLM, llama.cpp, TGI, Ollama).
- La tabla "Engram" en precisión BF16 requiere 38,15 GiB de RAM de host; sin `--table exact` el autor no garantiza equivalencia con BF16.
- Licencia Apache-2.0 heredada del modelo base; el formato FITQ se especifica como CC BY 4.0 y el codigo fitq como Apache-2.0. Uso comercial permitido por la licencia, pero con la advertencia del contenido sin filtros.
- Publicado hace muy poco (27-12-2026), con 0 likes y sin historial de estabilidad; conviene validar la calidad de la cuantizacion en propio caso de uso.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- Setup y simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Forks por arquitectura: VoltaXceed (https://github.com/wjsghk7664/VoltaXceed), TuringXceed (https://github.com/wjsghk7664/TuringXceed), AmpereXceed (https://github.com/wjsghk7664/AmpereXceed), AdaXceed (https://github.com/wjsghk7664/AdaXceed), HopperXceed (https://github.com/wjsghk7664/HopperXceed), BlackwellXceed (https://github.com/wjsghk7664/BlackwellXceed)
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
