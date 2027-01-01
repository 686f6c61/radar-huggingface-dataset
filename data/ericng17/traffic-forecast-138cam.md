# ericng17/traffic-forecast-138cam

## Resumen

`ericng17/traffic-forecast-138cam` es un conjunto de checkpoints de PyTorch para predicción de tráfico sobre una red de 138 cámaras, publicado por el usuario `ericng17`. El objetivo es predecir los recuentos de vehículos por minuto de los próximos 60 minutos a partir de los 60 minutos previos, usando cuatro classes de vehículos y modelos de grafos espaciotemporales (STGNN): MTGNN y STGCN, evaluados tanto con grafo como sin él, más una línea base LSTM sin grafo.

El repositorio destaca por ser un estudio controlado sobre el valor real de la información espacial en este dominio: con grafos aprendidos (MTGNN) la mejora frente a no usar grafo es pequeña e inconclusa, mientras que con un grafo de distancia caminable (STGCN) la mejora sí es estadísticamente significativa. Además se incluye una prueba simulada de caída de cámaras que muestra que el grafo aporta más cuando faltan datos en un 10-30 % de las cámaras.

Es relevante ahora porque cuantifica con intervalos de confianza por bootstrap qué aporta un grafo a un sistema de predicción de tráfico de corto plazo, algo útil para quienes diseñan sistemas de transporte urbano o evaluaciones de modelos espaciotemporales. El tamaño del repositorio es de 1,1 GB y no hay métricas de texto, código ni de benchmarks de modelos de lenguaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos espaciotemporales (STGNN): MTGNN, STGCN y LSTM como línea base |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 minutos de entrada a 1 minuto por paso, salida de 60 minutos |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante, cuantización no documentada) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `best.pt` y `last.pt` (PyTorch) en `runs/<config>-seed<seed>/` |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro configuraciones del mismo problema: MTGNN con grafo aprendido y sin grafo, y STGCN con grafo de distancia caminable y sin grafo, más un LSTM como línea base. Cada configuración se entrenó con tres semillas (42, 43 y 44), con 15 de 15 ejecuciones completadas. La entrada son 60 minutos de recuentos por minuto de cuatro clases de vehículos procedentes de 138 cámaras, y la salida son los 60 minutos siguientes.

Los datos abarcan de 2026-12-01T17:16:00+00:00 a 2026-12-20T14:46:00+00:00, con partición 70/15/15 en orden temporal (id de dataset `5b968481ec592402`). Los recuentos provienen de un detector YOLOv8s y no de etiquetado manual. Los minutos de entrada ausentes se rellenan de forma causal (filtro de Kalman hasta 30 minutos y, después, perfil de la cámara en el periodo de entrenamiento) y los minutos rellenados nunca se usan como objetivo. El repositorio documenta explícitamente que solo el par STGCN aísla el efecto del grafo (sin grafo, cada cámara ve solo su propia historia); en MTGNN sin grafo persiste una mezcla entre cámaras mediante la normalización por capas, por lo que la diferencia mide solo la convolución de grafo.

El LSTM se añadió después de conocer los resultados de los demás modelos, con ajustes y reglas de puntuación fijados antes de entrenarlo y evaluado una sola vez; no forma parte del test de caída de cámaras. Los logs terminados en `thieu-bo-nho` corresponden a un primer intento de LSTM que agotó la memoria de GPU y no produjo resultados.

## Capacidades

- Predicción multi-horizonte de recuentos de tráfico: genera los 60 minutos siguientes a partir de 60 minutos de historia, con granularidad de un minuto.
- Modelado de cuatro clases de vehículos por cámara y paso temporal.
- Explotación de estructura espacial entre las 138 cámaras mediante grafo (aprendido en MTGNN, de distancia caminable en STGCN).
- Relleno causal de datos ausentes en la entrada (Kalman hasta 30 minutos y perfil histórico de la cámara), sin usar dichos minutos como objetivo.
- Evaluación robusta a caídas de sensores: métricas específicas sobre cámaras enmascaradas al 10 % y al 30 %.
- No es un modelo de lenguaje: no dispone de generación de texto, tool calling, agentes, capacidades multilingües ni modalidad de visión.

## Casos de uso

- Predicción de congestión a corto plazo en una red urbana de cámaras: el modelo estima los próximos 60 minutos de recuentos por cámara, útil para paneles de movilidad y avisos tempranos de saturación.
- Planificación de semáforos y gestión adaptativa del tráfico: los recuentos previstos a 15, 30 y 60 minutos sirven de entrada a algoritmos de control de cruces y a la estimación de longitudes de cola.
- Investigación comparativa sobre el valor de la información espacial: los checkpoints de MTGNN y STGCN con y sin grafo, repetidos en tres semillas, permiten reproducir análisis de ablación con intervalos de confianza por bootstrap.
- Tolerancia a fallos de sensores: la prueba de caída simulada al 10 % y al 30 % de cámaras muestra el rendimiento esperado cuando varios sensores quedan fuera de servicio, relevante para sistemas que deben seguir operando con red incompleta.
- Evaluación de metodologías de relleno de datos ausentes: el tratamiento causal con Kalman y perfil histórico es un ejemplo reproducible para comparar técnicas de imputación en series temporales de tráfico.
- Docencia y desarrollo de modelos STGNN en PyTorch: los scripts de reanudación (`last.pt`) y los checkpoints de mejor MAE de validación (`best.pt`) permiten estudiar el flujo de entrenamiento con partición temporal estricta (70/15/15).
- Simulación de escenarios de tráfico: los modelos pueden usarse como componente de predicción en simuladores de flujo vehicular alimentados con datos de cámaras.

## Benchmarks y rendimiento

MAE en test (vehículos totales por minuto; menor es mejor), según la model card:

| Modelo | 15 min | 30 min | 60 min | Media | Desviación típica entre semillas |
|---|---|---|---|---|---|
| MTGNN (grafo aprendido) | 2,478 | 2,568 | 2,724 | 2,590 | 0,009 |
| MTGNN, sin grafo | 2,487 | 2,580 | 2,729 | 2,599 | 0,012 |
| STGCN (grafo de distancia caminable) | 2,625 | 2,758 | 3,021 | 2,801 | 0,004 |
| LSTM, sin grafo (una red compartida, cada cámara por su lado) | 2,623 | 2,803 | 3,134 | 2,853 | 0,002 |
| STGCN, sin grafo | 2,682 | 2,848 | 3,205 | 2,912 | 0,010 |
| Perfil estacional | 2,977 | 2,986 | 3,005 | 2,989 | no disponible |
| Persistencia | 3,457 | 3,721 | 4,246 | 3,808 | no disponible |

Diferencia sin grafo menos con grafo (positivo: el grafo ayuda), intervalo del 95 % por bootstrap de bloques de 6 horas:

| Modelo | Diferencia de MAE media | Intervalo del 95 % | Conclusión |
|---|---|---|---|
| MTGNN (grafo aprendido) | +0,009 | -0,009 a +0,028 | no concluyente |
| STGCN (grafo de distancia caminable) | +0,110 | +0,081 a +0,141 | el grafo es mejor |

Comparaciones frente a la línea base LSTM (positivo: el otro modelo es mejor; no aísla el efecto del grafo):

| Comparación | Diferencia | Intervalo del 95 % | Conclusión |
|---|---|---|---|
| LSTM menos MTGNN (grafo aprendido) | +0,263 | +0,204 a +0,323 | el otro modelo es mejor |
| LSTM menos STGCN (grafo de distancia caminable) | +0,052 | +0,032 a +0,072 | el otro modelo es mejor |
| LSTM menos STGCN sin grafo | -0,059 | -0,095 a -0,031 | el LSTM es mejor |
| LSTM menos perfil estacional | -0,136 | -0,280 a +0,026 | no concluyente |

Caída simulada de cámaras (test, puntuación solo en las cámaras enmascaradas; sin grafo menos con grafo, positivo: el grafo ayuda):

| Cámaras enmascaradas | Modelo | Diferencia de MAE | Intervalo del 95 % | Conclusión |
|---|---|---|---|---|
| 10 % | MTGNN | +0,037 | +0,007 a +0,072 | el grafo es mejor |
| 10 % | STGCN | +0,147 | +0,101 a +0,198 | el grafo es mejor |
| 30 % | MTGNN | +0,041 | +0,012 a +0,071 | el grafo es mejor |
| 30 % | STGCN | +0,132 | +0,089 a +0,180 | el grafo es mejor |

No se han publicado resultados de otras benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La documentación no especifica cuánta memoria consume; sí indica que un primer intento de LSTM agotó la memoria de GPU, lo que sugiere que el entrenamiento exige más de la memoria disponible en la máquina del autor.
- GPU recomendadas: no disponibles. No se nombra ningún modelo de GPU en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible; no se documenta el hardware empleado.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI u otros). El formato es PyTorch nativo (`best.pt`, `last.pt`), por lo que la ejecución se haría con código propio de PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto temporal | MAE medio en test | Energía de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MTGNN (grafo aprendido), este repositorio | STGNN | 60 min de entrada, 60 min de salida | 2,590 | no disponible | no disponible | Hugging Face, 1.1 GB |
| STGCN (grafo de distancia caminable), este repositorio | STGNN | 60 min de entrada, 60 min de salida | 2,801 | no disponible | no disponible | Hugging Face |
| LSTM sin grafo, este repositorio | LSTM compartido | 60 min de entrada, 60 min de salida | 2,853 | no disponible | no disponible | Hugging Face |
| Perfil estacional, este repositorio | Línea base no paramétrica | 60 min de entrada, 60 min de salida | 2,989 | no disponible | no disponible | Hugging Face |
| Persistencia, este repositorio | Línea base | 60 min de entrada, 60 min de salida | 3,808 | no disponible | no disponible | Hugging Face |

No se han identificado en la información disponible modelos externos comparables con los que se haya hecho una comparación directa.

## Limitaciones y advertencias

- Licencia no disponible: no se documenta permiso de uso comercial ni condiciones de redistribución. Antes de integrar este modelo en producción conviene contactar con el autor.
- Los recuentos de vehículos provienen de un detector YOLOv8s, no de etiquetas manuales; los errores del detector se propagan a las predicciones.
- El periodo de test es corto: 12 bloques de 6 horas con datos, lo que limita la generalización a otras estaciones, eventos o patrones de tráfico.
- La prueba de caída de cámaras es simulada, no una caída real con sensores fuera de servicio.
- El relleno de minutos ausentes se aplica de forma causal (Kalman hasta 30 minutos y luego perfil histórico); los minutos rellenados no se usan como objetivo, pero condicionan la entrada, y la documentación advierte de esta dependencia.
- Las comparaciones MTGNN con y sin grafo no aíslan completamente el efecto del grafo, porque la normalización por capas mezcla cámaras incluso sin grafo; la mejora observada es de +0,009 con intervalo que cruza cero (no concluyente).
- La línea base LSTM se entrenó después de conocer los resultados de los otros modelos y se puntuó una sola vez; no forma parte del test de caída y su comparación no aísla el efecto del grafo.
- Riesgo de sobreajuste a la ventana de datos de 19 días (2026-12-01 a 2026-12-20): no se documentan pruebas en otros periodos.
- No hay datos sobre sesgos, idiomas ni mitigaciones de error; no es un modelo de lenguaje y no ofrece generación textual ni funciones de agente.
- En entornos de producción se recomienda validar el rendimiento en un periodo distinto y con datos de cámaras reales, además de revisar los checkpoints `best.pt` (min MAE de validación) frente a `last.pt` (reanudación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericng17/traffic-forecast-138cam
- Dataset id citado en la model card: `5b968481ec592402` (sin URL disponible en la información proporcionada)
