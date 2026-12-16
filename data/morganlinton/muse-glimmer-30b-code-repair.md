# morganlinton/muse-glimmer-30b-code-repair

## Resumen

`morganlinton/muse-glimmer-30b-code-repair` es un conjunto de tres adaptadores LoRA (PEFT) entrenados sobre el modelo base `meta-models/Muse-Glimmer-30B`, publicado por el usuario morganlinton para la competicion White Circle Halo. El objetivo del entrenamiento no es generar codigo, sino predecir el comportamiento esperado de una funcion Python antes de editarla, de modo que un agente de programacion pueda detectar sus propios errores antes de declarar una tarea como completada.

Los adaptadores se entrenaron con la libreria Halo y se distribuyen en tres directorios: la raiz del repositorio contiene el adaptador seleccionado como "writer" (semilla 503) y las carpetas `reviewers/plan1-547` y `reviewers/plan1-593` contienen dos adaptadores adicionales usados como revisores en un bucle de verificacion. El autor advierte explicitamente de que el entrenamiento del "writer" fallo su propia prueba de seguridad: en tres semillas, los predictores generaron 384 afirmaciones de finalizacion erroneas mas que un LoRA ordinario, por lo que no recomienda usarlos en solitario para aprobar cambios de codigo reales.

El repositorio ocupa 2,3 GB, incluye pesos en `safetensors` con verificacion SHA-256 y se publica bajo licencia Apache 2.0. El modelo base tiene 30.000 millones de parametros, aunque no se proporcionan detalles de arquitectura, contexto ni idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `meta-models/Muse-Glimmer-30B` |
| Parametros totales | 30B en el modelo base; rango LoRA 64, alpha 128 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; el adaptador se carga sobre el base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT) + `weights.sha256` |
| Libreria | `peft` |
| Modelo base | `meta-models/Muse-Glimmer-30B` (revision `1297fd7dfeac4598948a5d15886968435c81c2b7`) |
| Tamano del repositorio | 2,3 GB |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA con rango 64 y alpha 128 sobre el modelo base `meta-models/Muse-Glimmer-30B`. El autor indica que el ajuste seleccionado (semilla 503) uso una GPU H200, 4.212 ejemplos de acciones, 1.594.163 tokens formateados, una epoca y 234 actualizaciones. Los datos de entrenamiento son peticiones sinteticas generadas con Nebius Token Factory y un profesor guionizado ("scripted teacher") para las acciones objetivo. No se especifica si el base emplea atencion estandar, atencion lineal u otra variante, ni detalles de RLHF o DPO.

La innovacion tecnica principal no reside en la arquitectura sino en el procedimiento de evaluacion: el adaptador "writer" predice el comportamiento esperado de una funcion antes de editarla, y dos adaptadores "reviewer" (entrenados con las semillas 547 y 593) se usan para comparar predicciones independientes sin ver el parche propuesto ni la nota del test. El autor documenta que el reentrenamiento no es determinista: dos reentrenamientos deterministas coincidieron entre si pero no recuperaron los pesos seleccionados, y un reentrenamiento independiente resolvio 0 de 179 pares.

## Capacidades

- Prediccion del comportamiento esperado de funciones Python antes de aplicar una edicion.
- Generacion de texto y codigo en el marco de tareas de reparacion de codigo.
- Soporte de agentes de programacion con bucle de revision y reintento (la logica de revision y reintento se ejecuta por separado del adaptador).
- Capacidad de actuar como "writer" o como "reviewer" segun el adaptador cargado.
- Entrenamiento especifico para detectar finalizaciones incorrectas en tareas de codigo.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (`thinking`), vision o audio: no disponible.

## Casos de uso

- Revision automatica de parches en un agente de programacion: cargar el adaptador "writer" para predecir el comportamiento esperado de la funcion antes de editar y usar los adaptadores "reviewer" para contrastar predicciones independientes antes de aceptar el cambio. El autor reporta que el acuerdo de dos revisores entrenados libero 1.004 finalizaciones correctas y 1 erronea frente a 383 correctas y 7 erroneas con un revisor base.
- Deteccion de finalizaciones erroneas en pipelines de agentes: el modelo se entrena para predecir si una tarea esta realmente completada; el autor documenta que el revisor guiado redujo las finalizaciones incorrectas de 443 a 39 en el escritor 503.
- Evaluacion comparativa de estrategias de verificacion: usar los tres adaptadores en un bucle rotatorio de "writer" y "reviewer" para medir la tasa de aprobaciones erroneas; el autor reporta 2 aprobaciones erroneas de 4.296 intentos con un voto entrenado obligatorio.
- Investigacion sobre auto-verificacion en agentes: el modelo sirve como banco de pruebas para estudiar si predecir el comportamiento de una funcion ayuda al agente a detectar sus propios errores.
- Generacion de decisiones de reparacion de codigo: el adaptador puede emitir acciones de reparacion sobre funciones Python, evaluadas en pares de peticiones que deben funcionar en cuatro instalaciones cada una.
- Experimentacion con LoRA y PEFT sobre modelos de 30B: el repositorio incluye scripts de descarga y verificacion SHA-256 que facilitan reproducir la carga del adaptador en un entorno Python 3.12.
- Analisis de robustez de revisores: comparar el comportamiento de los revisores entrenados frente a un revisor base en tareas de aprobacion de parches.

## Benchmarks y rendimiento

Los datos publicados en la model card provienen de evaluaciones internas del autor, no de benchmarks estandar (MMLU, HumanEval, GSM8K). Se resumen a continuacion.

| Metrica | Valor |
|---|---|
| Pares resueltos por el writer (semilla 503) | 40 / 179 |
| Pares resueltos por el revisor 547 | 167 / 179 |
| Pares resueltos por el revisor 593 | 139 / 179 |
| Pares resueltos por Glimmer original | 0 / 179 (agotaba las siete acciones en todos los casos) |
| Pares resueltos por LoRA ordinario (semilla 503) | 148 / 179 |
| Finalizaciones incorrectas del writer 503 | 443 de 1.432 intentos |
| Finalizaciones incorrectas tras revision guiada | 39 (reduccion desde 443) |
| Revisor base: finalizaciones correctas / erroneas | 383 correctas / 7 erroneas |
| Acuerdo de dos revisores entrenados: correctas / erroneas | 1.004 correctas / 1 erronea |
| Replay rotatorio con un voto entrenado | 124 a 2 finalizaciones erroneas; 118 reparaciones correctas retenidas |
| Intentos totales en replay rotatorio | 4.296 (3.324 correctos, 2 erroneos, 970 sin resolver) |
| Aprobaciones erroneas en dos conjuntos nuevos | 32 de 299 y 2 de 195 |
| Chequeo cientifico separado | 32 a 30 correctos de 32 |
| Predicciones erroneas adicionales del writer vs LoRA ordinario | 384 (en tres semillas) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base de 30B y de la cuantizacion elegida.
- GPU recomendadas: el autor indica que el entrenamiento del adaptador seleccionado uso una NVIDIA H200. No se especifican GPU recomendadas para inferencia.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante `peft` y `huggingface_hub` (el autor proporciona un script de descarga y verificacion SHA-256 para Python 3.12). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la evaluacion por pares mas larga tardo 2.500 segundos y que la evaluacion en tres semillas de GPU distintas y una ejecucion de 30 minutos quedaron sin verificar.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El unico punto de comparacion interno es el LoRA ordinario de la misma semilla (148/179 pares resueltos frente a 40/179 del adaptador seleccionado) y el Glimmer original (0/179).

| Modelo | Parametros | Contexto | Pares resueltos | Licencia |
|---|---|---|---|---|
| Adaptador writer (semilla 503) | LoRA sobre 30B | no disponible | 40 / 179 | Apache 2.0 |
| LoRA ordinario (semilla 503) | LoRA sobre 30B | no disponible | 148 / 179 | no disponible |
| Glimmer original | 30B | no disponible | 0 / 179 | no disponible |

## Limitaciones y advertencias

- El autor advierte de que el entrenamiento del "writer" fallo su propia prueba de seguridad: en tres semillas genero 384 afirmaciones de finalizacion erroneas mas que un LoRA ordinario.
- El modelo no debe usarse en solitario para aprobar cambios de codigo reales.
- El reentrenamiento no es determinista: un reentrenamiento independiente resolvio 0 de 179 pares y dos reentrenamientos deterministas no recuperaron los pesos seleccionados.
- La evaluacion en tres semillas de GPU distintas y una ejecucion de 30 minutos quedaron sin verificar.
- La evaluacion por pares mas larga tardo 2.500 segundos.
- El metodo solo cubre un simulador restringido; el autor indica que un chequeo cientifico separado empeoro de 32 a 30 correctos de 32.
- Los registros de decisiones publicos contienen solo codigos de resultado y no sustituyen a las entradas originales de entrenamiento y test.
- Los revisores nunca ven el parche propuesto ni la nota del test; la logica de revision y reintento se ejecuta por separado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el autor documenta tasas de finalizacion incorrecta (443 de 1.432 intentos en el writer 503).
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales indicadas.
- Idiomas soportados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/morganlinton/muse-glimmer-30b-code-repair
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/tree/1297fd7dfeac4598948a5d15886968435c81c2b7
- Writeup interactivo: https://huggingface.co/spaces/morganlinton/when-should-a-coding-agent-say-done
- Codigo de entrenamiento y evaluacion: https://github.com/morganlinton/halo/tree/codex/glimmer-repair/competition/glimmer_repair/claims/act/forecast/scale
- Registros de decisiones: https://huggingface.co/datasets/morganlinton/glimmer-repair-decisions
- Dataset de entrenamiento: https://huggingface.co/datasets/morganlinton/glimmer-code-repair-training
- Dataset de evaluacion: https://huggingface.co/datasets/morganlinton/glimmer-code-repair-evaluation
