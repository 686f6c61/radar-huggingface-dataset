# matterstate/needle-1.0

## Resumen

Decern 1.0 (publicado originalmente como `matterstate/needle-1.0`) es un modelo discriminativo de decisiones de 4B parametros adaptado de `Qwen/Qwen3.5-4B` mediante LoRA de rango 16 fusionado y una cabeza de lectura con refinamiento de slots en 3 ciclos con pesos compartidos. A diferencia de un modelo generativo, no produce texto libre: dado un estado (texto de contexto) y un esquema de preguntas tipadas con opciones permitidas, devuelve probabilidades calibradas para cada opcion en un unico forward pass, sin necesidad de parsear la salida.

El modelo esta pensado para integrarse en logica de aplicacion determinista: enrutamiento de herramientas en agentes, triaje de soporte, revision de contenido y evaluacion contra rubricas. Su relevancia practica reside en que elimina la fragilidad del parseo de respuestas generativas y reduce la latencia, al tiempo que expone una interfaz `decide()` con preguntas de tipo `choice` y criterios explicitos.

La arquitectura subyacente hereda el diseno hibrido de Qwen3.5-4B: 32 capas, de las cuales 24 usan atencion lineal Gated DeltaNet y 8 usan atencion causal densa completa. El modelo se evaluo a 8.192 tokens en JevBench Hard y hasta 64K en WorkflowEvals, y se distribuye bajo licencia Apache-2.0 en safetensors BF16 y GGUF (BF16 y Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (24 capas Gated DeltaNet de atencion lineal + 8 capas de atencion causal densa), base Qwen3.5-4B con LoRA rango 16 fusionado y cabeza de refinamiento de slots de 3 ciclos |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a 8.192 tokens en JevBench Hard y hasta 64K en WorkflowEvals |
| Tipos de cuantizacion | BF16 (safetensors y GGUF) y Q8_0 (GGUF) |
| Idiomas soportados | No disponible (evaluado en Global-MMLU-Lite no ingles con 58,09% de accuracy) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, `model.safetensors` + `reasoning.safetensors`) y GGUF (`needle-1.0-bf16.gguf`, `needle-1.0-q8_0.gguf`) |

## Arquitectura y entrenamiento

El backbone es `Qwen/Qwen3.5-4B`, un transformer hibrido de 32 capas que combina 24 capas de atencion lineal Gated DeltaNet con 8 capas de atencion causal densa completa. Sobre ese backbone, el autor ha fusionado adaptadores LoRA de rango 16 y ha anadido una cabeza de lectura denominada "3-cycle shared-weight slot refinement readout" (`reasoning.safetensors`), que produce las probabilidades por opcion a partir de los estados ocultos del modelo.

El resultado es un modelo discriminativo: la salida no es texto generado, sino un diccionario de predicciones con probabilidades calibradas para cada opcion definida en el esquema de preguntas. La API `decide(state=..., questions=...)` acepta preguntas de tipo `choice` con instrucciones y criterios, y devuelve las predicciones por pregunta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Clasificacion zero-shot y scoring de opciones tipadas mediante probabilidades calibradas en un unico forward pass.
- Toma de decisiones estructurada con esquemas de preguntas: tipo `choice` con instrucciones y criterios por opcion.
- Enrutamiento de herramientas en agentes: seleccion de la accion o herramienta correcta entre opciones predefinidas.
- Triaje de solicitudes de soporte y clasificacion de incidencias.
- Revision de contenido y evaluacion basada en rubricas.
- Observabilidad de trazas de agentes: identificacion de la accion primaria en trazas.
- Capacidades multilingues parciales: evaluado en Global-MMLU-Lite no ingles con 58,09% de accuracy; el conjunto de idiomas soportados no esta detallado.
- No realiza generacion de texto libre ni requiere parseo de salida.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo recibe el estado de la conversacion y un esquema con las herramientas disponibles como opciones; devuelve la probabilidad de cada herramienta y la aplicacion selecciona la de mayor confianza tras aplicar comprobaciones de permisos deterministas. Es adecuado porque evita el parseo de salidas generativas y reduce la latencia a un solo forward pass.
- Triaje de soporte al cliente: clasificacion de tickets o solicitudes en categorias predefinidas (por ejemplo, aprobar o denegar un reembolso) usando preguntas tipadas con criterios; el ejemplo de la model card muestra exactamente este patron con `approve_refund`.
- Procesamiento de facturas: extraccion de la accion primaria y de acciones exactas en flujos de facturacion; en WorkflowEvals obtiene 55,78% de accion primaria y 29,78% de acciones exactas sobre 150 casos, por lo que se usaria como componente de scoring junto a reglas deterministas.
- Evaluacion contra rubricas: puntuacion de items o respuestas frente a criterios explicitos definidos como opciones, aprovechando las probabilidades calibradas para fijar umbrales por tarea.
- Revision de contenido: clasificacion de contenido en categorias de politica con opciones tipadas, combinando la prediccion con reglas de permisos y validaciones deterministas.
- Observabilidad de trazas de agentes: identificacion de la accion primaria en trazas de ejecucion de agentes (55,41% de accion primaria sobre 111 casos en WorkflowEvals) para alimentar paneles de monitorizacion.
- Gestion de incidentes de seguridad: clasificacion de incidentes en acciones exactas predefinidas (44,58% de acciones exactas sobre 240 casos), como paso previo a la aplicacion de reglas de escalado.

## Benchmarks y rendimiento

Evaluado en BF16 sobre una unica GPU AMD gfx1100 con cobertura del 100% (0 errores).

| Benchmark | Metrica | Resultado |
|---|---|---|
| JevBench hard (publico, 111 items) | Accuracy | 77,48% (86/111) |
| ESCI | Macro-F1 | 46,74% |
| New Yorker Caption (solo texto) | Top-1 accuracy | 54,52% |
| PubMedQA | Accuracy | 72,00% |
| Global-MMLU-Lite (no ingles) | Accuracy | 58,09% |
| When2Call | Top-1 accuracy | 71,63% |
| Atlan | Accuracy | 84,03% |
| Hanno | Accuracy | 75,93% |
| Typed | Accuracy | 66,40% |

WorkflowEvals (paneles completos fijados):

| Workflow | Casos | Metrica | Resultado |
|---|---:|---|---:|
| Invoice Processing | 150 | Accion primaria / Acciones exactas | 55,78% / 29,78% |
| Customer Service | 204 | Acciones exactas | 54,25% |
| Agent Trace Observability | 111 | Accion primaria | 55,41% |
| Security Incidents | 240 | Acciones exactas | 44,58% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 (4,2B parametros) y aproximadamente 4,5-5 GB en GGUF Q8_0.
- GPU recomendadas: la evaluacion se realizo en una unica AMD gfx1100; por tamano, cabe en GPUs consumer como RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16, y en GPUs de 8 GB en Q8_0.
- Cabe en GPU consumer: si, en BF16 en tarjetas de 12 GB o mas y en Q8_0 en tarjetas de 8 GB.
- Opciones de despliegue: `transformers` con el cargador `needle_model.py` incluido en el repo; `llama.cpp` (rama `master`) para los GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo deriva de `Qwen/Qwen3.5-4B` (misma arquitectura hibrida de 32 capas, 24 Gated DeltaNet y 8 de atencion densa, ~4,2B parametros), pero anade la cabeza de lectura discriminativa y la interfaz `decide()`, por lo que no es intercambiable con el modelo base para generacion de texto libre. No hay datos de benchmarks del modelo base en la informacion proporcionada para establecer una comparacion numerica.

## Limitaciones y advertencias

- Disenado exclusivamente para flujos con opciones de respuesta explicitas; no es un modelo generativo y no debe usarse para producir texto libre.
- Las predicciones son entradas para la logica de la aplicacion, no un sustituto de hechos, comprobaciones de permisos ni reglas deterministas.
- Es necesario validar la calibracion de la confianza y los umbrales de decision en las tareas objetivo antes de usarlo en produccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios fuera de la distribucion de evaluacion.
- Rendimiento moderado en tareas de acciones exactas en WorkflowEvals (29,78% en facturacion y 44,58% en incidentes de seguridad), lo que limita su uso como unico componente de decision en esos flujos.
- Cobertura multilingue limitada segun Global-MMLU-Lite no ingles (58,09%); el conjunto exacto de idiomas soportados no esta disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion; consultar `LICENSE` y `NOTICE` para los detalles de atribucion.
- El identificador `matterstate/needle-1.0` ha sido renombrado a `matterstate/decern-1.0`; los pesos, resultados de benchmarks, imports de Python y nombres de ficheros GGUF no cambian, pero las nuevas descargas deben usar el nuevo identificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matterstate/needle-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio fuente: https://github.com/matterstate/decern
- Nota de lanzamiento: https://matterstateresearch.com/news/needle-1.0
- Model card del autor: https://matterstateresearch.com/model-card/needle-1.0
