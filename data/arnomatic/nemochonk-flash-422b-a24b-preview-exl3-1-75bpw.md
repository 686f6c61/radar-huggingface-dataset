# arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw es una cuantización en formato EXL3 del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de lenguaje de tipo Mixture-of-Experts con 422,1 mil millones de parámetros totales y 24,1 mil millones activos en el tronco de texto. El modelo base fue desarrollado por Mistral AI en colaboración con NVIDIA a través de Nemotron Coalition, y esta versión cuantizada la ha producido Mia's AI Lab; el repositorio aquí descrito es un espejo mantenido por arnomatic con pesos sin cambios, al que se han añadido ficheros auxiliares para su ejecución en AMD Strix Halo.

El objetivo de la cuantización es reducir el peso del modelo a 101,3 GiB (95,2 GiB del tronco de texto más 6,07 GiB del borrador MTP sin pérdida) para que quepa con holgura en una única NVIDIA DGX Spark de 128 GiB de memoria unificada, dejando unos 27 GiB libres para el sistema operativo y la caché KV. Emplea una tasa efectiva de 1,85 bits por peso con codebook mul1, una compresión muy agresiva que el autor evalúa frente a la referencia nativa MXFP4 en 204 conversaciones retenidas de hasta 8.192 tokens.

El modelo es relevante porque demuestra que un MoE de 422B puede desplegarse en hardware de escritorio o de borde con memoria unificada —DGX Spark, Strix Halo o dos RTX PRO 6000 Blackwell— manteniendo una degradación media de perplejidad de solo el 0,25 % y un Top-1 de coincidencia del 97,17 % frente a la referencia. Incluye además un borrador MTP MoE de 3 tokens para decodificación especulativa sin pérdida y capacidades de visión, según los ficheros auxiliares añadidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral 5), cuantizado en EXL3; incluye capa MTP MoE de 3 tokens |
| Parámetros totales | 422,1B (modelo base); recuento sin verificar según Hugging Face |
| Parámetros activos | 24,1B (texto) |
| Longitud de contexto | no disponible (evaluado hasta 8.192 tokens; formato Tekken v15) |
| Tipos de cuantización | EXL3 1,75 bpw (1,85 bpw efectivos, codebook mul1); MTP nativo en MXFP4/BF16; en spule, expertos a 4 bits y capas lineales a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (14 shards, 101,3 GiB) para exllamav3; incluye model-mtp.safetensors y spule/vision.safetensors |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral AI con 422,1B parámetros totales y 24,1B activos, preentrenado conjuntamente con NVIDIA dentro de Nemotron Coalition. La cuantización EXL3, realizada con ExLlamaV3 v1.7.1, comprime el tronco de texto a 1,85 bpw efectivos con codebook mul1 y deja el borrador MTP en su formato nativo sin pérdida (2.072 tensores, 6,07 GiB), lo que permite decodificación especulativa de 3 tokens.

La evaluación se ha hecho sobre 204 conversaciones multicampo estrictamente retenidas de hasta 8.192 tokens (747.569 tokens totales, 441.573 del asistente, 110.425 posiciones KL exactas sobre el vocabulario de 262.144 tokens, formato Tekken v15, sin solapamiento de calibración ni valores atípicos excluidos). El autor no documenta en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO; tampoco se especifican innovaciones de atención más allá de la mención a "Sparse-DSA" en el bloque de contexto largo.

## Capacidades

- Generación de texto conversacional multi-turno en contextos largos (evaluado hasta 8.192 tokens).
- Razonamiento de código y edición de código, según las categorías de evaluación Code Reasoning y Code Edit.
- Razonamiento matemático, con una degradación de perplejidad de solo +0,08 % tras la cuantización.
- Uso de herramientas y function calling: categorías Tools (Hermes) y Tools (Multi-Step), con Top-1 del 98,92 % y 94,89 % respectivamente.
- Razonamiento agéntico multi-paso y tareas de ingeniería de software (Agentic SWE 8K), con Top-1 del 98,36 %.
- Capacidades de visión: el repositorio incluye `spule/vision.safetensors` copiado del modelo base, pensado para su uso con spule en Strix Halo.
- Decodificación especulativa mediante borrador MTP MoE de 3 tokens sin pérdida.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en producción: el modelo mantiene un Top-1 del 97,76 % en Code Edit y del 97,64 % en razonamiento de código frente a la referencia MXFP4, por lo que puede integrarse en pipelines de revisión y edición automática de código sin perder fidelidad apreciable.
- Agentes de ingeniería de software autónomos: la categoría Agentic SWE (8K) obtiene un 98,36 % de Top-1, lo que lo hace adecuado para bucles multi-paso de resolución de incidencias con contexto de hasta 8.192 tokens.
- Automatización de flujos de trabajo con herramientas: en Tools (Hermes) alcanza un 98,92 % de Top-1, lo que permite enrutar llamadas a APIs y ejecutar function calling con alta fiabilidad.
- Orquestación multi-paso con herramientas: en Tools (Multi-Step) mantiene un 94,89 % de Top-1 y un Top-5 del 99,88 %, suficiente para cadenas de acciones encadenadas en agentes empresariales.
- Razonamiento matemático asistido: la categoría Math Reasoning conserva un 97,81 % de Top-1 y una variación de perplejidad de +0,08 %, adecuada para tutores o validadores de problemas numéricos.
- Despliegue en hardware de escritorio o de borde: con 101,3 GiB de pesos cabe en una DGX Spark (128 GiB) o en una Strix Halo de 128 GB, lo que permite servir el modelo sin infraestructura de centro de datos.
- Investigación en cuantización extrema: la evaluación detallada de KL, perplejidad y coincidencia Top-1 por dominio sirve como referencia para estudiar cuantizaciones por debajo de 2 bpw en MoE de gran tamaño.
- Chat general en producción con memoria unificada: la categoría General Chat conserva un 94,66 % de Top-1 con un aumento de perplejidad del 1,08 %, aceptable para asistencia conversacional donde prima el coste de memoria.

## Benchmarks y rendimiento

Evaluación propia de la cuantización frente a la referencia nativa MXFP4 (204 filas, 441.573 tokens del asistente):

| Dominio | Filas | Mean KL | Top-1 Match | Ref Top-1 en Top-5 | PPL (MXFP4 → EXL3) | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 0,00345 | 98,92 % | 100,00 % | 1,593 → 1,589 | -0,27 % |
| Code Reasoning | 28 | 0,00551 | 97,64 % | 100,00 % | 1,675 → 1,675 | -0,02 % |
| Math Reasoning | 28 | 0,00719 | 97,81 % | 100,00 % | 1,451 → 1,452 | +0,08 % |
| Agentic SWE (8K) | 30 | 0,00758 | 98,36 % | 99,98 % | 1,377 → 1,380 | +0,21 % |
| Code Edit | 30 | 0,01101 | 97,76 % | 99,97 % | 1,678 → 1,685 | +0,41 % |
| General Chat | 30 | 0,02353 | 94,66 % | 99,95 % | 2,621 → 2,649 | +1,08 % |
| Tools (Multi-Step) | 30 | 0,02985 | 94,89 % | 99,88 % | 2,366 → 2,383 | +0,74 % |
| Overall | 204 | 0,01170 | 97,17 % | 99,97 % | 1,7046 → 1,7088 | +0,25 % |

Contexto largo Sparse-DSA (más de 2.048 tokens, 112 filas, 273.052 tokens del asistente): Mean KL 0,01139 (p50 0,00012, p95 0,04643), Top-1 97,41 %, Ref Top-1 en Top-5 99,97 %, PPL 1,5936 → 1,5980 (+0,28 %).

No hay benchmarks públicos tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Peso total del checkpoint: 101,3 GiB en 14 shards safetensors (95,2 GiB de tronco de texto y 6,07 GiB de borrador MTP).
- Una NVIDIA DGX Spark (128 GiB de memoria unificada) lo ejecuta con unos 27 GiB de margen para el sistema operativo y la caché KV.
- Dos NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) es la configuración recomendada en GPUs dedicadas.
- AMD Strix Halo de 128 GB lo ejecuta mediante el proyecto spule; el repositorio incluye los ficheros auxiliares necesarios (`spule-model.json`, `spule/vision.safetensors`, `spule/model-mtp-exl3.safetensors`).
- No cabe en GPUs de consumo estándar de 24–48 GB de VRAM.
- Opciones de despliegue: ExLlamaV3 v1.7.1 (librería nativa del formato) y spule para Strix Halo. No consta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (EXL3 1.75 bpw) | 422,1B totales / 24,1B activos | no disponible (eval. 8K) | mistral-5-ecosystem-open-weight-license | 101,3 GiB, ejecuta en 128 GiB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | no disponible | mistral-5-ecosystem-open-weight-license | Referencia nativa MXFP4; requiere más memoria que la versión EXL3 |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 | 95B totales / 7B activos (según nombre) | no disponible | no disponible | Otra cuantización EXL3 de la familia NemoChonk, de menor tamaño |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Cuantización a 1,85 bpw efectivos: aunque la degradación media es del 0,25 % en perplejidad, dominios conversacionales como General Chat (+1,08 %) y Tools Multi-Step (+0,74 %) muestran más pérdida; conviene validar en el dominio de uso antes de producción.
- El recuento de parámetros de Hugging Face está sin verificar; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- La longitud máxima de contexto del modelo no se especifica; la evaluación cubre hasta 8.192 tokens.
- Idiomas soportados no disponibles.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar `LICENSE.md` para restricciones de uso comercial y obligaciones de atribución ("2026 - Mistral").
- Este repositorio es un espejo (ird) de Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw; los ficheros de la carpeta `spule/` no forman parte de la cuantización original y ExLlamaV3 no los necesita.
- Los ficheros `chat_template.jinja`, `generation_config.json` y `preprocessor_config.json` se han tomado de turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3, no del modelo base de Mistral.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arnomatic/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw
- Repositorio original (Mia's AI Lab): https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Implementación de referencia de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Cuantización relacionada de turboderp: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_4.12bpw
- spule (ejecución en AMD Strix Halo): https://github.com/spule-dev/spule#running-nemochonk-flash
- Organización Mistral AI en Hugging Face: https://huggingface.co/mistralai
- Organización NVIDIA en Hugging Face: https://huggingface.co/nvidia
