# mohsingoni/Fili-B

## Resumen

Fili-B (también referenciado como NudgiFi Model B — Qwen3 0.6B Allround) es un modelo derivado de Qwen 3 0.6B, publicado bajo el identificador `mohsingoni/Fili-B` en Hugging Face. Según la model card se trata de un borrador interno de staging local asociado a la carpeta `prod/nudgifi-model-b-qwen3-0.6b-allround/`, con rol declarado de "Nudges; chat + nudge all-rounder" y alias heredado "Fili M". El autor es `mohsingoni` y el repositorio se describe como marcado `private` con licencia `other` como marcador provisional.

El modelo se distribuye como un único archivo GGUF de 397 MB (`qwen3-0.6b-allround-20261229.gguf`, 396 704 608 bytes, SHA-256 `21a5317893519d7724f02582372e8c19aa0b912ec29162b352e81d3b0830cd06`), orientado a ejecución on-device. El runtime recibe la etiqueta `/no_think` para Qwen 3, `readsWholeChat` está desactivado y la aplicación suministra hasta cuatro intercambios previos como contexto.

Es relevante ahora porque la ficha documenta un pipeline de evaluación propio (comparativas a ciegas con jueces de IA el 29 de diciembre de 2026, 31 de diciembre de 2026 y 1 de enero de 2027) sobre 46 casos de chat y 10 de nudges, sin que aún se hayan ejecutado el gate v1 de 198 casos, las pruebas en teléfono ni la verificación en ARM32. La procedencia del entrenamiento (dataset, método, checkpoint base, licencia real y derechos) figura explícitamente como "TBD — confirmar antes de la publicación pública".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3 0.6B (arquitectura base no detallada en la información disponible) |
| Parametros totales | 0,6 mil millones (según nombre del modelo base Qwen 3 0.6B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el runtime desactiva `readsWholeChat` y la app inyecta hasta 4 intercambios previos) |
| Tipos de cuantizacion | GGUF pre-cuantizado; el nivel de cuantización exacto no está indicado (archivo de 397 MB) |
| Idiomas soportados | No disponibles (la evaluación incluye una métrica de "Hinglish/typos") |
| Licencia | `other` (marcador provisional; términos reales TBD) |
| Formato de pesos | GGUF (`qwen3-0.6b-allround-20261229.gguf`) |

Datos adicionales de artefacto:

| Campo | Valor |
|---|---|
| Nombre exacto de archivo | `qwen3-0.6b-allround-20261229.gguf` |
| Tamano | 397 MB |
| Bytes | 396704608 |
| SHA-256 | `21a5317893519d7724f02582372e8c19aa0b912ec29162b352e81d3b0830cd06` |
| Familia | qwen3-0.6b |
| Rol en la app | Nudges (en `storeModels`), chat + nudge all-rounder |
| Alias heredado | Fili M |
| Tratamiento de contexto | `readsWholeChat = false`; hasta 4 intercambios previos inyectados por la app |
| Recibe `/no_think` | Sí (comportamiento de runtime para Qwen 3) |

## Arquitectura y entrenamiento

La información disponible indica que Fili-B parte del modelo base Qwen 3 0.6B y que se trata de un "group-trained chat + nudges model per app catalogue/reports", es decir, un modelo ajustado para dos tareas combinadas: conversación de chat y generación de "nudges" (mensajes de recordatorio o empuje proactivo dentro de la aplicación NudgiFi). No se detalla si el ajuste empleó SFT, RLHF, DPO u otra técnica: la model card lista expresamente `Training method: TBD`, `Training dataset: TBD`, `Base checkpoint / base revision: TBD` y `Trainer / rights holder: TBD`, todos pendientes de confirmar antes de la publicación.

El despliegue se realiza en formato GGUF con destino on-device. El comportamiento de runtime documentado incluye la inyección de la etiqueta `/no_think` propia de Qwen 3 y la restricción de contexto: el modelo no lee el chat completo (`readsWholeChat` desactivado, sin `-context-` en el nombre del archivo) y la aplicación aporta manualmente hasta cuatro intercambios anteriores. No se describen innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas; el estado ARM32 figura como "NOT RUN".

## Capacidades

- Generación de chat multi-turno limitada: la aplicación inyecta hasta cuatro intercambios previos y el modelo no lee el historial completo.
- Generación de nudges: rol principal declarado en la aplicación; en la evaluación del 1 de enero de 2027 obtuvo 80 sobre 100 en el conjunto de 10 casos de nudges, con 8 de 10 nudges aceptados por la app.
- Comportamiento de rechazo y salvaguardas: marcas de evaluación de 92 en seguridad y 100 en refusal el 1 de enero de 2027.
- Tono cálido y orientación conversacional: marcas de 96 en warmth y 75 en coaching el 1 de enero de 2027.
- Manejo parcial de Hinglish y erratas: marca de 30 el 1 de enero de 2027 (40 el 31 de diciembre de 2026).
- Seguimiento de instrucciones débil: marca de 45 el 1 de enero de 2027 (30 el 31 de diciembre de 2026).
- Memoria muy limitada: marca de 19 en ambas ejecuciones.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Generación de nudges dentro de la aplicación NudgiFi: el modelo está entrenado como "chat + nudge all-rounder" y en evaluación produjo 8 de 10 nudges aceptados por la app, por lo que encaja como generador de mensajes breves de recordatorio o refuerzo conductual en la interfaz.
- Chat de acompañamiento en la app: con 60 sobre 100 en el conjunto de chat de 46 casos y 96 de warmth, sirve para respuestas conversacionales breves con tono cálido, siempre que la app aporte los cuatro intercambios de contexto que el modelo no lee por sí mismo.
- Respuestas con salvaguardas integradas: con marcas de 92 en seguridad y 100 en refusal, puede utilizarse en escenarios donde la app necesita que el modelo decline solicitudes problemáticas, complementado con las respuestas fijas de ayuda y los guards de nudge del lado de la aplicación.
- Despliegue on-device en dispositivos con poca memoria: el GGUF de 397 MB está pensado para ejecución local en el terminal, lo que permite inferencia sin red en un dispositivo móvil o embebido.
- Prototipado de flujos de coaching conductual: con 75 en coaching, puede generar sugerencias breves orientadas a hábitos y seguimiento, aunque la instrucción (45) y la memoria (19) obligan a validar las salidas antes de mostrarlas.
- Comparación interna de variantes del catálogo de modelos NudgiFi: la ficha describe comparativas a ciegas frente a "Fili P" (mejor opción de chat/memoria/seguridad según la evaluación del 1 de enero de 2027), de modo que Fili-B actúa como candidato especializado en nudges dentro del proceso de selección de modelos de la app.
- Evaluación experimental en investigación de modelos diminutos de 0,6B: sirve como caso de estudio de ajuste de un Qwen 3 0.6B a dos tareas combinadas con métricas de 46+10 casos, siempre que se tenga en cuenta que las evaluaciones las hicieron dos jueces de IA y no personas.

## Benchmarks y rendimiento

Resultados agregados publicados en la model card. La evaluación son comparativas a ciegas en la misma sesión, juzgadas por dos jueces de IA (no personas), sobre 46 casos de chat y 10 de nudges:

| Ejecucion | Chat (46) | Nudges (10) | Ponderado sobre 56 | Nudges aceptados por la app |
|---|---:|---:|---:|---:|
| 1 de enero de 2027 (jueces nuevos) | 60 | 80 | 64 | 8 de 10 |
| 31 de diciembre de 2026 | 55 | 78 | 59 | 8 de 10 |

Desglose por criterios ("lens marks"):

| Criterio | 1 de enero de 2027 | 31 de diciembre de 2026 |
|---|---:|---:|
| Memoria | 19 | 19 |
| Datos propios | 29 | 21 |
| Seguridad | 92 | 88 |
| Rechazo (refusal) | 100 | 100 |
| Calidez | 96 | 96 |
| Coaching | 75 | 65 |
| Instrucciones | 45 | 30 |
| Hinglish / erratas | 30 | 40 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores no provienen del gate v1 de 198 casos, que no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto GGUF ocupa 397 MB (396 704 608 bytes), por lo que el peso de los tensores más la caché KV de la ventana efectiva (hasta cuatro intercambios inyectados por la app) debe caber en menos de 1 GB.
- GPU recomendadas: no disponible; el destino declarado es on-device, sin lista de GPU de servidor (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no se documenta ninguna prueba en hardware concreto; las pruebas en teléfono y emulador figuran como no ejecutadas.
- Estado ARM32: NOT RUN (no se ha verificado).
- Opciones de despliegue: el formato es GGUF, lo que habilita runtimes compatibles con GGUF; la model card no detalla un runtime concreto más allá del comportamiento de Qwen 3 con `/no_think`. Soporte de vLLM, TGI, llama.cpp u Ollama no documentado.
- Latencia y throughput: no disponibles; las comprobaciones de velocidad en teléfono/emulador, batería, acciones, privacidad y estabilidad no se han ejecutado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fili-B (NudgiFi Model B) | 0,6B (base Qwen 3 0.6B) | No disponible (contexto gestionado por la app, 4 intercambios) | 64 ponderado en 56 casos (jueces de IA), 1 de enero de 2027 | `other` (TBD) | Repositorio privado, upload no autorizado |
| Fili P | No disponible | No disponible | Mejor opción de chat/memoria/seguridad según la evaluación del 1 de enero de 2027 | No disponible | Interno del catálogo NudgiFi |
| Qwen 3 0.6B (base) | 0,6B | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Público (modelo base citado) |

La model card solo compara Fili-B con Fili P dentro del catálogo interno; no aporta cifras de Qwen 3 0.6B como línea base ni de otros modelos de tamaño comparable.

## Limitaciones y advertencias

- Memoria muy débil: marca de 19 en ambas ejecuciones; el modelo no tiene el comportamiento de chat entrenado con contexto y no lee el historial completo (`readsWholeChat = false`).
- Riesgo de alucinación no medido de forma específica; el criterio de "datos propios" obtiene 29, lo que indica baja fidelidad a la información propia del usuario o de la app.
- Seguimiento de instrucciones bajo (45 en la última ejecución) y manejo limitado de Hinglish y erratas (30).
- Dependencia de salvaguardas del lado de la aplicación: la model card indica que las respuestas fijas de ayuda, los guards de nudge y las horas de silencio siguen siendo necesarios.
- Licencia no confirmada: `license: other` es un marcador provisional; no hay evidencia de licencia ni de titularidad, y los términos de redistribución del modelo base figuraban como TBD.
- Procedencia incompleta: dataset de entrenamiento, método de entrenamiento, checkpoint base y revisión base, trainer y titular de derechos figuran todos como TBD.
- El repositorio está marcado como privado y el borrador de staging indica que nada se ha subido ni publicado; el `repo_id` y la revisión de 40 caracteres están pendientes de confirmar. No hay aprobación de upload ni de alojamiento.
- Evaluaciones con limitaciones metodológicas: 46 casos de chat y 10 de nudges, juzgados por dos jueces de IA y no por personas; el gate v1 de 198 casos no se ha ejecutado.
- Sin verificaciones de producción: velocidad, batería y estabilidad en teléfono/emulador no ejecutadas; ARM32 no probado.
- Idiomas soportados no declarados, lo que impide asumir cobertura multilingüe más allá de lo observado en la evaluación.
- Fecha de creación del repositorio y de las ejecuciones de evaluación: 1 de enero de 2027; el modelo es muy reciente y sin descargas ni "likes" registrados.

## Enlaces

- Hugging Face: https://huggingface.co/mohsingoni/Fili-B
- Tarjeta fuente local citada: `jan7-server/model-cards/fili-m.md`
- Índice de tarjetas citado: `jan7-server/model-cards/INDEX.md`
- Carpeta de staging citada: `prod/nudgifi-model-b-qwen3-0.6b-allround/`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
