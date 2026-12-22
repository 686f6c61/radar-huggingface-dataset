# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano Uncensored MLX 6-bit es una cuantizacion en 6 bits para MLX (el framework de Apple Silicon) del modelo KRAFTON/Raon-1-nano, un modelo de generacion de texto conversacional desarrollado por KRAFTON y orientado a los idiomas coreano e ingles. La variante publicada por el usuario hletrd aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir la tasa de negativas del modelo, y elimina el bloque MTP (multi-token prediction) del checkpoint original para simplificar la ejecucion en `mlx-lm`.

El modelo resuelve el problema de ejecutar un LLM conversacional de forma local en equipos Apple Silicon con un consumo de memoria reducido (el build ocupa 2,69 GB), manteniendo una fidelidad alta respecto al modelo original en BF16: KL media de 0,010-0,022 y acuerdo top-1 del 93,0-93,75 % segun el conjunto de evaluacion. La cuantizacion y la abliteration apenas degradan las capacidades del modelo base: MMLU cae 0,04 puntos porcentuales, GSM8K 0,53 pp y ARC-Challenge 0,51 pp.

Es relevante ahora porque permite desplegar un modelo conversacional bilingue (coreano/ingles) en portatiles Mac sin GPU dedicada, con licencia Apache 2.0 y sin las restricciones de rechazo tipicas de los modelos alineados, lo que interesa a desarrolladores que necesitan inferencia local sin censura para tareas de investigacion o generacion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Raon-1-nano; sin bloque MTP) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (las evaluaciones usan `max_len=8192`) |
| Tipos de cuantizacion | 6-bit MLX (el tag de la ficha indica tambien 4-bit, pero el build publicado es 6-bit) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`, cuantizado) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-nano es un transformer de generacion de texto conversacional. Esta variante es un finetune del mismo mediante abliteration, una tecnica que identifica y proyecta fuera las direcciones de activacion asociadas al comportamiento de rechazo, de modo que el modelo deja de negarse a responder peticiones. El checkpoint se ha cuantizado a 6 bits en formato MLX y se ha eliminado el bloque MTP (multi-token prediction) presente en el modelo original, lo que simplifica la inferencia con `mlx-lm` a costa de renunciar a la decodificacion especulativa que dicho bloque permite.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card solo documenta el proceso de cuantizacion y abliteration, junto con evaluaciones de fidelidad frente al BF16 original y de capacidad frente al modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y matematicas basicas (GSM8K 54,13 % en modo estricto, 75,21 % flexible).
- Conocimiento general (MMLU 59,99 % en 5-shot).
- Seguimiento de instrucciones (IFEval 75,60 % prompt strict, 82,97 % instruction strict).
- Modo de pensamiento (thinking) opcional: la model card menciona etiquetas think y permite desactivarlo con `enable_thinking: false` en la plantilla de chat.
- Comportamiento sin censura (abliterated): tasa de rechazo del 0,5 % en HarmBench-200 y 0,0 % en Alpaca-100, frente a un modelo alineado convencional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mlx-lm` en Apple Silicon con un checkpoint de 2,69 GB, lo que permite mantener conversaciones multi-turno en un portatil Mac sin GPU dedicada y sin conexion a internet.
- Generacion de contenido creativo sin restricciones: la abliteration reduce la tasa de rechazo al 0,0-0,5 %, por lo que es adecuado para escritura creativa, guiones o ficcion donde los modelos alineados suelen negarse.
- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento del modelo base frente a la version abliterated con metricas de rechazo (HarmBench, Alpaca) y de capacidad (MMLU, GSM8K), util para estudiar el coste de la abliteration.
- Evaluacion de cuantizacion en MLX: el checkpoint sirve como caso de estudio de cuantizacion 6-bit con metricas de fidelidad documentadas (KL 0,010-0,022, top-1 93,0-93,75 %), util para validar pipelines de cuantizacion en Apple Silicon.
- Procesamiento de texto bilingue coreano-ingles: el modelo cubre ambos idiomas, por lo que puede usarse para tareas de generacion, resumen o traduccion informal en entornos donde se mezclan coreano e ingles.
- Prototipado rapido de aplicaciones de chat en local: al integrarse con `mlx-lm.generate` y soportar plantilla de chat, es adecuado para prototipos de asistentes conversacionales en desarrollo sin coste de API.
- Razonamiento matematico de nivel escolar: con un 75,21 % flexible en GSM8K, puede resolver problemas aritmeticos de varios pasos en un entorno local.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente al BF16 original (thinking off):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 6-bit | 2,69 GB | 0,009804 / 93,67 % | 0,021895 / 93,00 % | 0,010994 / 93,75 % | 6/7 (BF16: 6/7) | 0,5 % / 0,0 % |

Capacidad frente al modelo base (BF16, `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03 % | 59,99 % | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66 % / 75,21 % | 54,13 % / 75,21 % | -0,53 / +0,00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 54,18 % | 53,67 % | -0,51 pp |
| HellaSwag (10-shot) | Acc (norm) | 68,30 % | 68,11 % | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82 % / 83,81 % | 75,60 % / 82,97 % | -2,22 / -0,84 pp |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint cuantizado ocupa 2,69 GB en disco; en inferencia se necesita espacio adicional para la cache KV, por lo que se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que la libreria `mlx` esta optimizada para ese hardware. No es compatible con CUDA (A100, H100, RTX 4090) sin reconvertir el checkpoint a otro formato.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano Uncensored MLX 6-bit | No disponible | No disponible | MMLU 59,99 %, GSM8K 54,13 % | Apache 2.0 | Hugging Face (MLX) |
| KRAFTON/Raon-1-nano (base) | No disponible | No disponible | MMLU 60,03 %, GSM8K 54,66 % | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra una degradacion minima en capacidad (0,04-2,22 pp) a cambio de eliminar el comportamiento de rechazo y reducir el tamano a 2,69 GB. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un modelo abliterated, puede producir contenido sensible o inapropiado que un modelo alineado rechazaria.
- Riesgo de alucinacion: no se han publicado metricas de alucinacion; como todo LLM de este tamano, es probable que invente datos en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo coreano e ingles; el contexto maximo no esta documentado (las evaluaciones usan 8192 tokens). El modelo puede rendir peor en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la abliteration elimina las salvaguardas de seguridad, por lo que el responsable del despliegue asume el riesgo de contenido generado.
- Caveat para produccion: la cuantizacion 6-bit introduce una divergencia KL de hasta 0,022 y un acuerdo top-1 del 93,00 % en el conjunto de chat; para tareas sensibles a la precision conviene validar frente al BF16. El checkpoint solo es ejecutable con `mlx-lm` en Apple Silicon.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- BENCHMARKS.md: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
