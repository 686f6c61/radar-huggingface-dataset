# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini Uncensored MLX 4-bit es una cuantizacion en 4 bits para MLX de KRAFTON/Raon-1-mini, una version "abliterated" y sin censura del modelo base de KRAFTON. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`, lo que permite inferencia local en equipos con memoria unificada sin necesidad de GPU dedicada. La cuantizacion reduce el peso del modelo a 19,90 GB, un tamano que cabe en Macs con 24 GB o mas de memoria unificada.

El modelo base es un transformer de tipo MoE (Mixture of Experts), segun las etiquetas del repositorio, con soporte para coreano e ingles. La version "uncensored" elimina los mecanismos de rechazo mediante tecnicas de abliteration, de modo que responde a peticiones que el modelo base rechazaria. Es relevante para desarrolladores que necesitan un modelo local en macOS con capacidad de razonamiento y generacion de texto sin restricciones de contenido, aunque con las advertencias legales y eticas que ello implica.

La ficha se basa en la informacion disponible en el repositorio de Hugging Face y en su model card. No se dispone de datos detallados sobre la arquitectura interna, el numero de parametros o los datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun etiquetas del repositorio; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa max length 8.192) |
| Tipos de cuantizacion | 4-bit MLX |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer de tipo MoE, segun las etiquetas `moe` del repositorio. La version publicada por hletrd aplica dos transformaciones: abliteration para eliminar los mecanismos de rechazo del modelo original y cuantizacion a 4 bits en formato MLX para ejecucion en Apple Silicon. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La model card proporciona datos de fidelidad de la cuantizacion frente al modelo base en BF16 (MXFP8 dequantizado): la divergencia KL en Wiki es de 0,058109 con un 90,24% de coincidencia top-1; en Chat, KL de 0,022455 con 92,94% top-1; y en Held, KL de 0,022447 con 92,08% top-1. La tasa de rechazo en HarmBench-200 y Alpaca-100 es del 0,0%, confirmando el comportamiento "uncensored". El modelo soporta un modo de razonamiento (thinking) que puede desactivarse mediante `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K evaluado).
- Comprension lectora y conocimiento general (MMLU, ARC-Challenge, HellaSwag evaluados).
- Seguimiento de instrucciones (IFEval evaluado).
- Modo de razonamiento opcional (thinking) activable o desactivable.
- Comportamiento sin censura: no rechaza peticiones en HarmBench-200 ni Alpaca-100 (0,0% de rechazo).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en macOS: el modelo esta cuantizado en 4 bits para MLX y pesa 19,90 GB, por lo que puede ejecutarse en Apple Silicon con 24 GB o mas de memoria unificada usando `mlx-lm`, sin necesidad de GPU dedicada.
- Asistentes conversacionales en coreano e ingles: el modelo soporta ambos idiomas y puede gestionar conversaciones multi-turno con un modo de razonamiento opcional que se desactiva para respuestas directas.
- Evaluacion de modelos sin censura en investigacion: la tasa de rechazo del 0,0% en HarmBench-200 y Alpaca-100 lo hace adecuado para estudiar el comportamiento de modelos abliterated en entornos controlados de investigacion.
- Generacion de codigo y matematicas: con un 90,90% en GSM8K (strict) y 92,04% (flex), es util para tareas de resolucion de problemas matematicos y generacion de texto tecnico.
- Prototipado rapido en entornos de desarrollo: la instalacion con `mlx-lm` y la ejecucion mediante `mlx_lm.generate` permiten integrar el modelo en scripts y pipelines de desarrollo en macOS.
- Seguimiento de instrucciones en produccion ligera: con un 83,18% en IFEval (prompt strict) y 88,25% (inst strict), es adecuado para tareas de instruccion estructurada donde no se requiere el maximo rendimiento del modelo base.

## Benchmarks y rendimiento

Evaluacion comparativa frente al modelo base KRAFTON/Raon-1-mini en BF16, con thinking desactivado, decodificacion greedy y longitud maxima de 8.192 (lm-eval):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

Fidelidad de la cuantizacion MLX 4-bit frente a BF16:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 4-bit | 19,90 GB | 0,058109 / 90,24% | 0,022455 / 92,94% | 0,022447 / 92,08% | 32/33 (BF16: 32/33) | 0,0% / 0,0% |

## Requisitos de hardware

- VRAM/memoria estimada: 19,90 GB de pesos en cuantizacion 4-bit MLX; se recomienda al menos 24 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA; el formato MLX es especifico de Apple.
- Cabe en consumer GPU: no aplica en el sentido habitual; cabe en Macs con 24 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria oficial para MLX). Requiere `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1` segun la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini Uncensored MLX 4-bit | no disponible | no disponible | Apache 2.0 | MLX 4-bit | Hugging Face (hletrd) |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | no disponible | BF16 | Hugging Face (KRAFTON) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada. La unica comparativa directa disponible es frente al modelo base KRAFTON/Raon-1-mini, cuyos resultados se muestran en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo es "uncensored" (abliterated): no rechaza peticiones en HarmBench-200 ni Alpaca-100 (0,0% de rechazo), lo que implica que puede generar contenido danino o inapropiado. Su uso en produccion requiere filtros y politicas de moderacion externas.
- La abliteration degrada ligeramente el rendimiento: -1,44 pp en GSM8K (strict), -2,03 pp en IFEval (prompt strict) y -1,92 pp en IFEval (inst strict) frente al modelo base.
- La cuantizacion 4-bit introduce divergencia respecto al BF16: KL de 0,058109 en Wiki y coincidencia top-1 del 90,24%, lo que puede afectar a tareas sensibles a la precision.
- Idiomas limitados a coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no esta documentada; la evaluacion usa un maximo de 8.192 tokens, pero no se confirma cual es la ventana real del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede entrar en conflicto con legislacion local y con las politicas de las plataformas donde se despliegue.
- El formato MLX es especifico de Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni sobre su proceso de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Grafica de KL medio: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de coincidencia top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
