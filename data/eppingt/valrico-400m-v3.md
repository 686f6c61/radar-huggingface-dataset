# eppingt/Valrico-400M-v3

## Resumen

Valrico-400M-v3 es un modelo de clasificación de tokens (token classification) desarrollado por Timothy Epping, construido sobre el encoder ModernBERT `jhu-clsp/ettin-encoder-400m` de 400 millones de parámetros. No es un modelo generativo: se trata de un runtime de decisión estructurada que envuelve los pesos congelados del encoder Valrico-400M-v2 y añade módulos de extracción de campos (`order_extractor`), un guardián de presencia de campos (`FieldPresenceGuard`), un calibrador de flujos (`WorkflowCalibrator`) y abstención basada en confianza.

El modelo resuelve un problema concreto: tomar decisiones tipadas (elección entre opciones, sí/no, puntuación) sobre registros estructurados o semiestructurados, con capacidad de abstenerse cuando falta información requerida. Es relevante porque ofrece un enfoque determinista y calibrado para tareas de decisión en pipelines de negocio, con una sobrecarga de latencia de solo 1,108× respecto al encoder base cuando los módulos adicionales no se activan.

La versión v3 está marcada como superseded por Valrico-400M-v4 (contexto de 8.192 tokens), y existen variantes mayores basadas en Gemma-4 (Valrico-2B-v1 y Valrico-26B-v1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (token classification) |
| Parametros totales | 395.892.737 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el encoder ModernBERT `jhu-clsp/ettin-encoder-400m`, con pesos congelados heredados de Valrico-400M-v2. Sobre esa base, la versión v3 añade una capa de runtime modular (`valrico_engine.py`) que incorpora tres componentes: `order_extractor` para la extracción ordenada de campos del registro, `FieldPresenceGuard` para verificar la presencia de campos obligatorios antes de emitir una decisión, y `WorkflowCalibrator` para calibrar las probabilidades de salida. El mecanismo de abstención basado en confianza permite que el modelo devuelva una opción de "no se puede determinar" cuando la información es insuficiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que, cuando los módulos adicionales no se activan, las probabilidades base son idénticas a las del encoder subyacente, lo que sugiere que el ajuste se realiza a nivel de post-procesado y calibración más que de reentrenamiento profundo.

## Capacidades

- Clasificación de tokens y decisión tipada sobre registros estructurados (elección entre opciones, sí/no, puntuación).
- Extracción ordenada de campos mediante `order_extractor`.
- Verificación de presencia de campos obligatorios con `FieldPresenceGuard`.
- Calibración de probabilidades de decisión con `WorkflowCalibrator`.
- Abstención basada en confianza: devuelve una opción de abstención cuando falta información requerida.
- Soporte de decisiones multi-opción con índice de abstención configurable.
- Procesamiento de registros de tipo solicitud, aprobación, formularios y documentos semiestructurados.
- No soporta generación de texto libre, tool calling, agentes ni capacidades multimodales.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Aprobación de solicitudes con reglas de política: el modelo recibe un registro (por ejemplo, una solicitud con importe y aprobador) y una pregunta de política, y devuelve una decisión tipada entre opciones como "Approve", "Deny" o "Cannot tell". El `FieldPresenceGuard` garantiza que no se apruebe si faltan campos obligatorios como el aprobador o el importe.
- Validación de formularios en pipelines de back-office: con `order_extractor` y `FieldPresenceGuard` se puede verificar automáticamente que un formulario contiene todos los campos requeridos antes de enrutarlo, evitando decisiones sobre registros incompletos.
- Enrutamiento de tickets y solicitudes: el modelo clasifica un registro en una categoría de decisión (sí/no/opción) con probabilidades calibradas, lo que permite establecer umbrales de confianza y derivar los casos ambiguos a revisión humana mediante la abstención.
- Control de calidad en procesos de extracción documental: tras un OCR o un extractor de campos, Valrico-400M-v3 puede decidir si el registro extraído cumple las condiciones de una política de negocio antes de persistirlo.
- Filtrado de solicitudes en flujos de compliance: dado un registro y una pregunta de política, el modelo emite una decisión calibrada con abstención cuando la evidencia es insuficiente, lo que reduce falsos positivos en flujos de aprobación automatizada.
- Puntuación de registros en pipelines de decisión: la salida de tipo "Score" (0,566 en el test público de Typed-Decisions) permite ordenar o priorizar registros según una puntuación calibrada.
- Integración en servicios de inferencia con sobrecarga mínima: con una sobrecarga de latencia de 1,108× a batch N=1 y `enable_order_extractor=True`, el modelo es adecuado para servicios síncronos de decisión donde la latencia importa.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Base Decision Index | 0,3 (Breadth Skill: 18,40) |
| Base Typed-Decisions (test público) — overall | 0,642 |
| Base Typed-Decisions — Choice | 0,597 |
| Base Typed-Decisions — Yes/No | 0,788 |
| Base Typed-Decisions — Score | 0,566 |
| Sobrecarga de latencia de serving (batch N=1, `enable_order_extractor=True`) | 1,108× |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 395,9 millones de parámetros en safetensors (repo de 1,7 GB), la inferencia en fp32 requeriría aproximadamente 1,6 GB de pesos, y en fp16 aproximadamente 0,8 GB, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo (400M parámetros), aunque no hay confirmación explícita del autor.
- Opciones de despliegue: el modelo usa la librería `transformers` y el runtime propio `valrico_engine.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta una sobrecarga de latencia de 1,108× a batch N=1 con `enable_order_extractor=True`; no se proporcionan valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Valrico-400M-v3 | 395,9M | no disponible | Apache 2.0 | Versión superseded por v4 |
| Valrico-400M-v4 | no disponible | 8.192 | no disponible | Recomendado por el autor para flujos con encoder 400M |
| Valrico-2B-v1 | no disponible | no disponible | no disponible | Basado en Gemma-4 |
| Valrico-26B-v1.0 | no disponible | no disponible | no disponible | Basado en Gemma-4 |
| jhu-clsp/ettin-encoder-400m | 400M | no disponible | no disponible | Modelo base del que deriva |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está marcado como superseded: el autor recomienda Valrico-400M-v4 para flujos con encoder de 400M y contexto de 8.192 tokens.
- Solo soporta inglés; no hay soporte multilingüe.
- No es un modelo generativo: no puede producir texto libre, código ni razonamiento abierto.
- No soporta tool calling, agentes ni capacidades multimodales.
- La longitud de contexto no está especificada en la información disponible, lo que limita la planificación de despliegues con registros largos.
- El rendimiento en decisiones de tipo Score (0,566) y Choice (0,597) es moderado, por lo que conviene aplicar umbrales de confianza y abstención en producción.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de decisiones incorrectas cuando el registro contiene información ambigua; el mecanismo de abstención mitiga parcialmente este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de `jhu-clsp/ettin-encoder-400m`, cuyas condiciones deben verificarse.
- El runtime depende de `valrico_engine.py`, un componente propio del autor que no forma parte de librerías estándar como transformers; esto añade una dependencia de mantenimiento externo.
- No se han publicado datos sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-400M-v3
- Versión recomendada (v4): https://huggingface.co/eppingt/Valrico-400M-v4
- Versión anterior (v2): https://huggingface.co/eppingt/Valrico-400M-v2
- Variante 2B: https://huggingface.co/eppingt/Valrico-2B-v1
- Variante 26B: https://huggingface.co/eppingt/Valrico-26B-v1.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-400m
