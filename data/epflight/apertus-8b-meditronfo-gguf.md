# EPFLiGHT/Apertus-8B-MeditronFO-GGUF

## Resumen

Apertus-8B-MeditronFO-GGUF es la version cuantizada a 4 bits del modelo medico Apertus-8B-MeditronFO, desarrollado por el laboratorio LiGHT de la EPFL dentro del proyecto MeditronFO. Se trata de un modelo de lenguaje especializado en medicina y salud, construido sobre la arquitectura Apertus de 8.000 millones de parametros y afinado sobre el corpus Fully Open Meditron, un conjunto de datos clinicos auditables y de acceso abierto.

El modelo resuelve el problema de desplegar un LLM medico de calidad en hardware modesto: la cuantizacion Q4_K_M con importance matrix reduce el peso a 5,1 GB, lo que permite ejecutarlo en portatiles, CPUs y GPUs de consumo mediante llama.cpp. Segun la model card, el rendimiento en benchmarks medicos de opcion multiple practicamente iguala al modelo bf16 original, con una caida de unos 2 puntos en HealthBench.

Su relevancia actual reside en la combinacion de licencia Apache 2.0, apertura total del pipeline de datos y entrenamiento, y un formato GGUF listo para produccion con llama-server. Esto lo convierte en una alternativa auditable y desplegable localmente frente a modelos medicos propietarios o de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Apertus-8B), no disponible el detalle exacto de capas y atencion |
| Parametros totales | 8.053.338.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con importance matrix (unico archivo publicado); se incluye imatrix.gguf para generar otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Q4_K_M de 5,1 GB e imatrix.gguf de 11 MB) |

## Arquitectura y entrenamiento

El modelo base es Apertus-8B-MeditronFO, un transformer de 8.000 millones de parametros afinado por LiGHT (EPFL) sobre el corpus Fully Open Meditron. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite al modelo de precision completa y al preprint asociado.

La innovacion principal de esta publicacion es el proceso de cuantizacion: la importance matrix se calculo sobre 300 conversaciones (408.000 tokens) del corpus MeditronFO (Curated QA, Synthetic Curated QA y viñetas sinteticas), renderizadas con la plantilla de chat. La conversion y cuantizacion se realizaron con `convert_hf_to_gguf.py`, `llama-imatrix` y `llama-quantize` de llama.cpp (commit 08dc1ce). La plantilla de chat utilizada es la de Apertus en llama.cpp, que renderiza las conversaciones igual que la plantilla original del modelo, ya que llama-server no acepta esta ultima directamente.

## Capacidades

- Generacion de texto especializada en dominios medico y clinico.
- Respuesta a preguntas de opcion multiple sobre conocimiento medico (MedQA, MedMCQA, PubMedQA, MedXpertQA).
- Razonamiento clinico y respuesta a preguntas de salud abiertas (evaluado con HealthBench).
- Seguimiento de instrucciones en formato estricto (evaluado con IFEval).
- Conversacion multi-turno mediante plantilla de chat compatible con llama.cpp.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia clinica local en entornos con recursos limitados: el archivo Q4_K_M de 5,1 GB se ejecuta en portatiles y CPUs mediante llama.cpp, lo que permite desplegar un asistente medico sin conexion ni GPU dedicada.
- Triaje y respuesta a preguntas medicas de opcion multiple: el modelo mantiene precision cercana al bf16 en MedQA (60,3 frente a 60,7) y MedMCQA (51,5 frente a 52,0), adecuado para sistemas de formacion y evaluacion medica.
- Investigacion sobre LLMs medicos auditables: al estar entrenado sobre un corpus abierto y documentado, sirve para reproducir experimentos y estudiar sesgos en pipelines clinicos.
- Generacion de resumenes y respuestas sobre literatura biomedica: su rendimiento en PubMedQA (73,3 en Q4_K_M, superior al bf16 en esta metrica) lo hace util para tareas de preguntas sobre articulos cientificos.
- Prototipado rapido de aplicaciones de salud: con `llama-server -hf EPFLiGHT/Apertus-8B-MeditronFO-GGUF:Q4_K_M --jinja` se levanta un endpoint compatible con la API de chat en minutos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye la importance matrix y datos de divergencia KL, util para equipos que quieran generar sus propias cuantizaciones y medir la perdida de calidad.
- Educacion medica y simulacion de casos: las viñetas sinteticas del corpus de entrenamiento y la plantilla de chat permiten construir escenarios conversacionales de practica clinica.

## Benchmarks y rendimiento

Resultados de precision (%) del modelo bf16 (vLLM) y del Q4_K_M (llama-server) en el mismo harness (lm-eval, plantilla de chat, hasta 4.096 tokens nuevos):

| Benchmark | bf16 greedy | Q4_K_M greedy | bf16 mean@4 | Q4_K_M mean@4 |
|---|---:|---:|---:|---:|
| MedQA | 60,7 | 60,3 | 57,8 ± 1,5 | 57,9 ± 1,1 |
| MedMCQA | 52,0 | 51,5 | 50,3 ± 0,2 | 49,8 ± 0,7 |
| PubMedQA | 71,4 | 73,3 | 68,9 ± 0,6 | 69,3 ± 1,5 |
| MedXpertQA | 15,1 | 14,2 | 13,6 ± 0,5 | 13,5 ± 0,7 |
| MMLU-Pro health | 48,3 | 45,5 | 44,8 ± 2,1 | 44,6 ± 2,4 |
| IFEval (prompt, strict) | 38,6 | 42,5 | 39,2 ± 1,9 | 41,9 ± 1,3 |
| HealthBench (grader Gemma-4-31B) | no disponible | no disponible | 42,6 ± 0,3 | 40,8 ± 0,3 |

Metricas de calidad de la cuantizacion frente al bf16 sobre 100 conversaciones retenidas (116.000 tokens), con `llama-perplexity --kl-divergence`:

| Metrica | Q4_K_M vs bf16 |
|---|---:|
| Divergencia KL media | 0,051 |
| Mismo token top-1 | 91,1 % |
| Ratio de perplejidad | 1,055 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6 GB para el archivo Q4_K_M de 5,1 GB, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); tambien funciona en A100 y H100 aunque el modelo es pequeno para ellas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; tambien en CPU pura y en portatiles, segun la model card.
- Opciones de despliegue: llama.cpp mediante `llama-server` o `llama-cli` con `--jinja`; requiere una build de llama.cpp con soporte Apertus.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apertus-8B-MeditronFO-GGUF (este) | 8,05 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Version 4-bit del modelo medico abierto de EPFL |
| Apertus-8B-MeditronFO | 8,05 B | no disponible | Apache 2.0 | safetensors (bf16) | Modelo de referencia; mejor HealthBench, mas pesado |
| Apertus-8B-MeditronFO-FP8 | 8,05 B | no disponible | Apache 2.0 | no disponible | Cuantizacion FP8; perdida en HealthBench similar al Q4_K_M |

No se dispone de datos de otros modelos medicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Puede generar contenido no verificado factualmente, logicamente inconsistente o con sesgos presentes en los datos de entrenamiento.
- Esta especializado en medicina y pensado para evaluacion de tareas medicas; debe usarse como herramienta de asistencia, nunca como fuente definitiva de informacion.
- Solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion Q4_K_M pierde aproximadamente 1,9 puntos en HealthBench respecto al bf16, aunque las diferencias en benchmarks de opcion multiple estan dentro de la variabilidad entre ejecuciones.
- Requiere una build de llama.cpp con soporte Apertus y la plantilla de chat especifica; llama-server no acepta la plantilla original del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el uso clinico real exige validacion, supervision humana y cumplimiento normativo adicional.
- Riesgo de alucinacion relevante en un dominio de alto impacto como la salud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO
- Version FP8: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO-FP8
- Coleccion MeditronFO: https://huggingface.co/collections/EPFLiGHT/meditronfo
- Dataset Fully Open Meditron: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Preprint (arXiv): https://arxiv.org/abs/2605.16215
- Repositorio GitHub: https://github.com/EPFLiGHT/FullyOpenMeditron
- Web del proyecto: https://meditron.light-laboratory.org/
- llama.cpp: https://github.com/ggml-org/llama.cpp
