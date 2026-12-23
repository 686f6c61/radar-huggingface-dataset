# gitcommit90/spotext

## Resumen

Spotext es un detector de texto generado por IA orientado al ambito educativo, desarrollado por Joseph Yaksich y Public Bytes. Se presenta como un modelo gratuito y de codigo abierto que funciona integramente en el navegador en spotext.com, de modo que los ensayos de los estudiantes no se envian a ningun servidor para su analisis. El modelo resalta las frases que parecen escritas por IA y emite un veredicto global del documento: Human, AI, AI-assisted o Mixed.

Tecnicamente es un fine-tuning de `Qwen/Qwen3-4B-Instruct-2507` (4.022 millones de parametros) convertido en un modelo de clasificacion de tokens con una cabeza de tres clases (`Human`, `AI`, `AI-assisted`). Se entreno con el framework Halo 1.3.0 de White Circle mediante adaptadores LoRA r32/alpha64 fusionados en fp32, y se complementa con una sonda documental de regresion logistica multinomial sobre estados ocultos de las capas 27 y 36.

Su relevancia actual radica en la combinacion de una tasa de falsos positivos muy baja sobre escritura humana real y un rendimiento competitivo frente a Pangram 4 en los protocolos publicados del informe tecnico de Pangram 4 (arXiv:2607.27183), todo bajo licencia Apache-2.0 y con inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con cabeza de clasificacion de tokens de 3 clases (`Human`, `AI`, `AI-assisted`) |
| Parametros totales | 4.022.475.779 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; evaluado en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, sha256 `ea6000b2850dce1a3b5ebd0c4bf0ad45f20b2c8f2428f0e6f85e4ba58ef1ae6a`) |

## Arquitectura y entrenamiento

Spotext parte de `Qwen/Qwen3-4B-Instruct-2507` y lo adapta a una tarea de etiquetado por token con tres clases. El entrenamiento se realizo con el framework Halo 1.3.0 (`scripts/training/token_classification.py`), empleando adaptadores LoRA de rango 32 y alpha 64 fusionados en fp32, con una fusion 50/50 en el paso 13.154. El dataset de entrenamiento es `gitcommit90/spotext`, publicado en el Hub.

Sobre el modelo se anade una sonda documental bloqueada (`l27l36-tok-3cls-probe-v8m-l23000.pt`), una regresion logistica multinomial con L2 = 3000 sobre un vector de 10.252 dimensiones que combina medias y desviaciones tipicas de los estados ocultos de las capas 27 y 36 con 12 estadisticas de logits de token. La lectura en inferencia usa ventanas de 512 tokens con paso de 256, windowing Repeat2, Ramp-128 con peso maximo 0.25 y un umbral fijo de 0.5025.

## Capacidades

- Clasificacion de tokens y de documentos para deteccion de texto generado por IA.
- Etiquetado por frase y veredicto global del documento (Human, AI, AI-assisted, Mixed).
- Deteccion de contenido AI-assisted, es decir, texto humano editado o pulido con IA.
- Evaluacion de textos cortos, con resultados publicados para documentos de menos de 50 palabras.
- Robustez frente a ataques de humanizacion y parafraseo (evaluada en DetectRL y en el conjunto StealthGPT de UChicago).
- Capacidad de ejecucion local en navegador mediante el despliegue de spotext.com.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (el modelo esta especializado en clasificacion, no en generacion abierta).
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Revision de ensayos academicos en el aula: el profesor pasa el texto por el detector y obtiene el resaltado de frases sospechosas y un veredicto global. El umbral fijo de 0.5025 y la tasa de falsos positivos de 0.085% sobre 25.996 ensayos de PERSUADE 2.0 lo hacen adecuado para evitar acusaciones erroneas.
- Deteccion en el navegador con privacidad: al ejecutarse en spotext.com sin enviar el texto a un servidor, encaja en entornos educativos con requisitos de proteccion de datos de menores.
- Filtrado de contenido en plataformas de evaluacion: integrado como paso previo en un pipeline de correccion, permite marcar envios con porcentaje elevado de texto IA antes de la revision humana.
- Analisis de trabajos de investigacion y peer review: los resultados en el conjunto Saha Peer Review (0.0% de falsos positivos humanos y 99.6% en el caso dificil BP-EP-HI) lo hacen util para triaje editorial.
- Monitorizacion de foros y comunidades: la ventana de 512 tokens con paso de 256 permite procesar publicaciones largas por fragmentos y agregar la puntuacion documental.
- Auditoria de contenido generado en pipelines internos: puede usarse para verificar que textos supuestamente humanos en informes o formularios no han sido producidos por un LLM.

## Benchmarks y rendimiento

Reproduccion verificada con 3 semillas sobre `eval_public` (Baby MELD, 4.016 filas, sin solapamiento):

| Modelo | TPR @ 1% FPR | AUROC | FPR humano @ t | FNR IA @ t |
|---|---:|---:|---:|---:|
| Baseline: Qwen3-4B-Instruct-2507 (cabeza sin entrenar) | 3.7356% ± 3.24 | 52.1008% ± 11.73 | 20.1667% | 71.9054% |
| Spotext (sonda documental bloqueada) | 99.9668% ± 0.00 | 99.9908% ± 0.00 | 0.0000% (0/1.000) | 0.0332% (1/3.016) |

Comparativa publica frente a Pangram 4 (protocolos del informe tecnico arXiv:2607.27183, BF16):

| Benchmark | Metrica | Spotext | Pangram 4 |
|---|---|---:|---:|
| T25-26 Full MELD (227.998 filas) | TPR @ 1% FPR (FN / 220.136 IA) | 99.995% (11 FN) | 99.990% (21 FN) |
| T25-26 Full MELD, por generador | GPT-5.4-Mini / Gemini-3-Flash / Claude-Haiku / Qwen-3.6-Plus | 100.00 / 99.995 / 100.00 / 99.985% | 99.989 / 99.991 / 99.989 / 99.993% |
| T18 UChicago Standard | TPR @ 1% FPR (AUROC) | 99.86% (99.99%) | 100.00% (99.9997%) |
| T18 UChicago Standard <50w | TPR @ 1% FPR (AUROC) | 97.42% (99.82%) | 99.70% (99.9888%) |
| T18 UChicago StealthGPT | Full / <50w TPR @ 1% FPR | 87.87% / 47.26% | 98.93% / 73.32% |
| T19 UChicago Humans (7.968 docs) | Falsos positivos humanos | 0/7.968 (0.00%) | 0/7.968 (0.00%) |
| T20 VUB (40 docs IA) | Recall IA completa | 100.0% (40/40) | 100.0% (39/39) |
| T21 GEDESub (569 docs, 95 H) | Overall / Full / Improved / Humanized TPR @ 1% | 99.16 / 100.0 / 98.42 / 98.94% (0/95 FP H) | 100.0 / 100.0 / 100.0 / 100.0% |
| T22 Perkins et al. (114 docs) | Baseline / Manipulated AI accuracy media | 100.0% / 96.9% | 100.0% / 94.1% |
| T23 Epoch AI (1.089 docs) | Non-human FNR / Strict AI-only FNR / Human FPR | 0.67% (4/594) / 2.36% (14/594) / 0.61% (3/495) | no disponible / 2.86% / 0.00% (0/495) |
| T24 DetectRL (72.548 filas) | Avg F1 / Human-Writing F1 | 94.07 / 93.60 | 95.30 / 90.77 |
| T24 DetectRL AUROC | Multi-Domain / Multi-LLM / Multi-Attack | 99.18 / 98.75 / 98.93 | 97.02 / 97.32 / 97.22 |
| T27 Sem-Detect | AUROC / TPR @ 1% / TPR @ 0.1% | 99.874% / 96.28% / 82.73% | 97.8% / 95.5% / 95.5% |
| T28 Saha Peer Review | Human FP / Easy BP-EP-HI / Hard BP-EP-HI | 0.0% / 100-100-99.9 / 100-100-99.6% | 0.0% / 98.2-100-96.3 / 100-100-98.9% |
| T28 Saha H-AI Polished Human | Easy / Hard H-AI FPR | 0.33% / 0.48% | 1.4% / 2.5% |
| T29 OpAI-Bench (42.786 filas) | Mean AI Share v0 / v4 / v8 | 0.15% / 4.90% / 74.13% | 0.00% / 5.48% / 69.50% |

Benchmarks adicionales de escritura estudiantil y equidad:

| Benchmark | Ambito / metrica | Spotext |
|---|---|---:|
| PERSUADE 2.0 (25.996 ensayos) | FPR global (22/25.996) · >=300 palabras: aprendices de ingles (0/1.289), discapacidad (0/1.388), negros (0/3.051), asiaticos (0/1.416), multirraciales (0/721) | 0.085% FPR · 0 FP en los 5 subgrupos |
| Liang et al. ESL Bias | FPR humano en TOEFL (0/91), Hewlett (0/88), ensayos universitarios (0/70) | 0.0% FPR (0/249) |
| Russell et al. | Recall IA / recall parafraseado (F1 98.7) | 100.0% / 100.0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 4.022 millones de parametros, en BF16 los pesos ocupan aproximadamente 8 GB; en cuantizaciones de 8 bits o 4 bits el requisito se reduce de forma proporcional, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion en navegador en spotext.com, lo que sugiere despliegue en cliente o en hardware modesto, aunque no se detalla.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (segun los tags del Hub). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spotext | 4.022 M | no disponible | TPR @ 1% FPR 99.995% en Full MELD; 0/7.968 FP humanos en UChicago | Apache-2.0 | Hugging Face + spotext.com |
| Pangram 4 | no disponible | no disponible | TPR @ 1% FPR 99.990% en Full MELD; 0/7.968 FP humanos en UChicago | no disponible | Comercial (referencia en el informe tecnico) |
| Qwen/Qwen3-4B-Instruct-2507 (base sin entrenar) | 4.022 M | no disponible | TPR @ 1% FPR 3.7356% en Baby MELD; AUROC 52.10% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el autor publica resultados de equidad sobre PERSUADE 2.0 y Liang et al. con 0 falsos positivos en subgrupos, pero no se documentan sesgos adicionales por genero, edad u otras variables.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea; el modelo declara un umbral fijo de 0.5025 y una tasa de falsos positivos de 0.085% en PERSUADE 2.0.
- Limitaciones de contexto o idioma: solo ingles; el rendimiento cae en documentos de menos de 50 palabras (TPR @ 1% FPR de 47,26% en UChicago StealthGPT) y en ataques de humanizacion (StealthGPT full 87,87% frente al 98,93% de Pangram 4).
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tambien es Apache-2.0.
- Caveats para produccion: el modelo depende de una sonda documental con umbral fijo, por lo que cambios en la distribucion de textos pueden requerir recalibracion. El proyecto tiene 42 descargas y 0 likes en el Hub, lo que indica una adopcion todavia muy limitada. Los resultados de benchmarks provienen del propio autor y no de una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitcommit90/spotext
- Demo / informe tecnico: https://huggingface.co/spaces/gitcommit90/spotext
- Dataset de entrenamiento: https://huggingface.co/datasets/gitcommit90/spotext
- Aplicacion web: https://spotext.com
- Repositorio GitHub: https://github.com/Public-Bytes/spotext
- Informe tecnico Pangram 4 (referencia): https://arxiv.org/abs/2607.27183
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
