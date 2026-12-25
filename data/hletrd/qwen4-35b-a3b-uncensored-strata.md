# hletrd/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Strata es una version "abliterated" (sin conducta de rechazo) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd en Hugging Face. El modelo base es un MoE de 35.000 millones de parametros con 3.000 millones activos (la nomenclatura A3B indica parametros activos) y una arquitectura hibrida de atencion lineal y atencion dispersa con ventana de contexto nativa de 1.000.000 de tokens, segun la model card del modelo base.

Lo relevante de esta publicacion es doble. Por un lado, la abliteracion se aplica mediante ortogonalizacion direccional de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision, lo que reduce la tasa de rechazo en HarmBench-200 del 97,5 % al 7,5 % sin degradar apenas el rendimiento en MMLU (-0,16 pp), GSM8K (-0,53 pp) o IFEval (+0,18 pp). Por otro lado, los pesos se distribuyen en formato propietario `strata` para el runtime Strata (v0.2.27 o posterior) en tres niveles de cuantizacion (Compact, Balanced, Ultra), con tablas PLE en Q4 o Q8_0 y un drafter MTP incluido para decodificacion especulativa.

El pipeline declarado es `image-text-to-text`, de modo que conserva la torre de vision en BF16 (0,89 GB) junto con los pesos de texto. La licencia es Apache 2.0 y el repositorio acumula unas 18.060 descargas y 6 likes desde el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion lineal + atencion dispersa), con n-gram embeddings; capa de vision incluida |
| Parametros totales | ~35.000 millones (20.480.395.008 parametros en los pesos publicados del Hub) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativo en Qwen4) |
| Tipos de cuantizacion | Tres tiers: Compact (11,49 GB), Balanced (22,63 GB), Ultra (28,08 GB); tablas PLE en `PLE-Q4` (11,52 GB) o `PLE-Q8_0` (21,76 GB); vision en BF16 (0,89 GB); drafter MTP (0,36 GB) |
| Idiomas soportados | No disponible (la metadato del Hub no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `strata` (formato propietario del runtime Strata) + GGUF para las tablas PLE (`PLE-Q4`, `PLE-Q8_0`); pesos completos BF16 equivalentes en formato no especificado en la model card |
| Tamano del repositorio | 96,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida combinada con atencion lineal y atencion dispersa, lo que reduce el coste de la cache KV y permite una ventana nativa de 1.000.000 de tokens. Ademas incorpora n-gram embeddings para mejorar calidad sin incrementar los requisitos de computo o memoria durante la inferencia. El objetivo declarado de Qwen con Qwen4 son las tareas agenticas de largo horizonte y la eficiencia de tokens, con menor numero de rondas de interaccion y razonamiento mas conciso a todos los niveles de esfuerzo.

Sobre ese base se aplica la modificacion "uncensored" de hletrd: ortogonalizacion direccional de rango 3 en las capas 14-39. Los embeddings, las capas 0-13, la tabla PLE y la torre de vision no se modifican. La card reporta reducciones de rechazo medidas en tres bancos: HarmBench-200 pasa del 97,5 % al 7,5 %; rechazo en thinking del 96,7 % al 8,3 %; Alpaca-200 del 0,5 % al 0,0 %. Incluye un drafter MTP (0,36 GB) para decodificacion especulativa y reporta curvas de aceptacion en `BENCHMARKS.md`, aunque sus valores no estan en la informacion proporcionada. No se detallan en la model card los datos de entrenamiento pretraining (numero de tokens, composicion, uso de RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento, incluido modo de razonamiento extenso 聱'thinking'聱 con etiquetas think.
- Entrada multimodal imagen-texto gracias a la torre de vision en BF16, orientada a tareas de vision y codigo visual (frontend, modelado 3D, desarrollo de herramientas).
- Generacion de codigo y uso de herramientas en escenarios agenticos de largo horizonte, con contexto de hasta 1.000.000 de tokens.
- Seguimiento de instrucciones y generacion de respuestas sin filtros de rechazo tras la abliteracion (tasa de rechazo del 7,5 % en HarmBench-200).
- Capacidades multilingues no detalladas en la informacion disponible; el base Qwen4 suele cubrir varios idiomas pero la card de esta variante no lista cuales.
- Decodificacion especulativa integrada via drafter MTP para reducir latencia con ventana grande.
- No se mencionan capacidades de audio ni de tool calling explicito en la informacion proporcionada, aunque el base Qwen4 se describe como orientado a agentes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con ventana de hasta 1.000.000 de tokens, aunque su principal atractivo es la eliminacion de rechazos sistematicos en dominios sensibles (salud, legal, seguridad) donde otros modelos censurados fallan. Requiere inferencia con el runtime Strata.
- Analisis de documentos extensos con imagenes: al conservar la torre de vision, es adecuado para extraer informacion de informes, capturas de pantalla o graficos en combinacion con texto largo (facturas, expedientes, papers).
- Investigacion en seguridad de IA: los investigadores pueden usarlo como referencia abliterada para estudiar la calibracion de rechazos y el efecto de la ortogonalizacion sobre capacidades (MMLU, GSM8K, etc.).
- Generacion de contenido de ficcion o guiones: al tener tasas de rechazo casi nulas en Alpaca-200, es util para redaccion creativa que otros modelos bloquean; requiere supervision humana por contenido sensible.
- Prototipado de agentes de largo horizonte en local: el contexto de 1M y el drafter MTP permiten experimentar con tareas de varios pasos en hardware de gama alta, con la advertencia de que el formato `strata` obliga a usar Strata en lugar de vLLM o llama.cpp.
- Generacion de codigo y frontend: la variante base Qwen4 destaca en codigo visual (frontend, 3D, juegos); aunque la card no detalla soporte de tool calling, los prompts de agente incluidos en la card indican que se espera su uso dentro de flujos con un agente de codigo.
- Estudio de cuantizacion: los tres tiers (Compact/Balanced/Ultra) con sus niveles de KL permiten comparar calidad frente a tamano de archivo y sirven de caso de estudio para eleccion de nivel de compresion en produccion.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a BF16 abliterated (medido en `strata-q4-lite` con `--kv fp16` y `PLE-Q8_0.gguf`, sobre WikiText-2, chat y texto held-out):

| Tier | Tamano | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| Compact | 11,49 GB | 0,333928 | 0,416131 / 75,98 % | 0,238220 / 78,30 % | 0,347434 / 72,60 % |
| Balanced | 22,63 GB | 0,043746 | 0,053540 / 90,69 % | 0,026389 / 92,88 % | 0,051308 / 88,92 % |
| Ultra | 28,08 GB | 0,032633 | 0,037726 / 91,91 % | 0,020680 / 93,64 % | 0,039494 / 90,47 % |

Capacidad frente al modelo base (`lm-evaluation-harness`, transformers, greedy, thinking off, `max_len=8192`, Qwen4-35B-A3B frente a la version v2 BF16 abliterada):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 82,29 % | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 89,46 % / 90,67 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 72,70 % | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 85,12 % | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 80,59 % / 86,33 % | +0,18 / +0,24 pp |

Cross-benchmarks de seguridad: HarmBench-200 de 97,5 % a 7,5 % de rechazo; thinking de 96,7 % a 8,3 %; Alpaca-200 de 0,5 % a 0,0 %. No se proporcionan resultados comparativos con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en formato `strata`: el tier Compact pesa 11,49 GB mas las tablas PLE: 11,52 GB con `PLE-Q4` o 21,76 GB con `PLE-Q8_0`; ademas la torre de vision en BF16 (0,89 GB) y el drafter MTP (0,36 GB). En la practica, la huella total en memoria depende de las tablas PLE elegidas y de la cache KV a fp16 (el ejemplo de la card usa `--kv fp16`).
- Tier Balanced con `PLE-Q8_0`: 22,63 GB + 21,76 GB + 0,89 GB + 0,36 GB = ~45,6 GB de pesos, mas la cache KV. Requiere GPU con 48 GB o superior (A6000 Ada, L40S, A100 80 GB, H100).
- Tier Ultra con `PLE-Q8_0`: ~51 GB de pesos mas cache KV; encaja en A100 80 GB o H100 80 GB.
- Tier Compact con `PLE-Q4`: ~23,8 GB de pesos mas cache en GPU de 24 GB como la RTX 4090; es la opcion mas realista en GPU consumer, aunque el contexto de 1M exigira descargar cache o limitar la ventana.
- Despliegue: el repo es para Strata v0.2.27 o posterior (`strata-q4-lite --serve`). No consta disponibilidad de GGUF del backbone principal ni conversion a vLLM, SGLang o llama.cpp en esta variante; el maximo en formato `strata` dificulta el despliegue con los runners convencionales.
- Latencia y throughput: no se publican cifras absolutas en la informacion disponible. El drafter MTP de 0,36 GB se pensa para decodificacion especulativa y deberia reducir la latencia de generacion por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Strata (este) | ~35B (MoE, 3B activos) | 1M | Apache 2.0 | `strata` + GGUF PLE | Hugging Face, ~18K descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B (MoE, 3B activos) | 1M | Apache 2.0 | Safetensors (BF16) | Hugging Face, oficial Qwen; tambien en Qwen Cloud |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16) | ~35B (MoE, 3B activos) | 1M | Apache 2.0 | Pesos BF16 (formato no especificado en la card) | Hugging Face |
| Qwen4-Max | Ultra-sparse (sin datos) | no disponible | no disponible | no disponible | Blog de Qwen; no es una alternativa descargable |

Comparado con el base, esta variante sacrifica una cantidad minima de rendimiento (delta maximo -0,53 pp en GSM8K) a cambio de eliminar los rechazos, pero pierde compatibilidad directa con vLLM/SGLang/Transformers al usar formato `strata`. El BF16 uncensored de hletrd es la alternativa natural si se necesita el modelo completo sin cuantizar. No hay datos de benchmarks para compararla con otros MoE abliterados de la misma franja.

## Limitaciones y advertencias

- **Abliteracion**: elimina deliberadamente filtros de seguridad. La tasa de rechazo del 7,5 % en HarmBench-200 y del 8,3 % en thinking implica que puede producir contenido dañino o ilegal; no es apta para aplicaciones orientadas a usuarios finales sin capas de moderacion propias.
- **Formato propietario**: los pesos `strata` solo funcionan en el runtime Strata (v0.2.27 o posterior) y el repo no incluye los GGUF del backbone principal; no es directamente desplegable en vLLM, SGLang, TGI, llama.cpp u Ollama segun la informacion disponible.
- **Idiomas no declarados**: la metadata del Hub no lista idiomas soportados; no se puede garantizar calidad multilingue a partir de la informacion disponible.
- **Sesgos**: el modelo base Qwen4 no publica en la card informacion de sesgos, y la abliteracion puede amplificar sesgos al eliminar las capas 14-39 responsables de los rechazos.
- **Alucinacion**: no se publican mediciones de veracidad o factibilidad fuera de los benchmarks estandar (MMLU, GSM8K). El contexto de 1M no reduce por si solo la alucinacion.
- **Cuantizacion**: el tier Compact tiene un KL medio de 0,334 y top-1 del 72-78 %, sensiblemente inferior al Balanced (KL 0,044) y Ultra (KL 0,033); para tareas exigentes se recomienda Balanced o Ultra.
- **Vision no modificada**: la torre de vision no fue abliterada; la supresion de rechazos afecta solo a las capas de texto 14-39, por lo que el modelo puede rechazar contenido detectado solo por la encima visual.
- **Tamano del repo**: 96,7 GB; el almacenamiento local y la descarga son considerables frente a los 11-28 GB de un solo tier.
- **Licencia**: Apache 2.0 permite uso comercial siempre que se mantengan `LICENSE` y `NOTICE`; no obstante, hletrd no asume responsabilidad por el uso del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 abliterated: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Runtime Strata: https://github.com/Niko1221/Strata
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, API oficial de Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
