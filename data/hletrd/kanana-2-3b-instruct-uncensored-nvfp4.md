# hletrd/kanana-2-3b-instruct-Uncensored-NVFP4

## Resumen

`hletrd/kanana-2-3b-instruct-Uncensored-NVFP4` es una cuantización en formato NVFP4 del modelo `hletrd/kanana-2-3b-instruct-Uncensored`, una versión "abliterated" (sin los mecanismos de rechazo aplicados mediante edición de pesos) del modelo coreano `kakaocorp/kanana-2-3b-instruct`. Lo mantiene el usuario `hletrd`, que publica cuantizaciones agresivas de bajo peso dirigidas a cargar en memoria modelos de 3B parámetros con pérdida mínima de calidad.

El modelo resuelve el problema de desplegar un LLM conversacional en coreano e inglés en hardware con memoria muy limitada: el archivo de pesos completo ocupa 2,26 GB y usa FP4 E2M1 para todos los lineales (224 en 32 capas) con escalas FP8 E4M3 en grupos de 16, mientras que `embed_tokens`, `lm_head` y las normas permanecen en BF16. Con esta configuración, la divergencia KL media frente al BF16 original es de 0,06733 y la coincidencia top-1 es del 87,90 %, unos valores aceptables para uso conversacional.

Su relevancia actual radica en que la cuantización NVFP4 está diseñada para aceleradores con soporte FP4 nativo (NVIDIA H200, DGX Spark), lo que permite altas tasas de generación con un modelo que cabe con holgura en tarjetas de consumo de 4-8 GB. La licencia subyacente es la Kanana Open License Agreement, no estándar, y exige revisión cuidadosa para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (según etiquetas del repo) |
| Parametros totales | 3B (indicado en el nombre; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplicable (modelo denso) |
| Longitud de contexto | No disponible explícitamente; la evaluación se hizo con `max_len=8192` en vLLM |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16) con escalas FP8 E4M3; `embed_tokens`, `lm_head` y normas en BF16 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (licencia `other`) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer denso del linaje Qwen3 de 3B parámetros, sobre el que se ha aplicado el proceso de "abliteration" (edición de pesos que elimina selectivamente la dirección de rechazo en el espacio de activaciones) para eliminar las restricciones de contenido del modelo instruct original. El modelo base de esta cuantización es `hletrd/kanana-2-3b-instruct-Uncensored`, a su vez derivado de `kakaocorp/kanana-2-3b-instruct` de Kakao.

No se dispone en la información proporcionada de datos sobre el dataset de entrenamiento, número de tokens, composición del corpus ni procedimientos de RLHF o DPO del modelo original. La única información técnica específica disponible es la del proceso de cuantización: NVFP4 con tamaño de grupo 16, 224 capas lineales en 32 capas convertidas a FP4 con escalas FP8, dejando `embed_tokens`, `lm_head` y las capas de normalización en BF16 para preservar el rendimiento en la proyección de vocabulario. La versión actual (actualizada el 2026-12-22) unifica las escalas de las capas que vLLM fusiona y elimina las escalas de activación, lo que según el autor simplifica el servido en vLLM 0.35.0.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con soporte de formato instruct.
- Razonamiento de tipo "think" implícito (etiquetas think en la plantilla de chat, por defecto desactivadas con `no_think`).
- Capacidad de seguir instrucciones: IFEval 72,09 % estricto en prompt y 79,62 % en inst strict (ligeramente mejor que la base).
- Conocimiento general y resolución de preguntas tipo MMLU (59,48 % en 5-shot).
- Razonamiento aritmético básico (GSM8K 42,99 % en formato flexible, aunque muy débil en formato estricto).
- Comprensión lectora (ARC-Challenge 58,62 %, HellaSwag 69,59 %).
- Respuestas sin restricciones de contenido ético heredadas del modelo instruct original (efecto de la abliteration).
- Compatible con text-generation-inference y endpoints-compatible.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Atención al cliente automatizada en coreano: el modelo maneja conversaciones multi-turno con contexto evaluado hasta 8 192 tokens y un tamaño de pesos de 2,26 GB, lo que permite desplegarlo en instancias pequeñas con baja latencia en H200.
- Generación de contenido creativo sin filtros editoriales: útil para escritura de ficción, guiones o guiones de rol (roleplay) donde el modelo base rechazaría temas sensibles.
- Investigación sobre alineación y seguridad: como contrapunto experimental frente al modelo original, permite estudiar el efecto de la abliteration sobre el comportamiento y el rendimiento medido (MMLU, GSM8K, etc.).
- Prototipado rápido en local: con 2,26 GB cabe en tarjetas de consumo de 4 GB o más, permitiendo probar un LLM instruct en un portátil o workstation sin GPU dedicada de datacenter.
- Traducción coreano-inglés en entornos con restricciones de memoria: el modelo soporta ambos idiomas y puede servir como motor de traducción básica en dispositivos con poca VRAM.
- Evaluación de cuantizaciones NVFP4: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con divergencias KL y perplejidad del archivo frente a BF16, lo que lo convierte en una referencia reproducible para comparar configuraciones FP4.
- Despliegue en vLLM con aceleración FP4 nativa: en NVIDIA H200 o DGX Spark se obtiene una perplejidad cercana a BF16 (18,7 vs 17,8 en WikiText-2), lo que lo hace apto para aplicaciones de chat en tiempo real.

## Benchmarks y rendimiento

Resultados de calidad frente al modelo base BF16 evaluado en vLLM (plantilla `no_think`, greedy, `max_len=8192`):

| Tarea | Métrica | Base (BF16) | Uncensored | Delta |
|---|---:|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90 % | 59,48 % | -0,42 pp |
| GSM8K (5-shot) | Strict | 7,13 % | 7,28 % | +0,15 pp |
| GSM8K (5-shot) | Flex | 46,17 % | 42,99 % | -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81 % | 58,62 % | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05 % | 69,59 % | -0,46 pp |
| IFEval (0-shot) | Prompt strict | 70,98 % | 72,09 % | +1,11 pp |
| IFEval (0-shot) | Inst strict | 79,26 % | 79,62 % | +0,36 pp |

Fidelidad de la cuantización NVFP4 frente a BF16 sobre ventanas de 512 tokens (80 WikiText-2, 35 chat, 39 held-out):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 2,26 GB | 0,05521 | 0,07869 | 0,06810 | 0,06733 | 87,90 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| NVFP4 en H200 | solo pesos | 18,7 | 28,6 |
| BF16 en H200 | - | 17,8 | 27,4 |
| NVFP4 en DGX Spark | solo pesos | 18,7 | 28,5 |
| BF16 en DGX Spark | - | 17,8 | 27,3 |

Nota del autor: con activaciones también en 4 bits la perplejidad en DGX Spark sube a 31,5 y 50,1, por lo que la configuración recomendada es W4A16 (solo pesos en FP4).

## Requisitos de hardware

- Tamaño del repo: 2,3 GB, con archivo de pesos de 2,26 GB (NVFP4 W4A16).
- VRAM estimada para inferencia: ~3-4 GB incluyendo contexto de 8 192 tokens y buffers de KV; el archivo solo ocupa 2,26 GB.
- GPU con soporte FP4 nativo recomendadas: NVIDIA H200 (validado por el autor), NVIDIA DGX Spark (validado), cualquier Blackwell con NVFP4. En arquitecturas anteriores funcionará en modo emulado con menor throughput.
- GPU de consumo: cabe con holgura en RTX 4090, RTX 4080, RTX 3090 (24 GB) y en tarjetas de 8 GB como RTX 4070; incluso en 4 GB es ajustado pero viable con contexto reducido.
- Opciones de despliegue: vLLM 0.35.0 (comando `vllm serve hletrd/kanana-2-3b-instruct-Uncensored-NVFP4`, validado en H200), text-generation-inference (tag `text-generation-inference`), y compatible con endpoints-compatible. Llama.cpp y Ollama no están documentados para NVFP4 en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- El autor indica que la cuantización ha sido probada contra BF16 en H200 y DGX Spark; la perplejidad de NVFP4 es de 18,7 frente a 17,8 en BF16 en WikiText-2, lo que refleja una degradación pequeña.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmarks clave | Disponibilidad |
|---|---|---|---|---|---|
| `hletrd/kanana-2-3b-instruct-Uncensored-NVFP4` (este) | 3B (denso) | ~8 192 según eval | Kanana Open License Agreement | MMLU 59,48 %, IFEval 72,09 %, GSM8K 42,99 % | Hugging Face, NVFP4 |
| `kakaocorp/kanana-2-3b-instruct` | 3B | No disponible | Kanana Open License Agreement | MMLU 59,90 %, IFEval 70,98 %, GSM8K 46,17 % | Hugging Face, BF16 |
| `hletrd/kanana-2-3b-instruct-Uncensored` | 3B | No disponible | Kanana Open License Agreement | Similar a este (BF16) | Hugging Face, BF16 |
| Qwen3-4B (referencia de la misma familia arquitectónica) | 4B | 32K en versión estándar | Apache 2.0 (en la familia Qwen3) | No disponible en esta ficha | Hugging Face |

La diferencia principal frente al modelo base es el proceso de abliteration (pérdidas de -0,42 pp en MMLU, -3,18 pp en GSM8K flex, -1,19 pp en ARC-Challenge) y la cuantización NVFP4 que reduce el tamaño a 2,26 GB con una pérdida de perplejidad de ~0,9 puntos. La versión cuantizada es la opción indicada cuando la memoria es la restricción principal; el modelo base BF16 es preferible si la VRAM no es limitante.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo instruct, lo que implica que el modelo puede generar contenido sensible, ofensivo o potencialmente dañino sin previo aviso; requiere filtros externos si se va a exponer a usuarios finales.
- La cuantización NVFP4 introduce una degradación medible: KL media de 0,06733 y coincidencia top-1 del 87,90 % frente a BF16. La perplejidad en WikiText-2 sube de 17,8 a 18,7 y en held-out de 27,4 a 28,6.
- Con activaciones cuantizadas a 4 bits (W4A4) la degradación es severa: perplejidad de 31,5 y 50,1 en DGX Spark, por lo que no se recomienda esa configuración.
- El rendimiento en GSM8K en formato estricto es muy bajo (7,28 %), lo que indica una capacidad de razonamiento aritmético limitada; no es apto para aplicaciones matemáticas serias.
- El conocimiento multilingüe fuera de coreano e inglés no está garantizado.
- La licencia es la Kanana Open License Agreement, con restricciones no estándar (uso comercial sujeto a condiciones específicas); requiere revisión legal antes de despliegue productivo.
- La longitud de contexto efectiva no está documentada explícitamente; la evaluación se hizo con `max_len=8192`, y no se garantiza comportamiento correcto por encima de esa cifra.
- No se documenta soporte de tool calling, visión, audio ni agentes multi-paso.
- El modelo se ha validado solo en vLLM 0.35.0 sobre H200 y DGX Spark; otros backends (TGI, llama.cpp, Ollama) no están verificados en la información disponible.
- El recuento de parámetros del repo no está verificado; el tamaño "3B" proviene del nombre del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- Modelo base de la cuantización: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Benchmarks de cuantización: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/NOTICE
