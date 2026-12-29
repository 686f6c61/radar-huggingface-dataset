# Lucasgitguy-co/LvW-Dictate-1.5B-OpenVINO

## Resumen

LvW-Dictate-1.5B-OpenVINO es la version en formato OpenVINO IR del modelo de generacion de texto LvW-Dictate-1.5B, desarrollado por el usuario Lucasgitguy-co. Consiste en dos variantes cuantizadas (int8 e int4) exportadas con optimum-intel y comprimidas con NNCF mediante la herramienta lvw-calibrate. El modelo original esta orientado a tareas de "dictado", es decir, limpieza de transcripciones con disfluencias del habla, y se ha entrenado sobre los datasets Lucasgitguy-co/lvw-dictate-cleanup y amaai-lab/DisfluencySpeech.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en hardware Intel (CPU, GPU y NPU) y en CPUs de Apple silicon sin necesidad de GPU dedicada, algo util para despliegues en portatiles o entornos edge. Con 1.500 millones de parametros y pesos de 1041 MiB (int8) y 636 MiB (int4), el modelo cabe en maquinas modestas y mantiene un grado de fidelidad razonable respecto al modelo BF16 original segun las metricas de KL divergence publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Dense K2-Horizon, compatible tensor a tensor con Llama) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos int8) e int4 (NNCF AWQ + scale-estimation con calibracion en wikitext2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (carpetas int8/ e int4/) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso denominado K2-Horizon. Segun la model card, la arquitectura Dense K2-Horizon es equivalente a Llama "tensor por tensor", hasta el punto de que el exportador optimum-intel, que no reconoce el model_type `k2_horizon`, puede exportar el modelo usando una copia de la configuracion con `model_type: llama` y produce logits identicos a la version original. Esta variante OpenVINO se ha generado a partir de LvW-Dictate-1.5B (commit `3c46930`), exportado con optimum-intel y comprimido con NNCF.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible. La model card menciona que el modelo se asocia con el dataset Lucasgitguy-co/lvw-dictate-cleanup y amaai-lab/DisfluencySpeech, orientados a la limpieza de disfluencias en transcripciones. La cuantizacion int4 emplea NNCF AWQ junto con scale-estimation y un conjunto de calibracion derivado de wikitext2, con evaluacion sobre un held-out propio y medicion de KL divergence frente al modelo BF16 en 8160 tokens (32 chunks de 512 tokens). No se especifica si hubo RLHF, DPO ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto en ingles.
- Limpieza de transcripciones: eliminacion de muletillas y disfluencias propias del habla dictada (segun el nombre y los datasets asociados).
- Inferencia en hardware Intel (CPU, iGPU, NPU) y Apple silicon CPU via OpenVINO Runtime.
- Ejecucion mediante optimum-intel (OVModelForCausalLM) con el ecosistema Hugging Face / transformers.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".

## Casos de uso

- Limpieza automatica de dictados: el modelo puede procesar transcripciones en bruto de un dictado y devolver texto limpio sin muletillas; el fin especifico del modelo (LvW-Dictate) y los datasets DisfluencySpeech apuntan a este escenario.
- Integracion en aplicaciones de escritorio con CPU Intel: gracias a OpenVINO, el modelo se puede embeber en herramientas de productividad que no disponen de GPU, ejecutandose en CPU/NPU con un footprint de 636 MiB en int4.
- Procesamiento en portatiles Apple silicon sin GPU dedicada: el export se puede ejecutar en la CPU del Apple M4 a aproximadamente 30 tok/s en int8 (segun la tabla del autor).
- Prototipado en entornos edge: despliegue en dispositivos Intel con NPU (por ejemplo, Intel Core Ultra) donde se quiera generacion de texto local sin conectividad.
- Pipelines de pre-procesado de audio->texto: etapa previa a un ASR que limpia la salida antes de almacenarla o pasarla a un LLM mayor.
- Banco de pruebas de cuantizacion: comparacion de variantes int8 vs int4 con metricas de KLD y "same top token" para validar la perdida de calidad frente al modelo BF16 en tareas de limpieza.

## Benchmarks y rendimiento

Metricas de KL divergence respecto al modelo BF16 y velocidad en Apple M4 (16 GB, 128 tokens nuevos, greedy):

| Variante | KLD medio | Percentil 99 | Same top token | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0.0030 | 0.015 | 96.9% | 75.0 |
| MLX 4bit | 0.2803 | 1.640 | 72.3% | 125.1 |
| OpenVINO int8 (CPU) (este repo) | 0.0076 | 0.036 | 94.6% | 30.5 |
| OpenVINO int4 (CPU) (este repo) | 0.1377 | 0.806 | 80.7% | 21.0 |
| GGUF Q4_K_M (llama.cpp, referencia) | 0.1144 | no disponible | no disponible | no disponible |
| GGUF Q4_K_M dynamic (llama.cpp, referencia) | 0.0221 | no disponible | no disponible | no disponible |

Medido el 2026-12-08. No hay resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 1.7 GB; la variante int8 pesa 1041 MiB y la int4 636 MiB en disco. La RAM necesaria durante la inferencia es aproximadamente el tamano del modelo cuantizado mas overhead de OpenVINO y contexto.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para Intel CPU, iGPU, NPU y Apple silicon CPU. No se documentan requisitos de A100/H100/RTX 4090.
- Cabe en consumer: si, en PCs portatiles con CPU Intel modernas y en Apple silicon (probado en M4 16 GB).
- Despliegue: OpenVINO Runtime via optimum-intel (`OVModelForCausalLM.from_pretrained(..., subfolder="int8"|"int4")`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato (para GGUF existe un repo separado: LvW-Dictate-1.5B-GGUF).
- Rendimiento medido: 30.5 tok/s (int8 CPU) y 21.0 tok/s (int4 CPU) en Apple M4 16 GB generando 128 tokens greedy. No hay datos de latencia ni throughput en Intel CPU/NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Licencia | Rendimiento cuantizado | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Dictate-1.5B-OpenVINO (este) | 1.5B | no disponible | OpenVINO IR, Apache 2.0 | KLD int8 0.0076 / int4 0.1377 | HF (43 descargas) |
| LvW-Dictate-1.5B (BF16) | 1.5B | no disponible | PyTorch, Apache 2.0 | referencia (0 KLD) | HF |
| LvW-Dictate-1.5B-GGUF | 1.5B | no disponible | GGUF, Apache 2.0 | Q4_K_M 0.1144 / dynamic 0.0221 | HF |
| LvW-Dictate-1.5B MLX (8bit/4bit) | 1.5B | no disponible | MLX | 0.0030 / 0.2803 | HF |

No se han identificado modelos comparables de terceros en la informacion proporcionada, por lo que no se incluye comparativa con alternativas externas.

## Limitaciones y advertencias

- Idioma: solo ingles; no hay soporte multilingue declarado.
- Ambito: el modelo esta especializado en limpieza de dictado; su uso como generador de texto general no esta evaluado y probablemente tenga un rendimiento inferior a modelos generalistas.
- Alucinacion: no se han publicado evaluaciones especificas sobre tasas de alucinacion; al ser un modelo pequeno (1.5B) el riesgo en generacion abierta es no despreciable.
- Perdida por cuantizacion: int4 pierde bastante fidelidad (KLD medio 0.1377, same top token 80.7%); para aplicaciones sensibles conviene int8 o el BF16 original.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta dimensionar despliegues con entradas largas.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial; no obstante, al ser un modelo de autor individual (Lucasgitguy-co) sin soporte corporativo, no hay garantias de mantenimiento.
- Dependencia de OpenVINO Runtime y optimum-intel; requiere versiones compatibles de estas librerias para cargar el modelo.
- Los resultados de rendimiento provienen de una unica plataforma (Apple M4, CPU), no hay datos de Intel CPU/NPU pese a ser el objetivo declarado del formato.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-OpenVINO
- Modelo base (BF16): https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B
- Version GGUF: https://huggingface.co/Lucasgitguy-co/LvW-Dictate-1.5B-GGUF
- Repo de la herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark KLD: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset de limpieza de dictado: Lucasgitguy-co/lvw-dictate-cleanup (en Hugging Face)
- Dataset de disfluencias del habla: amaai-lab/DisfluencySpeech (en Hugging Face)
