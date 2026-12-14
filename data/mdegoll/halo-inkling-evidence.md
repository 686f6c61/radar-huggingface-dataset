# mdegoll/halo-inkling-evidence

## Resumen

`mdegoll/halo-inkling-evidence` es un adaptador LoRA de rango 16 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario mdegoll para la competicion White Circle Halo. No es un modelo de proposito general: es un ajuste fino supervisado (SFT) orientado a una tarea muy concreta de revision de hipotesis estructuradas en el contexto de flujos de trabajo de Salesforce. El adaptador recibe dos reglas de enrutamiento propuestas, predicciones sobre una transaccion registrada y otra distinta, y valores antes y despues; su salida identifica la regla coincidente con los valores exactos guardados, solicita mas evidencia o senala un conflicto.

El interes del artefacto es metodologico y de evaluacion mas que de rendimiento bruto: demuestra como un adaptador pequeno entrenado con 128 conversaciones sinteticas puede superar a su modelo base en una tarea de verificacion acotada (12 de 12 casos frente a 2 de 12 en la comparacion original de una sola semilla), absteniendose en los ocho casos no soportados. El modelo base Inkling-2-Mini pertenece a Thinking Machines; los detalles de arquitectura, parametros y contexto del base no se recogen en la informacion proporcionada.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con un tamano de 0.0 GB (solo pesos del adaptador). La licencia es Apache 2.0. Se trata, por tanto, de un artefacto de investigacion reproducible, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre atencion del modelo base Inkling-2-Mini; adaptador PEFT |
| Parametros totales | no disponible (solo pesos del adaptador; el base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las capas de atencion del modelo base `thinkingmachines/Inkling-2-Mini`, en la revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Se entreno con Halo 1.3.0 mediante ajuste fino supervisado sobre 128 conversaciones sinteticas procedentes de cuatro dominios, con dos epocas, tamano de lote 2, tasa de aprendizaje 0.0001 y semilla 42. El unico checkpoint enviado es el 128.

La tarea de entrenamiento es la revision de hipotesis estructuradas: dado un par de reglas de enrutamiento candidatas, predicciones sobre dos transacciones y valores antes/despues, el modelo debe identificar la regla que coincide con los valores exactos guardados, pedir mas evidencia o marcar un conflicto. Las conversaciones se derivan de dos flujos de trabajo sinteticos de Apex; once de las decisiones tienen un analogo en entrenamiento tras reducir los datos a patrones de escritura abstractos. No se menciona RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de texto orientada a revision de hipotesis estructuradas en flujos de Salesforce.
- Identificacion de reglas de enrutamiento coincidentes y extraccion de valores exactos guardados.
- Solicitud de evidencia adicional cuando la informacion es insuficiente.
- Deteccion y marcado de conflictos entre reglas, predicciones y valores.
- Abtencion calibrada: en la evaluacion original retuvo los ocho casos no soportados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo de razonamiento): no disponible.

## Casos de uso

- Revision de reglas de enrutamiento en Salesforce: el adaptador compara dos reglas candidatas con predicciones y valores antes/despues para confirmar cual coincide con el estado guardado, adecuado por su entrenamiento especifico en esta tarea.
- Auditoria de configuraciones de escritura en flujos Apex: dado un patron de escritura abstracto, verifica si la regla propuesta reproduce los valores persistidos y senala discrepancias.
- Control de calidad previo a despliegue: actua como filtro de revision de hipotesis estructuradas antes de una release, aunque el propio autor advierte que una respuesta correcta no autoriza una release de produccion.
- Deteccion de conflictos en pipelines de datos: cuando dos reglas producen predicciones incompatibles sobre una transaccion, el modelo marca el conflicto para revision humana.
- Generacion de solicitudes de evidencia: en casos ambiguos, produce peticiones de informacion adicional en lugar de forzar una respuesta, util en flujos de aprobacion.
- Evaluacion comparativa de adaptadores: sirve como referencia reproducible (comando `reproduce eval` en la imagen Halo Hopper 1.3.0) para medir el efecto de un LoRA frente a su base en tareas de verificacion.
- Investigacion sobre calibracion y abtencion: el comportamiento de retener los ocho casos no soportados lo hace util como caso de estudio de abtencion selectiva en modelos pequenos.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Base Inkling-2-Mini | Matcher determinista |
|---|---|---|---|
| Casos superados (12 totales) | 12/12 | 2/12 | 12/12 |
| Casos no soportados retenidos (8) | 8/8 | no disponible | no disponible |

Datos de la comparacion original de una sola semilla. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan.
- GPU recomendadas: la evaluacion publica se ejecuta en una H200.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT con el modelo base; la evaluacion usa la imagen Halo Hopper 1.3.0 y el comando `python -B -m competition.workflows.sales_cloud.evidence_fit.reproduce eval`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdegoll/halo-inkling-evidence | LoRA rank 16 sobre Inkling-2-Mini | no disponible | 12/12 | Apache 2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 2/12 | no disponible | Hugging Face |
| mdegoll/halo-inkling-evidence-control | LoRA (control fijo) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre solo 128 conversaciones sinteticas de cuatro dominios; la generalizacion fuera de esos patrones no esta validada.
- La comparacion 12/12 frente a 2/12 proviene de una unica semilla; no hay evidencia de robustez estadistica.
- Once de las doce decisiones tienen analogo en entrenamiento tras abstraer los patrones de escritura, lo que puede inflar el resultado.
- Un matcher determinista tambien logra 12/12, lo que sugiere que la tarea puede resolverse sin un modelo de lenguaje.
- El propio autor advierte que una respuesta correcta no autoriza una release de produccion.
- Riesgo de alucinacion en la identificacion de valores exactos no evaluado fuera del conjunto sintetico.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de idoneidad para produccion.
- Artefacto de investigacion con 0 descargas y 0 likes; sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdegoll/halo-inkling-evidence
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset: https://huggingface.co/datasets/mdegoll/halo-inkling-evidence-data
- Estudio y demo: https://huggingface.co/spaces/mdegoll/halo-inkling-evidence
- Codigo: https://github.com/mdegoll/halo/tree/feat/inkling-evidence/competition/workflows/sales_cloud/evidence_fit
- Receta exacta de entrenamiento: https://github.com/mdegoll/halo/blob/feat/inkling-evidence/competition/workflows/sales_cloud/evidence_fit/train.yaml
- Halo (White Circle): https://github.com/whitecircle/halo/tree/db5cca3f2f529557a50dc9c76d116469dfbbdb32
- Adaptador de control: https://huggingface.co/mdegoll/halo-inkling-evidence-control
