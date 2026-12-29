# ericng17/traffic-forecast-138cam

## Resumen

Traffic forecasting on a 138-camera network es un paquete de checkpoints de investigacion publicado por el usuario ericng17 en Hugging Face, orientado a la prediccion de flujo de trafico sobre una red de 138 camaras. No es un modelo de lenguaje ni un modelo generativo multimodal: se trata de una comparativa experimental de dos arquitecturas de grafos espacio-temporales (STGCN y MTGNN) entrenadas en PyTorch, cada una en dos variantes, con grafo y sin grafo (`khong_graph`), y con tres semillas (42, 43 y 44), lo que suma 12 entrenamientos completados de 12.

El modelo resuelve un problema concreto de series temporales: a partir de 60 minutos de conteos de vehiculos por minuto y por camara, distribuidos en cuatro clases, predecir los 60 minutos siguientes. Los datos provienen de un detector YOLOv8s, no de etiquetas manuales, y cubren del 1 de diciembre de 2026 a las 17:16 UTC al 20 de diciembre de 2026 a las 14:46 UTC, con particion temporal 70/15/15.

Su relevancia ahora es metodologica: el repositorio aisla de forma controlada el efecto de la informacion de grafo frente a la prediccion independiente por camara, e incluye una prueba de apagado simulado de camaras que cuantifica la ganancia del grafo en escenarios de fallo de sensores. El tamano del repositorio es de 0,9 GB, con descargas y likes nulos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de grafo espacio-temporales: STGCN y MTGNN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 60 minutos y horizonte de prediccion de 60 minutos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints PyTorch (`best.pt` y `last.pt`) |
| Framework | PyTorch |
| Entradas | Conteos de vehiculos por minuto, 4 clases, 138 camaras |
| Salida | Conteos totales de vehiculos por minuto para los 60 minutos siguientes |
| Repositorio | 0,9 GB |
| Fecha de creacion | 2026-12-29 |
| Fecha de actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de modelos. STGCN (spatio-temporal graph convolutional network) emplea un grafo construido a partir de la distancia de caminado entre camaras; su variante sin grafo elimina la convolucion de grafo y cada camara solo ve su propio historial, por lo que el par STGCN aislar de forma limpia el efecto de la informacion relacional. MTGNN (multi-temporal graph neural network) aprende el grafo de dependencias entre camaras; su variante sin grafo sigue mezclando informacion entre camaras a traves de su capa de normalizacion por capas, de modo que la diferencia observada en ese par cubre unicamente la convolucion de grafo y no toda la comunicacion entre nodos.

Los datos de entrenamiento son conteos generados por un detector YOLOv8s, con 60 minutos de historial y 60 de objetivo, sobre una particion temporal 70/15/15 del conjunto `5b968481ec592402`. Los minutos faltantes se rellenan de forma causal: filtro de Kalman hasta 30 minutos y, a partir de ahi, el perfil de la camara en el periodo de entrenamiento. Los minutos rellenados nunca se usan como objetivo de prediccion. Cada configuracion se entreno con las semillas 42, 43 y 44; el checkpoint `best.pt` corresponde a la menor MAE de validacion y `last.pt` permite reanudar el entrenamiento.

## Capacidades

- Prediccion de series temporales multivariantes de trafico: conteos por minuto en 138 camaras con horizonte de 60 minutos.
- Modelado relacional entre camaras mediante grafos: grafo aprendido en MTGNN y grafo por distancia de caminado en STGCN.
- Comparativa controlada con y sin grafo mediante la variante `khong_graph`.
- Evaluacion probabilistica con intervalos de confianza al 95% mediante bootstrap de bloques de 6 horas.
- Prueba de robustez ante apagado simulado de camaras, con puntuacion restringida a las camaras enmascaradas (10% y 30%).
- Baselines de referencia incluidos: perfil estacional y persistencia.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Planificacion de capacidad viaria: predecir el flujo por minuto de las proximas horas a partir de 60 minutos de conteos permite dimensionar carriles reversibles, semaforos adaptativos y ventanas de obras; STGCN con grafo ofrece MAE media de 2,801 vehiculos por minuto frente a 2,912 sin grafo.
- Deteccion temprana de congestión en tiempo casi real: el horizonte de 60 minutos con entrada de 60 minutos es adecuado para un bucle de inferencia continua por minutos, con el checkpoint `best.pt` seleccionado por menor MAE de validacion.
- Tolerancia a fallos de sensores: la prueba de apagado muestra que, con un 30% de camaras caidas, la diferencia de MAE a favor del grafo es de +0,132 en STGCN y +0,041 en MTGNN, lo que justifica usar la version con grafo cuando existan caidas de red.
- Investigacion de redes espacio-temporales: el repositorio permite reproducir con tres semillas una comparativa limpia entre grafo aprendido (MTGNN) y grafo fisico (STGCN), incluyendo la anomalia metodologica de la normalizacion por capas en MTGNN sin grafo.
- Benchmark de pipelines de deteccion: dado que los conteos provienen de un detector YOLOv8s, el conjunto sirve para medir el impacto de errores de deteccion en el pronostico, comparando contra los baselines de perfil estacional (MAE 2,989) y persistencia (MAE 3,808).
- Sistema de alertas por desviacion: comparar la prediccion de 60 minutos del modelo frente al perfil estacional permite priorizar intervenciones en las camaras con mayor error esperado.
- Estudio de incertidumbre: los intervalos bootstrap por bloques de 6 horas permiten cuantificar si una mejora del grafo es significativa antes de desplegarla en produccion.

## Benchmarks y rendimiento

MAE en test (vehiculos totales por minuto; menor es mejor), segun la model card:

| Modelo | 15 min | 30 min | 60 min | Media | SD entre semillas |
|---|---|---|---|---|---|
| MTGNN (grafo aprendido) | 2,478 | 2,568 | 2,724 | 2,590 | 0,009 |
| MTGNN sin grafo | 2,487 | 2,580 | 2,729 | 2,599 | 0,012 |
| STGCN (grafo por distancia de caminado) | 2,625 | 2,758 | 3,021 | 2,801 | 0,004 |
| STGCN sin grafo | 2,682 | 2,848 | 3,205 | 2,912 | 0,010 |
| Perfil estacional | 2,977 | 2,986 | 3,005 | 2,989 | no disponible |
| Persistencia | 3,457 | 3,721 | 4,246 | 3,808 | no disponible |

Diferencia sin grafo menos con grafo (positivo: el grafo ayuda), intervalo al 95% por bootstrap de bloques de 6 horas:

| Modelo | Diferencia | Intervalo 95% | Conclusion |
|---|---|---|---|
| MTGNN (grafo aprendido) | +0,009 | -0,009 a +0,028 | no concluyente |
| STGCN (distancia de caminado) | +0,110 | +0,081 a +0,141 | el grafo ayuda |

Apagado simulado de camaras, puntuado solo en las camaras enmascaradas:

| Camaras enmascaradas | Modelo | Diferencia de MAE (sin grafo menos con grafo) | Intervalo 95% | Conclusion |
|---|---|---|---|---|
| 10% | MTGNN | +0,037 | +0,007 a +0,072 | el grafo ayuda |
| 10% | STGCN | +0,147 | +0,101 a +0,198 | el grafo ayuda |
| 30% | MTGNN | +0,041 | +0,012 a +0,071 | el grafo ayuda |
| 30% | STGCN | +0,132 | +0,089 a +0,180 | el grafo ayuda |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,9 GB para 12 configuraciones con sus checkpoints `best.pt` y `last.pt`, lo que sugiere modelos compactos pero sin cifra oficial.
- GPU recomendadas: no disponible; no se publican requisitos hardware en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible de forma explicita; el peso conjunto del repositorio es compatible con GPUs de gama media, pero no hay datos de VRAM por configuracion.
- Opciones de despliegue: carga directa de checkpoints PyTorch (`best.pt`, `last.pt`); no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | MTGNN (este repo) | STGCN (este repo) | Perfil estacional | Persistencia |
|---|---|---|---|---|
| Tipo | GNN espacio-temporal con grafo aprendido | GNN espacio-temporal con grafo por distancia | Baseline estadistico | Baseline trivial |
| Contexto temporal | 60 min de entrada, 60 min de salida | 60 min de entrada, 60 min de salida | Perfil por camara y franja | Ultimo valor observado |
| MAE media (test) | 2,590 | 2,801 | 2,989 | 3,808 |
| Sensibilidad al grafo | No concluyente (+0,009) | Significativa (+0,110) | No aplica | No aplica |
| Licencia | no disponible | no disponible | no disponible | no disponible |
| Formato | Checkpoints PyTorch | Checkpoints PyTorch | no disponible | no disponible |

## Limitaciones y advertencias

- No hay licencia declarada en el repositorio, por lo que el uso comercial no esta autorizado de forma explicita.
- Los conteos provienen de un detector YOLOv8s y no de etiquetas manuales; el sesgo del detector se propaga a las predicciones.
- Los minutos faltantes se rellenan con Kalman hasta 30 minutos y con el perfil de entrenamiento despues; el desempeño en huecos largos rellenados por perfil es incierto.
- El periodo de test es corto: 12 bloques de 6 horas con datos, lo que limita la generalizacion estacional de las conclusiones.
- La prueba de apagado de camaras es simulada, no un fallo real de sensores.
- La comparativa de MTGNN sin grafo no aislar completamente el efecto relacional porque la normalizacion por capas sigue mezclando camaras.
- La diferencia a favor del grafo en MTGNN es no concluyente en test normal, aunque si significativa bajo apagado simulado.
- Riesgo de alucinacion: no aplica; es un modelo de prediccion numerica, no generativo.
- Sin datos de cuantizacion, idiomas ni requisitos de hardware, la integracion en produccion requiere validacion propia.
- El repositorio es reciente (creado y actualizado el 2026-12-29) y no tiene descargas ni likes, por lo que carece de validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ericng17/traffic-forecast-138cam
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
