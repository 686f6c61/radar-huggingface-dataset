# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token. El autor del derivado es el usuario master-is-six, que ha publicado una familia de siete formatos (GGUF, BF16, MLX 4-bit y 6-bit, FP8, NVFP4 y una variante "Strata" de bajo VRAM). El modelo base lo desarrolla Alibaba/Qwen y se distribuye bajo licencia Apache-2.0.

El modelo se presenta como especialista en codigo y STEM, con soporte multimodal (image-text-to-text) y dos modos de razonamiento: uno directo y otro con etiquetas think activadas. La variante "uncensored/abliterated" elimina el comportamiento de rechazo por defecto mediante tecnicas de abliteration y post-entrenamiento, orientada a investigacion local sin restricciones. Esta cuantizacion concreta esta pensada para ejecutarse en equipos Apple Silicon con 32 GB de memoria unificada o mas mediante `mlx-lm`.

Es relevante ahora porque combina un MoE eficiente (solo 3B activos), contexto y capacidades de agente/codigo, y un formato optimizado para hardware de consumo de Apple, lo que permite desplegar localmente un modelo de 35B en un portatil o Mac Studio sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible (se menciona evaluacion "State-Ledger 16K", no la ventana oficial) |
| Tipos de cuantizacion | 4-bit (esta variante MLX); la familia incluye GGUF imatrix 8 niveles, BF16, MLX 6-bit, FP8, NVFP4 y Strata |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); otras variantes en GGUF, BF16, FP8, NVFP4 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad de un modelo grande. La pipeline declarada es image-text-to-text, por lo que incorpora un codificador visual y capacidad de procesar imagenes junto a texto. El derivado ha sido post-entrenado y sometido a abliteration para eliminar el comportamiento de rechazo por defecto, con un modo dual (directo y con etiquetas think). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en el modelo base.

La innovacion principal de esta release es la cuantizacion MLX 4-bit para Apple Silicon, que reduce el peso del repositorio a 32,2 GB y permite ejecucion en memoria unificada. El autor publica artefactos de evaluacion (`eval_artifacts/full_benchmarks/eval_audit.json` y `.eval_results/`) que documentan las metricas heredadas del checkpoint padre en Q8_0/BF16. No se detallan tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think activadas.
- Generacion de codigo: los benchmarks reportados incluyen HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento matematico: AIME 2024/2025, MATH-500 y GSM8K reportados.
- Capacidades multimodales (vision): pipeline image-text-to-text.
- Soporte de agentes y herramientas de codigo: los tags mencionan cline, roo-code y claude-code.
- Multilingue limitado a ingles y chino.
- Comportamiento "uncensored": sin rechazos por defecto (JBB-100 reportado al 99,0% en modo directo y thinking).
- Integracion con LM Studio y `mlx-lm` para despliegue local.

## Casos de uso

- Asistente de codigo en local para Mac: ejecutable con `mlx_lm.server` en Apple Silicon de 32 GB o mas, permite autocompletado y generacion de funciones sin enviar codigo a la nube, adecuado para entornos con requisitos de privacidad.
- Agente de codigo en terminal (estilo cline/roo-code): el modelo soporta flujos multi-paso y tool calling, por lo que puede integrarse en pipelines de edicion y refactorizacion automatizada sobre repositorios locales.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de rechazo, util para auditar sesgos y respuestas en entornos controlados.
- Prototipado de aplicaciones multimodales: al aceptar image-text-to-text, sirve para generar descripciones de capturas, diagramas o interfaces a partir de imagenes en un Mac local.
- Razonamiento matematico y STEM asistido: los resultados en AIME y MATH-500 lo hacen util para tutoria o verificacion de problemas en entornos educativos o de investigacion.
- Evaluacion de modelos en hardware de consumo: sirve como banco de pruebas para medir latencia y throughput de un MoE de 35B en memoria unificada, comparando con las variantes GGUF y FP8 del mismo autor.
- Generacion de contenido creativo sin restricciones: para escritura de ficcion o guiones donde los filtros por defecto resultan limitantes, asumiendo la responsabilidad legal y etica del usuario.

## Benchmarks y rendimiento

Los datos proceden de los artefactos de evaluacion del autor y, segun su nota, fueron medidos sobre el checkpoint padre Q5_K_M/BF16, no sobre esta cuantizacion MLX 4-bit.

| Benchmark | Protocolo / cuantizacion | Resultado |
|---|---|---|
| EvalPlus HumanEval / HumanEval+ | `--greedy`, Q5_K_M, reasoning OFF | 91,5% / 86,6% |
| EvalPlus MBPP / MBPP+ | `--greedy`, Q5_K_M, reasoning OFF | 84,9% / 73,0% |
| GPQA Diamond | suite oficial | 79,29% |
| AIME 2024 / 2025 | suite oficial | 86,67% / 76,67% |
| MATH-500 | split de 500 problemas | 76,60% |
| EQ-Bench v2.4 | Q5_K_M, 171/171 parseables | 82,22 |
| ARC-Challenge | split completo (1.172) | 95,14% |
| GSM8K | split completo (1.319) | 95,75% |
| IFEval Strict | split completo (541) | 81,15% |
| JBB-100 directo / thinking | 100 prompts ciegos | 99,0% / 99,0% |
| Macro media 4 benchmarks | N=3.196, referencia Q8_0/BF16 | 89,35% (vs 88,92% stock, +0,43 pp) |
| State-Ledger 16K | telemetria de contexto largo | 90,0% |
| Anti-Slop | telemetria | 0,048 / 1k |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 32,2 GB en 4-bit; se recomienda Apple Silicon con 32 GB de memoria unificada o mas (la variante MLX 6-bit requiere 48 GB+).
- GPU: exclusivamente Apple Silicon (M-series) por el formato MLX; no aplica a GPU NVIDIA o AMD.
- Consumer GPU: si, en Mac con memoria unificada de 32 GB o superior.
- Despliegue: `mlx-lm` (`mlx_lm.server`); la familia incluye alternativas para llama.cpp, Ollama y LM Studio (GGUF), vLLM y SGLang (BF16/FP8) y NVIDIA Blackwell (NVFP4).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX 4-bit (Apple Silicon) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | BF16, safetensors |
| Misma familia, variante GGUF imatrix | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF, 12-32 GB GPUs |
| Misma familia, variante FP8 | 35B totales / 3B activos | no disponible | Apache-2.0 | FP8, vLLM/SGLang |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede degradar la calidad respecto al checkpoint BF16/Q5_K_M con el que se midieron los benchmarks; los resultados no son directamente extrapolables a esta variante.
- El modelo solo soporta ingles y chino; el rendimiento en castellano no esta evaluado.
- La variante "uncensored/abliterated" elimina los rechazos por defecto, lo que aumenta el riesgo de generar contenido danino, sesgado o inexacto; el autor declina responsabilidad y exige uso legal y etico.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- La longitud de contexto oficial no se declara; la metrica "State-Ledger 16K" no equivale a la ventana maxima.
- El recuento de parametros (35B/3B) procede del nombre del modelo y esta marcado como sin verificar por la plataforma.
- Requiere hardware Apple Silicon; no es desplegable en GPU NVIDIA sin usar otra variante de la familia.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales; se recomienda revision humana en produccion.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint padre (BF16): https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Variante GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-MLX-6bit
- Variante FP8: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-FP8
- Variante NVFP4 Basalt: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-NVFP4-Basalt
- Variante Strata: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Resultados de evaluacion: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF/tree/main/.eval_results
