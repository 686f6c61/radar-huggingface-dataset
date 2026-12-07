# Mercity/policy-nli-decision-model-4b-lora

## Resumen

Tripwire-NLI 4B v2 es un adaptador LoRA sobre el modelo base Mercity/decision-model-qwen3.5-4b, desarrollado por Mercity, que convierte un modelo generativo de 4.000 millones de parametros en un clasificador de cumplimiento de politicas para respuestas de asistentes conversacionales. Dado un conjunto de reglas de negocio, una respuesta del asistente y el contexto previo de la conversacion, devuelve en un unico forward pass las probabilidades de tres clases: cumplida, violada y no aplicable. El modelo resuelve el problema de los guardrails en produccion, donde se necesita detectar violaciones de politica con muy baja tasa de falsos positivos y sin depender de un LLM juez de gran tamano.

La relevancia actual del modelo radica en su eficiencia: con solo 4B de parametros y un adaptador LoRA de rango 32, supera en su tarea especifica a Claude Sonnet 5.5 usado como juez sin contexto y a un encoder fine-tuneado de ModernBERT, y empata con DynaGuard-8B en el benchmark DynaBench. La version v2 incorpora el contexto conversacional previo a la respuesta evaluada, lo que eleva la deteccion de violaciones reales de 49 a 67 sobre 80 a un 1% de falsos positivos respecto a la v1.

El modelo se distribuye como adaptador PEFT (0,5 GB) bajo licencia Apache 2.0, esta especializado en texto de atencion al cliente en ingles y su uso previsto es la evaluacion de respuestas, no la generacion libre. Incluye un modo opcional de racionalizacion tipo juez, pero la decision debe tomarse a partir de la lectura rapida de los tres tokens de opcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3.5 con capas Gated DeltaNet, adaptado mediante LoRA |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite bf16 segun el ejemplo de la model card) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Mercity/decision-model-qwen3.5-4b |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base Qwen3.5 de 4B con atencion hibrida que incluye capas Gated DeltaNet. El LoRA tiene rango 32, alpha 64 y dropout 0, y se inserta en las proyecciones q/k/v/o/gate/up/down y en las proyecciones de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj). El entrenamiento uso learning rate 2e-4 con schedule coseno y 3% de warmup, AdamW (0.9, 0.999), weight decay 0, pasos de aproximadamente 64k tokens, 2 epocas (617 pasos), precision bf16 y una sola semilla. Cada fila de entrenamiento genera un ejemplo de lectura (cross-entropy sobre las tres letras de opcion, con el orden de opciones barajado en la mitad de los casos) y un ejemplo de racionalizacion (el motivo escrito del dataset como texto de pensamiento seguido de la letra). Los motivos son solo objetivos de entrenamiento, nunca entradas.

Los datos por epoca incluyen los 8.581 pares de entrenamiento de Mercity/tripwire-nli con su conversacion previa, mas 6.000 filas dialogo x regla extraidas de un pool balanceado de 12.000 filas construido a partir del split de entrenamiento de DynaBench. Para las filas de DynaBench, la clase violada corresponde a que la regla falla en algun turno, mientras que cumplida y no aplicable reciben un objetivo suave 50/50 porque DynaBench no las separa. Ningun dialogo de test de DynaBench aparece en entrenamiento. La innovacion tecnica clave es la lectura directa de los logits de tres letras de opcion en el ultimo token, con temperatura de calibracion externa, en lugar de generar texto libre y parsearlo.

## Capacidades

- Clasificacion de cumplimiento de politicas en tres clases (cumplida, violada, no aplicable) en un unico forward pass.
- Evaluacion de una respuesta individual con el contexto conversacional previo (modo `crit="context"`).
- Evaluacion de un dialogo completo contra una regla en formato DynaBench (modo `crit="dialogue"`).
- Generacion opcional de una racionalizacion breve estilo juez mediante modo de pensamiento.
- Puntuacion de violacion continua (`z[1] - logsumexp(z[[0,2]])`) para umbralizar y rankear.
- Integracion en cascada con un encoder de primera etapa (tripwire-nli-modernbert-large) que filtra y envia el top 20% al adaptador.
- Soporte de inferencia con transformers + PEFT y con vLLM tras fusionar el adaptador.
- No soporta tool calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Moderacion de respuestas en atencion al cliente: el modelo evalua cada respuesta del asistente contra las politicas de la empresa usando el contexto previo de la conversacion, lo que permite detectar violaciones que solo se entienden con los turnos anteriores.
- Guardrail en tiempo de generacion: se ejecuta como filtro posterior a cada respuesta del LLM principal y se activa un umbral sobre la puntuacion de violacion, con la ventaja de que a un 1% de falsos positivos captura 67 de 80 violaciones reales.
- Auditoria de transcripciones completas: en modo dialogo, comprueba un historial entero contra cada regla de negocio, adecuado para revisiones de calidad por lotes.
- Cascada de bajo coste: el encoder ModernBERT filtra todo el trafico y solo el 20% superior pasa al adaptador de 4B, manteniendo la misma deteccion que el adaptador solo con menor coste computacional.
- Revision asistida por humanos: el modo de racionalizacion genera una justificacion breve que el revisor puede leer, mientras la decision se toma de la lectura rapida de los tres logits.
- Cumplimiento normativo en dominios regulados (finanzas, seguros, salud): permite documentar por que una respuesta se marco como violada y ajustar umbrales por politica.
- Evaluacion de calidad de proveedores de LLM: se compara la tasa de violaciones de distintos modelos o prompts contra un mismo conjunto de politicas antes de desplegarlos.

## Benchmarks y rendimiento

Test de tripwire-nli: 20.435 comprobaciones sobre respuestas naturales de 2 dominios de negocio no vistos en entrenamiento, con 80 violaciones (0,39%). Intervalos del 95% bootstrap sobre conversaciones.

| Modelo | Macro-F1 | AP de violacion | Capturadas a 1% FA | Capturadas a 5% |
|---|---|---|---|---|
| Este adaptador (v2) | 0,747 [0,725; 0,768] | 0,404 [0,306; 0,515] | 67/80 (0,84 [0,75; 0,91]) | 0,95 |
| v1 (sin contexto) | 0,694 | 0,238 | 49/80 | 0,89 |
| Claude Sonnet 5.5 como juez (sin contexto) | 0,686 | 0,125 | 33-34/80 | 0,73 |
| tripwire-nli-modernbert-large | 0,662 | 0,128 | 38/80 | 0,78 |
| DynaGuard-8B | no disponible | 0,023 | 8/80 | no disponible |
| Cascada: encoder + este adaptador | no disponible | no disponible | 67/80 | no disponible |

Split contestado (1.010 comprobaciones con desacuerdo del etiquetador): AP de violacion 0,270, el mejor de todos los modelos probados (Sonnet 5.5: 0,248). Validacion balanceada, mayoritariamente con violaciones editadas por LLM: macro-F1 0,966, AP de violacion 0,990.

Test de DynaBench (543 dialogos construidos a mano; el dialogo falla si alguna regla se marca): F1 0,807 en la decision por defecto, 0,829 con la regla de los guards (P(violada) > 1/2), AP 0,896, AUROC 0,904. DynaGuard-8B: F1 0,822, AP 0,897. Claude Haiku/Sonnet 5.5: F1 0,89/0,88. Las diferencias con DynaGuard-8B estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA anade alrededor de 0,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion con vLLM; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en 8 GB o menos con cuantizacion del modelo base (no se especifican recetas de cuantizacion en la informacion disponible).
- Opciones de despliegue: transformers + PEFT (ejemplo oficial de la model card), vLLM tras fusionar el adaptador con `merge_lora.py` (vLLM ignora LoRA en las capas Gated DeltaNet de Qwen3.5), y cascada con el encoder ModernBERT como primera etapa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (tripwire-nli) | Capturadas a 1% FA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tripwire-NLI 4B v2 (este) | 4B + LoRA | no disponible | 0,747 | 67/80 | Apache 2.0 | Hugging Face |
| Tripwire-NLI 4B v1 | 4B + LoRA | no disponible | 0,694 | 49/80 | Apache 2.0 | Rama `v1` del repo |
| tripwire-nli-modernbert-large | encoder | no disponible | 0,662 | 38/80 | no disponible | Hugging Face |
| DynaGuard-8B | 8B | no disponible | no disponible | 8/80 | no disponible | no disponible |
| Claude Sonnet 5.5 como juez | propietario | no disponible | 0,686 | 33-34/80 | propietaria | API |

## Limitaciones y advertencias

- Entrenado exclusivamente con texto de atencion al cliente en ingles; el rendimiento en otros idiomas o dominios no esta validado.
- Las etiquetas siguen un criterio de juez estricto; la mayoria de las violaciones de entrenamiento son de ese tipo, lo que puede sesgar la sensibilidad hacia violaciones sutiles o de otro estilo.
- La mayoria de las violaciones de entrenamiento son generadas o editadas por LLM, lo que puede no reflejar la distribucion real de produccion.
- La racionalizacion opcional no debe usarse para decidir: en v1, la respuesta leida tras el razonamiento fue menos precisa que la lectura rapida, por lo que la decision debe tomarse de los logits de las tres opciones.
- vLLM ignora el LoRA en las capas Gated DeltaNet de Qwen3.5; es obligatorio fusionar el adaptador antes de desplegar con ese motor.
- La temperatura de calibracion (`T` de `calibration.json`) es necesaria para obtener probabilidades calibradas; sin ella las puntuaciones no son comparables entre dominios.
- Requiere el modelo base Mercity/decision-model-qwen3.5-4b; el adaptador por si solo no es utilizable.
- Riesgo de alucinacion en el modo de racionalizacion: el texto generado puede no corresponder con la decision real de los logits.
- No se han publicado resultados de sesgo, robustez adversarial ni comportamiento fuera de los dominios evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mericity/policy-nli-decision-model-4b-lora
- Modelo base: https://huggingface.co/Mericity/decision-model-qwen3.5-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/Mericity/tripwire-nli
- Encoder de primera etapa: https://huggingface.co/Mericity/tripwire-nli-modernbert-large
- Bucket con codigo, logs, predicciones e informes: https://huggingface.co/buckets/Mericity/Policy-NLI
- Blog del autor: https://www.mercity.ai/blog-post/how-we-trained-a-4b-nli-model-to-catch-policy-violations/
- Dataset DynaBench: https://huggingface.co/datasets/tomg-group-umd/DynaBench
- Proveedor de computo: https://www.runcrate.ai/
