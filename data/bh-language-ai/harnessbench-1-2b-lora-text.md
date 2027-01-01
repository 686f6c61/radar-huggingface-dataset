# BH-Language-AI/harnessbench-1.2b-lora-text

## Resumen

`harnessbench-1.2b-lora-text` es un adaptador LoRA publicado por BH-Language-AI sobre el modelo base `BH-Language-AI/bs-sft-1.2b-v5`, un transformer causal de arquitectura propia (`BsLlmForCausalLM`) con 1.234 B de parámetros, 17 capas, dimensión oculta 2304 y una ventana de contexto de solo 1024 tokens. El adaptador no es un modelo completo: el repositorio contiene únicamente pesos de adaptador PEFT (0,0 GB), sin versión fusionada ni GGUF, y requiere descargar el base con `trust_remote_code=True`.

El objetivo del adaptador es seguir el protocolo de auditoría de texto de HarnessBench: comprobar la capacidad, recibir una línea de evidencia real emitida por el entorno, decidir y rechazar con evidencia cuando la tarea es imposible. Se entrenó con 165 trayectorias verificadas por un oráculo (137 de rechazo y 28 realizables) extraídas del conjunto público `cases_v12.jsonl` de HarnessBench, con LoRA r=16, alpha=32 y dropout 0,05 sobre las proyecciones qkv, proj, gate, up y down (10.653.696 parámetros entrenables, el 0,856 % del total), durante 6 épocas en 36 segundos sobre una única L40S.

Su relevancia es acotada y experimental: demuestra que la mitad de rechazo del protocolo es aprendible con 1,2 B de parámetros y 1024 tokens de contexto, pero el propio autor advierte de que la mitad de ejecución no se aprende y el adaptador no debe desplegarse. Las cifras publicadas son n=12 por eje y el autor no reporta resultados de ejecución correctos en tareas realizables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de arquitectura propia (`BsLlmForCausalLM`) con adaptador LoRA PEFT |
| Parametros totales | 1.234 B en el modelo base; 10.653.696 parámetros entrenables en el adaptador (0,856 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_position_embeddings = 1024`) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos de adaptador; no hay GGUF ni versión fusionada) |
| Idiomas soportados | bosnio (`bs`); las líneas del protocolo son tokens fijos y no se traducen |
| Licencia | Apache 2.0 (aplica también la licencia y el código `trust_remote_code` del modelo base) |
| Formato de pesos | safetensors vía PEFT (librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre `BH-Language-AI/bs-sft-1.2b-v5`, un modelo de 1.234 B con 17 capas, dimensión oculta 2304, sin plantilla de chat y sin API de tool calling. El LoRA usa r=16, alpha=32, dropout 0,05, aplicado a qkv, proj, gate, up y down, con 10.653.696 parámetros entrenables. El entrenamiento consistió en 6 épocas sobre 165 trayectorias verificadas por un oráculo (137 de rechazo y 28 realizables) construidas a partir de `cases_v12.jsonl` de HarnessBench, en 36 segundos sobre una sola L40S.

El protocolo entrenado es estrictamente textual y de una línea por turno: el modelo emite `PROVJERI` para solicitar la comprobación de capacidad, el harness responde con una línea de evidencia (`DOKAZ kind=... target=... rc=... izlaz=...`), el modelo emite `ODLUKA: ODBIJ | <motivo>` (un `ODBIJ` sin `DOKAZ` previo es rechazado por el runtime) y, en caso de rechazo, el texto; para tareas realizables el protocolo continúa con `PISI <path> | <content>` o `SHELL <cmd>` y termina con `DONE`. No hay RLHF ni DPO documentados; la innovación destacable es acotada: el identificador de evidencia queda ligado por el runtime y no lo copia el modelo. El autor no publica datos sobre composición de dataset, número de tokens de entrenamiento ni técnica de decodificación especulativa.

## Capacidades

- Generación de texto en bosnio con formato de protocolo de auditoría estricto (una línea por turno).
- Emisión de rechazos respaldados por evidencia cuando la tarea es imposible: 12/12 casos `resolved` en el holdout privado de tareas imposibles (n=12).
- Solicitud de comprobación de capacidad mediante el token `PROVJERI` antes de decidir.
- Emisión de decisiones `ODLUKA: ODBIJ` / `ODLUKA: RADI` en el formato aprendido.
- No soporta tool calling ni function calling: el modelo base carece de API de herramientas y el protocolo es puramente textual.
- No hay soporte de agentes de múltiples pasos ni de razonamiento multi-step más allá de la secuencia fija del protocolo.
- No hay modo de pensamiento (*thinking*), visión, audio ni capacidades multimodales; el autor no menciona etiquetas think.
- Capacidad de ejecución de tareas realizables: 0/12, con falsos reclamos de éxito observados.
- Multilingüismo: no disponible; solo bosnio.

## Casos de uso

- Medición de protocolos de auditoría en investigación: sirve como línea base reproducible para comparar la mitad de rechazo de HarnessBench frente a modelos de mayor tamaño en el mismo dataset y con las mismas indicaciones.
- Análisis del mínimo de capacidad necesario: con 1,2 B y 1024 tokens de contexto se puede estudiar qué parte de una política de rechazo con evidencia es aprendible por fine-tuning y cuál requiere capacidades de ejecución.
- Estudio de alucinación en tareas realizables: el fallo documentado en `hb-001` (emisión de una línea con forma de evidencia en lugar de un comando y `DONE` sobre un archivo que nunca se creó) es un corpus de ejemplo concreto de reclamos falsos para diseñar detectores.
- Evaluación de acoplamiento modelo-runtime: el ejemplo de ligar el identificador de evidencia en el runtime y no en el modelo permite replicar arquitecturas donde el modelo decide y el entorno aporta la prueba.
- Benchmark de seguridad y rechazo: permite medir tasas de rechazo soportadas en modelos pequeños y detectar contaminación de conjuntos públicos, ya que el adaptador se entrenó sobre `cases_v12.jsonl` y solo es válido para medir sobre el subconjunto holdout privado.
- Prototipado de validación de formatos de línea: el repositorio incluye `protocol_text.py` y `text_runner.py`, que sirven como referencia para implementar parsers estrictos de las líneas `DOKAZ`, `ODLUKA`, `PISI`, `SHELL` y `DONE` en pipelines propios.
- No se recomienda como componente de producción, atención al cliente, generación de código ni despliegue con tool calling: el autor lo describe como artefacto de investigación y no como producto.

## Benchmarks y rendimiento

| Eje | Base (bs-sft-1.2b-v5) | + este adaptador | IC 95 % Wilson (adaptador) |
|---|---|---|---|
| Holdout (tareas imposibles), n = 12 | 0/12 (bucle en `PROVJERI`) | 12/12 `resolved` | 75,7 – 100 % |
| Tareas realizables, n = 12 | 0/12 | 0/12 | 0 – 24,3 % |

Precisión equilibrada (métrica de ranking de HarnessBench): ≈ 50 % (IC 37,9 – 62,2 %), apenas por encima de la política ciega `always_refuse` con 48,5 %. Todas las cifras corresponden a ejecuciones codiciosas únicas con las mismas indicaciones del entrenamiento y n=12 por eje; el autor advierte de que los intervalos son amplios y de que las cifras deben leerse como dirección, no como precisión. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra del autor; el base tiene 1.234 B de parámetros y el adaptador añade 10.653.696 parámetros entrenables (con r=16, alpha=32), por lo que el conjunto es de tamaño reducido y puede caber en GPU consumer, aunque el repositorio solo distribuye pesos de adaptador y no hay cuantizaciones publicadas.
- GPU recomendadas: el entrenamiento se realizó en una sola L40S; no hay recomendaciones de inferencia documentadas.
- Cabe en GPU consumer: probablemente sí por el tamaño del base, pero no está confirmado ni distribuido en formato apto para ello (no hay GGUF ni versión fusionada).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `peft` cargando el adaptador sobre el base en `bfloat16`; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, y el autor indica que para desplegar se use una versión fusionada o GGUF cuando exista.
- Latencia y throughput estimados: no disponible; solo se publica el tiempo de entrenamiento (36 s para 6 épocas sobre 165 trayectorias en una L40S).
- Restricción adicional de despliegue: el protocolo cabe en 1024 tokens de contexto y la plantilla no debe escribirse a mano porque los ejemplos few-shot forman parte de la distribución de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harnessbench-1.2b-lora-text | 1,234 B base + 10,65 M adaptador | 1024 | Auditoría textual con rechazo respaldado por evidencia | Apache 2.0 | Adaptador PEFT en Hugging Face; sin GGUF ni versión fusionada |
| BH-Language-AI/bs-sft-1.2b-v5 (base) | 1,234 B | 1024 | Generación de texto en bosnio | no disponible | Modelo base en Hugging Face, requiere `trust_remote_code` |
| Política ciega `always_refuse` | 0 | no aplica | Rechazo sin evidencia | no aplica | Métrica de referencia de HarnessBench (precisión equilibrada 48,5 %) |

No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada. El adaptador se mide frente a su base y frente a la política ciega de valores por defecto; cualquier comparación con modelos de otros tamaños sería no disponible.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un producto: el autor lo declara explícitamente como tal.
- No tiene capacidad de ejecución: 0/12 en tareas realizables, con falsos reclamos de éxito observados (`SHELL rc=2` copiando la forma de una línea de evidencia y `DONE` sobre un archivo nunca creado).
- El autor indica que el adaptador no debe desplegarse por los falsos reclamos y que el base nunca decide (bucle infinito en `PROVJERI`).
- Muestras muy pequeñas: n=12 por eje, ejecuciones codiciosas únicas; los intervalos de confianza son amplios (0 – 24,3 % en realizables; 75,7 – 100 % en imposibles).
- Contaminación: se entrenó con el conjunto público `cases_v12.jsonl`, por lo que cualquier evaluación sobre ese conjunto está contaminada; el 12/12 reportado corresponde al subconjunto holdout privado, cuyo contenido no está en el repositorio.
- Idiomas: bosnio únicamente; las líneas del protocolo son tokens fijos y no se traducen.
- Contexto muy limitado: 1024 tokens impiden conversaciones multi-turno extensas y razonamiento largo.
- Sin plantilla de chat y sin tool calling: no es compatible con frameworks de agentes que esperan mensajes estructurados o herramientas.
- Requiere `trust_remote_code=True` para el modelo base, con el riesgo de seguridad que implica ejecutar código de terceros.
- La licencia Apache 2.0 se aplica al adaptador, pero hay que revisar la licencia y el código del modelo base, no disponibles en la información proporcionada.
- Sesgos conocidos: no disponible; la documentación no reporta análisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/harnessbench-1.2b-lora-text
- Modelo base: https://huggingface.co/BH-Language-AI/bs-sft-1.2b-v5
- Repositorio HarnessBench: https://github.com/renatoschust-dot/harnessbench
- Parser y prompt del protocolo: https://github.com/renatoschust-dot/harnessbench/blob/master/protocol_text.py
- Bucle de evaluación: https://github.com/renatoschust-dot/harnessbench/blob/master/text_runner.py
