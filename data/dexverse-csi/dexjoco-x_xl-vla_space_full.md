# Dexverse-CSI/DexJoCo-X_XL-VLA_space_full

## Resumen

DexJoCo-X_XL-VLA_space_full es un modelo de vision-lenguaje-accion (VLA) para manipulacion diestra con una unica mano (mano derecha), publicado por Dexverse-CSI en Hugging Face el 23 de diciembre de 2026. Su funcion es cubrir el caso de politicas de un solo brazo dentro del benchmark DexJoCo-X, operando sobre un espacio latente de mano de 32 dimensiones denominado XL-VLA hand latent, que actua como representacion intermedia de la accion e independiza el espacio de accion de la morfologia concreta del robot (cross-embodiment).

El modelo se ha entrenado sobre 21 celdas del benchmark, sin celdas reservadas para evaluacion (held-out cells: none), y reporta un error de codificacion-decodificacion en las celdas de entrenamiento de 0,47 grados de media y 0,93 grados en el peor caso. La ficha se publica con el repositorio vacio (0,0 GB), sin pesos, sin licencia declarada y sin idiomas declarados, por lo que la informacion tecnica disponible es muy limitada y procede unicamente de los metadatos y de la model card.

Su relevancia es acotada: aunque los tags robotics, dexterous-manipulation y cross-embodiment apuntan a un caso de interes creciente en manipulación dextra, el propio repositorio contradice parte de la documentacion (la model card interna se titula space_single_right_full y describe tareas de un solo brazo con mano derecha), lo que lo convierte en un caso de estudio de etiquetado inconsistente antes que en un candidato de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con espacio latente de accion de mano de 32 dimensiones; no disponible el detalle del backbone |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,0 GB, sin artefactos) |

Datos adicionales de la model card:

| Item | Valor |
|---|---|
| Mano | derecha (right hand) |
| Benchmark | DexJoCo-X, tareas de un solo brazo |
| Espacio de accion | XL-VLA hand latent, 32 dimensiones |
| Celdas de entrenamiento | 21 |
| Celdas held-out | ninguna |
| Error encode-decode (entrenamiento) | media 0,47 grados; peor caso 0,93 grados |

## Arquitectura y entrenamiento

La informacion disponible no detalla el backbone del modelo. Se describe como un modelo VLA, es decir, un encoder multimodal (vision mas lenguaje) que produce acciones de control, y se especifica unicamente la interfaz de salida: un espacio latente de mano de 32 dimensiones (XL-VLA hand latent) sobre el que se mide una reconstruccion con error angular en grados. No se indican el numero de capas, el tipo de transformer, si hay modulo de razonamiento, ni el mecanismo de fusion entre observacion visual e instruccion en lenguaje.

En cuanto a los datos, el entrenamiento cubre 21 celdas del benchmark DexJoCo-X para tareas de un solo brazo con mano derecha, sin ninguna celda apartada para evaluacion, lo que impide estimar generalizacion fuera de la distribucion de entrenamiento. No se reportan numero de tokens, numero de trayectorias, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). El unico metrique de fidelidad publicado es el error de encode-decode del espacio latente, con media de 0,47 grados y maximo de 0,93 grados sobre las celdas de entrenamiento; tambien se menciona un fichero settings.json con los ajustes de entrenamiento, que no aparece en el repositorio publicable.

## Capacidades

- Generacion de politicas de accion para manipulación dextra de una sola mano (mano derecha).
- Control por espacio latente de 32 dimensiones: la accion se representa como un vector latente reutilizable entre morfologias (cross-embodiment) en lugar de articulaciones especificas.
- Condicionamiento sobre observacion visual e instruccion (pipeline robotics).
- Uso sobre el benchmark DexJoCo-X en tareas de un solo brazo.
- No disponible: tool calling, function calling, uso como agente de proposito general, capacidades multilingues, modo de razonamiento explícito, vision de proposito general, audio.
- No disponible: soporte de interaccion multi-turno o planificacion multi-paso declarada.

## Casos de uso

- Reconstruccion de la accion en el espacio latente de mano: el modelo permite codificar poses de mano derecha en un vector de 32 dimensiones y decodificarlas con un error descrito de 0,47 grados de media; es util como componente de retargeting entre manos de distinta cinematica, siempre que el error angular sea aceptable para la tarea.
- Estandarizacion de datasets de manipulacion dextra: si se dispusiera de los pesos (no publicados), el espacio latente de 32-D permitiria comprimir trays de 21 celdas del benchmark DexJoCo-X a una representacion uniforme para entrenar politicas con arquitecturas independientes de la morfologia.
- Investigacion comparativa de cross-embodiment: el modelo sirve como referencia para estudiar si un espacio de accion latente compartido reduce el coste de transferencia entre manos; con solo 21 celdas y cero held-out, solo es valido como linea base de entrenamiento.
- Analisis de error de cuantizacion angular en politicas VLA: el par de valores 0,47 grados (media) y 0,93 grados (peor caso) permite fijar un limite practico de precision para tareas de precision media en dedos, como agarres cilindricos, antes de pasar a evaluaciones en simulacion.
- Pruebas de integracion en simuladores de manipulación: al tratarse de una politica de un solo brazo, puede acoplarse a un brazo de banco con mano dextra de 5 a 7 grados de libertad en simulacion, verificando la compatibilidad del espacio latente con el actuador real.
- Documentacion de referencia para el benchmark DexJoCo-X: el modelo ilustra la nomenclatura de variantes (single_right frente a full) y la estructura de evaluacion por celdas, lo que resulta util para equipos que preparen sus propias configuraciones experimentales.

## Benchmarks y rendimiento

| Metrica | Valor | Ambito |
|---|---|---|
| Error encode-decode (media) | 0,47 grados | celdas de entrenamiento |
| Error encode-decode (peor caso) | 0,93 grados | celdas de entrenamiento |
| Celdas de entrenamiento | 21 | DexJoCo-X, un solo brazo |
| Celdas held-out | 0 | no se reservo ninguna |
| Tasa de exito en tarea | no disponible | no publicado |
| MMLU, HumanEval, GSM8K | no disponible | no aplicable o no publicado |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque no se publican parametros, pesos ni cuantizaciones.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no determinable con los datos publicados; el repositorio ocupa 0,0 GB, por lo que no hay artefactos descargables que ejecutar.
- Opciones de despliegue: no disponibles; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexverse-CSI/DexJoCo-X_XL-VLA_space_full | no disponible | no disponible | error encode-decode 0,47/0,93 grados (entrenamiento) | no disponible | repo vacio, 0,0 GB |
| Modelos VLA de manipulacion dextra (familia de politicas VLA para manos multi-dedo) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Politicas de imitacion para un solo brazo en benchmarks de manipulacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos alternativos en la informacion proporcionada para construir una comparativa cuantitativa; las filas anteriores reflejan unicamente la ausencia de datos y no deben interpretarse como modelos concretos.

## Limitaciones y advertencias

- Repositorio vacio: el tamano del repo es 0,0 GB y no hay pesos ni fichero settings.json, aunque la model card lo menciona; no es ejecutable tal como se publica.
- Inconsistencia de nomenclatura: el identificador dice X_XL-VLA_space_full mientras que la model card interna dice XL-VLA_space_single_right_full y describe una mano derecha de un solo brazo; el alcance real del modelo es ambiguo.
- Sin celdas held-out: no existe evaluacion fuera de las 21 celdas de entrenamiento, por lo que no se puede afirmar generalizacion a tareas o morfologias nuevas.
- Metrica limitada: el unico resultado publicado es un error de reconstruccion angular del espacio latente, que no mide exito de tarea, robustez ni seguridad de la politica.
- Licencia no disponible: no se puede usar en produccion ni redistribuir hasta que el autor declare terminos; la ausencia de licencia implica, por defecto, ausencia de concesion de derechos.
- Idiomas no disponibles: no se especifica el conjunto de instrucciones en lenguaje que acepta ni si son multilenguaje.
- Sin detalle de backbone, datos, sesgos ni mitigaciones: no es posible evaluar riesgos de alucinacion, sesgos de datos o comportamiento fuera de distribucion.
- Etiquetado de tags: los tags region:us y pipeline robotics no aportan garantia de soporte; el modelo no debe tratarse como listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_full
- Fichero de configuracion mencionado en la model card (settings.json): no disponible en el repositorio
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
