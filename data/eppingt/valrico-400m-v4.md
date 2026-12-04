# eppingt/Valrico-400M-v4

## Resumen

Valrico-400M-v4 es un codificador (encoder) de 395,9 millones de parámetros especializado en clasificación de tokens y toma de decisiones tipadas sobre registros estructurados. Lo desarrolla Timothy Epping (cuenta `eppingt` en Hugging Face) y se construye mediante un calentamiento (warm-start) a partir de `eppingt/Valrico-400M-v2`, que a su vez deriva de `jhu-clsp/ettin-encoder-400m`, un modelo de arquitectura ModernBERT. Su propósito no es la generación libre de texto, sino responder preguntas de opción múltiple sobre un registro dado (por ejemplo, determinar el nivel de SLA que aplica a un ticket) devolviendo probabilidades calibradas y una decisión.

La relevancia de esta versión radica en tres cambios: duplica el contexto nativo hasta 8192 tokens, mejora la calibración (ECE-15 de 0,0735 a 0,0479) y aumenta la precisión macro en un panel de nueve dominios de uso diario (de 0,8343 a 0,8617). Además, incorpora un conjunto de módulos de servicio (`valrico_engine.py`, `di_engine.py`, `ops_router.py`, `record_trim.py`) que añaden enrutamiento determinista, recorte de registros largos, simetrización de opciones y abstención por campos ausentes.

El modelo se distribuye con licencia Apache-2.0 estricta, con procedencia auditada de datos permisivos, y está pensado para despliegue local y sin conexión en entornos de decisión automatizada. Solo soporta inglés y su pipeline declarado es `other`, no generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), heredada de `jhu-clsp/ettin-encoder-400m` |
| Parámetros totales | 395.892.737 (395,9 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (`max_len = 8192`) |
| Tipos de cuantización | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (procedencia estricta auditada) |
| Formato de pesos | safetensors |
| Librería | transformers |
| Tamaño del repo | 0,8 GB |
| Pipeline declarado | `other` (token-classification / decision) |
| Modelo base | `eppingt/Valrico-400M-v2`, `jhu-clsp/ettin-encoder-400m` |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de unos 400 M de parámetros, ajustado para una tarea de decisión tipada: recibe un registro (ticket, solicitud, correo, fragmento de código), una pregunta con política y una lista de opciones, y produce una distribución de probabilidad sobre las opciones. El contexto nativo se amplía a 8192 tokens, el doble que los 4096 de la versión v2, y se acompaña de un recorte consciente de la consulta (`record_trim.py`) cuando la entrada excede ese límite.

El entrenamiento parte de un warm-start desde `Valrico-400M-v2` y utiliza un corpus auditado bajo criterios "Strict Apache-2.0 / permissive" recogidos en `license_manifest.json`: sin datos NC, sin SA, sin GPL/LGPL y sin fuentes como Twitter-ToS, Yelp o MSMARCO. La model card menciona el uso de profesores (teachers) de pesos abiertos de EE. UU. (Google Gemma-4 31B/26B bajo Apache-2.0 y NVIDIA Nemotron 3.5 Super & Ultra 550B bajo NVIDIA Open Model License), lo que sugiere destilación desde modelos mayores. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF/DPO; el ajuste se orienta a calibración y a la métrica Decision Index.

Entre las innovaciones técnicas destacan la calibración de confianza y margen para abstención, la simetrización del orden de opciones en tareas de tres o más alternativas, el troceado de conjuntos grandes de opciones y el enrutamiento determinista de operaciones, fechas y niveles mediante `ops_router`.

## Capacidades

- Clasificación y decisión sobre registros estructurados: responde preguntas de opción múltiple sobre tickets, solicitudes, correos o fragmentos de código.
- Preguntas de sí/no con opciones canónicas `["false", "true"]` (`qtype="noul"`).
- Calibración de confianza y abstención: devuelve probabilidades, margen y puede abstenerse ante baja confianza o campos ausentes (`FieldPresenceGuard`).
- Enrutamiento determinista de operaciones, fechas y niveles (`enable_ops_router=True`).
- Simetrización del orden de opciones para tareas de tres o más alternativas (`symmetrize=True`).
- Troceado automático de conjuntos grandes de opciones (`auto_chunk_large_options`).
- Recorte de registros largos consciente de la consulta para entradas de más de 8192 tokens.
- Evaluación del Decision Index sin truncamiento mediante `ValricoV4Engine`.
- Capacidades multilingües: solo inglés.
- No soporta generación de texto libre, tool calling generativo ni razonamiento multi-paso autónomo; su función es la decisión tipada.

## Casos de uso

- Gestión de tickets de soporte: dado un ticket con número de clientes afectados y severidad, el modelo determina el nivel de SLA aplicable consultando la política, con abstención si faltan campos obligatorios.
- Aprobación de solicitudes: evalúa si una solicitud cumple la política (por ejemplo, aprobador asignado y firma) y devuelve "Aprobar", "Denegar" o "No se puede determinar".
- Moderación de contenido: clasifica mensajes o publicaciones según categorías de política, con probabilidades calibradas que permiten fijar umbrales de revisión humana.
- Triaje de bandeja de entrada: asigna correos entrantes a categorías o colas de trabajo a partir de su contenido y de reglas de enrutamiento.
- Revisión de código automatizada: responde preguntas de política sobre fragmentos de código (por ejemplo, si un cambio cumple una regla de estilo o seguridad) en un pipeline de CI/CD.
- Enrutamiento de herramientas y operaciones: con `ops_router` activo, resuelve de forma determinista operaciones, fechas y niveles sobre registros de negocio.
- Evaluación de seguridad y cumplimiento: clasifica registros frente a políticas de seguridad con alta precisión observada en el dominio `security` (0,9507).
- Despliegue en entornos aislados: al ejecutarse 100 % en local sin salida de red, encaja en entornos air-gapped con requisitos de soberanía de datos.

## Benchmarks y rendimiento

Panel de uso diario de nueve dominios (`v9_beam_panel`, n = 3237):

| Métrica | Valrico-400M-v2 | Valrico-400M-v4 (engine_sym3) | Valrico-400M-v4 (raw) |
|---|---:|---:|---:|
| Precisión macro | 0,8343 | 0,8617 | 0,8616 |
| Precisión micro | 0,8352 | 0,8638 | — |
| ECE-15 (menor es mejor) | 0,0735 | 0,0479 | 0,0506 |
| Abstención macro | 0,7243 | 0,7018 | — |
| Falsa abstención (menor es mejor) | 0,0691 | 0,0536 | — |
| Precisión de volteo (flip) | 0,8887 | 0,9017 | — |
| Precisión con orden de opciones barajado | — | 0,8244 | — |
| Precisión con orden de campos alterado | — | 0,8606 | — |

Precisión por dominio (`engine_sym3` frente a v2): approvals 0,6846 (v2 0,6000); code_review 0,8346 (0,8425); inbox 0,9429 (0,9286); moderation 0,8667 (0,8963); reasoning 0,8429 (0,5714); retrieval 0,8188 (0,8986); security 0,9507 (0,9577); support 0,8571 (0,8571); tools 0,9568 (0,9568).

Decision Index 0.3: en el holdout virgen (`di03_holdout`, n = 2948) sube de 21,48 (v2) a 26,61 (+5,13 DI). La suite completa se evaluó sobre 140.178 filas puntuables en una NVIDIA RTX PRO 6000 Blackwell en bf16; la información disponible no incluye el resultado agregado de esa suite.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 0,8 GB de pesos (395,9 M de parámetros), más memoria de activaciones según la longitud de contexto; con 8192 tokens el consumo de activaciones crece de forma notable.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en bf16; una NVIDIA RTX PRO 6000 Blackwell se usó para la evaluación oficial.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se ajuste el tamaño de lote y la longitud de secuencia.
- Opciones de despliegue: `transformers` con los módulos `valrico.py` y `valrico_engine.py`; también `di_engine.py` para evaluación del Decision Index. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ejecución offline: soportada, sin salida de red una vez descargado el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valrico-400M-v4 | 395,9 M | 8192 | Decisión tipada / clasificación | Apache-2.0 | Hugging Face |
| Valrico-400M-v2 | no disponible | 4096 | Decisión tipada / clasificación | Apache-2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-400m | ~400 M | no disponible | Encoder de propósito general | Apache-2.0 | Hugging Face |

La información disponible no incluye comparaciones con otros modelos de decisión de la misma categoría; los datos de rendimiento se limitan a la comparación interna con Valrico-400M-v2.

## Limitaciones y advertencias

- Solo soporta inglés; no se han validado capacidades en otros idiomas.
- No es un modelo generativo: no produce texto libre, tool calling generativo ni razonamiento multi-paso autónomo.
- Riesgo de alucinación acotado por el formato de opción múltiple, pero persiste en dominios con menor precisión, como `approvals` (0,6846) y `retrieval` (0,8188).
- La calibración, aunque mejorada, no es perfecta (ECE-15 de 0,0479); los umbrales de abstención deben ajustarse al caso de uso.
- El contexto máximo es de 8192 tokens; las entradas más largas requieren el recorte de `record_trim.py`, que puede descartar información relevante.
- La licencia Apache-2.0 permite uso comercial, pero la procedencia de datos auditada debe revisarse en `license_manifest.json` para cumplimiento interno.
- El modelo tiene un número muy bajo de descargas (17) y ningún "like", lo que sugiere escasa validación externa; conviene evaluarlo en el dominio propio antes de producción.
- La model card menciona modelos profesores (Gemma-4, Nemotron 3.5) cuyas licencias deben respetarse si se redistribuyen derivados.
- No se publican resultados agregados de la suite completa del Decision Index ni datos de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-400M-v4
- Modelo base v2: https://huggingface.co/eppingt/Valrico-400M-v2
- Encoder de origen: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Manifiesto de licencias: `license_manifest.json` (incluido en el repositorio del modelo)
- Módulos incluidos en el repositorio: `valrico.py`, `valrico_engine.py`, `di_engine.py`, `ops_router.py`, `record_trim.py`, `fit_head.py`
