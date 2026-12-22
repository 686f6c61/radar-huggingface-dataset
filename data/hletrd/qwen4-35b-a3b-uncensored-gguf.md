# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd. Se trata de una version "abliterated" del modelo base: se ha aplicado una ortogonalizacion direccional de rango 3 sobre las capas 14-39 para eliminar los mecanismos de rechazo, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision. El resultado es un modelo que reduce la tasa de rechazo en HarmBench-200 del 97,5 % al 7,5 %, con una perdida minima de capacidades (delta de -0,16 pp en MMLU).

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa, con embeddings n-gram y una ventana de contexto nativa de 1.000.000 de tokens. Es un modelo multimodal (image-text-to-text) orientado a inferencia eficiente y despliegue local autoalojado. El repositorio incluye cuantizaciones desde Q8_0 (59,08 GB) hasta IQ1_S (21,27 GB), ficheros mmproj para la torre de vision y drafters MTP para decodificacion especulativa nativa en llama.cpp.

La relevancia actual radica en que ofrece una via practica para ejecutar un modelo de ~35B parametros activos en hardware de consumo o servidores modestos, con control sobre el comportamiento de rechazo y con soporte completo de llama.cpp, incluyendo vision y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa, con embeddings n-gram (Qwen4) |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | 3B (MoE, segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj BF16/Q8_0 y drafters MTP BF16/Q8_0/Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion lineal y atencion dispersa, lo que reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, habilitando una ventana nativa de 1.000.000 de tokens. Incorpora embeddings n-gram para mejorar la calidad sin coste adicional de computo ni memoria de acelerador. La nomenclatura A3B indica un modelo MoE con aproximadamente 3B parametros activos sobre 55,5B totales.

La modificacion "abliterated" aplicada por hletrd consiste en una ortogonalizacion direccional de rango 3 sobre las capas 14-39. No se han alterado los embeddings, las capas 0-13, la tabla PLE (20B parametros, que con `--lazy-mode auto` permanece en disco y ahorra 11-13 GB de RAM) ni la torre de vision. El repositorio incluye ademas drafters MTP (multi-token prediction) para decodificacion especulativa nativa en llama.cpp. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking (etiquetas think) desactivable en evaluacion.
- Capacidades multimodales image-text-to-text mediante la torre de vision (ficheros mmproj BF16 y Q8_0).
- Razonamiento matematico (GSM8K 89,46 % strict / 90,67 % flex en el modelo abliterated).
- Generacion de codigo y seguimiento de instrucciones (IFEval 80,59 % prompt strict / 86,33 % inst strict).
- Ventana de contexto nativa de 1.000.000 de tokens, adecuada para tareas de largo horizonte.
- Decodificacion especulativa nativa via drafters MTP (`--spec-type draft-mtp`).
- Comportamiento de rechazo reducido: HarmBench-200 del 97,5 % al 7,5 %, thinking refusal del 96,7 % al 8,3 %, Alpaca-200 del 0,5 % al 0,0 %.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: el modelo base se describe como orientado a aplicaciones agenticas de largo horizonte, pero no se detallan capacidades concretas de agentes en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: con cuantizaciones Q4_K_M (35,17 GB) o inferiores y `--lazy-mode auto` para mantener la tabla PLE en disco, el modelo puede ejecutarse en equipos con 24-48 GB de VRAM/RAM, algo inviable con el modelo en BF16.
- Procesamiento de documentos largos y analisis de repositorios: la ventana nativa de 1.000.000 de tokens permite ingerir libros completos, bases de codigo o expedientes sin troceado agresivo, con una cache KV reducida gracias a la atencion lineal.
- Asistentes conversacionales sin filtros de rechazo: el modelo abliterated reduce el rechazo al 7,5 % en HarmBench-200, adecuado para aplicaciones de investigacion en seguridad, red teaming o generacion creativa sin restricciones excesivas.
- Analisis de imagenes y documentos escaneados: la pipeline image-text-to-text con mmproj Q8_0 permite extraer texto, describir graficos o responder preguntas sobre capturas y diagramas en un flujo local.
- Generacion de codigo asistida con decodificacion especulativa: los drafters MTP (Q8_0 de 2,02 GB o Q4_K_M de 1,30 GB) aceleran la generacion de codigo en llama.cpp sin necesidad de un modelo draft independiente.
- Evaluacion comparativa de tecnicas de abliteration: el repositorio publica metricas de KL divergence frente a BF16 abliterated y deltas en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval, lo que lo convierte en un banco de pruebas reproducible para investigadores que estudian el equilibrio entre supresion de rechazo y degradacion de capacidades.
- Servicio de inferencia autoalojado con llama-server: el despliegue con `llama-server -hf hletrd/Qwen4-35B-A3B-Uncensored-GGUF:Q4_K_M --mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf` expone una API compatible con endpoints, adecuada para entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

Evaluacion de capacidades frente al modelo base, con `lm-evaluation-harness` (transformers, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 82,29 % | -0,16 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 89,46 % / 90,67 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 72,70 % | +0,17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 85,12 % | -0,13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 80,59 % / 86,33 % | +0,18 / +0,24 pp |

Divergencia KL frente a BF16 abliterated (`-ngl 99`, contexto 512) por cuantizacion:

| Quant | Tamano | Mean KL | Wiki / Chat / Held KL | Ans |
|---|---:|---:|---|---:|
| Q8_0 | 59,08 GB | 0,026141 | 0,0285 / 0,0184 / 0,0315 | 7/7 |
| Q6_K | 51,30 GB | 0,027582 | 0,0315 / 0,0185 / 0,0327 | 7/7 |
| Q5_K_M | 42,37 GB | 0,031837 | 0,0350 / 0,0205 / 0,0399 | 7/7 |
| Q4_K_M | 35,17 GB | 0,043557 | 0,0462 / 0,0272 / 0,0573 | 7/7 |
| Q4_K_S | 34,16 GB | 0,047299 | 0,0495 / 0,0301 / 0,0623 | 7/7 |
| IQ4_NL | 33,10 GB | 0,049578 | 0,0533 / 0,0308 / 0,0646 | 7/7 |
| IQ4_XS | 32,03 GB | 0,055873 | 0,0599 / 0,0319 / 0,0758 | 7/7 |
| Q3_K_M | 30,88 GB | 0,063707 | 0,0697 / 0,0389 / 0,0825 | 7/7 |
| IQ3_S | 29,81 GB | 0,074567 | 0,0790 / 0,0447 / 0,1000 | 7/7 |
| IQ3_XXS | 28,73 GB | 0,089616 | 0,1017 / 0,0539 / 0,1132 | 7/7 |
| Q2_K | 27,68 GB | 0,114601 | 0,1275 / 0,0652 / 0,1511 | 7/7 |
| IQ2_M | 26,61 GB | 0,135927 | 0,1486 / 0,0811 / 0,1781 | 7/7 |
| IQ2_S | 25,54 GB | 0,168057 | 0,1875 / 0,1026 / 0,2141 | 7/7 |
| IQ2_XS | 24,47 GB | 0,208370 | 0,2432 / 0,1246 / 0,2573 | 6/7 |
| IQ2_XXS | 23,39 GB | 0,257825 | 0,2898 / 0,1617 / 0,3220 | 7/7 |
| IQ1_M | 22,34 GB | 0,328744 | 0,3603 / 0,2002 / 0,4258 | 7/7 |
| IQ1_S | 21,27 GB | 0,427529 | 0,4886 / 0,2579 / 0,5361 | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw estan marcadas con asterisco en la model card como destinadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM/RAM estimada: desde 21,27 GB (IQ1_S) hasta 59,08 GB (Q8_0) solo para pesos. Con `--lazy-mode auto`, la tabla PLE de 20B permanece en disco y se ahorran 11-13 GB de RAM.
- Para Q4_K_M (35,17 GB) se recomienda un minimo de 48 GB de memoria combinada (VRAM + RAM) o una GPU con 48 GB; con Q4_K_S o IQ4_XS el umbral baja a ~34-36 GB.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para Q8_0/Q6_K; A100 40GB, RTX A6000 48GB o RTX 6000 Ada para Q5_K_M/Q4_K_M. En consumer, RTX 4090 (24 GB) no puede alojar los pesos completos, pero con offloading parcial y `--lazy-mode auto` puede ejecutar cuantizaciones IQ2/IQ1 con degradacion notable.
- Opciones de despliegue: llama.cpp (llama-server / llama-cli), con soporte de mmproj para vision y drafters MTP para decodificacion especulativa. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero las cuantizaciones GGUF de este repo estan pensadas para llama.cpp.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible. La decodificacion especulativa MTP con `--spec-type draft-mtp --spec-draft-n-max 3` esta soportada y orientada a reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | GGUF en HF, llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | Safetensors en HF, Transformers/vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | Servicio/API Qwen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen4-35B-A3B mantiene la tasa de rechazo original (97,5 % en HarmBench-200, 96,7 % en thinking refusal) y esta disponible en formato Transformers; este repo ofrece la misma arquitectura en GGUF cuantizado con rechazo reducido al 7,5 % y 8,3 % respectivamente. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido sensible, danino o no seguro sin filtros. No es adecuado para aplicaciones de cara al publico sin una capa adicional de moderacion.
- La ortogonalizacion de rango 3 sobre capas 14-39 introduce una degradacion medible: -0,16 pp en MMLU, -0,53 pp en GSM8K strict, -0,13 pp en HellaSwag. Aunque pequena, es acumulativa en tareas de razonamiento complejo.
- Las cuantizaciones por debajo de 4,5 bpw (Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_*, IQ1_*) presentan divergencias KL crecientes (hasta 0,427529 en IQ1_S) y pueden degradar notablemente la calidad; estan pensadas solo para entornos con memoria muy limitada.
- El repositorio ocupa 556,9 GB en total, lo que exige planificacion de almacenamiento si se descargan varias cuantizaciones.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede garantizar un rendimiento multilingue uniforme.
- El modelo base se distribuye bajo Apache 2.0 y la modificacion conserva esa licencia, pero el uso comercial de una version abliterated puede entrar en conflicto con politicas de proveedores o requisitos regulatorios segun jurisdiccion.
- No se dispone de datos sobre sesgos conocidos, tasas de alucinacion ni comportamiento en contextos superiores a 8192 tokens (los benchmarks se ejecutaron con max_len=8192).
- El modelo tiene solo 1 like y 140.985 descargas en el momento de la consulta; la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- Ficheros de benchmarks del repo: BENCHMARKS.md y accuracy-by-size.csv (referenciados en la model card, dentro del repositorio de Hugging Face)
- Graficas de precision: accuracy-mean-kl-dark.png y accuracy-top1-dark.png (dentro del repositorio de Hugging Face)
