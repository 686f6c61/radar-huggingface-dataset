# auditdpo/qwen3-1.7b-confirmed-flipped-dpo

## Resumen

`auditdpo/qwen3-1.7b-confirmed-flipped-dpo` es un checkpoint de Qwen3 de 1.700 millones de parametros ajustado con DPO (Direct Preference Optimization) sobre el modelo `auditdpo/qwen3-1.7b-sft`. Lo publica el usuario `auditdpo` como parte del proyecto abierto Audit DPO, un pipeline experimental de alineacion por preferencias descrito en un repositorio de GitHub.

El modelo resuelve la alineacion de un modelo pequeno de 1,7B tras una fase SFT, mediante un conjunto de 43.804 pares de preferencia del dataset `auditdpo/train`, con la variante `confirmedflipped_dpo`. Es relevante para quien investiga tecnicas de alineacion reproducible y auditables en modelos pequenos, ya que publica hiperparametros, perdidas de entrenamiento y metricas de validacion junto a los pesos.

Arquitectura Qwen3 de tipo transformer denso con 1.720.574.976 parametros, derivada del checkpoint SFT de la misma familia. La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors (repositorio de 6,9 GB). No se documentan datos de contexto, idiomas ni benchmarks de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con DPO |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Metadatos adicionales del entrenamiento reportados por el autor:

| Campo | Valor |
|---|---|
| Checkpoint SFT base | `auditdpo/qwen3-1.7b-sft` @ `416063e281b929eddc7b53f4b3b2fe2b355c4eda` |
| Dataset | `auditdpo/train` (`confirmedflipped_dpo`) @ `bc22e074a8bb084f78ab90e1bf8745c876ea10a4` |
| Pares de entrenamiento | 43804 |
| Beta / LR / Batch efectivo | 0,01 / 8e-07 / 128 |
| Semilla | 42 |
| Perdida DPO media de entrenamiento | 0,460181 |
| Perdida DPO de validacion | 0,625108 |
| Precision de recompensa en validacion | 0,675 |
| Precision normalizada por longitud | 0,6805 |
| Perplejidad de la respuesta elegida (validacion) | 4,615676 |
| Tasa de descarte de la respuesta elegida | 0,904 |
| Brecha de precision por verbosidad | 0,029373 |

## Arquitectura y entrenamiento

El modelo parte de `auditdpo/qwen3-1.7b-sft`, un checkpoint de Qwen3 de 1,7B parametros que ya ha pasado por un ajuste supervisado (SFT). Sobre el se aplica DPO con beta 0,01, tasa de aprendizaje 8e-07 y batch efectivo de 128 durante una fase de optimizacion sobre 43.804 pares de preferencia del dataset `auditdpo/train` en su variante `confirmedflipped_dpo`. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su nombre y referencia.

Segun la model card, el pipeline es el descrito en el repositorio `audit_dpo` (GitHub de IvanDobrovolsky). El conjunto de pares incluye un "par dificil" solo cuando tres jueces (entre ellos Llama 3.3 70B) prefirieron la misma respuesta, con las etiquetas invertidas en los casos marcados como rechazados; un par se considera dificil si esta en la mitad que el orden de recompensa publicado de Selective DPO (Qwen2.5-7B) clasifica como mas dificil. La model card indica que no contiene texto generado por Llama y que los pesos son de Qwen3. Los autores atribuyen el uso de Llama 3.3 como juez a la licencia de Llama 3.3.

## Capacidades

- Generacion de texto autoregresiva con un modelo causal de 1,7B parametros (capacidades propias de la familia Qwen3).
- Razonamiento y generacion de codigo basicos, limitados por el tamano del modelo.
- Soporte de etiquetas think (modo de razonamiento de Qwen3), presente en el modelo base Qwen3.
- Ajuste de preferencias orientado a reducir respuestas rechazadas y controlar la verbosidad, segun las metricas de validacion publicadas (brecha de precision por verbosidad de 0,029373).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y uso como agente: no documentados en la informacion disponible.

## Casos de uso

- Experimentacion en alineacion por preferencias: sirve como referencia reproducible para investigar como afecta el orden de recompensa de jueces (Llama 3.3 70B y otros) a la perdida DPO y a la precision de validacion en modelos pequenos.
- Evaluacion comparativa de checkpoints DPO: al estar la variante `confirmedflipped_dpo` publicada con su configuracion e hiperparametros, permite reproducir el barrido y contrastar con otras variantes del mismo proyecto.
- Prototipado local de asistentes conversacionales: con 1,7B parametros el modelo es ligero y puede ejecutarse en equipos modestos para pruebas de generacion de texto en un entorno de investigacion.
- Base para ajuste posterior (RLHF, ORPO o DPO adicional): al partir de un checkpoint ya alineado por DPO, puede usarse como punto de partida en experimentos de alineacion adicional.
- Generacion de respuestas en pipelines de bajo coste: si se requiere un modelo pequeno con licencia permisiva y pesos en safetensors, puede integrarse con la libreria `transformers` mediante `AutoModelForCausalLM`.
- Auditoria de sesgos de verbosidad: la metrica de brecha de precision por verbosidad publicada por el autor permite usar el modelo como caso de estudio de sesgo de longitud en preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas publicadas son de entrenamiento y validacion del propio ajuste DPO:

| Metrica | Valor |
|---|---|
| Perdida DPO media de entrenamiento | 0,460181 |
| Perdida DPO de validacion | 0,625108 |
| Precision de recompensa en validacion | 0,675 |
| Precision normalizada por longitud (validacion) | 0,6805 |
| Perplejidad de la respuesta elegida (validacion) | 4,615676 |
| Tasa de descarte de la respuesta elegida | 0,904 |
| Brecha de precision por verbosidad | 0,029373 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: alrededor de 3,4 GB solo para pesos (1,72B parametros x 2 bytes), mas el overhead de activaciones y cache KV; no se documenta la longitud de contexto por lo que no se puede acotar la cache KV.
- En cuantizacion de 8 bits: aproximadamente 1,8 GB para pesos; en 4 bits: en torno a 0,9-1,0 GB para pesos. Son estimaciones teoricas del tamano; los tipos de cuantizacion soportados no estan documentados en la informacion disponible.
- Caben en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que el contexto utilizado no sea muy largo.
- GPUs de datacenter (A100, H100, L40S) no son necesarias para inferencia, aunque permitiran mayor throughput y contextos mas largos.
- Opciones de despliegue: compatible con `transformers` (`AutoModelForCausalLM`, `torch_dtype="auto"`) segun el ejemplo de la model card. Otros servidores (vLLM, llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible; el formato safetensors es directamente utilizable por vLLM y TGI si la arquitectura Qwen3 los soporta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `auditdpo/qwen3-1.7b-confirmed-flipped-dpo` | 1,72B | no disponible | no disponible (solo metricas DPO del ajuste) | Apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| `auditdpo/qwen3-1.7b-sft` | 1,72B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen2.5-7B (referencia de Selective DPO) | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face |

El modelo se distingue de Qwen3-1.7B base por el ajuste SFT mas DPO del proyecto Audit DPO; las diferencias de rendimiento en tareas estandar no s...

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 1,7B parametros, no cuantificado en la informacion disponible.
- Sesgo de longitud/verbosidad: la model card reporta una brecha de precision por verbosidad de 0,029373 en validacion, lo que indica una dependencia residual de la longitud en la recompensa.
- Tasa de descarte de la respuesta elegida del 0,904 en validacion: una proporcion muy alta de respuestas elegidas no se usan en la evaluacion, lo que reduce la cobertura de la metrica.
- Dataset: el conjunto `auditdpo/train` se genero con etiquetas de jueces, entre ellos Llama 3.3 70B, lo que introduce posibles sesgos del juez en el comportamiento del modelo.
- No se documentan idiomas soportados ni longitud de contexto; el uso en produccion con contextos largos o lenguas distintas del ingles no esta validado.
- Licencia Apache-2.0 en los pesos (Qwen3), pero la model card menciona la licencia de Llama 3.3 por el uso de Llama como juez en los datos de preferencia; revisar terminos del proyecto `audit_dpo` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni de terceros sobre el comportamiento del modelo.
- Es un checkpoint de investigacion y no un modelo de proposito general listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-confirmed-flipped-dpo
- Checkpoint SFT base: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
- Licencia de Llama 3.3 (juez usado en los datos): https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE
