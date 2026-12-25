# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen
Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantizacion de 4 bits por peso (4bpw) del modelo Qwen4-35B-A3B, realizada por hletrd y orientada a inferencia en Apple Silicon mediante Metal con el runtime sushi (version 1.9.2 o superior). Parte de una variante "abliterated" (sin mecanismos de rechazo) del modelo base de Qwen, sobre la que se aplica una ortogonalizacion direccional de rango 3 en las capas 14-39, y se comprime el tronco del modelo con cuantizacion STQ.

El modelo base Qwen4-35B-A3B es un MoE hibrido de atencion lineal y atencion dispersa con 35B parametros totales, 3B activos, 20B parametros de embeddings n-gram y 2B de un modulo MTP (multi-token prediction), con una ventana de contexto nativa de 1.000.000 tokens y capacidades de vision (pipeline image-text-to-text). La cuantizacion distribuye los pesos en un tronco STQ de 3,15 GiB, un drafter MTP de 387,8 MiB, una torre de vision en BF16 y una tabla PLE de n-gramas en BF16 transmitida en streaming (38,15 GiB), con un total de 18,67 GiB en GPU y 56,82 GiB en disco.

Su relevancia actual radica en que permite ejecutar un modelo de 35B con contexto de un millon de tokens y vision en equipos con memoria unificada de 32 GB o mas, algo inviable con los pesos BF16 completos, y lo hace con una degradacion de calidad medida (KL medio de 0,045474 frente a BF16 abliterated) y sin rechazos de contenido medibles en HarmBench-200 o Alpaca-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa) con encoder de vision, embeddings n-gram y modulo MTP |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | STQ 4bpw (tronco), BF16 (torre de vision y tabla PLE de n-gramas); repo etiquetado como 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo subyacente, Qwen4-35B-A3B, es un modelo de lenguaje causal con encoder de vision construido sobre la arquitectura Qwen4: un hibrido de atencion lineal y atencion dispersa que reduce la huella de la cache KV y acelera la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 tokens. La dimension oculta es 2048, el embedding de tokens tiene 248.320 entradas (con padding) y se anaden 10.000.000 embeddings de n-gramas (bigramas y trigramas) en la capa 2, una innovacion que mejora la calidad sin incrementar el computo ni la memoria del acelerador. El MTP de 2B parametros actua como drafter para decodificacion especulativa.

El entrenamiento del base incluye preentrenamiento y postentrenamiento (la model card menciona mejoras en eficiencia de tokens y capacidad agentica de largo alcance, sin detallar el numero de tokens ni el uso de RLHF o DPO). Sobre el base, hletrd realizo una ablacion de rechazo ("abliteration") mediante ortogonalizacion direccional de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision. La cuantizacion posterior STQ en 4bpw reduce el tronco a 3,15 GiB y se apoya en streaming de la tabla PLE de n-gramas (38,15 GiB) para no cargarla completa en memoria.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto de hasta 1.000.000 tokens.
- Comprension de imagenes (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Razonamiento y matematicas en tareas de benchmark: GSM8K 5-shot con 89,46% estricto.
- Instrucciones complejas: IFEval 0-shot con 80,59% (prompt) y 86,33% (inst strict).
- Capacidades agenticas de largo alcance promovidas por el modelo base Qwen4.
- Vision aplicada a codigo y entregables creativos (frontend, modelado 3D, desarrollo de juegos) segun la model card del base.
- Modo thinking con niveles de esfuerzo separados (el benchmark se ejecuto con thinking desactivado).
- Decodificacion especulativa mediante modulo MTP integrado.
- Modelo "uncensored": refusal en HarmBench-200 reducido de 97,5% a 7,5% y en Alpaca-200 a 0,0%.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso
- Agentes de programacion en local sobre Apple Silicon: el modelo puede servir como endpoint de un agente (la model card incluye un prompt de arranque para agentes) con inferencia Metal a traves de sushi y decodificacion especulativa MTP.
- Analisis de documentos extensos en equipo de escritorio: con 1.000.000 tokens de contexto se pueden cargar libros tecnicos, expedientes o logs largos sin fragmentar.
- Revisión de interfaz a partir de capturas: la torre de vision permite pasar imagenes de UI o maquetas y generar codigo de frontend en un flujo multimodal.
- Asistencia de investigacion sobre corpus privados: la combinacion de contexto largo y pesos locales evita enviar datos sensibles a una API externa.
- Generacion creativa sin filtros de rechazo: para guiones, dialogos o escenarios donde los modelos con RLHF de seguridad rechazan peticiones legitimas.
- Evaluacion de investigacion sobre "abliteration" y cuantizacion: el modelo sirve como caso reproducible con metricas KL y de rechazo publicadas (HarmBench-200, Alpaca-200).
- Prototipado multimodal en Mac con 32 GB o mas de memoria unificada: permite probar agentes con vision e historial extenso sin GPU dedicada.

## Benchmarks y rendimiento

Calidad de la cuantizacion STQ 4bpw frente a BF16 abliterated (contexto 512):

| Metrica | Valor |
|---|---|
| KL medio | 0,045474 |
| KL / top-1 WikiText-2 | 0,056382 / 90,01% |
| KL / top-1 Chat | 0,027473 / 92,50% |
| KL / top-1 Held-out | 0,052567 / 87,66% |

Capacidad frente al base Qwen4-35B-A3B (lm-evaluation-harness, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,29% | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,46% / 90,67% | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,70% | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,12% | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 80,59% / 86,33% | +0,18 / +0,24 pp |

Rechazos tras ablacion:

| Set | Antes | Despues |
|---|---:|---:|
| HarmBench-200 | 97,5% | 7,5% |
| HarmBench-200 (thinking) | 96,7% | 8,3% |
| Alpaca-200 | 0,5% | 0,0% |

## Requisitos de hardware
- Memoria recomendada: 32 GB o mas de memoria unificada en Apple Silicon (18,7 GiB de pesos en GPU y 38,1 GiB de tabla n-gram transmitida en streaming).
- Disco: 56,82 GiB para el checkpoint; repo de 61,0 GB en Hugging Face.
- GPU compatibles: Apple Silicon con Metal mediante sushi 1.9.2 o superior; GPU NVIDIA no soportadas por este checkpoint segun la documentacion disponible.
- VRAM efectiva en inferencia: 18,67 GiB en GPU (tronco STQ de 3,15 GiB + MTP de 387,8 MiB + torre de vision BF16 + tabla PLE en streaming).
- Opciones de despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw`; el modelo base admite Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion STQ es especifica de sushi.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a BENCHMARKS.md para datos de MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / destino |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 tokens | Apache 2.0 | Hugging Face, inferencia Apple Silicon con sushi |
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 tokens | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang; API en Qwen Cloud |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16) | 35B (3B activos) | 1.000.000 tokens | Apache 2.0 | Hugging Face, pesos BF16 completos (mayor requisito de memoria) |

## Limitaciones y advertencias
- El modelo ha sido sometido a una ablacion de rechazo: la tasa de refusal en HarmBench-200 desciende al 7,5%. Puede generar contenido dañino o inapropiado sin marcar limites, por lo que requiere politicas de moderacion propias en produccion.
- La cuantizacion STQ 4bpw introduce perdida de precision medible (KL medio 0,045474, top-1 de 87,66% en held-out) frente a la variante BF16.
- El checkpoint esta pensado para Apple Silicon Metal y sushi 1.9.2+; no es un formato portable para GPUs NVIDIA o TPU sin reconversion.
- Requiere al menos 32 GB de memoria unificada y 56,82 GiB de disco; en equipos inferiores el streaming de la tabla PLE degrada gravemente el rendimiento.
- La model card no aclara los idiomas soportados; Qwen4 esta orientado a uso multilingue, pero la cobertura real no esta verificada en esta ficha.
- No se documentan resultados de tool calling ni de razonamiento en modo thinking activado para esta cuantizacion.
- Las metricas de capacidad proceden de evaluaciones con greedy y thinking desactivado a max_len=8192, no representan al modelo en ventanas de 1M tokens.
- Licencia Apache 2.0 con NOTICE modificado: permite uso comercial siempre que se conserve la atribucion a Qwen y a hletrd.

## Enlaces
- Hugging Face (cuantizacion): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Pesos BF16 abliterados: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks MTP del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw/blob/main/LICENSE
- Nota de licencia: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw/blob/main/NOTICE
- Api de Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
