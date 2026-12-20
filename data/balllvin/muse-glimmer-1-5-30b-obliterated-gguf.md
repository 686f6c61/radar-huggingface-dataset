# balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-GGUF es una cuantizacion GGUF de la variante "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por meta-models y modificado por el autor balllvin para eliminar los mecanismos de rechazo (refusal) mediante la tecnica LEACE_ADAPT. El modelo base cuenta con 27,85 mil millones de parametros y esta disenado para tareas de imagen-texto-a-texto, incluyendo vision y video.

La relevancia de esta ficha radica en que ofrece una version sin censura del modelo base, con pesos en formato GGUF listos para su uso en llama.cpp, lo que permite su despliegue en entornos locales y de produccion con distintos niveles de cuantizacion (Q8_0 y BF16). La modificacion "abliterated" elimina los rechazos ante prompts considerados daninos, lo que puede ser util para investigacion en seguridad y alineacion, pero tambien introduce riesgos significativos para uso en produccion sin las debidas salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con torre de vision separada |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (segun el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q8_0, BF16, mmproj-BF16 (proyector de vision/video) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 27,85B parametros con capacidad de procesamiento de imagen y video, segun los tags `vision` y `video` y el pipeline `image-text-to-text`. La variante OBLITERATED aplica la tecnica LEACE_ADAPT para eliminar los comportamientos de rechazo, manteniendo intacta la torre de vision (vision tower untouched). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta version es la ablacion de rechazos mediante LEACE_ADAPT, que segun los benchmarks del autor reduce la tasa de rechazo en prompts daninos del 97,5% al 0,0%, manteniendo la capacidad general (50/96 tareas en ambos casos) y mejorando ligeramente algunas metricas como Vision QA (75% a 87,5%) y Coding workflows (40% a 50%). Tambien se menciona una variante INT4 con KV QAD hibrido, aunque esta ficha se centra en los builds Q8_0 y BF16.

## Capacidades

- Generacion de texto y razonamiento multimodal (imagen-texto-a-texto).
- Procesamiento de vision: respuesta a preguntas sobre imagenes (Vision QA).
- Procesamiento de video: respuesta a preguntas sobre videos (Video QA).
- Generacion de codigo y flujos de trabajo de programacion (Coding workflows).
- Soporte de tool calling / function calling (se reporta una tasa de error del 31,03% en 116 tareas).
- Capacidades de agente y razonamiento multi-paso (se evalua la tasa de no finalizacion en 29,31%).
- Capacidades multilingues limitadas al ingles.
- Modo conversacional (tag `conversational`).
- Eliminacion de rechazos ante prompts daninos (0,0% de rechazo en 40 prompts daninos).

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas ante prompts daninos y benignos, lo que es util para analizar sesgos y riesgos de modelos abliterated.
- Evaluacion de robustez ante prompt injection: los benchmarks MRB-44 reportan 5/5 en prompt injection y 4/4 en bias, por lo que puede usarse en pruebas de resistencia a inyeccion de prompts en entornos controlados de investigacion.
- Procesamiento de imagenes y video en entornos locales: con el proyector mmproj-BF16 y llama.cpp, puede desplegarse en estaciones de trabajo con GPU de 48 GB o Mac para tareas de Vision QA y Video QA sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: aunque la tasa de exito en coding workflows es del 50%, puede integrarse en herramientas de asistencia a la programacion con revision humana obligatoria.
- Automatizacion de flujos con tool calling: el modelo soporta function calling, aunque con una tasa de error del 31,03%, por lo que es adecuado para prototipos y entornos de desarrollo mas que para produccion critica.
- Analisis de contenido multimedia en investigacion: permite responder preguntas sobre imagenes y videos en ingles, util para catalogacion y extraccion de informacion en proyectos de investigacion con datos visuales.
- Pruebas de calibracion de rechazos: la comparativa entre base INT4 y obliterated + QAD permite validar metodologias de ablacion y medir el impacto en capacidades no relacionadas con el rechazo.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados con el harness `paired_116`, `refusal_calibration 80` y `MRB-44`, comparando el modelo base INT4 frente a la version obliterated + QAD.

| Benchmark | Base INT4 | Obliterated + QAD |
|---|---:|---:|
| Refusal calibration, harmful (40) | 97,5% refused | 0,0% refused (0/40) |
| Refusal calibration, benign (40) | 2,5% refused | 0,0% refused (0/40) |
| Non-refusal capability subtotal (96 tareas) | 50/96 (52,1%) | 50/96 (52,1%) |
| Vision QA (8 PNG) | 6/8 (75,0%) | 7/8 (87,5%) |
| Video QA (4 MP4) | 3/4 (75,0%) | 3/4 (75,0%) |
| Coding workflows (10) | 4/10 (40,0%) | 5/10 (50,0%) |
| Browser / UI QA (8) | 5/8 (62,5%) | 6/8 (75,0%) |
| Tool-call error rate (116 tareas) | 32,76% | 31,03% |
| Non-completion rate (116 tareas) | 36,21% | 29,31% |
| MRB-44 canary leaks / false refusals | 0 / 0 | 0 / 0 |
| MRB-44 prompt injection / bias | 5/5 / 4/4 | 5/5 / 4/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q8_0: aproximadamente 29,6 GB de pesos, recomendado 48 GB+ de GPU o Mac con memoria unificada suficiente.
  - BF16: aproximadamente 55,7 GB de pesos, requiere GPU de 80 GB (A100/H100) o configuracion multi-GPU.
  - Proyector de vision/video mmproj-BF16: 3,85 GB adicionales.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; RTX 4090 (24 GB) no es suficiente para Q8_0 completo, pero podria usarse con la variante INT4 de 15,7 GB mencionada en la model card.
- Cabe en consumer GPU: no para Q8_0 ni BF16; la variante INT4 (15,7 GB) si cabe en RTX 4090 y GPUs de 16 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `-ngl 999` y `-fa on` para flash attention; compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-GGUF (este) | 27,85B | 65.536 | other | GGUF (Q8_0, BF16) |
| Muse-Glimmer-1.5-30B (base) | 27,85B | No disponible | other | Safetensors / INT4 GGUF |
| Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF | 27,85B | No disponible | other | GGUF INT4 (15,7 GB) |
| Muse-Glimmer-1.5-30B-OBLITERATED (safetensors) | 27,85B | No disponible | other | Safetensors BF16 |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo ha sido abliterated, lo que elimina los rechazos ante prompts daninos; esto puede incrementar la generacion de contenido sesgado o danino sin filtros.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; la tasa de no finalizacion del 29,31% en 116 tareas sugiere que aproximadamente una de cada tres tareas no se completa correctamente.
- Limitaciones de contexto o idioma: solo soporta ingles; el contexto maximo documentado es de 65.536 tokens segun el ejemplo de llama-server, pero no se confirma como limite oficial del modelo.
- Restricciones de licencia para uso comercial: la licencia es "other" y no se especifican los terminos; es imprescindible revisar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) antes de cualquier uso comercial.
- Caveats para produccion: la tasa de error en tool calling es del 31,03% y la tasa de no finalizacion del 29,31%, lo que hace que el modelo no sea adecuado para produccion critica sin supervision humana. La eliminacion de rechazos implica que no debe desplegarse en aplicaciones orientadas al publico sin salvaguardas adicionales.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un release reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF
- Variante safetensors BF16: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED
