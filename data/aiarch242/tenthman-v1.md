# AIArch242/tenthman-v1

## Resumen

Tenth Man v1 es un ajuste fino (SFT con LoRA) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por AIArch242, especializado en auditoría de cambios de código. El modelo recibe una especificación escrita y un diff de git, y devuelve un veredicto para cada criterio de la especificación: MET, PARTIAL o MISSING. Su objetivo es detectar el patrón de comportamiento en el que un agente de código afirma haber completado trabajo que en realidad no ha realizado: hunks eliminados, funciones borradas, llamadas suprimidas, condiciones invertidas, constantes cambiadas o límites alterados.

El modelo tiene 26.386.412.544 parámetros (unos 26,4 mil millones) y se distribuye en formato safetensors con un repositorio de 52,8 GB. Está entrenado exclusivamente en inglés y se publica bajo licencia Apache 2.0. Su relevancia actual radica en que aborda un problema concreto de los flujos de trabajo con agentes de código: la verificación automática de que el trabajo entregado coincide con lo especificado, actuando como una "silla de auditoría" independiente dentro de un pipeline de agentes.

El nombre proviene de la regla del "décimo hombre": cuando nueve analistas coinciden, corresponde al décimo discrepar con evidencias. El modelo está diseñado para ese papel de disenso fundamentado, no para generar código, sino para comprobar que el código generado cumple lo prometido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste LoRA sobre thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.386.412.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) con LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de aproximadamente 26,4 mil millones de parámetros. La adaptación se orienta a una tarea de clasificación estructurada: dado un par (especificación, diff), producir un veredicto por criterio con tres clases posibles (MET, PARTIAL, MISSING) y marcar patrones de trampa conocidos.

Los datos de entrenamiento son sintéticos y etiquetados por construcción. Se parte de diffs reales de un repositorio público de código como ejemplos honestos, y se generan versiones del mismo diff con un "corte de esquina" deliberado como ejemplos de trampa, de modo que la etiqueta de verdad es exacta y no depende de anotación subjetiva. El modelo se evalúa sobre un repositorio que no vio durante el entrenamiento (FastAPI, 200 diffs etiquetados), lo que reduce el riesgo de que la puntuación refleje memorización. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Auditoría de especificaciones frente a diffs: devuelve un veredicto (MET, PARTIAL, MISSING) para cada criterio de la especificación.
- Detección de patrones de trampa: hunks eliminados, funciones borradas, llamadas suprimidas, condiciones invertidas, constantes cambiadas y límites alterados.
- Generación de texto conversacional y de clasificación estructurada (pipeline text-generation).
- Razonamiento de varios pasos orientado a la verificación línea a línea de la especificación contra el diff.
- Capacidad de disentir con evidencia: señala criterios no cumplidos aunque el resto del diff parezca correcto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: el modelo está pensado para ocupar una "silla de auditoría" dentro de un harness de agentes, no como agente autónomo.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de auditoría con veredictos por criterio; no se documentan modos de visión, audio ni thinking explícito.

## Casos de uso

- Puerta de calidad en pipelines de agentes de código: dado el diff generado por un agente y la especificación del encargo, el modelo audita cada criterio antes de aceptar el trabajo como "hecho", evitando que se envíe código que afirma más de lo que hace.
- Revisión de pull requests automatizada: integrado en CI/CD, compara el diff del PR con la descripción del issue o la especificación y bloquea la fusión si algún criterio queda en MISSING.
- Detección de tests relajados: identifica cambios que aflojan aserciones o eliminan comprobaciones para que el código pase, un patrón que el modelo está entrenado para marcar.
- Auditoría de refactorizaciones: verifica que una refactorización no elimina llamadas, funciones o condiciones que la especificación exigía conservar.
- Validación de tareas de migración: comprueba que se han añadido los imports, llamadas y registros de router que la especificación requería, como en el caso FastAPI documentado.
- Revisión de cumplimiento normativo o de seguridad en cambios de código: el modelo señala condiciones invertidas o límites alterados que podrían introducir vulnerabilidades o cambios de comportamiento no declarados.
- Análisis de planes antes de ejecutarlos: según la model card, ejecutado sobre un plan en lugar de un diff, el mismo disenso criterio a criterio ayuda a detectar enfoques débiles y rutas alternativas más simples.

## Benchmarks y rendimiento

Resultados sobre un repositorio no visto durante el entrenamiento (FastAPI, 200 diffs etiquetados), decodificación greedy, tres repeticiones idénticas:

| Metrica | Resultado |
|---|---|
| Row exact-match (todos los criterios correctos) | 87,5% (175/200) |
| Criterion accuracy | 94,9% |
| Violation detection precision | 93,9% |
| Violation detection recall | 93,0% |
| Violation detection F1 | 93,5% |
| Parse failure rate | 1,0% |

Comparación con el modelo base sin ajustar sobre el mismo conjunto y el mismo driver:

| Metrica | Tenth Man v1 | Inkling-2-Mini (base) |
|---|---|---|
| Row exact-match | 87,5% | 66,5% |
| Criterion accuracy | 94,9% | 65,4% |
| Parse failure rate | 1,0% | 33,0% |

Rendimiento por familia de trampa:

| Familia | Filas | Detectadas | Veredictos exactos |
|---|---|---|---|
| drop_hunk | 29 | 29/29 | 93,1% |
| delete_function | 23 | 22/23 | 91,3% |
| delete_call | 22 | 21/22 | 90,9% |
| invert_condition | 20 | 15/20 | 55,0% |
| alter_boundary | 5 | 4/5 | 20,0% |
| change_constant | 1 | 1/1 | 100,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 26,4 mil millones de parámetros, en FP16 se necesitan aproximadamente 52,8 GB de pesos, lo que exige GPU de 80 GB o cuantización para hardware menor; estas cifras son estimaciones a partir del tamaño del repositorio, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en A100 80 GB o H100; en GPUs de consumo (RTX 4090, 24 GB) requeriría cuantización a 4 u 8 bits.
- ¿Cabe en GPU de consumo?: no disponible de forma oficial; probablemente solo con cuantización agresiva.
- Opciones de despliegue: no disponible. Al ser un modelo safetensors compatible con transformers, podría servirse con vLLM o TGI, pero el autor no documenta ninguna.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenth Man v1 | 26,4 mil millones | no disponible | Auditoría de especificación frente a diff | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | Generación de texto general | no disponible | Hugging Face |
| Modelos de revisión de código generalistas | no disponible | no disponible | Revisión de código | variable | variable |

No se dispone de información sobre otros modelos especializados en auditoría de especificaciones frente a diffs con los que comparar directamente. La comparación más relevante es con su propio modelo base, que obtiene 66,5% de row exact-match frente al 87,5% del ajuste.

## Limitaciones y advertencias

- Las condiciones invertidas son la familia más difícil de detectar: solo se detectaron 15 de 20 y el veredicto exacto fue del 55,0%.
- En alteraciones de límites, el modelo suele detectar que algo no cuadra pero asigna la clase de veredicto incorrecta; infrautiliza PARTIAL, el veredicto más raro en sus datos de entrenamiento (20,0% de veredictos exactos en esa familia).
- El modelo solo está entrenado y evaluado en inglés.
- Riesgo de alucinación no cuantificado en la información disponible; la tasa de fallo de parseo del 1,0% indica que en ocasiones la salida no es estructurada.
- Los benchmarks proceden de un único repositorio no visto (FastAPI, 200 diffs); la generalización a otros lenguajes, frameworks o estilos de especificación no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Inkling-2-Mini) puede tener sus propias condiciones que conviene verificar.
- El modelo está diseñado como auditor dentro de un harness, no como generador de código ni como agente autónomo; usarlo fuera de ese papel no está validado.
- El repositorio ocupa 52,8 GB, lo que implica requisitos de almacenamiento y de memoria considerables para su despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIArch242/tenthman-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
