# garciarsdiego/qwen4-tunadaodamassa-gguf

## Resumen

Qwen4-35B-A3B Tunadão da Massa es un refinamiento del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario garciarsdiego. Se distribuye exclusivamente en formato GGUF cuantizado, pensado para su uso con llama.cpp, y está orientado a agentes de código, tool calling, razonamiento conciso (anti-overthinking) y tareas STEM. El modelo parte de una arquitectura MoE del linaje Qwen4 con 35B de parámetros nominales y aproximadamente 3B activos por token, aunque el repositorio declara 56.376.690.560 parámetros en safetensors, dato que no coincide con la nomenclatura del modelo base y que conviene tratar con cautela.

El pipeline de refinamiento combina tres técnicas: un ajuste LoRA supervisado (SFT) sobre los 250 módulos siempre activos, un entrenamiento DPO para reducir bucles de razonamiento, y una poda estructural REAP del 25% de expertos (de 256 a 192 por capa) guiada por saliencia de enrutamiento. Posteriormente se recalibra con matrices de importancia (imatrix) y perfiles de enrutamiento STRP para las distintas cuantizaciones.

La relevancia actual del modelo reside en su enfoque de despliegue por perfiles de hardware: ofrece variantes desde Q8_0 para estaciones de trabajo con 96 GB de VRAM hasta cuantizaciones IQ3_XXS y HotQ4-ColdIQ2 para portátiles con 6-8 GB de VRAM. La licencia Apache 2.0 facilita su uso comercial, aunque la calidad y reproducibilidad de los resultados declarados dependen en gran medida de la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), linaje Qwen4, con poda REAP del 25% de expertos (256 a 192 por capa) |
| Parametros totales | 56.376.690.560 (dato declarado en safetensors); el nombre del modelo base indica 35B nominales |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks NIAH cubren 16K-64K |
| Tipos de cuantizacion | Q8_0, Q4_K_M-imatrix, IQ4_XS-imatrix, IQ3_XXS-imatrix, REAP25-IQ4_XS, REAP25-IQ3_XXS, HotQ4-ColdIQ2 |
| Idiomas soportados | Inglés (en) y portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo cuantizaciones; no se distribuyen pesos en safetensors) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer con mezcla de expertos (MoE) del linaje Qwen4, con 40 capas MoE y 256 expertos por capa en el modelo original, reducidos a 192 tras la poda REAP. El refinamiento se ejecutó en una NVIDIA RTX PRO 6000 Blackwell de 96 GB y consta de varias fases. La fase 1A consistió en un SFT LoRA en BF16 sobre los 250 módulos siempre activos (r=16, alpha=32, 19,17M parámetros entrenables, 749 pasos, una época), con un dataset curado de 20.997 muestras y sequence packing de 4096 tokens (11.975 bloques). El entrenamiento usó una máscara v3t-mask en trayectorias agénticas, aplicando la pérdida solo en turnos de assistant y tool_call.

La fase 1B aplicó DPO anti-overthinking con 4.988 pares de preferencia (312 pasos), orientado a recortar bucles de razonamiento sin perder exactitud, con una precisión de recompensas del 80,8% y una reducción del 47,7% en tokens de razonamiento. La fase 1C aplicó un gate de Pareto por alpha-scaling con scale=0,35, seleccionado por igualar o superar al modelo base en todos los benchmarks simultáneamente. La fase 2 calibró con perfiles STRP 40x256 y una imatrix multi-dominio sobre 65.697 tokens. La fase 3 aplicó la poda REAP-25% reteniendo el 97,02% de la masa media del enrutador, con protección Q8_0 en tensores críticos (hc, nextn, blk.40, ple).

## Capacidades

- Generación de texto y razonamiento conciso, con control explícito de longitud y reducción de sobrepensamiento mediante DPO.
- Generación de código y tareas de programación competitiva, con soporte para agentes de código y terminal (SWE/CLI).
- Tool calling y function calling, con entrenamiento específico en trayectorias agénticas.
- Razonamiento multi-paso y flujos agénticos con enmascaramiento de pérdida en tool_response.
- Matemáticas y tareas STEM (GSM8K, MATH-500, GPQA-D).
- Capacidades multilingües limitadas a inglés y portugués.
- Modo de razonamiento con etiquetas think, optimizado para reducir su longitud.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Agentes de código en producción: el modelo está entrenado específicamente en trayectorias SWE/CLI y tool calling, por lo que puede integrarse en pipelines de CI/CD para resolución de issues, generación de parches y ejecución de comandos en terminal con contexto multi-turno.
- Asistente de terminal y automatización de tareas: gracias al entrenamiento con v3t-mask en tool_call y tool_response, es adecuado para agentes que ejecutan comandos y procesan sus salidas de forma iterativa.
- Razonamiento matemático y STEM: los resultados declarados en GSM8K (96,97-97,04%) y MATH-500 (73,4-74,2%) lo hacen apto para tutoría técnica, verificación de cálculos y resolución de problemas de programación competitiva.
- Despliegue en portátiles con VRAM limitada: las variantes REAP25-IQ3_XXS e IQ3_XXS-imatrix (24,69 GiB) permiten ejecutar el modelo en equipos con 6-8 GB de VRAM y 32-64 GB de RAM, útil para desarrollo local y prototipado.
- Atención al cliente técnica en inglés y portugués: el soporte bilingüe y la ventana de contexto (validada hasta 64K en NIAH) permiten gestionar conversaciones multi-turno con historial largo.
- Evaluación de calidad de cuantizaciones: el repositorio incluye múltiples variantes con benchmarks comparativos, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización y la poda en modelos MoE.
- Generación de código asistida en entornos con restricciones de memoria: la variante Q4_K_M-imatrix (33,59 GiB) ofrece un equilibrio entre calidad (79,62% de media en 8 benchmarks) y huella de memoria para GPUs de consumo múltiples.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados con llama.cpp en RTX PRO 6000 de 96 GB, temperature=0.0. Todos los modelos alcanzaron 100% en NIAH (16K-64K).

| Modelo | Tamaño | Media (8) | PPL | HumanEval+ (164) | MBPP+ (378) | GSM8K (1319) | MATH-500 (500) | GPQA-D (198) | MMLU-Pro (500) | IFEval (541) | BFCL (600) | pp2048 / tg256 (tok/s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tunadão IQ4_XS-imatrix | 28,83 GiB | 80,44% | 5,4712 | 76,83% | 84,13% | 96,97% | 73,4% | 67,17% | 76,4% | 74,31% | 94,33% | 10014,07 / 219,51 |
| Tunadão Q4_K_M-imatrix | 33,59 GiB | 79,62% | 5,4158 | 66,46% | 82,54% | 96,97% | 73,4% | 73,23% | 75,8% | 73,38% | 95,17% | 9613,77 / 222,62 |
| Tunadão Q8_0 | 55,86 GiB | 79,41% | 5,4061 | 65,24% | 84,13% | 97,04% | 74,2% | 72,73% | 74,8% | 72,83% | 94,33% | 9429,69 / 192,04 |
| Upstream UD-Q4_K_M (Unsloth) | 32,77 GiB | 78,69% | 5,6727 | 77,44% | 83,86% | 96,29% | 70,4% | 69,7% | 74,4% | 63,77% | 93,67% | 9990,1 / 182,37 |
| Tunadão IQ3_XXS-imatrix | 24,69 GiB | 77,48% | 5,6682 | 77,44% | 85,45% | 96,51% | 66,6% | 57,07% | 70,4% | 73,2% | 93,17% | 8943,84 / 217,06 |
| Upstream UD-IQ3_XXS (Unsloth) | 26,76 GiB | 77,28% | 5,5581 | 70,73% | 81,75% | 96,21% | 71,2% | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa BF16 antes/después del refinamiento:

| Checkpoint | WikiText PPL | HumanEval (25) | GSM8K (40) | MATH-500 (25) |
|---|---|---|---|---|
| Qwen4-35B-A3B Base (oráculo BF16) | 10,2033 | 25/25 (100,0%) | 38/40 (95,0%) | 14/25 (56,0%) |
| Fase 1A SFT LoRA (scale=1.0) | 9,4963 | 23/25 (92,0%) | 28/40 (70,0%) | 7/25 (28,0%) |
| Fase 1B SFT + DPO (scale=1.0) | 9,7027 | 24/25 (96,0%) | 25/40 (62,5%) | 11/25 (44,0%) |
| Fase 1C SFT + DPO (scale=0,35) | 9,8183 (-3,77%) | 25/25 (100,0%) | 38/40 (95,0%) | 15/25 (60,0%) |

## Requisitos de hardware

- VRAM estimada para inferencia: 55,86 GiB (Q8_0), 33,59 GiB (Q4_K_M-imatrix), 28,83 GiB (IQ4_XS-imatrix), 24,69 GiB (IQ3_XXS-imatrix), y por debajo para las variantes REAP25-IQ4_XS, REAP25-IQ3_XXS y HotQ4-ColdIQ2.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para Q8_0; configuraciones multi-GPU de consumo (por ejemplo, 2x RTX 5060 Ti de 16 GB) para Q4_K_M-imatrix e IQ4_XS-imatrix; RTX 3060 Laptop de 6 GB o similar para las variantes REAP25 e IQ3_XXS.
- Cabe en GPU de consumo: sí, en las variantes cuantizadas IQ3/IQ4 y REAP25, con requisitos de RAM del sistema de 32-64 GB para las variantes más pequeñas.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench), compatible con endpoints; no se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput declarados (RTX PRO 6000, pp2048 / tg256): 10014,07 / 219,51 tok/s (IQ4_XS-imatrix), 9613,77 / 222,62 tok/s (Q4_K_M-imatrix), 9429,69 / 192,04 tok/s (Q8_0), 8943,84 / 217,06 tok/s (IQ3_XXS-imatrix).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento declarado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Tunadão (este) | 35B nominales (56,38B en safetensors) | No disponible (NIAH hasta 64K) | Apache 2.0 | GGUF | Media 8 benchmarks: 77,48-80,44% |
| Qwen4-35B-A3B Upstream UD-Q4_K_M (Unsloth) | 35B nominales | No disponible | Apache 2.0 | GGUF | Media 8 benchmarks: 78,69% |
| Qwen4-35B-A3B Upstream UD-IQ3_XXS (Unsloth) | 35B nominales | No disponible | Apache 2.0 | GGUF | Media 8 benchmarks: 77,28% |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Discrepancia entre el nombre del modelo (35B-A3B) y los parámetros declarados en safetensors (56,38B); conviene verificar la configuración real antes de dimensionar el hardware.
- Solo se distribuyen pesos GGUF cuantizados; no hay safetensors ni pesos BF16 en el repositorio, lo que limita el reentrenamiento o la fusión de adaptadores.
- Idiomas soportados únicamente inglés y portugués; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; los resultados de HumanEval+ muestran variaciones notables entre cuantizaciones (por ejemplo, 65,24% en Q8_0 frente a 76,83% en IQ4_XS-imatrix).
- La poda REAP del 25% de expertos puede degradar capacidades no cubiertas por los benchmarks de calibración, especialmente en dominios poco representados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad.
- El entrenamiento DPO anti-overthinking puede reducir la profundidad de razonamiento en tareas que requieren cadenas largas, aunque los benchmarks declarados no muestran regresión en GSM8K.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia y reproducibilidad del pipeline de refinamiento dependen de la documentación del autor.
- El repositorio tiene un tamaño de 233,2 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las variantes.
- No se dispone de información sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/garciarsdiego/qwen4-tunadaodamassa-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
