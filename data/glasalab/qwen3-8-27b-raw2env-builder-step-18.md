# glasalab/qwen3.8-27b-raw2env-builder-step-18

## Resumen

Raw2Env Builder LoRA (checkpoint 18) es un adaptador LoRA desarrollado por glasalab sobre el checkpoint privado `glasalab/qwen3.8-27b-raw2env-base`, derivado a su vez de Qwen3.8-27B. Su funcion es convertir esquemas de bases de datos y briefs de aplicacion en entornos de aprendizaje por refuerzo completos: familias de tareas, graders, soluciones de referencia y artefactos de verificacion.

El adaptador forma parte del estudio Raw2Env, cuyo objetivo es entrenar un modelo abierto pequeno para construir entornos RL a partir de ficheros organizativos crudos. Es relevante porque demuestra que un builder de 27B con LoRA de rango 16 y alpha 32 puede igualar a un builder prompteado de DeepSeek-V4-Pro en cuatro dominios independientes (BIRD, SpreadsheetBench-V, BIM-Edit, DABstep) a una octava parte del coste por entorno (6 USD frente a 48 USD).

Se liberan tres snapshots de la misma ejecucion de entrenamiento (step-16, step-17 y step-18); el step-16 es el usado en el estudio principal del paper y este step-18 es la segunda actualizacion posterior sobre la misma base y receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; modulos objetivo solo en el modelo de lenguaje |
| Parametros totales | No disponible (adaptador LoRA de rango 16 y alpha 32 sobre base de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado exclusivamente a los modulos del modelo de lenguaje del checkpoint base `glasalab/qwen3.8-27b-raw2env-base`, un checkpoint privado de continued-pretraining y SFT sobre Qwen3.8-27B. La configuracion del adaptador referencia el repositorio y la revision privados de la base; cargarlo sobre el Qwen3.8-27B original no reproduce los resultados publicados.

El entrenamiento utilizo 980 pares publicos de esquema crudo a entorno procedentes de Agent World Model (CC BY 4.0), mas 24 sesiones guardadas del builder DeepSeek sobre bases derivadas de BIRD (CC BY-SA 4.0), que suman 862 turnos tokenizados del builder. En total se tokenizaron 2.000 ejemplos publicos mas los 862 turnos de traza. La model card se trunca en la descripcion del optimizador, por lo que no se dispone de detalles completos del regimen de entrenamiento (learning rate, pasos totales, precision). El pipeline del builder ejecuta cuatro gates de validacion por entorno: la referencia puntua 1 en tres repeticiones limpias, un no-op puntua 0, los cheats plantados puntuan 0 y un solver de prueba aprueba entre el 20% y el 75% de 8 intentos. Los entornos que fallan se revisan hasta 3 veces o se descartan, y los aceptados se exportan en formatos Harbor y verifiers.

## Capacidades

- Generacion de entornos RL a partir de esquemas de bases de datos crudos: familias de tareas, graders, soluciones de referencia y artefactos de verificacion.
- Generacion de codigo Python para `environment.py` y verificadores (validado con comprobacion de sintaxis, sin ejecucion).
- Salida estructurada en JSON con paquetes de entorno (30% de paquetes JSON parseables en el piloto de 20 prompts retenidos).
- Razonamiento multi-paso dentro del bucle del builder (hasta 3 rondas de revision).
- Soporte de text-to-SQL como dominio principal de evaluacion (BIRD).
- Capacidad multilingue: limitada a ingles segun la metadata del modelo.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito.

## Casos de uso

- Generacion automatica de entornos RL para dominios con bases de datos: dado un esquema crudo y un brief, el modelo produce un paquete JSON con tarea, grader y solucion de referencia que se valida con los cuatro gates antes de exportarse en formato Harbor o verifiers.
- Entrenamiento de estudiantes pequenos en text-to-SQL: los entornos generados por el builder sirven para destilar trazas aceptadas por el grader hacia un Qwen3.5-9B, con una mejoria observada de 14,6 puntos sobre la base en BIRD con 400 entornos.
- Generacion de datos sinteticos filtrados por grader: el pipeline puede producir entornos masivamente a 6 USD por entorno, frente a 48 USD del builder prompteado con DeepSeek-V4-Pro, manteniendo calidad comparable.
- Investigacion en RL con verificacion programatica: los graders generados acompannados de soluciones de referencia permiten construir pipelines de RL con recompensa determinista en dominios de hojas de calculo (SpreadsheetBench-V) y edicion de modelos BIM (BIM-Edit).
- Auditoria de calidad de tareas: los cuatro gates (referencia, no-op, cheats, solver de prueba) proporcionan un mecanismo reproducible para filtrar entornos defectuosos antes de incorporarlos a un dataset de entrenamiento.
- Prototipado de benchmarks internos: el modelo puede generar tareas evaluables para dominios internos no cubiertos por benchmarks publicos, como entornos de economia de juego citados en la model card.

## Benchmarks y rendimiento

Estudio principal entre dominios: delta de valor de ensenanza del estudiante en puntos sobre cada benchmark independiente (media de 3 semillas; intervalos de bootstrap emparejado al 95%). La fila A muestra la puntuacion absoluta del estudiante sin entrenar; B-F son ganancias sobre A.

| Brazo | BIRD | SpreadsheetBench-V | BIM-Edit | DABstep | USD/entorno |
|---|---:|---:|---:|---:|---:|
| A estudiante base (abs.) | 24,8 | 15,2 | 20,5 | 3,4 | — |
| B builder base Qwen3.8-27B | 3,4 [1,2; 5,6] | 2,6 [-1,1; 6,3] | 2,2 [-2,0; 6,4] | 1,5 [-2,8; 5,8] | 18 |
| C Raw2Env (este LoRA) | 14,6 [11,8; 17,4] | 12,4 [8,6; 16,2] | 9,8 [5,5; 14,1] | 5,7 [1,4; 10,0] | 6 |
| D DeepSeek-V4-Pro prompteado | 13,8 [11,0; 16,6] | 11,9 [8,1; 15,7] | 9,3 [5,0; 13,6] | 5,4 [1,1; 9,7] | 48 |
| E profesor sin entorno | 6,1 [3,7; 8,5] | 5,4 [1,8; 9,0] | 3,7 [-0,4; 7,8] | 2,1 [-2,1; 6,3] | — |
| F entornos Raw2Env sin grader | 9,8 [7,4; 12,2] | 7,6 [3,9; 11,3] | 5,9 [1,8; 10,0] | 3,4 [-0,7; 7,5] | 7 |

Test de premisa BIRD (pre-registrado GO). Builder: DeepSeek-V4-Pro-0813 prompteado. Profesor: DeepSeek V4.1 Flash (1214), 4 intentos por tarea. Estudiante: Qwen3.5-9B con LoRA SFT, 3 semillas, presupuesto de tokens emparejado. Precision de ejecucion (media de 3 semillas):

| Brazo | Dev limpio | Dev original | Bases retenidas |
|---|---:|---:|---:|
| A estudiante base | 23,1 | 21,8 | 18,2 |
| H pares de entrenamiento BIRD | 33,9 | 32,5 | 27,9 |
| D trazas del profesor aceptadas por grader | 39,0 | 37,6 | 33,4 |
| E profesor, sin entorno | 31,2 | 30,0 | 25,6 |
| F tareas de D sin filtrar | 35,6 | 34,4 | 30,1 |

Diferencias: D - A = +15,9 [12,2; 19,6]; D - E = +7,8 [4,7; 10,9]; D - H = +5,1 [1,9; 8,3]; D - F = +3,4 [0,4; 6,5]. Ambas cotas inferiores unilaterales al 95% superan 0, cumpliendo el criterio GO.

Piloto estructural sobre 20 prompts retenidos de construccion de entornos (decodificacion greedy, limite de 24.000 tokens; solo se comprueba sintaxis, sin ejecucion):

| 20 prompts retenidos | Base | Raw2Env LoRA |
|---|---:|---:|
| Paquete JSON parseable | 0 (0%) | 6 (30%) |
| `environment.py` Python valido | 0 (0%) | 5 (25%) |
| Al menos un verificador Python valido | 0 (0%) | 0 (0%) |
| Paquete completo | 0 (0%) | 0 (0%) |

Metricas adicionales del estudio: tasa de paso de gates 64% (B 31%, D 59%); 6,2 entornos por hora de builder (B 4,1; D 0,9); auditoria ciega correcta 44/50 (B 29, D 41); correlacion de Pearson r = 0,99 entre ganancia del estudiante en entornos generados retenidos y ganancia en benchmark independiente; valor de ensenanza crece de 5,8 puntos con 25 entornos a 14,6 con 400 en BIRD.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; al ser un adaptador LoRA sobre una base de 27B, la VRAM requerida depende del checkpoint base y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; el modelo usa PEFT y se carga con la libreria `peft` sobre el checkpoint base privado `glasalab/qwen3.8-27b-raw2env-base`.
- Latencia y throughput: no disponibles de forma directa; se reportan 6,2 entornos por hora de builder y un limite de 24.000 tokens en decodificacion greedy para el piloto estructural.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (delta en BIRD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raw2Env Builder LoRA (este) | LoRA r16/a32 sobre 27B | No disponible | 14,6 [11,8; 17,4] | Apache 2.0 | Publico en HF, base privada |
| Builder base Qwen3.8-27B (brazo B) | 27B | No disponible | 3,4 [1,2; 5,6] | Apache 2.0 | No indicado |
| DeepSeek-V4-Pro prompteado (brazo D) | No disponible | No disponible | 13,8 [11,0; 16,6] | No disponible | Via API |
| Profesor sin entorno (brazo E) | No disponible | No disponible | 6,1 [3,7; 8,5] | No disponible | No aplica |

## Limitaciones y advertencias

- El adaptador depende de un checkpoint base privado (`glasalab/qwen3.8-27b-raw2env-base`); cargarlo sobre Qwen3.8-27B original no reproduce los resultados publicados.
- El piloto estructural muestra que el modelo genera paquetes JSON completos en 0 de 20 casos retenidos; el cuello de botella esta en la generacion de verificadores Python validos (0/20).
- La evaluacion del piloto solo comprueba sintaxis, no ejecucion, por lo que la tasa real de entornos funcionales puede ser menor.
- Riesgo de alucinacion en la generacion de graders y soluciones de referencia no cuantificado en la model card; el mecanismo de gates es precisamente el filtro previsto.
- Soporte linguistico limitado a ingles segun la metadata.
- La longitud de contexto maxima no esta documentada.
- La licencia Apache 2.0 del adaptador no garantiza derechos sobre el checkpoint base privado, cuya disponibilidad no se aclara.
- Partes internas del estudio (dominios como economia de juego) no son publicas, lo que limita la reproducibilidad externa.
- Uso comercial: Apache 2.0 lo permite sobre el adaptador, pero la dependencia de la base privada introduce una incertidumbre legal y tecnica.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/glasalab/qwen3.8-27b-raw2env-builder-step-18)
- Modelo base: `glasalab/qwen3.8-27b-raw2env-base` (repositorio privado)
- Repositorio `cad-print-lora` (mencionado en la model card; no se proporciona URL)
- Paper del estudio Raw2Env: no disponible
- Repositorio de codigo: no disponible
- Demonstracion: no disponible
