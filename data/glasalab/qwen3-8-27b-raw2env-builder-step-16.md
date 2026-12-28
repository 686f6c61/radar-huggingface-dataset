# glasalab/qwen3.8-27b-raw2env-builder-step-16

## Resumen

Raw2Env Builder LoRA (checkpoint 16) es un adaptador LoRA de rango 16 y alpha 32 publicado por glasalab sobre el checkpoint privado `glasalab/qwen3.8-27b-raw2env-base`, derivado a su vez de `Qwen/Qwen3.8-27B`. Su funcion concreta es transformar esquemas de bases de datos en bruto y briefs de aplicacion en entornos de aprendizaje por refuerzo completos: familias de tareas, graders ejecutables, soluciones de referencia y artefactos de verificacion en formatos Harbor y verifiers.

Es relevante porque los entornos generados se evaluan por lo que ensenan: en el estudio principal, un estudiante Qwen3.5-9B entrenado con trazas aceptadas por el grader del entorno mejora +14,6 puntos en BIRD, +12,4 en SpreadsheetBench-V, +9,8 en BIM-Edit y +5,7 en DABstep sobre el estudiante base, a un coste de 6 USD por entorno frente a 48 USD del builder con DeepSeek-V4-Pro prompteado. El adaptador se distribuye bajo licencia Apache 2.0, ocupa 0,5 GB en el repositorio y esta etiquetado para generacion de texto en ingles.

El checkpoint 16 es el evaluado en el articulo principal; se liberan tambien los snapshots step-17 y step-18 de la misma ejecucion. El repositorio registra 0 descargas y 0 likes en el momento de la consulta (creado el 27 de diciembre de 2026) y la model card no esta completa: el bloque de entrenamiento se corta en "16 optimizer steps," sin datos posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un checkpoint transformer Qwen3.8-27B; rank 16, alpha 32, modulos objetivo solo en el modelo de lenguaje |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen3.8-27B |
| Parametros activos | No procede (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el piloto estructural uso un limite de 24.000 tokens por respuesta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en PEFT); tamano del repositorio 0,5 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 con alpha 32 aplicado unicamente a los modulos del modelo de lenguaje del checkpoint base privado `glasalab/qwen3.8-27b-raw2env-base`, un continuado de preentrenamiento y SFT sobre `Qwen/Qwen3.8-27B`. La configuracion del adaptador referencia el repositorio y la revision privados del base: cargarlo sobre el Qwen3.8-27B estandar no reproduce los resultados publicados.

Los datos de entrenamiento citados son 980 pares publicos de esquema bruto a entorno procedentes de Agent World Model (CC BY 4.0), mas 24 sesiones guardadas del builder DeepSeek sobre bases derivadas de BIRD (CC BY-SA 4.0), que suman 862 turnos de builder tokenizados. En total se tokenizaron 2.000 ejemplos publicos mas los 862 turnos de traza. La model card menciona "16 optimizer steps" antes de truncarse, por lo que no se dispone de hiperparametros completos, regimen de RL ni detalles de la receta de SFT/RLHF posterior.

El pipeline de construccion de entornos ejecuta cuatro puertas de calidad: la solucion de referencia puntua 1 en tres reruns limpios, una ejecucion no-op puntua 0, los cheats plantados puntuan 0 y un solucionador de prueba acierta entre el 20 % y el 75 % de 8 intentos. Los entornos que fallan se revisan hasta tres veces o se descartan. El filtrado del grader aporta por si mismo: la ablacion sin grader (brazo F) pierde entre 3,4 y 4,8 puntos respecto al brazo completo segun dominio.

## Capacidades

- Generacion de paquetes de entorno en JSON: perfila los datos, propone una familia de tareas cuyas respuestas se calculan desde los datos, escribe grader, solucion de referencia y verificador.
- Generacion de codigo Python: `environment.py` y scripts de verificacion, con comprobacion de sintaxis en el piloto estructural.
- Razonamiento multi-paso y agentico orientado a text-to-SQL y entornos de RL.
- Ejecucion autocritica: aplica las cuatro puertas de validacion y revisa o descarta entornos fallidos hasta tres veces.
- Exportacion en formatos Harbor y verifiers.
- Capacidad multilingue: solo ingles segun la etiqueta `language: en`.
- Soporte de tool calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de entornos de RL para dominios con datos propios: el builder convierte un esquema SQL bruto en familias de tareas con grader y solucion de referencia, lo que permite entrenar estudiantes de 9B en dominios sin benchmark publico; en BIRD el incremento medido es de +14,6 puntos.
- Apoyo a text-to-SQL en produccion: los entornos generados sobre bases reales producen trazas de profesor filtradas por grader que, usadas como SFT LoRA, elevan la exactitud de ejecucion de 24,8 a 39,4 en BIRD cleaned dev.
- Evaluacion reproducible de modelos de codigo: los artefactos en formato Harbor y verifiers permiten puntuar soluciones alternativas con un grader determinista y cuatro puertas de calidad.
- Refuerzo de tareas de hojas de calculo: el estudio reporta +12,4 puntos en SpreadsheetBench-V y +9,8 en BIM-Edit, util para crear entornos de edicion de modelos y hojas de calculo.
- Generacion de datos sinteticos con control de coste: a 6 USD por entorno frente a 48 USD del builder con DeepSeek-V4-Pro prompteado, es adecuado para campañas de sintesis a gran volumen (400 entornos escalan la ganancia en BIRD de 5,8 a 14,6 puntos).
- Auditoria y descarte de entornos defectuosos: el filtrado del grader y las puertas reducen cheats y no-ops; en el estudio el 64 % de los entornos construidos supera las puertas frente al 31 % del base sin adaptador.
- Entrenamiento de modelos pequenos en dominios internos: la correlacion de Pearson r = 0,99 entre la ganancia en entornos generados retenidos y la ganancia en benchmark independiente permite usar el entorno generado como proxy de calidad antes de invertir en entrenamiento completo.

## Benchmarks y rendimiento

Estudio principal cruzado, ganancia del estudiante Delta en puntos sobre el estudiante base (media de 3 semillas, intervalos bootstrap pareados al 95 %):

| Brazo | BIRD | SpreadsheetBench-V | BIM-Edit | DABstep | $/entorno |
|---|---:|---:|---:|---:|---:|
| A estudiante base (puntuacion absoluta) | 24,8 | 15,2 | 20,5 | 3,4 | — |
| B builder base Qwen3.8-27B | 3,4 [1,2; 5,6] | 2,6 [−1,1; 6,3] | 2,2 [−2,0; 6,4] | 1,5 [−2,8; 5,8] | 18 |
| C Raw2Env (este LoRA) | 14,6 [11,8; 17,4] | 12,4 [8,6; 16,2] | 9,8 [5,5; 14,1] | 5,7 [1,4; 10,0] | 6 |
| D DeepSeek-V4-Pro prompteado | 13,8 [11,0; 16,6] | 11,9 [8,1; 15,7] | 9,3 [5,0; 13,6] | 5,4 [1,1; 9,7] | 48 |
| E profesor sin entorno | 6,1 [3,7; 8,5] | 5,4 [1,8; 9,0] | 3,7 [−0,4; 7,8] | 2,1 [−2,1; 6,3] | — |
| F entornos Raw2Env sin grader | 9,8 [7,4; 12,2] | 7,6 [3,9; 11,3] | 5,9 [1,8; 10,0] | 3,4 [−0,7; 7,5] | 7 |

Test de premisa BIRD (preregistrado GO), exactitud de ejecucion media de 3 semillas sobre estudiante Qwen3.5-9B con LoRA SFT:

| Brazo | Dev limpio | Dev original | Bases retenidas |
|---|---:|---:|---:|
| A estudiante base | 23,1 | 21,8 | 18,2 |
| H pares BIRD de entrenamiento | 33,9 | 32,5 | 27,9 |
| D trazas del profesor aceptadas por grader | 39,0 | 37,6 | 33,4 |
| E profesor sin entorno | 31,2 | 30,0 | 25,6 |
| F tareas de D sin filtrar | 35,6 | 34,4 | 30,1 |

Diferencias del brazo D: D − A = +15,9 [12,2; 19,6]; D − E = +7,8 [4,7; 10,9]; D − H = +5,1 [1,9; 8,3]; D − F = +3,4 [0,4; 6,5].

Piloto estructural sobre 20 prompts retenidos de construccion de entorno (greedy, limite de 24.000 tokens, sin ejecucion de artefactos):

| Metrica (20 prompts) | Base | Raw2Env LoRA |
|---|---:|---:|
| Paquete JSON parseable | 0 (0 %) | 6 (30 %) |
| `environment.py` Python valido | 0 (0 %) | 5 (25 %) |
| Al menos un verificador Python valido | 0 (0 %) | 0 (0 %) |
| Paquete completo | 0 (0 %) | 0 (0 %) |

Otras metricas reportadas: tasa de paso de puertas 64 % (B 31 %, D 59 %), 6,2 entornos por hora de builder (B 4,1, D 0,9), auditoria ciega correcta 44/50 (B 29, D 41). En la liberacion publica CAD con control por veredicto de grader, la cuota aceptada de tareas generadas sube de 8,0 % (base) a 21,7 % (G) frente a 13,4 % (E), con G − E = +0,029 IoU en Ortho2CAD y +0,014 en BenchCAD.

## Requisitos de hardware

- No se proporcionan estimaciones de VRAM para el adaptador ni para el modelo base.
- El repositorio del adaptador ocupa 0,5 GB; la inferencia requiere cargarlo junto con el checkpoint base privado `glasalab/qwen3.8-27b-raw2env-base` (tamano no disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- No se confirma si cabe en GPU consumer; el base declarado es de 27B parametros y el adaptador se distribuye en safetensors PEFT.
- Opciones de despliegue: PEFT segun la model card; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponibles. El piloto estructural reporta respuestas con limite de 24.000 tokens en modo greedy.

## Comparativa con modelos similares

En el estudio se compara el builder aquí descrito con dos alternativas de la misma tarea (construccion de entornos), aunque no son modelos publicados de tamano comparable con adaptador LoRA propio:

| Criterio | Raw2Env LoRA (C) | Qwen3.8-27B base (B) | DeepSeek-V4-Pro prompteado (D) |
|---|---:|---:|---:|
| Ganancia BIRD | 14,6 | 3,4 | 13,8 |
| Ganancia SpreadsheetBench-V | 12,4 | 2,6 | 11,9 |
| Ganancia BIM-Edit | 9,8 | 2,2 | 9,3 |
| Ganancia DABstep | 5,7 | 1,5 | 5,4 |
| Coste por entorno (USD) | 6 | 18 | 48 |
| Tasa de paso de puertas | 64 % | 31 % | 59 % |
| Auditoria ciega (correctas) | 44/50 | 29 | 41 |
| Licencia | Apache 2.0 | No disponible en esta ficha | No disponible |

No hay modelos comparables publicados con sus propios numeros en la informacion disponible.

## Limitaciones y advertencias

- El adaptador depende del checkpoint base privado `glasalab/qwen3.8-27b-raw2env-base`; cargarlo sobre el Qwen3.8-27B publico no reproduce ningun resultado de la tabla.
- Idiomas: solo ingles; no hay evaluacion multilingue.
- Piloto estructural debil: 0 % de paquetes completos y 0 % de verificadores Python validos sobre 20 prompts retenidos; el scorer no ejecuta los artefactos, solo comprueba sintaxis.
- Contexto: no se documenta la ventana de contexto; el limite de 24.000 tokens es del piloto estructural, no una especificacion.
- Riesgo de alucinacion en tareas de generacion de codigo y esquemas: el propio diseno del pipeline exige cuatro puertas de validacion y revision hasta tres veces porque los entornos generados pueden ser invalidos o manipulables.
- La model card esta truncada en la seccion de entrenamiento ("16 optimizer steps,"), por lo que faltan hiperparametros y detalles de la receta RL/SFT.
- La licencia del adaptador es Apache 2.0, pero los datos de entrenamiento incluyen material CC BY 4.0 y CC BY-SA 4.0, cuyas condiciones de atribucion deben respetarse.
- Los resultados de dominios internos (incluidos entornos de economia de juego) no se liberan; solo estan publicos los datos CAD.
- No hay datos de cuantizacion ni de compatibilidad con runners de inferencia concretos.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; no hay validacion de terceros publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-raw2env-builder-step-16
- Checkpoint base (privado): glasalab/qwen3.8-27b-raw2env-base
- Modelo subyacente: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la liberacion CAD: `cad-print-lora` (referenciado en la model card, sin URL)
- Paper, blog, demos y repos adicionales: no disponibles en la informacion proporcionada.
