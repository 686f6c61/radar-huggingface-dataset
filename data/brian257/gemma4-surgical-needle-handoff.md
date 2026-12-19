# brian257/gemma4-surgical-needle-handoff

## Resumen

`brian257/gemma4-surgical-needle-handoff` es un bundle de adaptadores LoRA publicado por el usuario brian257 para la competicion White Circle Halo (track de post-entrenamiento Gemma, `ft-gemma`). El modelo base es `google/gemma-4-26B-A4B-it`, un modelo de arquitectura Mixture-of-Experts de Google con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. El bundle contiene dos adaptadores secuenciales: un adaptador SFT (supervised fine-tuning) en el paso 1292 y un adaptador de preferencias en el paso 55 que requiere el padre supervisado ya fusionado.

El problema que aborda es la transferencia estereoscopica de una aguja quirurgica entre dos pinzas roboticas (donor grasper y receptor) en simulacion. El modelo recibe vistas estereo simuladas y cinematica observada, y replanifica la trayectoria bajo restricciones de contacto y agarre asistido proporcionadas por el simulador. Es relevante porque demuestra un flujo completo de post-entrenamiento (SFT + preferencias) sobre un modelo MoE grande aplicado a robotica quirurgica simulada, con verificacion reproducible de hashes SHA-256 y evaluacion tanto de tarea como de retencion de capacidades generales.

El repositorio ocupa 0,2 GB (solo adaptadores, no pesos completos) y se distribuye bajo licencia Apache 2.0. No ha sido validado para atencion a pacientes ni para control de hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo base Gemma 4) |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | ~4.000 millones (modelo base, segun denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el bundle contiene adaptadores LoRA en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); requiere fusion con el modelo base |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer Mixture-of-Experts con 26.000 millones de parametros totales y unos 4.000 millones activos por token. Sobre el se aplican dos adaptadores LoRA secuenciales: primero un adaptador SFT (paso 1292) entrenado con supervision, y despues un adaptador de preferencias (paso 55) que debe aplicarse sobre el padre supervisado ya fusionado. El autor advierte explicitamente que aplicar el adaptador de preferencias directamente sobre Gemma original cambia el modelo, por lo que el orden de fusion es obligatorio.

El entrenamiento se realizo en el marco de la competicion Halo 1.3.0, con reconstruccion reproducible mediante el script `surgical_transfer/rebuild.py` y verificacion de hashes SHA-256 contra `surgical_transfer/freeze.json`. En una comprobacion en frio sobre H100 con Hopper 1.3.0, la reconstruccion y verificacion de ambos modelos tardo 6,63 minutos (397,99 segundos). La simulacion se renderiza con SurRoL (Med-AIR@CUHK, revision a903fa6) y PyBullet 3.2.7. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el algoritmo exacto de optimizacion de preferencias.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma 4.
- Replanificacion de trayectorias roboticas a partir de vistas estereo simuladas y cinematica observada.
- Razonamiento multi-paso bajo restricciones de contacto y agarre asistido proporcionadas por el simulador.
- Uso nativo de herramientas (tool use): el diagnostico general reporta 4/4 en tool use nativo.
- Capacidades matematicas y de conocimiento general: 4/4 en math y 4/4 en knowledge en el diagnostico de 16 items.
- Seguimiento de instrucciones: 4/4 en el diagnostico de 16 items.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Transferencia de aguja en simulacion quirurgica: el modelo replanifica desde vistas estereo y cinematica observada para entregar una aguja entre pinzas; en la evaluacion H100 logro 5/12 Keeps predichos y 10/12 handoffs fisicos frente a 0/12 del modelo base.
- Investigacion en robotica quirurgica simulada: sirve como politica de referencia reproducible con hashes verificables para comparar tecnicas de post-entrenamiento (SFT + preferencias) sobre modelos MoE grandes.
- Evaluacion de retencion de capacidades tras fine-tuning: el diagnostico de 16 items (instrucciones, conocimiento, matematicas y tool use) permite comprobar que el post-entrenamiento no degrada capacidades generales; ambos modelos puntuaron 16/16.
- Benchmarking de pipelines de adaptadores LoRA secuenciales: el flujo de reconstruccion (`rebuild.py` + `freeze.json`) sirve para validar reproducibilidad de fusiones de adaptadores en entornos de investigacion.
- Generacion de datos sinteticos de agarre y transferencia: las trayectorias generadas en simulacion pueden alimentar datasets de entrenamiento para politicas de manipulacion.
- Prototipado de asistentes con tool calling en entornos simulados: el modelo conserva 4/4 en tool use nativo, lo que permite integrarlo en pipelines donde el simulador actua como herramienta externa.
- Estudio de alineacion con preferencias en dominios de alto riesgo: el adaptador de preferencias permite analizar como cambia el comportamiento de una politica tras optimizacion de preferencias, aunque sin validez clinica.

## Benchmarks y rendimiento

| Evaluacion | Gemma original | Modelo entrenado (dos etapas) | Notas |
|---|---|---|---|
| Keeps predichos (H100, 12 casos) | 0/12 | 5/12 | Todos los intentos del original fallaron el limite de pitch del donor |
| Handoffs fisicos (H100, 12 casos) | 0/12 | 10/12 | Todos los outputs entrenados se parsearon correctamente |
| Transferencias con aguja (RTX PRO 6000, 8 intentos) | no evaluado | 8 intentos con transferencia; 2 pasaron la rubrica geometrica | Conjunto prospectivo separado |
| Rubrica de cirujano ciego (un evaluador) | no evaluado | 1 agarre aceptado, 7 ajustados, 4 clasificados como transferencia fallida | Sobre los intentos en RTX PRO 6000 |
| Tarea downstream tip-to-dot | 0 completadas | 0 completadas | El prompt terminaba con una sujecion estable |
| Diagnostico general (16 items, H100, greedy) | 16/16 | 16/16 | Instrucciones 4/4, conocimiento 4/4, matematicas 4/4, tool use nativo 4/4; cero items cambiados |
| Retencion completa de benchmarks | no disponible | no disponible | El autor indica que queda sin probar |

## Requisitos de hardware

- El bundle de adaptadores ocupa 0,2 GB; los pesos completos del modelo base (26B parametros, ~4B activos) no estan incluidos y deben descargarse por separado.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 26B.
- GPU utilizadas en la evaluacion: NVIDIA H100 (esquema emparejado) y NVIDIA RTX PRO 6000 (conjunto prospectivo).
- Compatibilidad con GPU de consumo: no disponible; un modelo MoE de 26B totales requiere cuantizacion agresiva para caber en GPU consumer.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo documentado es la reconstruccion con `surgical_transfer/rebuild.py` y el entorno Halo 1.3.0.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de reconstruccion y verificacion en frio (6,63 minutos, 397,99 segundos, en H100 con Hopper 1.3.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brian257/gemma4-surgical-needle-handoff | 26B totales / ~4B activos (base) + 2 LoRA | no disponible | 10/12 handoffs fisicos, 5/12 Keeps (H100) | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | no disponible | 0/12 Keeps, 0/12 handoffs fisicos en la misma tarea | Apache 2.0 (segun el bundle) | Hugging Face |
| Alternativas de robotica quirurgica simulada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base frente al modelo post-entrenado, ya que no se proporcionan datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- No validado para atencion a pacientes ni para control de hardware real; el autor lo indica explicitamente.
- La tarea utiliza restricciones de agarre asistido en simulacion, por lo que los resultados no son directamente transferibles a un robot fisico.
- Ninguna de las dos politicas completo la tarea downstream tip-to-dot en ninguna comparacion.
- En la evaluacion con un cirujano ciego sobre 8 intentos en RTX PRO 6000, solo 1 agarre se acepto tal cual, 7 se ajustaron y 4 se clasificaron como transferencias fallidas.
- El adaptador de preferencias requiere el padre supervisado ya fusionado; aplicarlo directamente sobre Gemma original modifica el modelo.
- La retencion completa de benchmarks del modelo base tras el post-entrenamiento no ha sido probada; solo se verifico un diagnostico de 16 items.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 en el bundle, pero el autor recomienda revisar los terminos del modelo base y la procedencia antes de cualquier redistribucion.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no existe validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/brian257/gemma4-surgical-needle-handoff
- Space con writeup y replay de los 12 casos de test: https://huggingface.co/spaces/brian257/gemma4-surgical-needle-handoff
- Modelo base: google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52)
- SurRoL (Med-AIR@CUHK, revision a903fa6): referenciado en la model card
- AMBF (mallas de instrumentos modificadas): https://github.com/WPI-AIM/ambf/tree/ambf-1.0/ambf_models/meshes/dvrk/psm
- dVRK description (descripcion original del robot PSM): https://github.com/WPI-AIM/dvrk_env/tree/master/dvrk_description/psm
