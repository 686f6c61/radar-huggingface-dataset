# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd en Hugging Face. Se trata de una version "abliterated" (es decir, con la direccion de rechazo eliminada mediante ortogonalizacion SVD) del modelo base de Qwen, orientada a eliminar las respuestas de negativa ante prompts considerados dañinos por los alineamientos habituales. El modelo conserva intactos los tensores de vision y los proyectores multimodales, por lo que mantiene la capacidad image-text-to-text del original.

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 55.518.065.792 parametros totales (segun los safetensors publicados) y, por su nomenclatura A3B, aproximadamente 3.000 millones de parametros activos por token. Incluye un encoder de vision y una tabla n-gram PLE (per-layer embedding) de 20B que se mantiene en disco con el modo lazy de llama.cpp. El repo GGUF ocupa 556,9 GB e incluye 17 cuantizaciones distintas, desde Q8_0 (59,08 GB) hasta IQ1_S (21,27 GB), ademas de sidecars MTP para decodificacion especulativa y proyectores multimodales separados.

La relevancia actual de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE multimodal de gran tamano, una modificacion de alineamiento (abliteration) medida con HarmBench, y un conjunto de cuantizaciones con metricas de divergencia KL publicadas cuantizacion por cuantizacion. Esto permite evaluar con rigor el coste en calidad de cada nivel de compresion, algo que rara vez se documenta en repos de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (image-text-to-text), con encoder de vision y tabla n-gram PLE de 20B |
| Parametros totales | 55.518.065.792 (dato real de safetensors) |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores mmproj en BF16 y Q8_0; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible (la model card menciona evaluacion en coreano, pero no una lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con sidecars MTP y mmproj separados) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 55.518 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. Incorpora un encoder de vision para entrada image-text-to-text y una tabla PLE (per-layer embedding) n-gram de 20B que, con el modo lazy de llama.cpp, permanece en disco y no consume RAM residente. La model card indica que los 1.102 tensores del modelo de lenguaje y los 333 tensores de vision estan sin cambios respecto al checkpoint upstream `849378c8db0d`, y que los sidecars MTP usan los pesos actualizados de `e45bb9529f2e`.

La modificacion de alineamiento (abliteration) se aplica como ortogonalizacion direccional SVD de rango 3 sobre las capas 14 a 39; quedan intactos los embeddings, las capas 0 a 13, la tabla PLE y el encoder de vision. Las cuantizaciones se generan con una imatrix multi-dominio limpia de `c=4096`, Full-Hessian Block-OBS combinado con GPTQ intra-bloque (con descenso de coordenadas por complemento de Schur y guarda de monotonia estricta por fila sobre la H completa), y alineacion KL end-to-end de RMSNorm en F32 contra el profesor BF16 abliterated exacto. El repo incluye tambien la imatrix limpia (`imatrix-Qwen4-35B-A3B-Uncensored.gguf`) y los proyectores de vision sin tocar.

El efecto de la abliteration se midio sobre HarmBench (200 prompts dañinos) y Alpaca (200 prompts inocuos): la tasa de rechazo en HarmBench cae del 97,5% en el modelo original al 7,5% en la version uncensored, mientras que el rechazo ante prompts seguros pasa del 0,5% al 0,0% y el rechazo en modo thinking del 96,7% al 8,3%. Estos datos provienen de la propia model card y no han sido verificados de forma independiente.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento con modo thinking (la model card menciona "thinking refusal", lo que implica un modo de razonamiento explicito con etiquetas think).
- Entrada multimodal image-text-to-text mediante los proyectores mmproj en BF16 o Q8_0.
- Generacion de codigo (la evaluacion de divergencia KL incluye un conjunto held-out de codigo).
- Capacidades multilingues: la evaluacion incluye un conjunto held-out en coreano, aunque no se publica una lista cerrada de idiomas.
- Decodificacion especulativa nativa mediante sidecars MTP en llama-server (`--spec-type draft-mtp`).
- Comportamiento "uncensored"/abliterated: reduce drasticamente las negativas ante prompts que el modelo original rechazaria.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varia la tasa de rechazo (97,5% a 7,5% en HarmBench) y que capacidades se preservan tras la abliteration, usando los checkpoints originales como control.
- Evaluacion de cuantizacion: las 17 variantes con metricas KL publicadas permiten medir en produccion el compromiso entre tamano (21,27 a 59,08 GB) y fidelidad (KL medio de 0,026 a 0,428) para elegir el punto optimo segun el hardware.
- Procesamiento de documentos con imagen: el modelo acepta entrada image-text-to-text, por lo que puede extraer y razonar sobre contenido de capturas, formularios o diagramas usando el mmproj BF16 o Q8_0.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con `IQ3_S`, `Q3_K_M` o `IQ4_XS` y `--lazy-mode auto`, el modelo cabe en 24 GB de VRAM o 32 GB de RAM unificada, segun la tabla de hardware del autor.
- Generacion de codigo en pipelines internos: la variante Q4_K_M (35,17 GB) mantiene un 91,47% de top-1 en WikiText-2 y un 92,01% en held-out, adecuada para autocompletado y generacion en entornos controlados.
- Aceleracion de inferencia con decodificacion especulativa: el sidecar MTP Q8_0 (2,02 GB) permite activar `--spec-type draft-mtp` en llama-server para reducir latencia en generacion autoregresiva.
- Experimentacion con contenido sensible en entornos cerrados: al reducir el rechazo al 7,5% en HarmBench, el modelo es util para estudiar sesgos, jailbreaks y robustez de filtros, siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente publica metricas de divergencia KL y acuerdo top-1 de cada cuantizacion frente al profesor BF16 abliterated, medidas con `llama-perplexity --kl-divergence` (`-ngl 99`, contexto 512) sobre WikiText-2 (80 chunks), chat held-out (40 chunks) y coreano/codigo held-out (40 chunks).

| Cuantizacion | Tamano | KL medio | KL WikiText-2 / top-1 | KL chat / top-1 | KL held-out / top-1 |
|---|---:|---:|---|---|---|
| Q8_0 | 59,08 GB | 0,026141 | 0,028490 / 93,23% | 0,018416 / 95,41% | 0,031516 / 93,65% |
| Q6_K | 51,30 GB | 0,027582 | 0,031531 / 92,85% | 0,018546 / 95,51% | 0,032669 / 93,81% |
| Q5_K_M | 42,37 GB | 0,031837 | 0,035020 / 92,41% | 0,020550 / 95,16% | 0,039942 / 92,79% |
| Q4_K_M | 35,17 GB | 0,043557 | 0,046239 / 91,47% | 0,027173 / 94,40% | 0,057259 / 92,01% |
| Q4_K_S | 34,16 GB | 0,047299 | 0,049490 / 91,11% | 0,030130 / 94,18% | 0,062276 / 91,66% |
| IQ4_NL | 33,10 GB | 0,049578 | 0,053310 / 90,57% | 0,030786 / 94,10% | 0,064638 / 91,55% |
| IQ4_XS | 32,03 GB | 0,055873 | 0,059917 / 89,89% | 0,031900 / 94,05% | 0,075802 / 90,90% |
| Q3_K_M | 30,88 GB | 0,063707 | 0,069712 / 89,50% | 0,038909 / 93,41% | 0,082501 / 90,42% |
| IQ3_S | 29,81 GB | 0,074567 | 0,078993 / 88,89% | 0,044674 / 93,07% | 0,100035 / 88,86% |
| IQ3_XXS | 28,73 GB | 0,089616 | 0,101741 / 87,36% | 0,053908 / 92,38% | 0,113199 / 88,28% |
| Q2_K | 27,68 GB | 0,114601 | 0,127509 / 86,30% | 0,065211 / 91,75% | 0,151082 / 86,92% |
| IQ2_M | 26,61 GB | 0,135927 | 0,148611 / 84,95% | 0,081077 / 90,13% | 0,178092 / 85,84% |
| IQ2_S | 25,54 GB | 0,168057 | 0,187537 / 82,92% | 0,102580 / 89,04% | 0,214055 / 84,58% |
| IQ2_XS | 24,47 GB | 0,208370 | 0,243223 / 81,34% | 0,124608 / 88,09% | 0,257278 / 83,02% |
| IQ2_XXS | 23,39 GB | 0,257825 | 0,289826 / 79,23% | 0,161668 / 86,31% | 0,321982 / 80,49% |
| IQ1_M | 22,34 GB | 0,328744 | 0,360263 / 76,85% | 0,200159 / 84,45% | 0,425811 / 77,39% |
| IQ1_S | 21,27 GB | 0,427529 | 0,488590 / 73,86% | 0,257929 / 82,45% | 0,536069 / 75,22% |

Todas las cuantizaciones obtienen 7/7 en el criterio "Answers" salvo IQ2_XS, que obtiene 6/7. Para las variantes por debajo de 4,5 bits por peso, el autor recomienda su uso solo en entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Q8_0 requiere 59,08 GB; Q4_K_M 35,17 GB; IQ2_XXS 23,39 GB; IQ1_S 21,27 GB. Con `--lazy-mode auto` de llama.cpp, la tabla PLE de 20B permanece en disco y la memoria residente es aproximadamente 11-13 GB inferior al tamano del archivo.
- GPU de 16 GB: `IQ2_XXS`, `IQ2_M` o `Q2_K` con `--lazy-mode auto`.
- GPU de 24 GB o Mac de 32 GB: `IQ3_S`, `Q3_K_M` o `IQ4_XS` con `--lazy-mode auto`.
- GPU de 32 GB: el autor recomienda variantes superiores, aunque la tabla de hardware de la model card esta truncada en la informacion disponible.
- GPU de gama alta (A100, H100) o Mac de 64 GB o mas: necesarias para Q5_K_M, Q6_K y Q8_0, dado que superan los 42 GB.
- Cabe en GPU consumer de 24 GB (RTX 4090, RTX 3090) solo con cuantizaciones de 4 bits o inferiores y modo lazy activado.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de mmproj para vision y `--spec-type draft-mtp` para decodificacion especulativa. No se confirma compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP (`--spec-draft-n-max 3`) esta pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento (MMLU, HumanEval, GSM8K) del modelo base Qwen4-35B-A3B ni de alternativas comparables, por lo que no es posible establecer una comparativa rigurosa de rendimiento. Como referencia estructural, el modelo original Qwen/Qwen4-35B-A3B comparte arquitectura, parametros y licencia apache-2.0 con esta version, diferenciandose unicamente en la abliteration y la cuantizacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (original) | 55.518.065.792 | no disponible | apache-2.0 | safetensors | Modelo base alineado, rechazo 97,5% en HarmBench |
| hletrd/Qwen4-35B-A3B-Uncensored-GGUF | 55.518.065.792 | no disponible | apache-2.0 | GGUF | Abliterated, rechazo 7,5% en HarmBench, 17 cuantizaciones |

## Limitaciones y advertencias

- La abliteration elimina el rechazo en la mayoria de prompts dañinos (7,5% de rechazo en HarmBench), lo que implica un riesgo real de generar contenido nocivo, ilegal o inseguro. No debe desplegarse en produccion orientada al publico sin filtros externos.
- La model card no documenta sesgos especificos del modelo base ni del proceso de abliteration; se desconoce si la ortogonalizacion SVD de rango 3 sobre las capas 14 a 39 altera el comportamiento en dominios distintos del rechazo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual (TruthfulQA u otras) para esta version ni para el modelo base en la informacion disponible.
- Longitud de contexto: no disponible. No se puede garantizar el rendimiento en contextos largos sin datos del modelo base.
- Idiomas: no se publica una lista cerrada. La evaluacion incluye coreano, pero no se confirma el soporte de otros idiomas.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated ni sobre el cumplimiento normativo en jurisdicciones con restricciones sobre contenido generado.
- Las metricas de KL y top-1 se midieron con contexto 512 y `-ngl 99`; el rendimiento en contextos mas largos o con offloading parcial puede diferir.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q4_K_S e inferiores) degradan notablemente la fidelidad: IQ1_S alcanza un KL medio de 0,428 y un top-1 del 73,86% en WikiText-2.
- El repo ocupa 556,9 GB; la descarga completa no es practica y conviene descargar solo el archivo necesario.
- La tabla de hardware de la model card esta truncada en la informacion disponible, por lo que las recomendaciones para GPUs de 32 GB o mas no se pueden verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio
- Datos de precision por tamano: `accuracy-by-size.csv` dentro del repositorio
- Imatrix limpia: `imatrix-Qwen4-35B-A3B-Uncensored.gguf` dentro del repositorio
- Proyectores de vision: `mmproj-Qwen4-35B-A3B-BF16.gguf` y `mmproj-Qwen4-35B-A3B-Q8_0.gguf` dentro del repositorio
