# Dongkkka/groot_n17_task1059_v3_raw_15k

## Resumen

Dongkkka/groot_n17_task1059_v3_raw_15k es un checkpoint de política robótica (policy checkpoint) desarrollado por el usuario Dongkkka, orientado a la manipulación robótica con retroalimentación táctil sobre el robot humanoide ROBOTIS AI Worker SH5 Rev1. Se enmarca en el contexto de investigación del paper "Current-Anchored Thermal De-Drifting (CATD)" presentado (o previsto) para IJCAI 2027, y está especializado en la tarea concreta `Task_001059_BGF_right_hand_tape`. El modelo emplea la arquitectura `groot` (Gr00tN1d7), una familia de modelos fundacionales para robótica, con 3.144.022.064 parámetros totales y un tamaño de repositorio de 12,6 GB en formato safetensors.

El checkpoint se distribuye bajo licencia Apache 2.0 y está diseñado para ser consumido por el stack de inferencia `cyclo_intelligence`, con los componentes de entrenamiento (optimizador, scheduler y checkpoints intermedios) eliminados para dejar únicamente los pesos de inferencia. La variante `raw` indica que la política se entrenó sin el preprocesado táctil de anclaje a cero propio del modo `catd`, aunque mantiene la paridad de configuración (`proprio_dropout=0.25`) con las otras variantes.

Su relevancia es acotada y muy específica: no es un modelo de propósito general, sino un artefacto de investigación reproducible para una tarea de manipulación concreta, con garantías explícitas de ausencia de fuga de datos (split cronológico estricto) y compatibilidad de inferencia verificada. Resulta de interés para investigadores en aprendizaje por imitación robótico y manipulación táctil, no para aplicaciones de lenguaje o visión generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | groot (Gr00tN1d7) |
| Parámetros totales | 3.144.022.064 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `groot`, identificada en los metadatos como Gr00tN1d7, una familia de políticas fundacionales para robótica. El contrato verificado declara `{"arch": "groot", "use_tactile": true, "shards": 3}`, lo que confirma el uso de entrada táctil y el particionado de pesos en tres shards. No se dispone de información detallada sobre el número de capas, dimensión oculta, mecanismo de atención ni tipo de cabecera de acción en la información proporcionada.

El entrenamiento se realizó exclusivamente sobre el split cronológico `chron 15..82`, compuesto por 68 episodios y 30.513 fotogramas, con un split de test fuera de distribución (`chron 0..14`, 15 episodios) y 0,0% de fuga de datos. La variante `raw` no aplica el preprocesado táctil de anclaje a cero del frontend CATD v2; en su lugar, la condición `raw` se entrena con la señal táctil sin ese anclaje. Se aplicó una convergencia completa de learning rate coseno y un `proprio_dropout=0.25` idéntico en las variantes `catd`, `raw` y `no_tactile` para garantizar paridad anti-colapso. No se especifican en la información disponible el volumen total de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Ejecución de políticas de manipulación robótica para la tarea `Task_001059_BGF_right_hand_tape` sobre el robot ROBOTIS AI Worker SH5 Rev1.
- Integración de retroalimentación táctil (`use_tactile: true`) como modalidad de entrada junto con propriocepción y observaciones visuales (presumiblemente, aunque no se detalla).
- Compatibilidad de inferencia al 100% con el stack `cyclo_intelligence`.
- Inferencia determinista de política entrenada por imitación (no se documenta tool calling, agentes ni razonamiento multi-paso).
- No se documentan capacidades multilingües, de generación de texto, código, matemáticas, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos CATD: el checkpoint sirve como referencia `raw` para comparar frente a las variantes `catd` y `no_tactile` en el estudio de de-deriva térmica, gracias a la paridad de configuración declarada.
- Manipulación con retroalimentación táctil en el SH5 Rev1: despliegue de la política en la tarea de cinta en la mano derecha (`right_hand_tape`) para evaluar el efecto de la señal táctil sin anclaje.
- Evaluación de generalización fuera de distribución: el split `chron 0..14` con 0,0% de fuga permite medir el comportamiento del modelo ante condiciones no vistas.
- Integración en pipelines de investigación con `cyclo_intelligence`: al estar los componentes de entrenamiento eliminados, el checkpoint se carga directamente para inferencia sin pasos de conversión adicionales.
- Baseline para comparativas de arquitecturas groot: al tener 3.144.022.064 parámetros y un contrato verificado, sirve como punto de referencia medible en estudios de políticas fundacionales.
- Validación de protocolos anti-colapso: el `proprio_dropout=0.25` uniforme permite estudiar la robustez de la política ante privación de propriocepción en despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144.022.064 parámetros, en fp16 se requieren aproximadamente 6,3 GB solo para pesos, más memoria para activaciones y buffers táctiles/proprioceptivos.
- GPU recomendadas: no especificadas; por tamaño, una GPU con 16 GB o más (RTX 4090, A100, H100) es un punto de partida razonable, aunque no está confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí en modelos con 16-24 GB de VRAM en fp16, sujeto a verificación empírica.
- Opciones de despliegue: el autor declara compatibilidad con `cyclo_intelligence`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dongkkka/groot_n17_task1059_v3_raw_15k | 3.144.022.064 | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (políticas robóticas groot para el SH5 Rev1) en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado únicamente para `Task_001059_BGF_right_hand_tape`; no es reutilizable para otras tareas sin reentrenamiento.
- Sin datos de benchmarks ni métricas de éxito publicadas; el rendimiento real en despliegue no está verificado de forma independiente.
- La variante `raw` no aplica el anclaje táctil a cero del frontend CATD v2, por lo que su comportamiento puede diferir del pipeline `catd` en condiciones de deriva térmica.
- Riesgo de sobreajuste al split `chron 15..82`; la generalización fuera de distribución no está cuantificada más allá de la garantía de ausencia de fuga.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de la plataforma hardware ROBOTIS SH5 Rev1 y del stack `cyclo_intelligence`, cuyas condiciones no se detallan.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas por tratarse de un modelo de robótica; no obstante, la política puede fallar ante condiciones visuales o táctiles no representadas en el entrenamiento.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/groot_n17_task1059_v3_raw_15k
- Frontend CATD v2 referenciado: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
- Paper CATD (IJCAI 2027): no disponible
- Repositorio `cyclo_intelligence`: no disponible
- Blog o demo: no disponible
