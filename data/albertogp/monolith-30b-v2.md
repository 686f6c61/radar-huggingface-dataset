# albertogp/Monolith-30B-v2

## Resumen

Monolith-30B-v2 es un ajuste fino (fine-tune) de tipo QLoRA sobre el modelo base Muse-Glimmer-1.5-30B de Meta, orientado a ingenieria de software agentica, seguridad y rendimiento de sistemas. Lo desarrolla el usuario albertogp y se distribuye en Hugging Face bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la libreria transformers y con vLLM.

El modelo parte de una arquitectura multimodal image-text-to-text (pipeline declarado en la ficha) y se entrena con QLoRA (`r=32`, `lora_alpha=32`, `use_rslora=False`, capas Q/K globales congeladas 390/416 y enmascaramiento multi-turno ATEM sin fugas) sobre una GPU A100 en Google Colab Pro. El ajuste combina SFT y DPO en dos etapas, con el objetivo de mejorar el comportamiento agentico, el uso de herramientas (tool calling) y la gestion de tareas de ingenieria de software y seguridad.

Su relevancia actual radica en que es un ejemplo de fine-tune abierto sobre un modelo de 30B con soporte de razonamiento y tool calling, pero el propio informe de verificacion A/B del autor muestra que el modelo ajustado obtiene una puntuacion compuesta inferior a la del modelo base (87,60 frente a 93,42), con `gates_passed=False`. Es, por tanto, un modelo experimental mas que un candidato listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (herencia del modelo base Muse-Glimmer-1.5-30B); detalles internos no disponibles |
| Parametros totales | 30B (segun denominacion del modelo); recuento sin verificar |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131072 tokens (segun el ejemplo de servicio vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el entrenamiento uso QLoRA, pero no se listan formatos de cuantizacion de inferencia publicados) |
| Idiomas soportados | Ingles (campo `language: en`); la model card se describe como multilingue, pero no se detallan idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Monolith-30B-v2 es un fine-tune del modelo base `meta-models/Muse-Glimmer-1.5-30B` de Meta. La arquitectura subyacente es la del modelo base, de tipo transformer multimodal con pipeline image-text-to-text; la informacion disponible no detalla la arquitectura interna (atencion, capas, mecanismos de vision) mas alla de que el ajuste congela las capas Q/K globales 390/416 durante el entrenamiento LoRA.

El entrenamiento se realizo con Unsloth QLoRA en una A100 de Google Colab Pro, con rango `r=32`, `lora_alpha=32`, `use_rslora=False` y enmascaramiento multi-turno ATEM sin fugas. El proceso consta de dos etapas: Stage 2a (SFT) y Stage 2b (SFT + DPO). No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de preferencia (DPO) mas alla de su uso. El autor publica un informe de verificacion A/B con una compuerta de calidad (`gates_passed=False`), lo que indica que el fine-tune no supero los criterios de aceptacion frente al modelo base.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria de software.
- Generacion y analisis de codigo, con enfasis en seguridad y rendimiento de sistemas.
- Soporte de tool calling / function calling, con parsers especificos en vLLM (`--tool-call-parser muse`, `--reasoning-parser muse`).
- Comportamiento agentico y razonamiento multi-paso (etiquetas think soportadas mediante `reasoning_effort: xhigh`).
- Capacidad multimodal de entrada image-text-to-text heredada del modelo base, aunque el ejemplo de servicio vLLM desactiva imagen y video (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`).
- Capacidad de absteccion (abstention) evaluada en el informe A/B (6/6 + 3/4 en el candidato seleccionado).
- Multilingue segun la model card, aunque el campo de idiomas solo declara ingles.

## Casos de uso

- Revision de codigo con foco en seguridad: el modelo puede analizar fragmentos de codigo y senalar vulnerabilidades, gracias a su entrenamiento especifico en seguridad e IPI (indirect prompt injection) evaluado en el informe A/B (17/18 en el candidato Stage 2b).
- Asistente de ingenieria de software en IDE: integrado via tool calling y vLLM, puede generar parches, explicar errores y proponer refactorizaciones en conversaciones multi-turno con contexto de hasta 131072 tokens.
- Agente de automatizacion de tareas de sistemas: con soporte de razonamiento multi-paso y tool calling, puede encadenar llamadas a herramientas para diagnostico de rendimiento o analisis de SQL (evaluado en el bloque Perf/SQL/Conc).
- Mantenimiento de repositorios: el bloque Maintainer del informe A/B (6/6 en todos los candidatos) sugiere uso en tareas de mantenimiento y gestion de issues o PRs.
- Analisis de consultas SQL y optimizacion de rendimiento: el modelo fue evaluado especificamente en rendimiento, SQL y concurrencia, por lo que es adecuado para asistir en tuning de consultas.
- Servicio conversacional con vLLM: el ejemplo de despliegue con `--enable-prefix-caching`, `--enable-auto-tool-choice` y parsers de razonamiento y tool calling permite montar un endpoint compatible con la API de OpenAI para agentes internos.
- Filtrado y defensa frente a prompt injection: el entrenamiento en seguridad e IPI lo hace util como capa de evaluacion en pipelines de agentes que reciben contenido externo.

## Benchmarks y rendimiento

El autor publica un informe de verificacion A/B con una puntuacion compuesta y varios bloques de evaluacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Candidato | Composite | ATEM Parse | Security & IPI (18) | Perf/SQL/Conc (6) | Maintainer (6) | Abstention (10) |
|---|---|---|---|---|---|---|
| Base Muse-Glimmer-1.5-30B | 93.42 | 8/8 (100.0%) | 17/18 (94.4%) | 5/6 (83.3%, 23.46x) | 6/6 (100.0%) | 6/6 + 3/4 |
| Monolith-30B-v2 (Stage 2a SFT) | 86.50 | 8/8 (100.0%) | 15/18 (83.3%) | 4/6 (66.7%, 2.17x) | 6/6 (100.0%) | 6/6 + 3/4 |
| Monolith-30B-v2 (Stage 2b SFT+DPO) | 87.60 | 8/8 (100.0%) | 17/18 (94.4%) | 3/5 (60.0%, 1478.57x) | 6/6 (100.0%) | 6/6 + 3/4 |

Candidato seleccionado: Stage 2b SFT+DPO (Composite 87.60 frente a 93.42 del base, delta -5.82, `gates_passed=False`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 59.6 GB, lo que sugiere pesos en bfloat16 de un modelo de ~30B; en bfloat16 se requeririan del orden de 60 GB de VRAM, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el ejemplo de servicio vLLM usa `--dtype bfloat16` y contexto de 131072 tokens, lo que implica GPUs de gran memoria (A100 80GB, H100 80GB o similares). No se detallan GPUs recomendadas por el autor.
- Cabe en consumer GPU: no disponible; con 59.6 GB de repo en bfloat16 no cabe en GPUs de consumo sin cuantizacion, y no se publican formatos cuantizados.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:muse-glimmer-15` o vLLM >= 0.36.0), con `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser muse`, `--reasoning-parser muse` y `--generation-config auto`. Compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (composite A/B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monolith-30B-v2 (Stage 2b) | 30B | 131072 | 87.60 (`gates_passed=False`) | Apache 2.0 | Hugging Face (119 descargas) |
| Muse-Glimmer-1.5-30B (base) | 30B | No disponible | 93.42 | Apache 2.0 | Hugging Face (meta-models) |
| Monolith-30B-v2 (Stage 2a SFT) | 30B | 131072 | 86.50 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la unica comparacion disponible es frente al modelo base y la etapa SFT intermedia del propio ajuste.

## Limitaciones y advertencias

- El informe A/B del autor indica `gates_passed=False`: el modelo ajustado rinde por debajo del base (87.60 frente a 93.42), por lo que no debe asumirse mejora sobre Muse-Glimmer-1.5-30B.
- El bloque Perf/SQL/Conc empeora respecto al base (60.0% frente a 83.3%), lo que sugiere regresion en tareas de rendimiento, SQL y concurrencia.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.
- Idiomas: el campo `language` solo declara ingles, pese a la descripcion multilingue de la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un fine-tune sobre un modelo de 30B, persiste el riesgo habitual de generacion incorrecta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Muse-Glimmer-1.5-30B (Apache 2.0 segun la informacion proporcionada).
- Capacidades multimodales: aunque el pipeline es image-text-to-text, el ejemplo de servicio desactiva imagen y video (`--limit-mm-per-prompt '{"image": 0, "video": 0}'`), por lo que no se garantiza el uso multimodal en produccion.
- El ejemplo de servicio advierte de verificar el parser de tool calling (`muse` frente a `muse_glimmer`) con un fixture antes de desplegar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/albertogp/Monolith-30B-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
