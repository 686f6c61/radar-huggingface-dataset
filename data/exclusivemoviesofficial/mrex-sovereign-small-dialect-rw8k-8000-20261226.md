# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-rw8k-8000-20261226

## Resumen

mrex-sovereign-small-dialect-rw8k-8000-20261226 es un modelo de identificacion de dialectos arabigos publicado por ExclusiveMoviesOfficial dentro de la iniciativa "sovereign-arabic-llm". Corresponde al segundo experimento de una pareja de entrenamientos: una funcion de perdida de entropia cruzada balanceada por clase sobre las clases msa, egypt, gulf y levant, ejecutada durante 8.000 pasos a partir del modelo base `wce-s1` (publicado como `mrex-sovereign-small-dialect-wce-s1-trained-800-20261225`). El control, con entropia cruzada simple durante los mismos 8.000 pasos, se publico como `mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226`.

El checkpoint resultante ocupa 26.583.467 bytes (76 tensores, 0.1 GB en el repo) y se distribuye en formato PyTorch (`.pt`). El resultado principal del autor es negativo: el re-weighting no logra rescatar la clase gulf y sacrifica su recall en favor de msa, de modo que el macro-F1 sobre cuatro clases (0,296474) sigue estando 0,0562 por debajo del suelo de un clasificador de n-gramas de caracteres (0,3527) que se ejecuta en 23 segundos. Su relevancia actual es, por tanto, mas metodologica que de rendimiento: documenta de forma transparente un ablacion fallido con trazas completas de entrenamiento.

Las especificaciones disponibles son escasas: no se documenta la arquitectura interna, el numero de parametros ni la longitud de contexto; la secuencia de entrenamiento se limito a 64 tokens. La licencia es propietaria (`proprietary-exclusive-movies-ltd`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos en PyTorch/`.pt`, 76 tensores) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenado con secuencias de hasta 64 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea sobre variantes dialectales del arabe: msa, egypt, gulf, levant; magreb presente en los datos) |
| Licencia | propietaria (`proprietary-exclusive-movies-ltd`, campo `license: other`) |
| Formato de pesos | PyTorch (`.pt`); checkpoint `rw8k-20261226.pt`, 26.583.467 bytes |

## Arquitectura y entrenamiento

El modelo es un clasificador de dialectos arabigos, no un modelo generativo: la salida se evalua en terminos de F1, precision y recall por clase sobre una tarea de identificacion. La model card no describe el bloque de arquitectura, por lo que la familia (transformer, encoder pequeno u otra) no esta disponible. El entrenamiento parte del checkpoint `wce-s1` y aplica entropia cruzada balanceada por clase sobre msa, egypt, gulf y levant, manteniendo magreb con peso 1,0 pero excluido de la metrica.

El recipe concreto es AdamW con learning rate 3e-4 y scheduler OneCycle durante 8.000 pasos, batch de 32, secuencia de hasta 64 tokens y semilla 13. El estado del optimizador se reinicializo en el paso 4.775 tras una escritura truncada de checkpoint que dano el fichero de estado; los pesos hasta ese paso se recuperaron del archivo danado y se retrocedio el scheduler a su posicion, de modo que este endpoint proviene de dos optimizadores distintos y no de uno solo. La prueba de carga reporta `missing 0 / unexpected 0`, con sha256 `9845280b5bbbe65ac86e4c5c844a9f14c80f5f5418b4bcb6fd433fd669d9f5c5`.

## Capacidades

- Clasificacion de dialecto arabe en cinco etiquetas: msa, egypt, gulf, levant y magreb.
- Salida con distribucion de probabilidad por clase, util para analisis de confianza (precision y recall por clase estan documentados).
- Validacion reproducible sobre el split de test de `testing_data.csv` (3.000 filas).
- No se documenta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni modo de pensamiento.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- Capacidades multilingues: no disponibles; el alcance declarado se limita al arabe y sus variantes dialectales.

## Casos de uso

- Enrutamiento de contenido arabe en un pipeline de atencion al cliente: clasificar el mensaje entrante para asignarlo a un equipo o plantilla adecuada. Es adecuado para la clase msa (F1 0,755) pero no para egypt (F1 0,290), gulf (F1 0,119) ni levant (F1 0,022).
- Analisis de corpus para investigacion sociolinguistica: etiquetar grandes volumenes de texto arabe y medir la distribucion dialectal. Util como linea base comparativa, no como oraculo.
- Baseline reproducible en experimentos de clasificacion: el repo publica el control y este run con el mismo seed, script de evaluacion y delta frente al paso 0, lo que permite replicar ablaciones de funciones de perdida.
- Deteccion de desequilibrio de clases en datasets: las cifras de support (msa 2.323, egypt 306, gulf 322, levant 47, magreb 2) documentan un problema de cola larga que se puede usar como caso de estudio.
- Filtrado previo en un sistema de preprocesado de texto: descartar o marcar registros no msa antes de enviarlos a otro modelo; el recall de msa (0,7038) hace viable ese filtrado conservador.
- Evaluacion de modelos de clasificacion frente a baselines baratos: comparar contra el suelo de n-gramas de caracteres (macro-F1 0,3527 en 23 segundos) para decidir si un modelo neuronal justifica su coste.
- Pruebas de regresion en pipelines de datos: verificar que cambios en el preprocesado no degradan la etiqueta dominante (msa) por debajo de los umbrales conocidos.

## Benchmarks y rendimiento

Resultados del autor sobre el split de test de 3.000 filas de `testing_data.csv`, con delta frente al baseline del paso 0:

| Clase | F1 | Precision | Recall | Support | Delta F1 vs paso 0 |
|---|---|---|---|---|---|
| msa | 0,755022 | 0,8142 | 0,7038 | 2.323 | +0,145030 |
| egypt | 0,290262 | 0,2034 | 0,5065 | 306 | -0,028437 |
| gulf | 0,119107 | 0,2963 | 0,0745 | 322 | -0,072263 |
| levant | 0,021505 | 0,0144 | 0,0426 | 47 | -0,014442 (no medible: menos de 100 positivos) |
| magreb | no medible con n=2 | - | - | 2 | - |

Metricas agregadas:

| Metrica | Este modelo | Control (CE simple, 8.000 pasos) | Delta |
|---|---|---|---|
| Accuracy | 0,605333 | 0,5900 | +0,015333 |
| Macro-F1 (4 clases) | 0,296474 | 0,290628 | +0,005846 |
| Suelo n-gramas de caracteres | 0,3527 | - | -0,056226 frente al suelo |

La conclusion declarada por el autor es que el macro-F1 mejora solo porque sube msa, mientras las tres clases ponderadas restantes empeoran: el recall de gulf cae de 0,1584 en el paso 0 a 0,0745.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint pesa 26,6 MB en PyTorch, por lo que la huella en memoria es trivial; no se publican mediciones.
- GPU recomendadas: no disponible. El tamano del artefacto permite ejecutarlo en CPU, pero no hay datos de latencia que lo confirmen.
- Uso en GPU de consumo: no disponible (no se documenta requisito alguno).
- Opciones de despliegue: no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; la unica libreria declarada es PyTorch con carga directa del `.pt`.
- Latencia y throughput: no disponibles. La unica referencia temporal del texto es que el suelo de n-gramas de caracteres tarda 23 segundos en el mismo conjunto.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Macro-F1 (4 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-rw8k-8000 (este) | Identificacion de dialecto arabe | no disponible | no disponible (entrenamiento a 64 tokens) | 0,296474 | Propietaria | Hugging Face, 0 descargas |
| mrex-sovereign-small-dialect-wce-s1-8000steps-control | Identificacion de dialecto arabe | no disponible | no disponible | 0,290628 | Propietaria | Publicado por el mismo autor |
| mrex-sovereign-small-dialect-wce-s1-trained-800 | Identificacion de dialecto arabe (base) | no disponible | no disponible | no disponible | Propietaria | Publicado por el mismo autor |
| Clasificador de n-gramas de caracteres (baseline) | Identificacion de dialecto arabe | no disponible | no disponible | 0,3527 | no disponible | Referencia interna del autor |

No se dispone de datos sobre modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor concluye que el objetivo no funciono: el re-weighting no rescata gulf y reduce su recall de 0,1584 a 0,0745 a cambio de mejorar msa.
- El macro-F1 (0,296474) queda 0,056226 por debajo de un suelo de n-gramas de caracteres que corre en 23 segundos; en terminos de coste/beneficio no justifica su uso en produccion.
- Clases practicamente inservibles: levant con 47 positivos (F1 0,0215) y magreb con 2 positivos (no medible). Cualquier prediccion sobre estas etiquetas debe considerarse no fiable.
- Riesgo alto de falsos positivos en egypt y gulf: precision de 0,2034 y 0,2963 respectivamente.
- Sesgo de clase evidente hacia msa (support de 2.323 frente a 306, 322 y 47), heredado del dataset y amplificado por el entrenamiento.
- El entrenamiento se hizo con secuencias de hasta 64 tokens; no hay datos de comportamiento con entradas mas largas.
- Incidente de entrenamiento documentado: reinicializacion del optimizador en el paso 4.775 y recuperacion de pesos desde un checkpoint danado; el endpoint proviene de dos optimizadores.
- Licencia propietaria `proprietary-exclusive-movies-ltd` con campo `license: other`: no hay terminos publicados en la informacion disponible, por lo que no se puede asumir uso comercial. Consultar el fichero `LICENSE` antes de cualquier despliegue.
- No se documentan arquitectura, numero de parametros, cuantizaciones ni idiomas soportados, lo que impide evaluar su encaje en un stack existente.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validacion independiente por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-rw8k-8000-20261226
- Modelo de control (`mrex-sovereign-small-dialect-wce-s1-8000steps-control-20261226`): no se proporciona URL; referenciado en la model card
- Modelo base (`mrex-sovereign-small-dialect-wce-s1-trained-800-20261225`): no se proporciona URL; referenciado en la model card
- Fichero de licencia: `LICENSE` dentro del repositorio de Hugging Face
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
