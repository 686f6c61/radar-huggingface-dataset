# abraha-1259/q-learning-taxi-v3

## Resumen

`abraha-1259/q-learning-taxi-v3` es un agente de Q-learning tabular entrenado desde cero en Python con NumPy y Gymnasium para el entorno Taxi-v3 de Gymnasium. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una implementacion de aprendizaje por refuerzo clasico que mantiene una tabla Q y la actualiza mediante la regla de Q-learning, desarrollada como parte de la Unidad 2 del curso de Deep Reinforcement Learning de Hugging Face.

El repositorio contiene la tabla Q entrenada junto con los ficheros de configuracion y metricas de evaluacion. El autor declara una recompensa media de 7,56 con desviacion tipica de 2,71 en 100 episodios de evaluacion, lo que supera el umbral de 4,5 exigido por el curso. Es relevante como referencia pedagogica de un pipeline completo de RL tabular (entrenamiento, evaluacion con semillas fijas y publicacion en el Hub), no como componente para produccion.

El modelo ocupa 0,0 GB en el repositorio, no tiene licencia declarada ni idiomas asociados, y su unico artefacto funcional es un fichero pickle con la Q-table y su configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de un solo paso, sin contexto textual) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) con Q-table y configuracion |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular puro: una tabla Q indexada por estado y accion, actualizada con la regla de Bellman off-policy. El entorno Taxi-v3 tiene 500 estados discretos y 6 acciones, por lo que la tabla Q tiene 3000 entradas. No hay funcion de aproximacion, ni red neuronal, ni proceso de entrenamiento con gradientes; toda la "arquitectura" es la tabla y la politica epsilon-greedy.

El entrenamiento se ejecuto durante 100.000 episodios con tasa de aprendizaje 0,1, factor de descuento 0,99, epsilon inicial 1,0, epsilon minimo 0,01 y decaimiento de epsilon de 0,99995, con semilla 42. La evaluacion se realizo sobre 100 episodios con las semillas fijas de evaluacion de Taxi-v3, obteniendo recompensa media 7,560, desviacion tipica 2,707 y media menos desviacion de 4,853, por encima del objetivo de 4,5. No se reporta composicion de dataset ni tecnicas de RLHF/DPO, que no aplican a este tipo de agente.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gymnasium: recoger y dejar pasajeros en las cuatro paradas con la politica aprendida.
- Politica greedy derivada de la Q-table para seleccionar acciones en cualquier estado del entorno.
- Evaluacion reproducible con semillas fijas del entorno.
- No soporta generacion de texto, razonamiento simbolico, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico de Taxi-v3.
- No tiene capacidades multilingues ni modo de razonamiento explicito (thinking).
- No incluye vision, audio ni ninguna modalidad distinta de la observacion discreta del entorno.

## Casos de uso

- Docencia de Q-learning tabular: sirve como ejemplo completo de implementacion desde cero con NumPy y Gymnasium, incluyendo entrenamiento, evaluacion con semillas fijas y publicacion de artefactos en el Hub.
- Verificacion de pipelines de RL: el fichero `q-learning.pkl` y los JSON de metricas permiten reproducir la evaluacion y comprobar que un pipeline de entrenamiento converge al umbral de 4,5 en Taxi-v3.
- Punto de partida para comparativas de algoritmos: al ser una implementacion minima y determinista (semilla 42), es util como linea base frente a SARSA, Double Q-learning o metodos con funcion de aproximacion en el mismo entorno.
- Pruebas de integracion de entornos Gymnasium: el agente permite validar wrappers, semillas de evaluacion y utilidades de registro de metricas sin depender de modelos grandes.
- Referencia para el curso Deep RL de Hugging Face: el repositorio cumple el formato esperado (model-index, `results.json`, `training.json`, `evaluation.json`) y puede usarse como plantilla para otras unidades.
- Experimentos de depuracion de hiperparametros: con 100.000 episodios y una tabla de 3000 entradas, el coste de reentrenar es bajo y permite estudiar el efecto de epsilon, alpha y gamma en la recompensa media.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Entorno | Taxi-v3 |
| Episodios de evaluacion | 100 |
| Recompensa media | 7,560 |
| Desviacion tipica | 2,707 |
| Media menos desviacion | 4,853 |
| Objetivo requerido | 4,5 |
| Resultado | PASS |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El campo `verified` del model-index es `false`.

## Requisitos de hardware

- VRAM estimada: 0 GB; el agente es una tabla Q en memoria principal de 3000 entradas, no requiere GPU.
- GPU recomendadas: ninguna; la inferencia y el reentrenamiento se ejecutan en CPU.
- Cabe en cualquier equipo, incluido un portatil de gama baja o una Raspberry Pi, dado el tamano de la tabla y la simplicidad del entorno.
- Opciones de despliegue: carga directa del pickle con Python y NumPy, integracion con Gymnasium para ejecutar la politica, o conversion a un formato propio si se quiere evitar pickle por motivos de seguridad.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica, la seleccion de accion es una consulta a una tabla y el cuello de botella es el propio entorno Taxi-v3.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|---|
| abraha-1259/q-learning-taxi-v3 | Q-learning tabular | Taxi-v3 | Tabla Q 500x6 | no aplica | 7,56 +/- 2,71 | no disponible |
| Implementacion SARSA tabular (referencia del curso) | SARSA tabular | Taxi-v3 | Tabla Q 500x6 | no aplica | no disponible | no disponible |
| Implementacion Double Q-learning tabular | Double Q-learning | Taxi-v3 | Dos tablas Q 500x6 | no aplica | no disponible | no disponible |

No se dispone de datos publicados de los modelos comparables en la informacion proporcionada; las alternativas se citan por categoria y no por resultados verificados.

## Limitaciones y advertencias

- El agente solo es valido para Taxi-v3; no generaliza a otros entornos ni a observaciones continuas.
- La recompensa media de 7,56 con desviacion 2,71 indica una politica funcional pero con varianza apreciable entre episodios; el margen sobre el umbral de 4,5 es limitado (4,853 de media menos desviacion).
- El resultado no esta verificado (`verified: false` en el model-index) y procede unicamente del autor.
- El artefacto principal es un pickle (`q-learning.pkl`); cargar pickles de origen no confiable implica riesgo de ejecucion de codigo arbitrario.
- No hay licencia declarada, por lo que no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- No hay idiomas ni sesgos documentados, pero tampoco evaluacion fuera del entorno de entrenamiento.
- No apto para produccion: es un ejercicio docente sin pruebas de robustez, sin versionado de la tabla Q y sin documentacion de fallos.
- No se reportan semillas de entrenamiento multiples ni intervalos de confianza mas alla de la desviacion tipica de la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/abraha-1259/q-learning-taxi-v3
- Curso Deep Reinforcement Learning de Hugging Face (Unidad 2, contexto del proyecto): no disponible en la informacion proporcionada
- Repositorio de Gymnasium / Taxi-v3: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
