# AB1817/prguard-detector

## Resumen

PRGuard detector es un modelo de clasificacion binaria de codigo Python publicado por el usuario AB1817 en Hugging Face. Se construye sobre `microsoft/unixcoder-base`, un encoder de tipo RoBERTa entrenado de forma contrastiva para comprender codigo fuente, y anade una unica capa lineal de salida que produce una puntuacion para ordenar funciones Python segun su probabilidad de contener un bug.

El modelo recibe una funcion Python de como maximo 512 tokens y devuelve una puntuacion de ranking, no una probabilidad calibrada. Su proposito declarado es priorizar funciones candidatas para revision o herramientas como PRGuard, no sustituir a un analizador estatico ni a un revisor humano. La model card es explicitamente honesta sobre el alcance: el modelo detecta bien errores inyectados de forma sintetica, pero su rendimiento cae drasticamente con bugs reales extraidos de repositorios.

Es relevante ahora por dos motivos: primero, porque documenta un caso de uso realista y bien acotado de modelos de codigo en tareas de aseguramiento de calidad; segundo, porque su model card ejemplifica buenas practicas de transparencia al publicar metricas en datos nunca vistos y advertir claramente de que el modelo no encuentra bugs reales de forma fiable. El repositorio ocupa 0,5 GB y se distribuye en formato ONNX de precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de tipo RoBERTa (base: microsoft/unixcoder-base) con una capa lineal de salida |
| Parametros totales | No disponible de forma explicita (corresponde a la base UniXcoder, aproximadamente 126 M, valor no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de como maximo 512 tokens (una funcion Python) |
| Tipos de cuantizacion | ONNX en precision completa. Se probo int8 y se descarto porque degradaba las puntuaciones |
| Idiomas soportados | No disponibles (el modelo trabaja sobre codigo Python, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/unixcoder-base`, un encoder transformer de tipo RoBERTa adaptado a codigo fuente mediante aprendizaje contrastivo y tareas complementarias como prediccion de tokens y reconstruccion de codigo. Sobre esa base, el autor anade una unica capa lineal de salida que convierte la representacion del codigo en una puntuacion escalar utilizada para ordenar funciones.

Los datos de entrenamiento se detallan en un fichero `DATASET_CARD.md` del repositorio que no se incluye en la informacion proporcionada. La model card indica que las etiquetas son parcialmente incorrectas y que el entrenamiento se realizo con funciones mas cortas de lo habitual en codigo real. Se evaluo con la media de tres semillas sobre datos de test nunca vistos; los pesos publicados corresponden a la ejecucion con semilla 13. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo discriminativo de clasificacion.

## Capacidades

- Clasificacion y ranking de funciones Python de hasta 512 tokens segun su probabilidad de contener un bug.
- Puntuacion escalar util para ordenar candidatos, no calibrada como probabilidad.
- Deteccion relativamente fiable de bugs inyectados de forma sintetica (pair accuracy de 0,896).
- Integracion como etapa de priorizacion dentro de pipelines de revision de codigo o herramientas como PRGuard.
- Entrada y salida unicamente textual/codigo; sin soporte de tool calling, agentes, vision ni audio.
- Sin capacidades multilingues declaradas; el modelo se limita a Python.

## Casos de uso

- Priorizacion de ficheros en revision de pull requests: el modelo puntua cada funcion cambiada y permite al revisor empezar por las de mayor puntuacion, reduciendo el tiempo dedicado a funciones de bajo riesgo.
- Filtro previo en pipelines de CI: se puede usar como paso opcional que marque funciones sospechosas para revision manual o para ejecutar analisis mas costosos (fuzzing, pruebas diferenciales) solo sobre ellas.
- Generacion de datasets de revision: al ordenar funciones de un repositorio por puntuacion, permite muestrear candidatos interesantes para revision humana o para construir conjuntos de datos de calidad.
- Herramientas docentes de revision de codigo: sirve para ilustrar a estudiantes que funciones Python suelen concentrar defectos, siempre acompanado de las advertencias de la model card sobre su fiabilidad limitada.
- Comparativa de versiones en tareas de mantenimiento: combinado con reglas simples, puede priorizar funciones que han cambiado recientemente y tienen puntuacion alta.
- Evaluacion de modelos de deteccion de bugs: su metodologia de metricas (pair accuracy sobre datos nunca vistos, media de tres semillas) sirve como referencia reproducible para comparar otros clasificadores de codigo.

## Benchmarks y rendimiento

La model card publica metricas de pair accuracy (frecuencia con la que una funcion con bug puntua por encima de su version corregida; valor aleatorio 0,50) promediadas sobre tres semillas y datos de test nunca vistos:

| Conjunto de evaluacion | Pair accuracy (media 3 semillas) |
|---|---|
| Bugs inyectados | 0,896 |
| Bugs reales extraidos de repositorios | 0,475 |
| BugsInPy | 0,432 |

Los pesos publicados corresponden a la ejecucion con semilla 13. No se proporcionan resultados de benchmarks generales de codigo como HumanEval, MMLU o GSM8K, ni comparativas numericas con otros modelos.

## Requisitos de hardware

- Al estar basado en un encoder de tamano base (UniXcoder) y distribuirse en ONNX de precision completa, cabe con holgura en GPU de consumo: una RTX 3060 de 12 GB o una RTX 4090 de 24 GB son mas que suficientes para inferencia por lotes.
- VRAM estimada en precision completa: del orden de 1-2 GB incluyendo pesos y activaciones para lotes moderados de secuencias de 512 tokens (estimacion orientativa; no se publican cifras oficiales).
- Tamano del repositorio: 0,5 GB en disco.
- Despliegue recomendado con ONNX Runtime, que permite ejecucion en CPU y en GPU. Es compatible con infraestructura basica de inferencia y con integracion en servicios Python.
- No se publican cifras de latencia ni throughput. Dado el tamano del modelo, la latencia por funcion deberia ser de milisegundos en GPU y decenas de milisegundos en CPU (estimacion orientativa).
- No apto para cuantizacion int8 segun el propio autor, que la descarto por degradar las puntuaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRGuard detector | Base UniXcoder (tamano exacto no disponible) | 512 tokens | Clasificacion/ranking de bugs en Python | Apache-2.0 | ONNX, Hugging Face |
| microsoft/unixcoder-base | ~126 M (valor no confirmado en la informacion) | 512 tokens | Embeddings y comprension de codigo (base de este modelo) | Apache-2.0 | Hugging Face |
| CodeBERT | ~125 M | 512 tokens | Comprension de codigo multilingue | MIT | Hugging Face |
| CodeT5+ small | ~220 M | 512 tokens | Codigo generativo y comprension | Apache-2.0 | Hugging Face |

No se dispone de comparativas publicadas entre PRGuard detector y otros detectores de bugs de codigo en datos compartidos, por lo que no es posible ordenar los modelos por rendimiento.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo "no encuentra bugs reales": su pair accuracy en bugs reales extraidos de repositorios es de 0,475 y en BugsInPy de 0,432, por debajo o en torno al nivel del azar (0,50).
- Solo funciona con Python; no hay soporte para otros lenguajes.
- Se entreno con funciones mas cortas que las tipicas en codigo real, por lo que el rendimiento puede degradarse con funciones largas o con el limite de 512 tokens.
- Las etiquetas de entrenamiento son parcialmente incorrectas segun la model card, lo que introduce ruido en las puntuaciones.
- El modelo no ve el diff ni el contexto del repositorio, solo la funcion aislada; no puede detectar errores por dependencias o cambios entre versiones.
- Es practicamente ciego a codigo ausente, como una comprobacion de `None` que falta; solo valora el codigo presente.
- La salida es una puntuacion para ordenar, no una probabilidad calibrada; no debe umbralizarse como probabilidad sin calibracion previa.
- Se descarto la cuantizacion int8 porque arruinaba las puntuaciones; no existe una version cuantizada recomendada.
- La licencia Apache-2.0 permite uso comercial con atribucion y sin restricciones adicionales relevantes, siempre que se respete el aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/AB1817/prguard-detector
- Modelo base: https://huggingface.co/microsoft/unixcoder-base
- Fichero DATASET_CARD.md mencionado en la model card (no verificado en la informacion proporcionada): disponible en el repositorio del modelo.
