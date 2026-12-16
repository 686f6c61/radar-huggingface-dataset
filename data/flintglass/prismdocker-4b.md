# flintglass/PrismDocker-4B

## Resumen

PrismDocker-4B es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario flintglass. Su propósito es especializar un modelo de lenguaje de 4.000 millones de parámetros en la generación de Dockerfiles multi-etapa de calidad de producción, cubriendo requisitos de seguridad, higiene en tiempo de ejecución y orden correcto de capas de caché. El modelo se entrenó exclusivamente con el corpus sintético PrismDocker-Hard-Corpus, que abarca 14 stacks de aplicación.

La relevancia de este modelo radica en su enfoque verticalizado: en lugar de competir en capacidades generales, optimiza una tarea concreta de DevOps donde los modelos generalistas cometen errores críticos de seguridad (secretos codificados, usuarios root, capas mal ordenadas). Según la evaluación del autor sobre 500 Dockerfiles multi-etapa de prueba con 4 stacks no vistos, el ajuste eleva el All-Pass@1 del 85,60 % del base al 97,20 %, acercándose a modelos frontera de mucho mayor tamaño como DeepSeek-V3.2 (97,60 %) o Gemma-4-31B-IT (97,20 %).

El repositorio aloja únicamente el adaptador LoRA (0,4 GB, `adapter_model.safetensors`), no los pesos completos. Para inferencia local autónoma se ofrece una versión GGUF separada en flintglass/PrismDocker-4B-GGUF. La licencia es Apache-2.0 tanto para el adaptador como para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B); adaptador PEFT LoRA |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no declara su número de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador; la versión GGUF ofrece cuantizaciones (tipos concretos no especificados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA SFT sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se entrenó exclusivamente con el dataset flintglass/PrismDocker-Hard-Corpus, un corpus 100 % sintético de Dockerfiles multi-etapa de producción generados y verificados de forma determinista por un pipeline oráculo dual (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b) bajo licencia Apache-2.0. El corpus cubre 14 stacks de aplicación en entrenamiento y reserva 4 stacks no vistos para test, con splits estrictamente disjuntos.

El checkpoint seleccionado corresponde a la época 2, elegido por mejor All-Pass@1 de validación (92,00 % sobre 300 tareas de `validation.jsonl`). La evaluación se realizó con `temperature=0.0` y `max_tokens=1024` sobre cuatro ejes deterministas de verificación: DAG multi-etapa válido con tags base fijados, orden estricto de caché de capas, higiene en tiempo de ejecución (WORKDIR, EXPOSE, HEALTHCHECK, CMD/ENTRYPOINT en forma exec) y endurecimiento de seguridad (USER no root, limpieza de apt-get, cero secretos codificados). No se documentan técnicas como RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de Dockerfiles multi-etapa con tags base fijados y DAG de etapas válido.
- Ordenación correcta de capas para maximizar el aprovechamiento de la caché de build.
- Aplicación de higiene en tiempo de ejecución: WORKDIR, EXPOSE, HEALTHCHECK y CMD/ENTRYPOINT en forma exec.
- Endurecimiento de seguridad: usuario no root, limpieza de paquetes apt-get y ausencia de secretos codificados.
- Cobertura de 14 stacks de aplicación en entrenamiento y generalización a 4 stacks no vistos en test.
- Generación de texto y modo conversacional (pipeline text-generation, tag conversational).
- Capacidad multilingüe limitada al inglés.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de Dockerfiles en pipelines de CI/CD: el modelo produce Dockerfiles multi-etapa verificables que cumplen los cuatro ejes de control, reduciendo la necesidad de revisión manual en repositorios con muchos servicios.
- Auditoría y corrección de Dockerfiles existentes: dado un Dockerfile con problemas de seguridad (root, secretos, capas mal ordenadas), el modelo puede reescribirlo aplicando las reglas de endurecimiento aprendidas.
- Estandarización de imágenes base en una organización: al fijar tags base y forzar estructura multi-etapa, sirve para imponer convenciones internas de construcción de contenedores.
- Asistencia a desarrolladores en entornos de DevOps: integrado como asistente conversacional en inglés, ayuda a redactar Dockerfiles para stacks concretos (los 14 cubiertos en entrenamiento).
- Generación de plantillas para nuevos microservicios: a partir de una descripción del stack, produce un Dockerfile base que luego se adapta, acelerando el onboarding de equipos.
- Verificación automatizada en pipelines de revisión: combinado con linters y escáneres de seguridad, el modelo puede proponer correcciones antes de que el Dockerfile llegue a producción.
- Formación y documentación técnica: útil para generar ejemplos didácticos de Dockerfiles seguros en inglés.

## Benchmarks y rendimiento

Evaluación sobre PrismDocker-Hard (`hard_test`, n = 500 Dockerfiles multi-etapa, 4 stacks no vistos), `temperature=0.0`, `max_tokens=1024`:

| Modelo | All-Pass@1 | Multi-Stage | Layer Cache | Runtime Hygiene | Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismDocker-4B (Ep 2) | 97,20 % | 99,20 % | 97,80 % | 99,40 % | 99,60 % | 440,2 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 85,60 % | 92,20 % | 93,20 % | 90,00 % | 91,00 % | 358,8 |
| DeepSeek-V3.2 | 97,60 % | 99,60 % | 98,40 % | 99,60 % | 100,00 % | 394,5 |
| Gemma-4-31B-IT | 97,20 % | 98,80 % | 98,40 % | 100,00 % | 100,00 % | 382,8 |
| GPT-OSS-120B | 91,00 % | 98,00 % | 91,60 % | 98,00 % | 98,20 % | 494,4 |
| Qwen3.6-35B-A3B | 89,20 % | 98,60 % | 97,00 % | 99,60 % | 93,20 % | 434,3 |
| Qwen3.8-27B | 88,00 % | 98,40 % | 88,40 % | 98,40 % | 98,60 % | 386,8 |

El ajuste aporta +11,60 puntos de All-Pass@1 sobre el base. Los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base de 4B: aproximadamente 8-9 GB en FP16/BF16, ~4-5 GB en cuantización de 8 bits y ~2,5-3 GB en cuantización de 4 bits (estimación orientativa; el repositorio no publica cifras).
- GPU recomendadas para servicio: A100, H100 o L40S para mayor throughput; RTX 4090 o RTX A6000 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en cuantización de 4-8 bits (p. ej. RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: PEFT + Transformers para el adaptador; llama.cpp u Ollama con la versión GGUF (flintglass/PrismDocker-4B-GGUF); vLLM o TGI para servir el modelo fusionado (no se documenta integración directa del adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-Pass@1 (PrismDocker-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismDocker-4B | 4B (base) + LoRA | No disponible | 97,20 % | Apache-2.0 | HF (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 85,60 % | Apache-2.0 (según base) | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 97,60 % | No disponible | OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 97,20 % | No disponible | OpenRouter |
| GPT-OSS-120B | 120B | No disponible | 91,00 % | No disponible | OpenRouter |

PrismDocker-4B iguala a Gemma-4-31B-IT y queda a 0,40 puntos de DeepSeek-V3.2 en la tarea específica, con un modelo base de 4B y licencia Apache-2.0. La comparación es válida solo dentro de este benchmark sintético; no hay datos de capacidades generales.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para Dockerfiles y puede degradar su rendimiento en tareas generales de generación de texto o razonamiento respecto al base Qwen3.5-4B.
- Corpus 100 % sintético: el entrenamiento y la evaluación proceden de un pipeline oráculo sintético, por lo que el rendimiento en Dockerfiles reales de producción puede diferir.
- Sesgo de dominio: cubre 14 stacks de entrenamiento y 4 no vistos; stacks fuera de ese conjunto pueden generar resultados de menor calidad.
- Solo inglés: el modelo no está entrenado ni evaluado en castellano.
- Riesgo de alucinación: como todo LLM, puede inventar tags de imagen, paquetes o directivas; la verificación determinista del pipeline de evaluación no sustituye una revisión en producción.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse también la licencia del modelo base Qwen/Qwen3.5-4B.
- El repositorio contiene solo el adaptador LoRA; para despliegue autónomo es necesario fusionar con el base o usar la versión GGUF.
- Sin datos publicados de longitud de contexto, cuantizaciones del adaptador ni latencia; conviene validar estos extremos antes de llevarlo a producción.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismDocker-4B
- Versión GGUF: https://huggingface.co/flintglass/PrismDocker-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDocker-Hard-Corpus
