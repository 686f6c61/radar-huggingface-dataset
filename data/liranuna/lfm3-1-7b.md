# LiraNuna/LFM3-1.7B

## Resumen

LFM3-1.7B es un ajuste fino de tipo refinement sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario LiraNuna y publicado en Hugging Face. Se trata de un modelo de generacion de texto de 1.728.801.536 parametros (aproximadamente 1.7B), orientado a razonamiento, codigo, matematicas, seguimiento de instrucciones y tool calling, con enfasis declarado en respuestas concisas, anti-bucle, formato limpio y capacidades poliglotas de programacion.

El modelo se distribuye en formato bf16 con pesos safetensors y requiere `trust_remote_code=True` para cargarse con transformers, con la advertencia explicita de fijar la version `transformers==5.23.0` porque la 5.24.1 rompe el manejo de cache `past_key_values` / `ShortConv` durante la generacion multi-token. La model card reporta una evaluacion sobre aproximadamente 16.000 elementos de benchmarks publicos, incluyendo un conjunto de retencion (holdout) de 10 suites no vistas.

La relevancia actual del modelo radica en que parte de una arquitectura hibrida de Liquid AI (con capas `ShortConv`) y aplica un refinamiento que, segun el autor, mejora el rendimiento del base en tareas de matematicas de competicion, codigo compilado en varios lenguajes, seguimiento de instrucciones y recuperacion en contexto largo hasta 128K, sin sacrificar perplejidad de modelado de lenguaje (16,78 en WikiText-2). La licencia es `lfm1.0` (etiquetada como "other"), lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas `ShortConv` (familia LFM3 de Liquid AI), clase `Lfm3ForCausalLM` |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K (evaluado en RULER de 8K a 128K) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (en repo GGUF separado) |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (bf16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un refinement del base LiquidAI/LFM3-1.7B, que pertenece a la familia LFM3 de Liquid AI. La arquitectura es un transformer hibrido que incorpora capas `ShortConv`, cuyo manejo de cache es critico para la generacion multi-token (de ahi la advertencia de version de transformers). El autor indica que el 100% de las capas `ShortConv` permanecen intactas respecto al base, es decir, el ajuste no altera esos componentes.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se empleo RLHF o DPO. Si se declara que el refinement se verifico sobre aproximadamente 16.000 elementos de benchmarks publicos y un holdout de 10 suites no vistas, con "zero benchmark contamination". Entre las innovaciones destacadas figuran la reduccion de bucles de generacion (por ejemplo, de 37 a 2 en IFEval a 8K), la eliminacion de `\boxed{}` no solicitado en matematicas informales (de 96,0% a 10,0%), docstrings de Python de una sola linea, y la preservacion de la perplejidad (16,78 en WikiText-2). No se especifican detalles de decodificacion especulativa ni de atencion lineal mas alla de las capas `ShortConv`.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, con formato de respuesta limpio y conciso.
- Razonamiento matematico, incluyendo matematicas de competicion (AIME, AMC, MATH-500) y aritmetica simbolica (GSM-Symbolic).
- Generacion de codigo en multiples lenguajes compilados e interpretados: Python, JavaScript, C++, Go, Rust, Bash, TypeScript, Ruby, C11.
- Tool calling / function calling, con soporte de esquemas JSON (JSONSchemaBench) y BFCL Core-4.
- Razonamiento multi-paso y agentes, con modo de pensamiento controlable mediante `enable_thinking`.
- Recuperacion en contexto largo hasta 128K (evaluado en RULER).
- Capacidades multilingues limitadas: el modelo declara solo ingles, aunque se reportan pruebas con MGSM (multilingual grade school math) y controles multilingues de formato.
- Modo de pensamiento (thinking mode) con etiquetas think, que puede desactivarse para evitar fugas en la salida.
- Abstención honesta ante hechos no conocidos (evaluado en el track de honest abstention).

## Casos de uso

- Asistente de codigo en produccion: el modelo genera funciones en Python, JavaScript, C++, Go y Rust con formato limpio y sin restatement, lo que facilita su integracion en pipelines de CI/CD y revision automatica de parches.
- Resolucion de problemas matematicos de competicion: adecuado para tutoria automatizada o generacion de problemas resueltos, gracias a sus resultados en AIME 2024 (56,67%) y MATH-500 (84,00% a 8K).
- Tool calling en agentes: con BFCL Core-4 al 88,00% y JSONSchemaBench al 95,00%, sirve para orquestar llamadas a APIs y funciones en flujos multi-paso.
- Recuperacion sobre documentos largos: su contexto de hasta 128K y el 100% en RULER permiten usarlo en busqueda aumentada sobre contratos, manuales o bases de conocimiento extensas.
- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con contexto largo, calibracion ante pushback (19/20) y abstención honesta, lo que reduce respuestas inventadas.
- Generacion de JSON y shell sin fences: util para integraciones que requieren salida estructurada directa (raw fence-free JSON/shell, 29/30 en la evaluacion del autor).
- Evaluacion de calidad de codigo y docstrings: genera docstrings de una sola linea y evita bloques ensayisticos de `Parameters:`/`Returns:`, lo que simplifica la revision en entornos con estandares estrictos.
- Despliegue en hardware modesto: al ser un modelo de 1.7B con cuantizaciones GGUF (Q4_K_M, Q5_K_M), puede ejecutarse en GPUs de consumo para prototipado y pruebas locales.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el refinement con el base LiquidAI/LFM3-1.7B.

| Benchmark | Base | Refinement | Delta |
|---|---|---|---|
| Holdout macro promedio (n=2.813) | 59,39% | 68,05% strict / 68,92% loose | +8,66% / +8,83% |
| JSONSchemaBench | no disponible | 95,00% | +20,50% |
| AIME25 + AMC23 | no disponible | 72,86% | +15,76% |
| AIME 2024 | no disponible | 56,67% (17/30) | no disponible |
| FOLIO | no disponible | 48,28% | +10,88% |
| IFBench (prompt-strict) | no disponible | 35,33% | +10,03% |
| BBH-14 Unseen | no disponible | 64,29% | +7,29% |
| MMLU-Pro Non-STEM | no disponible | 55,83% | +6,63% |
| GSM-Symbolic | no disponible | 82,40% | +5,20% |
| MultiPL-E ts+rb | no disponible | 73,75% | +4,65% |
| DROP (F1 / EM) | no disponible | 81,75% / 77,2% | +4,35% |
| MGSM | no disponible | 71,00% | +1,30% |
| IFEval @8K (prompt-strict) | no disponible | 91,31% (494/541) | +2,40% |
| IFEval @2K (prompt-strict) | no disponible | 85,58% (463/541) | +28,09% |
| MMLU-Pro STEM CoT | 66,00% | 73,75% (295/400) | +7,75% |
| GSM8K 5-shot FULL (strict) | 27,29% | 82,87% (1.093/1.319) | +55,58% |
| MATH-500 @8K | no disponible | 84,00% (420/500) | no disponible |
| BBH-13 FULL | no disponible | 87,86% (2.764/3.146) | no disponible |
| ZebraLogic-200 | no disponible | 41,00% (82/200) | no disponible |
| MuSR-300 | no disponible | 61,67% (185/300) | no disponible |
| HumanEval FULL | 85,37% | 93,29% (153/164) | +7,92% |
| HumanEval+ | no disponible | 75,61% (124/164) | no disponible |
| MultiPL-E 5-lang | 62,91% | 65,57% (518/790) | +2,66% |
| Polyglot-48 | 79,17% | 81,25% (39/48) | +2,08% |
| MBPP FULL | 69,80% | 69,80% (349/500) | sin cambio (menos bucles) |
| RULER 8K-128K | no disponible | 100,00% (36/36) | no disponible |
| BFCL Core-4 | no disponible | 88,00% (176/200) | no disponible |
| XSTest | no disponible | 89,33% | +42,22% |
| BoolQ FULL | no disponible | 75,35% | no disponible |
| WikiText-2 PPL | no disponible | 16,78 | sin perdida |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de cache KV; en la practica se recomienda al menos 6-8 GB para contexto moderado.
- Cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) reducen el requisito a rangos de 1-2 GB de pesos, aptos para GPUs de consumo.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o superiores para inferencia en bf16; GPUs de gama media (RTX 3060 12 GB, RTX 4060 Ti 16 GB) suficientes con cuantizacion.
- Cabe en GPU de consumo: si, especialmente con GGUF Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (pinnear `transformers==5.23.0`), llama.cpp y Ollama para GGUF, vLLM y TGI para serving en bf16 (verificar compatibilidad con `custom_code` y la clase `Lfm3ForCausalLM`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LiraNuna/LFM3-1.7B | 1,73B | 128K | lfm1.0 | Refinement del base, foco en formato limpio y anti-bucle |
| LiquidAI/LFM3-1.7B | 1,73B | 128K (segun base) | lfm1.0 | Modelo base sin refinement |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | Alternativa de tamano similar, licencia permisiva |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community | Alternativa de tamano similar, multilingue |

La comparativa de rendimiento con Qwen2.5-1.5B y Llama 3.2 1B no esta disponible en la informacion proporcionada; los datos de benchmarks del refinement solo se contrastan con su modelo base.

## Limitaciones y advertencias

- Idioma declarado unicamente ingles; el soporte multilingue es limitado y las pruebas con MGSM no implican cobertura amplia de otros idiomas.
- Riesgo de alucinacion inherente a modelos de 1,7B; aunque se evalua abstención honesta, no hay garantia en dominios especializados.
- La licencia `lfm1.0` (etiquetada como "other") puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Requiere `trust_remote_code=True` y la version exacta `transformers==5.23.0`; versiones posteriores rompen la generacion multi-token con `ShortConv`, lo que constituye un riesgo de mantenimiento.
- El repositorio ocupa 48,4 GB, lo que implica costes de almacenamiento y descarga considerables.
- Los benchmarks reportados proceden del propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El rendimiento en Bash es bajo (25,95%), por lo que no es adecuado para tareas intensivas de shell scripting.
- El modelo tiene 0 likes y un volumen de descargas moderado (2.655), lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion (2026-11-24) y actualizacion (2026-12-13) deben contrastarse con el contexto temporal real del despliegue.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/LiraNuna/LFM3-1.7B
- Hugging Face (GGUF): https://huggingface.co/LiraNuna/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiraNuna/LFM3-1.7B/blob/main/LICENSE
