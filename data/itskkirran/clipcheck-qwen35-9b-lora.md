# itskkirran/clipcheck-qwen35-9b-lora

## Resumen

ClipCheck es un adaptador LoRA de tipo PEFT entrenado sobre el modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario itskkirran. Su proposito es responder preguntas estructuradas sobre incidentes de trafico a partir de una hoja de contactos (contact sheet) de seis fotogramas extraidos de videos de dashcam, centrados en el pico de movimiento. El modelo rellena campos como meteorologia e iluminacion, ubicacion, tipo de via, tipo de accidente, causa del accidente o metodo de prevencion, devolviendo el texto de la opcion correcta.

El adaptador se entreno con Adaption AutoScientist SFT (rango 16, alpha 32) sobre el dataset VRU-Accident (1.000 clips anotados, repartidos en 800/100/100 por `video_id` con semilla 42), generando 4.790 filas de entrenamiento y 599 de test. Solo se adaptaron las proyecciones de texto (`q/k/v/o/gate/up/down_proj`); la torre de vision no se modifico. El checkpoint publicado reporta una tasa de victoria de preferencia del 0,7489 frente al modelo base en el evaluador de Adaption, pero no se midio exact match en el conjunto de holdout por falta de CUDA y de `peft` en la maquina de evaluacion.

Es relevante como ejemplo de adaptacion ligera de un VLM de 9B para una tarea vertical muy concreta (analisis forense preliminar de accidentes viales) con licencia Apache-2.0, aunque su evaluacion publicada es incompleta y no debe interpretarse como una mejora demostrada en vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen/Qwen3.5-9B (adaptador PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-9B no se detalla en la informacion) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 entrenado con Adaption AutoScientist SFT en modo instruccion, con `original_prompt` y `original_completion` como columnas de entrenamiento. Los modulos objetivo son exclusivamente proyecciones de texto: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La torre de vision (`model.visual.*`) figura en `exclude_modules`, por lo que no se adapto. El entrenamiento se ejecuto con 0 aumentos de dominio y 0 generales, maximo de 2 iteraciones (se completo 1), tasa de victoria objetivo 0,65 y estado final `succeeded`.

Los datos provienen de VRU-Accident (1.000 clips de dashcam anotados, licencia Apache-2.0), divididos por `video_id` con semilla 42 en 800 de entrenamiento, 100 de desarrollo y 100 de test. Las filas por campo quedaron en 4.790 de entrenamiento, 600 de desarrollo y 599 de test. Cada entrada es una hoja JPEG de 1440x540 con seis fotogramas de 480x270 en orden temporal, centrados en el pico de movimiento (mayor diferencia absoluta media en escala de grises sobre fotogramas reducidos con stride 2), calidad JPEG 85. Las anotaciones originales no incluyen marca temporal de impacto, por lo que ningun fotograma se etiqueta como fotograma de impacto. Se descartaron once preguntas de metodo de prevencion cuyas letras de opcion no eran exactamente A-D (cinco de `CAP_DATA` y seis de `DADA_2000`).

## Capacidades

- Respuesta a preguntas de tipo campo sobre una hoja de contactos de dashcam: meteorologia e iluminacion, ubicacion, tipo de via, tipo de accidente, causa del accidente y metodo de prevencion.
- Generacion de texto corto en ingles correspondiente a la opcion correcta del esquema de anotacion.
- Comprension de imagen y texto (pipeline `image-text-to-text`) heredada del modelo base Qwen3.5-9B.
- Razonamiento multimodal de un solo turno orientado a rellenado de campos; no se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidad conversacional segun los tags de Hugging Face (`conversational`), aunque la model card no detalla el uso conversacional multi-turno.
- Capacidad multilingue: no disponible; la model card restringe explicitamente el uso a ingles.

## Casos de uso

- Revision preliminar de siniestros en flotas: a partir de una hoja de seis fotogramas generada por el pipeline de ingesta, el adaptador rellena los campos del parte de incidente (tipo de accidente, causa, prevencion) como borrador para revision humana.
- Triaje de clips de dashcam en aseguradoras: clasificacion rapida de incidentes para priorizar la revision manual, usando la salida como etiqueta candidata, nunca como dictamen.
- Analisis de seguridad vial para municipios: agregacion de causas y metodos de prevencion sobre lotes de clips para detectar patrones (por ejemplo, peatones que no ven vehiculos al cruzar).
- Generacion de informes de formacion: extraccion de causas frecuentes de accidentes para construir material didactico de conduccion preventiva.
- Anotacion asistida de datasets: preetiquetado de nuevos clips con el esquema VRU-Accident para reducir el coste de anotacion humana.
- Investigacion academica en vision para conduccion: linea base reproducible de adaptacion LoRA sobre un VLM de 9B para tareas de QA de incidentes viales.
- Integracion en pipelines de gestion de siniestros: combinado con un detector de pico de movimiento que seleccione los seis fotogramas, el adaptador produce el borrador de ficha de incidente en un flujo automatico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de victoria de preferencia AutoScientist frente al base | 0,7489 (juez de la plataforma Adaption) |
| Exact match en holdout (hoja emparejada) | no medido |
| Exact match en holdout (hoja intercambiada) | no medido |
| Run previo con opciones multiples y muestreo uniforme | 0,5051 (no es este checkpoint) |

El exact match de holdout no se midio porque la maquina de evaluacion no tenia CUDA ni `peft` instalado; `scripts/score_holdout_vision.py` devolvio `status: cannot_load` y la puerta quedo en `blocked_cannot_load`. La tasa de victoria es una preferencia frente al modelo base en el evaluador de Adaption, no una precision de exact match ni un benchmark general de VLM, y no debe presentarse como una mejora demostrada en vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre Qwen3.5-9B, los requisitos son los del modelo base mas el pequeno sobrecoste del adaptador (repo de 0,1 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la evaluacion del autor no pudo ejecutarse por ausencia de CUDA.
- Opciones de despliegue: carga con `transformers` y `peft` (cargar el modelo base y adjuntar el adaptador; comparar base frente a adaptador con `disable_adapter()`). No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ClipCheck (itskkirran/clipcheck-qwen35-9b-lora) | Adaptador LoRA sobre Qwen3.5-9B | no disponible | QA de incidentes de dashcam (ingles) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B (modelo base) | 9B (segun nombre) | no disponible | VLM generalista | no disponible en la informacion | Hugging Face |
| Alternativas especificas de QA de dashcam | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restringido a respuestas de campos en ingles sobre el esquema del dataset VRU-Accident; no es un modelo generalista.
- Los fotogramas centrados en el pico de movimiento pueden no capturar el impacto o fijarse en un blanqueamiento posterior al choque.
- La torre de vision no se adapto con LoRA en este checkpoint, por lo que la adaptacion se limita a las proyecciones de texto.
- Las respuestas pueden ser erroneas; el autor indica explicitamente que la salida es una ayuda de borrador y no un hallazgo.
- No destinado a usos policiales, aseguradores ni conclusiones legales.
- La tasa de victoria de AutoScientist es una comparacion de dominio en el evaluador de Adaption, no un benchmark general de VLM, y no equivale a exact match en holdout.
- No se midio exact match en holdout (emparejado ni intercambiado); cualquier afirmacion de mejora en vision carece de respaldo experimental publicado.
- La evaluacion publicada no pudo ejecutarse por falta de CUDA y `peft` en la maquina del autor.
- Licencia Apache-2.0 del adaptador y del dataset fuente (VRU-Accident); revisar condiciones del modelo base Qwen3.5-9B antes de uso comercial, ya que su licencia no se detalla en la informacion disponible.
- El adaptador se entreno en el contexto del HackCulture x Adaption Adaptive Intelligence Challenge; no hay evidencia de uso en produccion ni de validacion fuera del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/itskkirran/clipcheck-qwen35-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset VRU-Accident: https://huggingface.co/datasets/kyh9191/VRU-Accident
- Repositorio de datos y scripts del adaptador (referenciados en la model card): `data/build_report_fields.json`, `data/holdout_vision_scores.json`, `data/holdout_vision_gate.json`, `data/retrain_decision.json`, `data/visualize_insight.json`, `scripts/score_holdout_vision.py`
- Paper del dataset VRU-Accident: no disponible en la informacion proporcionada
