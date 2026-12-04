# diarizers-community/DiarizationLM-Gemma-4-E4B-v2

## Resumen

DiarizationLM-Gemma-4-E4B-v2 es un modelo de lenguaje especializado en el post-procesado de salidas de reconocimiento automatico del habla (ASR) y diarizacion de hablantes. Lo desarrolla la comunidad diarizers-community sobre el modelo fundacional google/gemma-4-E4B, un transformer denso de 4B parametros (8.000 millones en los pesos safetensors publicados). Su funcion es tomar transcripciones con etiquetas de hablante ruidosas y corregir tanto los errores de transcripcion como las asignaciones erroneas de hablante, mejorando la precision global del pipeline.

La version v2 se entrena igual que la v1 pero incorpora datos sinteticos no ingleses para dar soporte multilingue. El modelo se distribuye con pesos en bfloat16 (unos 16 GB) y una cuantizacion GGUF Q4_K_M (unos 5,3 GB), lo que permite ejecutarlo en CPU y en GPUs de consumo. Es relevante porque demuestra que un modelo de 4B puede igualar o superar a alternativas de 8B en esta tarea concreta, reduciendo coste de inferencia y latencia.

El modelo se integra en el ecosistema `diarizers` (perfil `fast`) y en la libreria `diarizationlm` de Google, y esta pensado para pipelines de transcripcion de reuniones, call centers y audio conversacional con multiples hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 E4B), pipeline image-text-to-text |
| Parametros totales | 7.996.156.490 (~8B en pesos publicados; modelo base descrito como 4B denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | bfloat16 (safetensors) y GGUF Q4_K_M |
| Idiomas soportados | multilingue (entrenado con datos sinteticos no ingleses); lista concreta no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B, un transformer denso de la familia Gemma 4. Sobre esa base se aplica el framework DiarizationLM (paper arXiv:2401.03506), que formula la correccion de ASR y diarizacion como una tarea de generacion de texto: el modelo recibe la hipotesis de transcripcion con etiquetas de hablante y emite una version corregida. La v2 se entrena igual que la v1 pero anade datos sinteticos no ingleses para ampliar la cobertura multilingue.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base Gemma 4 incorpora capacidades multimodales (image-text-to-text), aunque el uso principal de esta variante es el post-procesado de texto de transcripcion. La innovacion destacable es el uso de un modelo de 4B que, segun los benchmarks del autor, alcanza o supera a un modelo de 8B (DiarizationLM-8b-Fisher-v2) en WDER y cpWER.

## Capacidades

- Post-procesado de transcripciones ASR: corrige errores de palabras y de asignacion de hablante.
- Correccion de diarizacion: reasigna turnos a hablantes y reduce el error de conteo de hablantes (SpkCntMAE).
- Generacion de texto y razonamiento sobre secuencias conversacionales largas (etiquetado long-context).
- Soporte multilingue mediante datos sinteticos no ingleses.
- Capacidades multimodales heredadas del modelo base Gemma 4 (image-text-to-text).
- Integracion con pipelines de audio: ASR + diarizacion + DiarizationLM en `diarizers`.
- Formato GGUF para ejecucion en llama.cpp, Ollama y llama-cpp-python.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones corporativas: el modelo corrige las etiquetas de hablante y los errores de ASR en grabaciones de varios participantes, mejorando la precision de las actas automaticas.
- Analisis de call centers: post-procesa conversaciones agente-cliente para separar correctamente los turnos y reducir errores en la transcripcion, lo que mejora la analitica de calidad y el cumplimiento.
- Subtitulado y transcripcion de audio conversacional: integrado en el perfil `fast` de `diarizers`, permite generar subtitulos con hablantes identificados en CPU con unos 7,6 GiB de RAM.
- Investigacion en diarizacion: sirve como componente de referencia para comparar mejoras de WDER y cpWER en corpus como Fisher, Callhome, ICSI y AMI.
- Pipelines de transcripcion multilingue: al incluir datos sinteticos no ingleses, es adecuado para entornos con audio en varios idiomas.
- Despliegue en hardware limitado: la cuantizacion Q4_K_M (5,3 GB) permite ejecutarlo en GPUs de consumo o en CPU, con generacion aproximadamente 2x mas rapida que el modelo de 12B.
- Procesamiento por lotes de archivos de audio: el modelo corrige salidas de ASR de forma automatica antes de almacenarlas en un sistema de gestion documental.

## Benchmarks y rendimiento

Resultados publicados por el autor con frontend USM + Turn-to-Diarize (WDER y cpWER en %):

| Benchmark | Sistema | WDER (%) | cpWER (%) | SpkCntMAE |
|---|---|---|---|---|
| Fisher (TEST FULL, 172 sesiones) | Baseline (USM + Turn-to-Diarize) | 5,32 | 20,88 | 0,215 |
| Fisher | DiarizationLM-8b-Fisher-v2 (Llama 3 8B) | 3,28 | 18,37 | no disponible |
| Fisher | DiarizationLM-Gemma-4-E4B-v1 (4B) | 2,99 | 17,62 | 0,093 |
| Fisher | DiarizationLM-Gemma-4-E4B-v2 (4B) | 3,03 | 17,63 | 0,105 |
| Callhome (TEST FULL, 20 llamadas) | Baseline | 7,74 | 24,31 | 0,050 |
| Callhome | DiarizationLM-8b-Fisher-v2 | 6,66 | 23,57 | no disponible |
| Callhome | v1 (4B) | 4,92 | 20,69 | 0,000 |
| Callhome | v2 (4B) | 5,20 | 21,03 | 0,000 |
| ICSI (TEST FULL, 3 sesiones) | Baseline | 14,70 | 43,90 | 0,333 |
| ICSI | v1 (4B) | 14,10 | 43,32 | 0,333 |
| ICSI | v2 (4B) | 13,96 | 43,28 | 0,333 |
| AMI (TEST WORD FULL, 16 sesiones) | Baseline | 15,68 | 40,32 | 0,500 |
| AMI | v1 (4B) | 14,89 | 39,57 | 0,438 |
| AMI | v2 (4B) | 14,82 | 39,54 | 0,500 |

Resultados con frontend open source `diarizers` v1.2.0 (`powerset_ward`), WDER / cpWER:

| Perfil / sistema | Fisher (172) | CALLHOME (20) | ICSI (3) | AMI (16) | Micro / Macro WDER |
|---|---|---|---|---|---|
| `acoustic-only` (ECAPA) | 4,49 / 24,58 | 6,07 / 26,81 | 7,82 / 40,14 | 9,48 / 35,68 | 5,65 / 6,96 |
| ECAPA + v1 | 2,76 / 22,08 | 4,60 / 25,40 | 6,99 / 39,52 | 8,71 / 35,03 | 4,16 / 5,77 |
| `fast` (ECAPA + v2) | 2,86 / 22,16 | 4,05 / 24,85 | 6,59 / 39,25 | 8,45 / 34,84 | 4,13 / 5,49 |

En el perfil `fast`, el modelo consume unos 7,6 GiB de RAM en CPU y genera aproximadamente 2x mas rapido que el modelo de 12B.

## Requisitos de hardware

- VRAM estimada: unos 16 GB en bfloat16; unos 5,3 GB en GGUF Q4_K_M.
- GPU recomendadas: A100 o H100 para bfloat16 a gran escala; RTX 4090 (24 GB) para bfloat16 en una sola GPU.
- GPU de consumo: cabe en RTX 3090/4090 con bfloat16; con Q4_K_M cabe en GPUs de 8 GB o menos.
- CPU: el perfil `fast` de `diarizers` ejecuta el GGUF en CPU con unos 7,6 GiB de RAM.
- Despliegue: transformers, llama.cpp, Ollama, llama-cpp-python y la libreria `diarizationlm`; el repo indica compatibilidad con endpoints.
- Latencia y throughput: no se publican cifras absolutas; solo la comparacion relativa (2x mas rapido que el 12B en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WDER Fisher (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiarizationLM-Gemma-4-E4B-v2 | ~8B en pesos (base 4B) | no disponible | 3,03 | apache-2.0 | Hugging Face, GGUF |
| DiarizationLM-Gemma-4-E4B-v1 | ~8B en pesos (base 4B) | no disponible | 2,99 | apache-2.0 | Hugging Face |
| DiarizationLM-Gemma-4-12B-v1 | 12B | no disponible | no disponible | no disponible | Hugging Face (`best-quality`) |
| DiarizationLM-8b-Fisher-v2 (Llama 3 8B) | 8B | no disponible | 3,28 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un producto oficialmente soportado por Google, tal como indica la model card.
- El modelo esta especializado en post-procesado de ASR y diarizacion; no es un modelo generalista de proposito multiple.
- Riesgo de alucinacion en la reescritura de transcripciones: puede introducir palabras o reasignaciones no presentes en el audio original.
- La cobertura multilingue se basa en datos sinteticos; el rendimiento en idiomas reales distintos del ingles no esta cuantificado en la informacion disponible.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B.
- El rendimiento en corpus con pocas sesiones (ICSI, 3 sesiones) presenta intervalos de confianza amplios, por lo que las mejoras deben interpretarse con cautela.
- Para produccion se recomienda validar con datos propios antes de desplegar, dado que las metricas publicadas corresponden a corpus de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-E4B-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Version anterior v1: https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-E4B-v1
- Hermano de 12B: https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-12B-v1
- Paper DiarizationLM: https://arxiv.org/abs/2401.03506
- Repositorio diarizers: https://github.com/diarizers-community/diarizers
- Libreria diarizationlm (Google): https://github.com/google/speaker-id/tree/master/DiarizationLM
- Demo de pipeline de audio: https://huggingface.co/spaces/diarizers-community/diarizers
- Demo GGUF de texto: https://huggingface.co/spaces/diarizers-community/DiarizationLM-GGUF
