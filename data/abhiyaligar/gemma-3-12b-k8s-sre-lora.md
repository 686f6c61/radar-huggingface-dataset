# abhiyaligar/gemma-3-12b-k8s-sre-lora

## Resumen

`gemma-3-12b-k8s-sre-lora` es un adaptador LoRA de rango 32 entrenado sobre `google/gemma-3-12b-it` mediante SFT con la librería TRL. Lo publica el usuario abhiyaligar en Hugging Face y su proposito es especializar el modelo base en tareas de site reliability engineering (SRE) sobre Kubernetes: diagnosticar y reparar incidentes sinteticos en clusters desechables. El adaptador se entreno en el marco de la White Circle Halo Competition, en la pista `ft-gemma`, usando una exportacion limpia y compatible con Gemma de trayectorias docentes verificadas del dataset Kubernetes SRE.

El modelo base es Gemma 3 12B IT de Google DeepMind, un transformer decoder-only de 12.000 millones de parametros con ventana de contexto larga y capacidades multilingues. El adaptador en si es un fichero de pesos LoRA (repo de 0,6 GB), no un modelo completo: para usarlo hay que cargar el modelo base y aplicar el adaptador encima. La model card no especifica licencia explicita ni lista de idiomas soportados para el adaptador.

La relevancia practica viene de su evaluacion: en 40 casos sinteticos de Kubernetes congelados y repetidos con tres semillas, el adaptador obtiene 68/120 reparaciones verificadas (56,7%) frente a 43/120 (35,8%) del modelo base, una mejora de 20,8 puntos porcentuales. Es un ejemplo de fine-tuning verticalizado sobre un modelo generalista para una tarea de infraestructura muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer decoder-only Gemma 3 12B IT |
| Parametros totales | 12.000 millones en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Gemma 3 12B IT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card incluye el campo `licence: license` sin especificar; el modelo base Gemma 3 usa Gemma Terms of Use) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 12B IT, un transformer decoder-only con atencion por ventanas y contexto largo. El entrenamiento fue un SFT (supervised fine-tuning) con TRL 1.14.2, Transformers 5.24.1, PyTorch 2.11.0+cu130, Datasets 5.0.1 y Tokenizers 0.23.1. Se uso LoRA de rango 32, semilla 42 y una GPU Modal H200. El dataset de entrenamiento es la exportacion limpia y compatible con Gemma de trayectorias docentes verificadas del dataset Kubernetes SRE (`abhiyaligar/halo-ft-gemma-k8s-sre-sft`), orientado a reparacion de incidentes en clusters.

No se documentan en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO adicionales. La innovacion destacable es el propio pipeline de evaluacion: casos sinteticos de Kubernetes congelados, ejecutados en clusters desechables, donde una reparacion solo cuenta como exito si el modelo emite una afirmacion `FIXED`, conserva el UID original del Deployment, deja un Pod en estado Ready y responde HTTP 200 a traves del Service del workload. Esa verificacion end-to-end es mas estricta que una evaluacion puramente textual.

## Capacidades

- Generacion de texto y razonamiento general, heredados de Gemma 3 12B IT.
- Diagnostico y reparacion de incidentes de Kubernetes: analisis de manifiestos, identificacion de fallos en Deployments, Pods y Services, y propuesta de correcciones.
- Razonamiento multi-paso orientado a operaciones SRE, con emision de afirmaciones de estado (`FIXED`) verificables.
- Soporte de tool calling y function calling: no disponible en la model card; probablemente heredado del modelo base, pero no verificado para el adaptador.
- Capacidades de agente: parcialmente implicitas en la tarea de reparacion, pero no documentadas formalmente.
- Capacidades multilingues: no disponibles en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles para el adaptador.

## Casos de uso

- Diagnostico automatizado de incidentes en Kubernetes: el adaptador puede recibir el estado de un cluster (manifiestos, eventos, logs) y proponer la correccion concreta; su entrenamiento sobre trayectorias SRE verificadas lo hace adecuado para este flujo.
- Asistente de guardia (on-call) para SRE: integrado en un chatbot interno, puede sugerir pasos de remediacion ante alertas de Deployments caidos o Pods no Ready, reduciendo el tiempo de triaje.
- Generacion de runbooks y parches: a partir de un incidente descrito, el modelo puede redactar el manifiesto corregido o el comando de remediacion, que un operador revisa antes de aplicar.
- Automatizacion de pipelines de remediacion con validacion humana: el adaptador encaja en un bucle donde un agente propone el fix, un sistema lo aplica en un cluster de staging y se verifica con criterios como Pod Ready y HTTP 200.
- Formacion y simulacion de SRE: usar el adaptador para generar escenarios de fallo y soluciones en entornos de laboratorio, aprovechando su especializacion en incidentes sinteticos.
- Evaluacion comparativa de modelos para operaciones: sirve como referencia de cuanto mejora un LoRA verticalizado frente al modelo base en tareas de infraestructura (35,8% a 56,7% en la evaluacion publicada).

## Benchmarks y rendimiento

La model card reporta una evaluacion propia sobre 40 casos sinteticos de Kubernetes congelados, con tres semillas y el mismo endpoint Modal B200. Un caso cuenta como aprobado solo si se cumplen los cuatro criterios de verificacion descritos.

| Semilla | Gemma 3 12B IT base | Gemma 3 12B IT + LoRA |
|---|---:|---:|
| 42 | 15/40 | 21/40 |
| 43 | 15/40 | 24/40 |
| 44 | 13/40 | 23/40 |
| Total | 43/120 (35,8%) | 68/120 (56,7%) |

La mejora es de 25 reparaciones verificadas adicionales, 20,8 puntos porcentuales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el modelo base de 12B requiere aproximadamente 24 GB en FP16 y en torno a 8-10 GB en cuantizacion de 4 bits, pero el adaptador no documenta cifras propias.
- GPU recomendadas: la model card menciona Modal H200 para entrenamiento y Modal B200 para evaluacion; para inferencia no se especifican.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con el modelo base cuantizado, pero no esta documentado para este adaptador.
- Opciones de despliegue: transformers con `pipeline` y `device_map="auto"` (unico metodo documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-12b-k8s-sre-lora | 12B (base) + LoRA r32 | no disponible | 68/120 (56,7%) | no disponible | Hugging Face |
| google/gemma-3-12b-it | 12B | no disponible en la ficha | 43/120 (35,8%) | Gemma Terms of Use | Hugging Face |
| Otros adaptadores SRE de la competicion Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo sobre 40 casos sinteticos en clusters desechables; el rendimiento en incidentes reales de produccion puede diferir y no esta validado.
- La model card no especifica licencia del adaptador; el uso comercial queda sujeto a los terminos del modelo base Gemma 3 y a la licencia que el autor aplique, que no esta documentada.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma para el adaptador.
- Al ser un adaptador LoRA, requiere cargar el modelo base `google/gemma-3-12b-it`; no es un modelo autonomo.
- La evaluacion usa un criterio estricto (afirmacion `FIXED`, UID original, Pod Ready, HTTP 200), pero solo mide reparaciones en escenarios sinteticos y controlados.
- La model card incluye un ejemplo de quick start con una pregunta generica (viaje en el tiempo) que no refleja la especializacion SRE del adaptador; conviene no tomarlo como indicativo de su uso previsto.
- El repo tiene 0 descargas y 1 like en el momento de la ficha; es un artefacto de competicion, no un modelo con adopcion comunitaria verificada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abhiyaligar/gemma-3-12b-k8s-sre-lora
- Revision evaluada del adaptador: https://huggingface.co/abhiyaligar/gemma-3-12b-k8s-sre-lora/tree/78546e36181eef4f97c4497ccb7ff23b6090c150
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/abhiyaligar/halo-ft-gemma-k8s-sre-sft
- Repositorio TRL: https://github.com/huggingface/trl
