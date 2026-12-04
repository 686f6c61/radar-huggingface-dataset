# Carbon787/coilstellaration-flow-lm-two-start

## Resumen

Carbon787/coilstellaration-flow-lm-two-start es un modelo ONNX especializado en el diseno de bobinas para reactores de fusión de tipo stellarator. No es un modelo de lenguaje: el nombre "lm" proviene del modelo base del que deriva (coilstellaration-net-lm), pero su funcion es mapear una frontera de plasma simetrica y cuatro restricciones objetivo a cinco bobinas base y sus corrientes relativas, en la pista de forma fija con tres periodos de campo.

El modelo combina un flujo condicional (conditional flow matching) que propone dos arranques independientes a partir de dos extracciones gaussianas fijas almacenadas en el grafo, con un refinamiento mediante Levenberg-Marquardt de hasta 241 y 181 iteraciones respectivamente. Una comprobacion fisica densa basada en la frontera mide holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal normalizado, y selecciona el punto final con menor peor ratio de restriccion.

Es relevante porque sustituye el inicializador neuronal y el reinicio circular del modelo base por propuestas de flujo condicional, con inferencia determinista y sin necesidad de equilibrio externo, etiquetas, bobinas de referencia ni acceso a red. El autor lo publica como artefacto ONNX con licencia MIT, aunque a fecha de la informacion disponible no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujo condicional (conditional flow matching) con refinamiento Levenberg-Marquardt, exportado como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo numerico para fisica de plasmas) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura consta de dos componentes acoplados. Primero, un flujo condicional entrenado desde inicializacion aleatoria sobre 41.719 ejemplos de entrenamiento de forma fija; genera dos propuestas desde dos vectores latentes gaussianos fijos (semilla PCG64 61704) mediante 16 pasos de Euler cada una. Segundo, un bucle Levenberg-Marquardt adaptado del modelo MIT coilstellaration-net-lm de a-hernandez, que refina cada propuesta con hasta 241 y 181 iteraciones respectivamente, disparando el segundo refinamiento cuando el peor ratio de restriccion normalizado supera 1,00.

El checkpoint EMA se selecciono en la actualizacion 9.000 de una ejecucion de 50.000 actualizaciones (semilla de entrenamiento 61703), usando un holdout disjunto por frontera de 2.229 ejemplos del lado de entrenamiento. El multiplicador de reintento se eligio entre 1,00, 1,03 y 1,08 sobre 48 fronteras distintas de ese holdout. La puntuacion independiente con DESC reporto 46 aprobaciones estrictas con el primer arranque y 48 con la regla seleccionada, con tres reintentos activados por el verificador. Todos estos son resultados de seleccion de modelo; la evaluacion oficial del leaderboard es independiente y se realizo sobre los bytes ONNX congelados.

## Capacidades

- Mapeo de frontera de plasma simetrica y cuatro restricciones objetivo a cinco bobinas base con sus corrientes relativas.
- Salida de coeficientes de Fourier cartesianos de las bobinas base en modos con signo de -6 a +6.
- Generacion de dos propuestas independientes mediante flujo condicional con 16 pasos de Euler.
- Refinamiento numerico con Levenberg-Marquardt de hasta 241 y 181 iteraciones.
- Verificacion fisica basada en frontera: holgura bobina-bobina, holgura bobina-plasma, curvatura maxima y error de campo normal normalizado.
- Seleccion determinista del mejor endpoint segun el peor ratio de restriccion (desempate a favor del primero).
- Inferencia reproducible: entradas identicas producen propuestas identicas.
- Funcionamiento autonomo sin equilibrio externo, etiquetas, bobinas de referencia ni acceso a red.
- Soporte de la pista de forma fija con tres periodos de campo.

## Casos de uso

- Diseno automatizado de bobinas en stellarators de forma fija: el modelo recibe la frontera de plasma y las restricciones y devuelve directamente la geometria de cinco bobinas base con sus corrientes, eliminando la necesidad de un inicializador manual.
- Exploracion de configuraciones en pipelines de investigacion en fusion: al ser un grafo ONNX determinista, permite barridos reproducibles sobre conjuntos de fronteras de plasma sin dependencias de red.
- Verificacion de factibilidad fisica en etapas tempranas: la comprobacion integrada de holguras y curvatura descarta propuestas inviables antes de pasar a simulaciones de equilibrio mas costosas.
- Integracion en herramientas de optimizacion existentes: al adaptar los bucles LM del modelo base MIT, puede sustituir el inicializador neuronal en flujos de trabajo ya establecidos.
- Evaluacion comparativa de metodos de inicializacion: sirve como referencia para medir el impacto de propuestas por flujo condicional frente a inicializadores aleatorios o circulares.
- Despliegue en entornos sin conectividad: al no requerir acceso a red ni datos externos, es adecuado para ejecucion en clusters aislados o en inferencia local sobre ONNX Runtime.

## Benchmarks y rendimiento

La informacion disponible unicamente reporta resultados de seleccion de modelo sobre el holdout interno, no benchmarks publicos comparables:

| Metrica | Resultado |
|---|---|
| Aprobaciones estrictas con primer arranque (DESC, 48 fronteras) | 46 |
| Aprobaciones estrictas con regla de reintento seleccionada | 48 |
| Reintentos activados por el verificador | 3 |
| Multiplicador de reintento seleccionado | entre 1,00, 1,03 y 1,08 (seleccionado, valor no especificado) |

No se han publicado resultados de benchmarks publicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0,0 GB y no se especifica el numero de parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un grafo ONNX de proposito especifico, es probable que quepa en hardware modesto, pero no hay datos que lo confirmen.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); otros runtimes ONNX no confirmados.
- Latencia y throughput: no disponibles; el coste dominante son las hasta 241 y 181 iteraciones de Levenberg-Marquardt por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carbon787/coilstellaration-flow-lm-two-start | Flujo condicional + LM (ONNX) | no disponible | no aplica | MIT | Hugging Face (0 descargas) |
| a-hernandez/coilstellaration-net-lm | Inicializador neuronal + LM (modelo base) | no disponible | no aplica | MIT | Hugging Face |
| Otros modelos de la familia CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base declarado; no se dispone de datos de rendimiento de terceros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ambito restringido: solo cubre la pista de forma fija con tres periodos de campo; no es un modelo general de diseno de bobinas.
- No es un modelo de lenguaje ni procesa texto; cualquier uso fuera del mapeo numerico descrito no esta soportado.
- Los resultados de aprobacion (46/48) son de seleccion de modelo sobre holdout interno, no de la evaluacion oficial del leaderboard.
- El segundo refinamiento solo se activa cuando el peor ratio de restriccion supera 1,00, de modo que propuestas con ratios cercanos al umbral pueden no beneficiarse del reintento.
- La inferencia es determinista por diseno (latencias fijas), lo que limita la diversidad de propuestas en una sola llamada.
- El autor declara que experimentos exploratorios previos examinaron ejemplos de evaluacion; aunque el entrenamiento y la seleccion usaron solo el split de entrenamiento, conviene tenerlo en cuenta al interpretar resultados.
- Licencia MIT: permite uso comercial y modificacion con atribucion; el codigo de bucles LM y verificador procede de coilstellaration-net-lm (MIT) y el dataset y software de puntuacion pertenecen a los autores de CoilStellaration.
- Sin descargas ni likes registrados: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Carbon787/coilstellaration-flow-lm-two-start
- Modelo base (a-hernandez/coilstellaration-net-lm): https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/f731426d0018617d100332691b1054d390c74c20
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
