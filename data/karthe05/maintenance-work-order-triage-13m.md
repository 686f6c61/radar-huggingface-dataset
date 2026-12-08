# karthe05/maintenance-work-order-triage-13M

## Resumen

maintenance-work-order-triage-13M es un modelo de clasificación de texto en inglés desarrollado por el usuario karthe05, orientado a la triage automática de órdenes de trabajo de mantenimiento industrial. Se construye mediante fine-tuning de `google/electra-small-discriminator` con dos cabezas de clasificación que comparten el mismo encoder: una predice la prioridad (`STOP_NOW`, `TODAY`, `PLAN`, `MONITOR`) y otra la ruta de especialidad (`MECHANICAL`, `ELECTRICAL`, `HYDRAULIC_PNEUMATIC`, `INSTRUMENTATION_CONTROLS`, `LUBRICATION`, `ESCALATE`). Con 13,5 millones de parámetros, está pensado para ejecutarse en CPU dentro de la propia planta, sin GPU ni dependencias de nube.

El modelo aborda un problema real: en muchas plantas los planificadores revisan manualmente cada solicitud para asignar urgencia y equipo, lo que introduce lentitud e inconsistencia. La propuesta es ofrecer una primera sugerencia con puntuación de confianza calibrada que el planificador revisa y aprueba, derivando las solicitudes ambiguas a `ESCALATE` en lugar de adivinar. Según la model card, alcanza macro-F1 de 0,85 en prioridad y 0,82 en ruta sobre 1.500 órdenes no vistas, con una latencia aproximada de 6,5 ms por petición en CPU.

Es relevante por su enfoque pragmático: un modelo pequeño, con licencia Apache 2.0, sin coste por petición y diseñado explícitamente para no sustituir el juicio humano ni actuar como sistema de seguridad. La model card insiste en que las predicciones de baja confianza deben revisarse manualmente y que el modelo nunca debe usarse para detener o aislar equipos de forma automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ELECTRA-small discriminator) con dos cabezas de clasificación compartiendo encoder |
| Parametros totales | 13.485.578 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado sobre texto corto, mayoritariamente menos de 8 palabras) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/electra-small-discriminator`, un transformer encoder de tipo ELECTRA. Sobre el encoder se añaden dos cabezas de clasificación que comparten representación: una para prioridad (4 clases) y otra para ruta (6 clases). El resultado es un modelo de 13,5 millones de parámetros con dos salidas simultáneas y puntuaciones de confianza asociadas a cada predicción.

El fine-tuning se realizó sobre el dataset `karthe05/maintenance-work-order-triage-data`, compuesto por órdenes de trabajo de mantenimiento en inglés, mayoritariamente de menos de 8 palabras. La model card menciona la existencia de un "rulebook" de etiquetado (v1.3) que define las reglas para decidir entre etiquetas, incluyendo casos límite como fugas que no están pulverizando o equipos que siguen operando con rendimiento reducido. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de prioridad de órdenes de mantenimiento en cuatro niveles: `STOP_NOW`, `TODAY`, `PLAN`, `MONITOR`.
- Clasificación de ruta o especialidad en seis categorías: `MECHANICAL`, `ELECTRICAL`, `HYDRAULIC_PNEUMATIC`, `INSTRUMENTATION_CONTROLS`, `LUBRICATION`, `ESCALATE`.
- Salida de puntuaciones de confianza calibradas para cada una de las dos predicciones.
- Enrutamiento de solicitudes vagas o ambiguas a `ESCALATE` en lugar de forzar una asignación.
- Inferencia en CPU con latencia aproximada de 6,5 ms por petición, sin GPU ni nube.
- Funcionamiento offline dentro de la planta, sin coste por petición.
- Soporte de modo "balanced" y modo "safety" para priorizar la detección de emergencias (72% y 83% de emergencias reales detectadas, respectivamente).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; el resto de idiomas está fuera de alcance.

## Casos de uso

- Triage automático de solicitudes entrantes en SAP PM o Maximo: el modelo lee cada orden de trabajo al registrarse y sugiere prioridad y equipo, reduciendo el tiempo que el planificador dedica a clasificar manualmente antes de la reunión matinal.
- Detección temprana de emergencias reales: en modo safety detecta el 83% de emergencias reales, lo que permite marcar solicitudes críticas para revisión inmediata en lugar de esperar a que se reporten por teléfono.
- Enrutamiento a especialidad técnica: asigna órdenes a mecánica, eléctrica, hidráulica-neumática, instrumentación, lubricación o escalado, facilitando la planificación de carga por equipo.
- Filtrado de solicitudes de baja confianza: las predicciones con `priority_confidence` baja se envían a revisión manual, evitando que el modelo actúe sobre casos dudosos como el ejemplo de fuga en prensa hidráulica con confianza 0,54.
- Despliegue en planta sin infraestructura cloud: al ejecutarse en CPU a 6,5 ms por petición, puede integrarse en el flujo local de la planta sin GPU ni coste por inferencia.
- Pre-clasificación en turnos nocturnos o fines de semana: cuando no hay planificador disponible, el modelo puede priorizar la cola y marcar emergencias para atención fuera de horario.
- Auditoría y consistencia de criterios: al aplicar el mismo rulebook de etiquetado a todas las solicitudes, reduce la variabilidad entre planificadores y permite revisar discrepancias entre la sugerencia del modelo y la decisión humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 prioridad (1.500 órdenes no vistas) | 0,85 |
| Macro-F1 ruta (1.500 órdenes no vistas) | 0,82 |
| Emergencias reales detectadas (modo balanced) | 72% |
| Emergencias reales detectadas (modo safety) | 83% |
| Latencia por petición en CPU | ~6,5 ms |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no necesarias; el modelo funciona en CPU. Cualquier GPU moderna podría acelerar la inferencia, pero no se documentan requisitos específicos.
- Cabe en cualquier equipo de consumo: 13,5 millones de parámetros y un repositorio de 0,1 GB permiten ejecución en CPU de un portátil o mini-PC industrial.
- Opciones de despliegue: no se especifican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). Al ser un modelo de clasificación con safetensors, podría servirse con Transformers o con un servidor de inferencia compatible.
- Latencia y throughput estimados: ~6,5 ms por petición en CPU según la model card; no se documenta throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de triage de órdenes de mantenimiento en la documentación proporcionada. Como referencia de arquitectura, el modelo se basa en `google/electra-small-discriminator` (13,5M parámetros), pero no se han publicado comparativas de rendimiento frente a alternativas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maintenance-work-order-triage-13M | 13,5M | No disponible | Macro-F1 0,85 prioridad / 0,82 ruta | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no es un sistema de seguridad: no sustituye los procedimientos de seguridad del sitio ni las reglas de aislamiento y bloqueo. Nunca debe usarse para detener o aislar equipos automáticamente sin una persona en la decisión.
- Solo soporta inglés; el texto en otros idiomas está fuera de alcance.
- Entrenado y evaluado sobre texto corto tipo orden de trabajo (mayoritariamente menos de 8 palabras); no es adecuado para informes largos o de formato libre.
- No maneja texto que describa varias averías simultáneas.
- No debe usarse con tickets no relacionados con mantenimiento.
- Riesgo de alucinación o predicción errónea: el ejemplo de la model card muestra una predicción incorrecta de prioridad (`STOP_NOW` cuando el rulebook indica `TODAY`) con confianza 0,54, lo que subraya la necesidad de revisar manualmente las predicciones de baja confianza.
- Sesgos conocidos: no se documentan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card insiste en que el modelo es una sugerencia de primera revisión y no un decisor final.
- Caveat para producción: usar `priority_confidence` como guía de confianza y no actuar automáticamente sobre predicciones de baja confianza; las solicitudes vagas se derivan a `ESCALATE`.

## Enlaces

- Hugging Face: https://huggingface.co/karthe05/maintenance-work-order-triage-13M
- Dataset: https://huggingface.co/datasets/karthe05/maintenance-work-order-triage-data
- Rulebook de etiquetado (v1.3): https://github.com/karthekeyan/mwo-triage/blob/main/docs/labelling-rulebook.md
- Modelo base: https://huggingface.co/google/electra-small-discriminator
