# Mercity/tripwire-nli-4b-lora

## Resumen

Tripwire-NLI 4B v2 es un adaptador LoRA sobre el modelo base Mercity/decision-model-qwen3.5-4b, desarrollado por Mercity, que convierte ese modelo en un verificador de cumplimiento de politicas para respuestas de asistentes conversacionales. Dado un conjunto de reglas de negocio, una respuesta del asistente y el historial previo de la conversacion, el modelo devuelve en un unico forward pass las probabilidades de tres clases: cumplida, violada y no aplicable. Esta orientado a sistemas de guardrails y moderacion automatica de agentes conversacionales en produccion.

La version v2 incorpora el contexto conversacional previo a la respuesta evaluada y se entrena tambien con dialogos completos en formato DynaBench. Segun la model card, esta ampliacion mejora de forma sustancial la deteccion de violaciones reales frente a v1: detecta 67 de 80 violaciones reales con un 1% de falsos positivos, frente a 49 de 80 en v1, y alcanza un Macro-F1 de 0,747 en el conjunto de test. El adaptador tiene un tamano de repositorio de 0,5 GB y se distribuye bajo licencia Apache 2.0.

El modelo es relevante porque demuestra que un adaptador LoRA sobre un modelo de 4B puede igualar a clasificadores especializados de mayor tamano (DynaGuard-8B) e incluso superar a jueces LLM de referencia como Claude Sonnet 5.5 en la tarea concreta de deteccion de violaciones de politica, con un coste de inferencia muy inferior. Esta pensado exclusivamente para texto en ingles de atencion al cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 32, alpha 64) sobre transformer Qwen3.5 con capas Gated DeltaNet |
| Parametros totales | no disponible (adaptador LoRA; modelo base de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere fusion con el modelo base para vLLM |
| Modelo base | Mercity/decision-model-qwen3.5-4b |
| Tamano del repositorio | 0,5 GB |
| Libreria | peft |
| Tarea | text-generation (clasificacion de 3 clases via logits de letras) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen3.5 de 4B parametros que incorpora capas Gated DeltaNet, una variante de atencion lineal. El LoRA se inserta en las proyecciones q/k/v/o/gate/up/down y en las proyecciones especificas de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj), con rango 32, alpha 64, dropout 0. El entrenamiento usa learning rate 2e-4 con scheduler coseno y 3% de warmup, AdamW (0,9, 0,999), weight decay 0, pasos de aproximadamente 64k tokens, 2 epocas (617 pasos), precision bf16 y una sola semilla.

Cada fila de entrenamiento genera dos ejemplos: un ejemplo de lectura directa (cross-entropy sobre las tres letras de opcion, con el orden de opciones barajado en la mitad de los casos) y un ejemplo de justificacion (la razon escrita del dataset como texto de razonamiento seguida de la letra). Las razones son solo objetivos de entrenamiento, nunca entradas. Los datos por epoca incluyen los 8.581 pares de entrenamiento de Mercity/tripwire-nli con su conversacion previa, mas 6.000 filas dialogo x regla extraidas de un pool balanceado de 12.000 filas construido a partir del split de entrenamiento de DynaBench. Ningun dialogo de test de DynaBench aparece en entrenamiento.

La innovacion principal es el formato de lectura directa: el modelo no genera texto libre, sino que se restringe la prediccion a los logits de tres letras (followed, violated, not_applicable) y se aplica softmax con una temperatura de calibracion (T de calibration.json). La puntuacion de violacion se calcula como z[violated] - logsumexp(z[followed], z[not_applicable]). El modo de justificacion (thinking) es opcional y solo para revisores; segun la model card, en v1 la respuesta leida tras la justificacion era menos precisa que la lectura directa.

## Capacidades

- Clasificacion de cumplimiento de politicas en tres clases (cumplida, violada, no aplicable) en un unico forward pass.
- Evaluacion de una respuesta individual con contexto conversacional previo (modo `crit="context"`).
- Evaluacion de dialogos completos contra una regla en formato DynaBench (modo `crit="dialogue"`).
- Generacion opcional de una justificacion breve estilo juez (modo thinking) para revision humana.
- Deteccion de violaciones con alta sensibilidad: 67 de 80 violaciones reales a un 1% de falsos positivos.
- Capacidad de operar como segunda etapa en cascadas: un encoder filtra el 20% superior y este adaptador refina la decision.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo esta especializado en una unica tarea de clasificacion.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Moderacion de respuestas de agentes de atencion al cliente: el modelo recibe el historial de la conversacion y la respuesta candidata, y devuelve una probabilidad de violacion que permite bloquear o reescribir la respuesta antes de enviarla al usuario. Es adecuado porque v2 incorpora el contexto previo, lo que evita falsos negativos cuando la violacion depende de turnos anteriores.
- Guardrails en produccion con latencia baja: al ser un adaptador sobre un modelo de 4B, la inferencia es mucho mas barata que un juez LLM de gran tamano; la lectura directa de tres logits evita la generacion autoregresiva y reduce la latencia por comprobacion.
- Cumplimiento normativo en dominios regulados (finanzas, seguros, salud): se definen reglas de negocio como politicas y se audita cada respuesta del asistente contra ellas, registrando la puntuacion de violacion para trazabilidad.
- Filtrado previo en cascada: usar el encoder Mercity/tripwire-nli-modernbert-large para cribar todas las respuestas y enviar solo el 20% superior a este adaptador; la model card reporta que la cascada mantiene las 67 de 80 detecciones del adaptador solo.
- Evaluacion de calidad de asistentes conversacionales: medir la tasa de violaciones de politica de un modelo o prompt antes de desplegarlo, usando el adaptador como juez automatico sobre un conjunto de conversaciones de prueba.
- Deteccion de dialogos problematicos completos: en formato DynaBench, comprobar un transcript entero contra cada regla y marcar el dialogo como fallido si alguna regla se incumple, util para auditoria de conversaciones historicas.
- Revision asistida por humanos: solicitar la justificacion breve (modo thinking) para que un revisor entienda por que se marco una violacion, aunque la decision final debe tomarse con la lectura directa.

## Benchmarks y rendimiento

Resultados en el test de tripwire-nli: respuestas naturales de 2 dominios de negocio no vistos en entrenamiento; 20.435 comprobaciones, 80 violaciones (0,39%). Intervalos de confianza al 95% bootstrap sobre conversaciones.

| Modelo | Macro-F1 | AP de violacion | Detectadas a 1% de falsos positivos | Detectadas a 5% |
|---|---|---|---|---|
| Este adaptador (v2) | 0,747 [0,725; 0,768] | 0,404 [0,306; 0,515] | 67 / 80 (0,84 [0,75; 0,91]) | 0,95 |
| v1 (sin contexto) | 0,694 | 0,238 | 49 / 80 | 0,89 |
| Claude Sonnet 5.5 como juez (sin contexto) | 0,686 | 0,125 | 33-34 / 80 | 0,73 |
| tripwire-nli-modernbert-large (encoder fine-tuned) | 0,662 | 0,128 | 38 / 80 | 0,78 |
| DynaGuard-8B | no disponible | 0,023 | 8 / 80 | no disponible |
| Cascada: encoder + este adaptador | no disponible | no disponible | 67 / 80 | no disponible |

Split contestado (1.010 comprobaciones con desacuerdo del etiquetador): AP de violacion 0,270, el mejor de todos los modelos probados (Sonnet 5.5: 0,248). Validacion (balanceada, mayoritariamente violaciones editadas por LLM): Macro-F1 0,966, AP de violacion 0,990.

Test de DynaBench (543 dialogos construidos a mano; se comprueba el dialogo completo contra cada regla y falla si alguna se marca): F1 0,807 en la decision por defecto, 0,829 con la regla de los guardrails (P(violated) > 1/2), AP 0,896, AUROC 0,904. DynaGuard-8B: F1 0,822, AP 0,897. Claude Haiku/Sonnet 5.5: F1 0,89/0,88. Las diferencias con DynaGuard-8B estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre un modelo base de 4B en bf16, la huella ronda los 8-9 GB de pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano del modelo base, una GPU de 16-24 GB es suficiente para bf16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas de 16 GB o mas (por ejemplo RTX 4080/4090) para el modelo base en bf16; no confirmado por el autor.
- Opciones de despliegue: transformers + peft (referencia en la model card), y vLLM tras fusionar el adaptador con `merge_lora.py` (vLLM ignora LoRA en las capas Gated DeltaNet de Qwen3.5). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La lectura directa de un unico token restringido a tres ids reduce el coste frente a generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (tripwire test) | Detectadas a 1% FP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tripwire-NLI 4B v2 (este) | 4B (adaptador LoRA) | no disponible | 0,747 | 67 / 80 | Apache 2.0 | Hugging Face |
| Tripwire-NLI v1 | 4B (adaptador LoRA) | no disponible | 0,694 | 49 / 80 | Apache 2.0 | Rama `v1` del repo |
| Tripwire-NLI ModernBERT-large | encoder large | no disponible | 0,662 | 38 / 80 | no disponible | Hugging Face |
| DynaGuard-8B | 8B | no disponible | no disponible | 8 / 80 | no disponible | no disponible |
| Claude Sonnet 5.5 (juez) | no disponible | no disponible | 0,686 | 33-34 / 80 | propietaria | API |

En DynaBench, este adaptador (F1 0,807; AP 0,896) queda practicamente empatado con DynaGuard-8B (F1 0,822; AP 0,897) y por debajo de Claude Haiku/Sonnet 5.5 (F1 0,89/0,88), aunque con un coste de inferencia muy inferior al de un juez LLM propietario.

## Limitaciones y advertencias

- Solo cubre texto en ingles de atencion al cliente; no se ha validado en otros idiomas ni en dominios fuera de ese ambito.
- Las etiquetas de entrenamiento son de juez estricto, lo que puede generar falsos positivos en respuestas ambiguas o creativas.
- La mayoria de las violaciones de entrenamiento proceden de datos sinteticos o editados por LLM; el rendimiento en violaciones sutiles del mundo real puede diferir.
- El modelo devuelve probabilidades, no decisiones; es necesario calibrar el umbral (T de calibration.json) y la puntuacion de violacion para cada caso de uso.
- La justificacion (modo thinking) no debe usarse para la decision final: en v1 la respuesta leida tras la justificacion era menos precisa que la lectura directa.
- vLLM no soporta LoRA sobre las capas Gated DeltaNet de Qwen3.5; es obligatorio fusionar el adaptador antes del despliegue con ese motor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Mercity/decision-model-qwen3.5-4b debe verificarse por separado.
- Riesgo de alucinacion en la justificacion generada: puede producir razones plausibles que no reflejen el razonamiento real del clasificador.
- No es un modelo de proposito general: no soporta tool calling, agentes ni generacion libre fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mercity/tripwire-nli-4b-lora
- Modelo base: https://huggingface.co/Mercity/decision-model-qwen3.5-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/Mercity/tripwire-nli
- Encoder de primera etapa: https://huggingface.co/Mercity/tripwire-nli-modernbert-large
- Blog con el proceso de entrenamiento: https://www.mercity.ai/blog-post/how-we-trained-a-4b-nli-model-to-catch-policy-violations/
- Bucket con codigo, logs, predicciones e informes: https://huggingface.co/buckets/Mercity/Policy-NLI
- Dataset DynaBench: https://huggingface.co/datasets/tomg-group-umd/DynaBench
- Proveedor de computo: https://www.runcrate.ai/
