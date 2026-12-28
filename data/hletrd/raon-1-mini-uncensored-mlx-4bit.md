# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen
Raon-1-mini-Uncensored-MLX-4bit es una cuantización de 4 bits en formato MLX de KRAFTON/Raon-1-mini, preparada por el usuario hletrd para ejecutarse con `mlx-lm` en Apple Silicon. Se trata de un ajuste fino con técnicas de abliteración (eliminación de direcciones de rechazo en los pesos), lo que busca reducir las negativas del modelo a solicitudes legítimas y permitir un uso menos censurado en entornos controlados.

El modelo mantiene la arquitectura MoE del original y está orientado a generación de texto conversacional en coreano e inglés. La cuantización a 4 bits reduce el peso del repositorio a aproximadamente 19,9 GB, lo que permite desplegarlo en equipos Apple con memoria unificada, evitando la necesidad de GPUs dedicadas. Es relevante ahora porque crece el interés por modelos locales con control total sobre los pesos y por pipelines de agentes que requieren ejecución en hardware de consumo.

El autor publica también los pesos completos en bf16 (hletrd/Raon-1-mini-Uncensored) y compara el impacto de la cuantización frente al modelo base mediante métricas de divergencia KL y acuerdo top-1.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformador; no se detalla la configuración exacta |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información disponible (evaluaciones realizadas con longitud máxima 8.192) |
| Tipos de cuantizacion | 4 bits MLX (cuantización propia de MLX); se menciona MXFP8 de referencia en la evaluación de divergencia |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento
Raon-1-mini-Uncensored-MLX-4bit parte de KRAFTON/Raon-1-mini, un modelo de arquitectura MoE (Mixture of Experts) según las etiquetas del repositorio. Sobre ese modelo base se ha aplicado un proceso de abliteración (modificación de los pesos para eliminar la dirección de rechazo identificada en las activaciones) y principalmente una cuantización a 4 bits específica para MLX, orientada a ejecución local en Apple Silicon.

El autor declara que la cuantización de 4 bits mantiene una alta fidelidad frente al BF16 sin cuantizar: la divergencia KL en WikiText-2 es 0,058109 con un acuerdo top-1 del 90,24%, y en datos de chat la KL baja a 0,022455 con top-1 del 92,94%. No hay información detallada sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset, ni sobre técnicas de RLHF o DPO. Tampoco se detalla si la abliteración conlleva un ajuste posterior o solo la proyección ortogonal de los pesos.

## Capacidades
- Generación de texto conversacional en coreano e inglés.
- Razonamiento y resolución de problemas: en evaluaciones del modelo base se reportan MMLU 5-shot del 78,79%, GSM8K 5-shot del 90,90% (strict) y ARC-Challenge del 69,03%, si bien estas métricas corresponden a la versión BF16 evaluada por el autor.
- Comprensión lectora y razonamiento cotidiano: HellaSwag 10-shot 82,73% accuracy normalizada.
- Seguimiento de instrucciones: IFEval 0-shot con 83,18% prompt strict y 88,25% instruction strict.
- Modo de razonamiento desactivable mediante el parámetro de plantilla de chat `enable_thinking: false`; el repositorio permite respuestas directas sin el bloque de razonamiento explícito.
- Comportamiento "uncensored" tras abliteración: la tasa de rechazo medida en HarmBench-200 y Alpaca-100 es del 0,0%.
- Capacidad de ejecutarse en pipelines de agentes de código a través de `mlx-lm`, con prompts sencillos de un solo paso.

No se documentan capacidades de visión, audio, tool calling o agentes multi-paso en la información disponible.

## Casos de uso
- Asistente local conversacional en Mac: el modelo puede ejecutarse en Apple Silicon mediante `mlx-lm` con un único comando, sin necesidad de GPU dedicada. Es adecuado para asistentes personales o prototipos en escritorio.
- Generación de texto en coreano e inglés: ideal para herramientas que asisten a usuarios bilingües, ya que el modelo declara soporte para estos dos idiomas.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 del repositorio permiten a investigadores medir el compromiso fidelidad/tamaño en cuantizaciones MLX de 4 bits frente al modelo en BF16.
- Investigación sobre seguridad y alineación: el proceso de abliteración y las métricas de rechazo (HarmBench y Alpaca) lo convierten en un caso de estudio para estudiar cómo la eliminación de direcciones de rechazo afecta a las capacidades generales (se observan caídas de 1-2 puntos en IFEval y GSM8K).
- Pruebas de robustez de pipelines de agentes: la integración con prompts de "un solo paso" para agentes de código permite probar de forma cualitativa su comportamiento en tareas de razonamiento e instrucción.
- Despliegue en entornos de desarrollo sin conectividad a la nube: al ser una cuantización de 19,9 GB, puede caber en equipos con memoria unificada suficiente y ejecutarse completamente en local, manteniendo los datos de usuario fuera de servicios externos.
- Inferencia con plantilla de chat configurable: permite alternar entre modo con razonamiento explícito y respuestas directas, útil para escenarios donde se prioriza el tiempo de respuesta.

## Benchmarks y rendimiento
Los datos publicados corresponden a la comparación entre el modelo Uncensored en BF16 y el base KRAFTON/Raon-1-mini, con el razonamiento desactivado (lm-eval, greedy decode, longitud máxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69% | 78,79% | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34% / 92,72% | 90,90% / 92,04% | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28% | 69,03% | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81% | 82,73% | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21% / 90,17% | 83,18% / 88,25% | -2,03 / -1,92 pp |

Métricas de fidelidad de la cuantización MLX 4-bit frente al BF16 (dequantizado MXFP8):

| Cuantizacion | Tamano | KL / top-1 WikiText-2 | KL / top-1 Chat | KL / top-1 Held-out | HB / Alp refusal |
|---|---:|---|---|---|---:|
| MLX 4-bit | 19,90 GB | 0,058109 / 90,24% | 0,022455 / 92,94% | 0,022447 / 92,08% | 0,0% / 0,0% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: no disponible (no se ha inferido a partir del recuento de parámetros). El peso total del repositorio es de 19,9 GB en 4 bits, por lo que se necesita al menos esa cantidad más el margen para el contexto y activaciones.
- GPU recomendadas: no disponible. El formato MLX está diseñado específicamente para Apple Silicon (series M1/M2/M3/M4); no es compatible con GPUs NVIDIA o AMD en su forma actual.
- Cabe en GPU de consumo: no es el propósito; el destinatario son equipos Apple con memoria unificada. En una GPU NVIDIA no es ejecutable con este formato sin conversión previa.
- Opciones de despliegue: `mlx-lm` (requiere mlx, mlx-lm y transformers, con versiones concretas indicadas por el autor). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-4bit | no disponible | no disponible (8.192 en eval) | Apache 2.0 | MLX / safetensors | Cuantización 4-bit con abliteración; KO + EN |
| KRAFTON/Raon-1-mini | no disponible | no disponible | No indicada en la información | Original BF16 | Modelo base, sin abliteración |
| hletrd/Raon-1-mini-Uncensored | no disponible | no disponible | Apache 2.0 | BF16 | Versión completa sin cuantizar del mismo autor |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La abliteración reduce los rechazos a 0,0% en HarmBench-200 y Alpaca-100, lo que implica un riesgo elevado de generar contenido sensible o inapropiado sin filtros. No es apto para aplicaciones de cara al público sin supervisión y moderación adicional.
- El proceso de abliteración deteriora ligeramente capacidades de razonamiento e instrucción: caídas de 1,4 puntos en GSM8K y alrededor de 2 puntos en IFEval respecto al modelo base en BF16.
- La cuantización a 4 bits introduce pequeñas pérdidas de fidelidad (KL entre 0,022 y 0,058 según dominio); las evaluaciones del modelo base pueden no reflejar exactamente el rendimiento de la versión cuantizada.
- Solo soporta coreano e inglés de forma declarada; para otros idiomas no hay garantías de calidad.
- La longitud de contexto efectiva no se ha detallado en la información disponible; las evaluaciones se han hecho con 8.192 tokens como máximo, lo que sugiere que ese es el contexto operativo recomendado.
- Restricciones de licencia Apache 2.0: permite uso comercial, pero incluye cláusulas de patentes y requiere conservar el aviso de licencia y la declaración de cambios.
- Depende de MLX y Apple Silicon; no es portable a entornos CUDA sin reprocesar la cuantización.
- El repositorio citado incluye un prompt para agentes que puede ejecutar acciones locales; conviene revisar dicho prompt antes de usarlo en entornos de producción.
- Riesgo de alucinación estándar en modelos de lenguaje; el modo `enable_thinking: false` puede reducir el razonamiento paso a paso y empeorar tareas complejas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Versión BF16 completa del autor: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/LICENSE
- Comparativa completa de benchmarks: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Gráfico de divergencia KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
