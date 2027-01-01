# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800-20261225

## Resumen

El modelo `mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800-20261225` es un checkpoint experimental de clasificacion de dialectos arabes publicado por ExclusiveMovies dentro de la familia "sovereign-arabic-llm". Se trata de un ajuste fino del checkpoint base `mrex-sovereign-small-dialect-wce-s1` (paso 1412) que descongela la columna vertebral (backbone) y mantiene la cabeza original, entrenado durante 800 pasos adicionales sobre el dataset ArSarcasm-v2 con la misma particion y semilla que los otros brazos del experimento.

Este "arm B" se plantea como una ablacion tecnica: compara el efecto de descongelar el backbone frente a otras variantes. Los resultados muestran que mejora el macro-F1 (0,2375 en cinco clases y 0,2968 en cuatro clases), pero no supera a la linea base por mayoria en precision global (0,4403 frente a 0,7743 prediciendo siempre msa). Es relevante mas como evidencia de investigacion sobre el compromiso entre metricas macro y precision global en clasificacion dialectal arabe, que como modelo listo para produccion.

El modelo es un artefacto pequeno (0,1 GB en el repositorio), con etiquetas que indican `pytorch`, `arabic` y `dialect-classification`. La model card no documenta la arquitectura subyacente, el numero de parametros ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (tarea de clasificacion dialectal; no se enumeran idiomas de generacion) |
| Licencia | proprietary-exclusive-movies-ltd (licencia "other", ver LICENSE) |
| Formato de pesos | pesos PyTorch (library_name: pytorch); safetensors no disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna. Se sabe que el modelo parte del checkpoint distribuido `mrex-sovereign-small-dialect-wce-s1` en su paso 1412 y que este brazo (arm B) descongela el backbone conservando la cabeza original. El ajuste se realizo durante 800 pasos sobre ArSarcasm-v2, con la misma particion de datos, la misma semilla y la misma perdida balanceada por clase (`class-balanced loss`) que los demas brazos del estudio.

La model card compara cuatro ejecuciones. En este brazo se observa que descongelar el backbone mejora las metricas macro (mejor resultado de las cuatro ejecuciones: 0,2375 en cinco clases y 0,2968 en cuatro clases), pero empeora la deteccion de `gulf`: 81 de 322 casos detectados frente a 109 de la linea base. Como referencia, arm A (sin descongelar) alcanza 0,3560 de precision global y 0,2118 de macro-F1 en cinco clases; arm B alcanza 0,4403 y 0,2375 respectivamente. La linea base de mayoria (predecir siempre `msa`) obtiene 0,7743 de precision global, 0,174563 de macro-F1 y 0,218204 de macro-F1 en cuatro clases.

## Capacidades

- Clasificacion de dialectos arabes en cinco clases: `msa`, `egypt`, `gulf`, `levant` y `magreb`.
- Evaluacion tambien en configuracion de cuatro clases.
- Entrenamiento con perdida balanceada por clase para mitigar el desequilibrio del dataset.
- No se documentan capacidades de generacion de texto, razonamiento, codigo ni matematicas.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades multimodales, de audio ni modo "thinking".
- Recordar por clase en la particion de test: `msa` 0,4757, `egypt` 0,6405, `gulf` 0,2516, `levant` 0,2553.

## Casos de uso

- Investigacion academica sobre adaptacion de dominio: usar este checkpoint como control para medir el efecto de descongelar el backbone frente a otras estrategias de ajuste en clasificacion dialectal. Es adecuado porque documenta exactamente esa comparacion con la misma semilla y particion.
- Analisis de sarcasmo por dialecto en redes sociales: la model card menciona que el entrenamiento se realizo sobre ArSarcasm-v2, un dataset de sarcasmo en arabe, por lo que el clasificador puede utilizarse para segmentar el corpus por variedad dialectal antes de un analisis posterior. La advertencia es la baja precision global frente a la mayoria.
- Construccion de lineas base en proyectos de clasificacion dialectal: sirve para fijar un punto de partida experimental reproducible (precision 0,4403, macro-F1 0,2375) antes de entrenar modelos mas grandes.
- Filtrado y etiquetado debil de corpus: dado que la clase `egypt` presenta la mejor recall (0,6405), el modelo es usable como etiquetador debil para identificar arabe egipcio, con revision humana obligatoria por la baja precision (0,2121).
- Estudio de sesgos y desequilibrio de clases: la documentacion expone por clase las cifras de recall y precision, lo que lo convierte en un ejemplo util para analizar por que `levant` es "no medible" (47 filas de test) y por que `magreb` solo tiene 2 filas.
- Evaluacion de coste computacional de descongelar el backbone: con un repositorio de 0,1 GB, permite reproducir el experimento en hardware modesto y comparar el coste frente al enfoque congelado (arm A).

## Benchmarks y rendimiento

Resultados de test publicados en la model card (clasificacion dialectal sobre ArSarcasm-v2):

| Metrica | arm B | arm A | Linea base mayoria (msa) |
|---|---|---|---|
| Precision global | 0,4403 | 0,3560 | 0,7743 |
| Macro-F1 (5 clases) | 0,2375 | 0,2118 | 0,174563 |
| Macro-F1 (4 clases) | 0,2968 | 0,2648 | 0,218204 |
| Casos `gulf` detectados | 81/322 | — | 109/322 (linea base) |

Recall / precision por clase en test (arm A / arm B):

| Clase | arm A (recall / precision) | arm B (recall / precision) |
|---|---|---|
| msa | 0,3590 / 0,9368 | 0,4757 / 0,8500 |
| egypt | 0,6405 / 0,2121 | 0,6405 / 0,2121 |
| gulf | 0,2640 / 0,2591 | 0,2516 / 0,2605 |
| levant | 0,2979 / 0,0203 | 0,2553 / 0,0264 |
| magreb | 0 / 0 | 0 / 0 (2 filas de test, no medible) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere un modelo de tamano reducido, pero no se especifica el numero de parametros ni la huella de memoria.
- GPU recomendadas: no disponibles. Por el tamano del repositorio, es probable que quepa en cualquier GPU consumer (incluso en CPU), aunque no esta confirmado.
- Opciones de despliegue: la libreria es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (test ArSarcasm-v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arm B (este modelo) | 0,1 GB de repo | no disponible | Precision 0,4403; macro-F1 0,2375 | Propietaria (Exclusive Movies Ltd.) | Hugging Face |
| arm A | no disponible | no disponible | Precision 0,3560; macro-F1 0,2118 | Propietaria | mencionado en la model card |
| `mrex-sovereign-small-dialect-wce-s1` (base) | no disponible | no disponible | 109/322 en `gulf` | Propietaria | checkpoint de origen |
| Linea base mayoria (msa) | — | — | Precision 0,7743; macro-F1 0,174563 | — | trivial |

No se dispone de comparativas con modelos externos de clasificacion dialectal arabe en la informacion proporcionada.

## Limitaciones y advertencias

- No supera a la linea base trivial de predecir `msa` en precision global (0,4403 frente a 0,7743). No es un modelo adecuado para tareas donde la precision global sea el criterio principal.
- La precision en `levant` es de 0,0264: el modelo predice esa clase entre 10 y 12 veces por cada fila real. La model card la declara "no medible" con 47 filas de test.
- `magreb` solo tiene 2 filas de test, por lo que no se puede evaluar.
- La deteccion de `gulf` empeora respecto a la linea base (81 de 322 frente a 109 de 322).
- Riesgo de sobreajuste a la particion y semilla concretas del experimento; no se han documentado validaciones cruzadas.
- Licencia propietaria de Exclusive Movies Ltd.: es necesario revisar `LICENSE` antes de cualquier uso comercial; no se ofrecen garantias de uso abierto.
- No hay informacion sobre sesgos, idiomas soportados mas alla del arabe ni riesgos de alucinacion (es un clasificador, no un generador).
- Checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta; no se ha publicado material de soporte ni demos.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s1-arm-b-unfrozen-backbone-800-20261225
- Checkpoint base citado: `mrex-sovereign-small-dialect-wce-s1` (mismo autor, ExclusiveMovies)
- Dataset citado: ArSarcasm-v2
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
