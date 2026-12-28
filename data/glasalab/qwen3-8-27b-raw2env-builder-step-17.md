# glasalab/qwen3.8-27b-raw2env-builder-step-17

## Resumen

`glasalab/qwen3.8-27b-raw2env-builder-step-17` es un adaptador LoRA (PEFT) publicado por Glasa Lab que convierte esquemas de bases de datos sin procesar y briefings de aplicaciones en entornos de aprendizaje por refuerzo: familias de tareas, graders, soluciones de referencia y artefactos de verificacion. Se corresponde con el componente "builder" del estudio Raw2Env, en su actualizacion posterior al checkpoint `step-16` (el usado en el estudio principal del paper). El adaptador se aplica sobre `glasalab/qwen3.8-27b-raw2env-base`, un checkpoint privado de preentrenamiento continuado y SFT derivado de Qwen3.8-27B; no reproduce los resultados si se carga sobre el Qwen3.8-27B publico.

El modelo resuelve un cuello de botella concreto de la ingenieria de datos sinteticos: la generacion de entornos RL verificables y economicos. En el estudio, el builder Raw2Env (este LoRA) supera al builder base en todos los dominios evaluados, iguala a DeepSeek-V4-Pro con prompting y lo hace a una octava parte del coste por entorno (6 USD frente a 48 USD), con una tasa de paso de gates del 64% frente al 31% del base. Es relevante ahora porque la escasez de datos de entrenamiento verificables empuja a construir gradedores y tareas automaticamente, y este trabajo demuestra que un adaptador pequeno sobre un modelo abierto puede hacerlo de forma reproducible. El tamano del adaptador es de 0,5 GB en el repositorio, con rango 16 y alpha 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de la familia Qwen3.8; modulos objetivo solo en el modelo de lenguaje |
| Parametros totales | No disponible (no se publica el conteo del adaptador ni del modelo base indicado como "27B" en el identificador) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la evaluacion estructural uso limite de generacion de 24.000 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | glasalab/qwen3.8-27b-raw2env-base (privado), derivado de Qwen/Qwen3.8-27B |
| Rango / alpha | 16 / 32 |
| Biblioteca | peft |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de rango 16 y alpha 32 aplicado unicamente a los modulos del modelo de lenguaje del checkpoint base `glasalab/qwen3.8-27b-raw2env-base`, que a su vez es un SFT/preentrenamiento continuado sobre Qwen3.8-27B. Este checkpoint base es privado, y la configuracion del adaptador referencia su repositorio y revision, por lo que cargar el LoRA sobre el Qwen3.8-27B publico no reproduce los resultados reportados.

El entrenamiento se realizo sobre datos de construccion de entornos: 980 pares publicos de esquema crudo a entorno procedentes de Agent World Model (CC BY 4.0) mas 24 sesiones guardadas del builder de DeepSeek sobre bases BIRD derivadas (CC BY-SA 4.0), que suman 862 turnos de builder tokenizados. En total se tokenizaron 2.000 ejemplos publicos mas los 862 turnos de traza. La informacion disponible sobre la configuracion del optimizador se corta en el texto de la model card, por lo que no puede confirmarse el numero de pasos, el esquema de aprendizaje o la composicion exacta de las mezclas. El procedimiento incluye revision de entornos fallidos (hasta 3 intentos) y descarte, con exportacion final en formatos Harbor y verifiers.

## Capacidades

- Generacion de paquetes JSON de entorno RL a partir de esquemas de base de datos y briefings de aplicacion, con `environment.py`, grader, solucion de referencia y artefactos verificadores.
- Redaccion de graders y soluciones de referencia evaluables de forma automatica.
- Verificacion propia mediante gates: puntuacion 1.0 del reference en 3 repeticiones limpias, 0 del no-op, 0 de cheats plantados y tasa de exito de un solver de prueba entre el 20% y el 75% en 8 intentos.
- Revision iterativa de entornos que fallan (hasta 3 ciclos) y descarte de los invalidos.
- Exportacion de entornos en formatos Harbor y verifiers.
- Generacion de tareas de text-to-SQL y tareas de analisis de datos evaluadas por ejecucion (segundo el estudio, con dominio BIRD).
- Capacidad de sintaxis correcta verificada en pilotos estructurales (validacion de Python y JSON; no ejecucion).
- No consta capacitacion declarada en tool calling general, agentes de proposito general, vision ni audio.

## Casos de uso

- Generacion automatizada de entornos de entrenamiento RL para dominio SQL: se alimenta al builder un esquema y un briefing, el modelo produce la familia de tareas, grader y referencias, y se filtran con los gates; en el estudio este pipeline mejora a un estudiante Qwen3.5-9B en accuracion de ejecucion en BIRD (incremento absoluto de 14,6 puntos frente a base).
- Aumento de datos para Fine-tuning especifico por dominio: el adaptador genera tareas con respuestas computables a partir de las fuentes, permitiendo fabricar datasets de dominio (BI, hojas de calculo, BIM, analisis ad hoc) sin etiquetado manual.
- Filtrado de datos por gradedores economicos: en el estudio, la tasa de paso de gates es del 64% frente al 31% del builder base, lo que reduce horas de revision manual de entornos.
- Construccion de benchmarks privados o internos: el modelo puede generar conjuntos de tareas y graders propios para evaluar modelos internos sin depender de benchmarks publicos, con exportacion directa a Harbor.
- Sintesis de verificadores Python: los pilotos muestran 30% de paquetes JSON parseables y 25% de `environment.py` con sintaxis valida en prompts retenidos, lo que es util para arrancar pruebas de calidad sobre entornos generados antes de ejecutarlos.
- Automatizacion de pipelines text-to-SQL con feedback de grader: pasar las respuestas del solver por el grader generado y recomputar recompensas sin interaccion humana, para entrenar estudiantes o hacer RL online.
- Escenarios de investigacion sobre entornos de economia de juegos y otros dominios internos: el paper menciona evaluaciones internas adicionales, aunque no se publican datos.

## Benchmarks y rendimiento

El modelo es un adaptador builder; los benchmarks reflejan el valor de ensenanza de los entornos generados por el builder, medido como mejora de un estudiante (Qwen3.5-9B, LoRA SFT, 3 semillas, presupuesto de tokens emparejado).

Test de premisa BIRD (builder DeepSeek-V4-Pro-0813, teacher DeepSeek V4.1 Flash, 4 intentos por tarea):

| Brazo | Cleaned dev | Original dev | Held-out DBs |
|---|---:|---:|---:|
| A estudiante base | 23.1 | 21.8 | 18.2 |
| H pares de entrenamiento BIRD | 33.9 | 32.5 | 27.9 |
| D trazas del teacher aceptadas por grader | 39.0 | 37.6 | 33.4 |
| E teacher sin entorno | 31.2 | 30.0 | 25.6 |
| F tareas de D sin filtrar | 35.6 | 34.4 | 30.1 |

Estudio principal entre dominios (ganancia Delta sobre el estudiante base, 3 semillas, intervalos bootstrap del 95%):

| Brazo | BIRD | SpreadsheetBench-V | BIM-Edit | DABstep | $/env |
|---|---:|---:|---:|---:|---:|
| A estudiante base (puntuacion absoluta) | 24.8 | 15.2 | 20.5 | 3.4 | — |
| B builder Qwen3.8-27B base | 3.4 [1.2, 5.6] | 2.6 [−1.1, 6.3] | 2.2 [−2.0, 6.4] | 1.5 [−2.8, 5.8] | 18 |
| C Raw2Env (este LoRA) | 14.6 [11.8, 17.4] | 12.4 [8.6, 16.2] | 9.8 [5.5, 14.1] | 5.7 [1.4, 10.0] | 6 |
| D builder DeepSeek-V4-Pro con prompting | 13.8 [11.0, 16.6] | 11.9 [8.1, 15.7] | 9.3 [5.0, 13.6] | 5.4 [1.1, 9.7] | 48 |
| E teacher sin entorno | 6.1 [3.7, 8.5] | 5.4 [1.8, 9.0] | 3.7 [−0.4, 7.8] | 2.1 [−2.1, 6.3] | — |
| F entornos Raw2Env con grader desactivado | 9.8 [7.4, 12.2] | 7.6 [3.9, 11.3] | 5.9 [1.8, 10.0] | 3.4 [−0.7, 7.5] | 7 |

Metricas auxiliares del builder C: tasa de paso de gates 64% (B 31%, D 59%); 6.2 entornos por hora de builder (B 4.1, D 0.9); auditoria ciega de sonido 44/50 (B 29, D 41). Correlacion entre ganancia en entornos generados y ganancia en benchmark independiente: Pearson r = 0.99. El valor de ensenanza crece de 5,8 puntos con 25 entornos de entrenamiento a 14,6 con 400 en BIRD.

Piloto estructural en 20 prompts retenidos (greedy, limite de 24.000 tokens; solo validacion de JSON y sintaxis Python, sin ejecucion):

| 20 prompts retenidos | Base | Raw2Env LoRA |
|---|---:|---:|
| Paquete JSON parseable | 0 (0%) | 6 (30%) |
| `environment.py` con sintaxis Python valida | 0 (0%) | 5 (25%) |
| Al menos un verificador Python valido | 0 (0%) | 0 (0%) |
| Paquete completo | 0 (0%) | 0 (0%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el artefacto es un adaptador PEFT/LoRA; el despliegue tendria que combinar el LoRA con el modelo base, que es privado. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el checkpoint base `glasalab/qwen3.8-27b-raw2env-base` es privado y las referencias de configuracion apuntan a su revision; sin acceso a ese base no es posible reproducir la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Dominio | Rendimiento (según datos proporcionados) | Coste por entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Raw2Env Builder LoRA (este modelo) | LoRA sobre Qwen3.8-27B | text-to-SQL, entornos RL | BIRD +14.6 [11.8, 17.4]; SB-V +12.4; BIM +9.8; DAB +5.7 | 6 USD | Apache 2.0 (adaptador); base privado | Adaptador publico en HF; base restringido |
| Builder Qwen3.8-27B base | Transformer | text-to-SQL, entornos RL | BIRD +3.4; SB-V +2.6; BIM +2.2; DAB +1.5 | 18 USD | No indicada en el extracto | Base privado |
| Builder DeepSeek-V4-Pro con prompting | Modelo cerrado con prompting | text-to-SQL, entornos RL | BIRD +13.8; SB-V +11.9; BIM +9.3; DAB +5.4 | 48 USD | Modelo cerrado | API, no pesos |
| Trazas de teacher (DeepSeek V4.1 Flash) sin entorno | Control (no builder) | text-to-SQL | BIRD +6.1; SB-V +5.4; BIM +3.7; DAB +2.1 | No aplica | Modelo cerrado | No aplica |

No se han publicado resultados de benchmarks para 'no disponible' en la informacion proporcionada; la comparativa se basa exclusivamente en los brazos del estudio Raw2Env.

## Limitaciones y advertencias

- Dependencia de un base privado: el adaptador solo funciona como reportado sobre `glasalab/qwen3.8-27b-raw2env-base`; cargarlo sobre `Qwen/Qwen3.8-27B` publico no reproduce los resultados.
- Idioma: el modelo esta etiquetado solo para ingles; no se documenta soporte multilingue.
- Solo genera artefactos validos en el 30% de paquetes JSON y 25% de `environment.py` validos en pilotos retenidos; ningun paquete completo en 0 de 20. Se necesita validacion y filtrado adicionales en produccion.
- Alucinacion: los graders y soluciones de referencia generados pueden no ser semanticamente correctos aunque pasen el filter local; el estudio reporta auditoria ciega de 44/50 entornos sonidos, lo que implica un 12% de entornos potencialmente defectuosos.
- Riesgo de evaluacion sesgada: los datos de entrenamiento incluyen sesiones del builder de DeepSeek sobre bases BIRD; el dominio de entornos externo puede no generalizar tan bien como BIRD.
- Licencia: adaptador Apache 2.0; el estudio tambien referencia datos de terceros con CC BY 4.0 (Agent World Model) y CC BY-SA 4.0 (sesiones de DeepSeek), cuyas obligaciones de atribucion y copyleft aplican a los datos derivados, no al adaptador.
- Coste por entorno y velocidad reportados (6 USD, 6.2 entornos/h) son datos agregados del estudio, no garantias por entorno individual.
- No se documentan capacidades de vision, audio, tool calling general ni agentes, por lo que no debe asumirse compatibilidad con pipelines genericos.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/glasalab/qwen3.8-27b-raw2env-builder-step-17
- Modelo base (privado, requiere acceso): https://huggingface.co/glasalab/qwen3.8-27b-raw2env-base
- Modelo de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper Raw2Env y otros enlaces (paper, blog, repo): no disponible en la informacion proporcionada.
