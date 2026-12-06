# KAYT-SAVAV/kayt-savav-wave3-unified-model-4weathers-3seeds-261206

## Resumen

KAYT Wave 3 es un modelo unificado de mundo audio-visual y planificador de trayectorias para conduccion autonoma en condiciones meteorologicas adversas (seco, lluvia, niebla y nieve) y con oclusion fisica (intersecciones ciegas, vehiculos ocultos tras furgonetas, setos o esquinas de edificios, y trafico fuera del campo de vision de 360 grados). Lo desarrolla el autor KAYT-SAVAV y se publica bajo licencia Apache 2.0. El modelo aborda el problema de que los vehiculos ocultos no pueden detectarse solo con vision, y de que los enfoques que fuerzan audio y video por un unico encoder compartido suprimen informacion critica.

Tecnicamente combina tres piezas: un backbone de vision para conduccion congelado (Drive-JEPA ViT-L, 303,9 millones de parametros, entrenado sobre 208 horas de conduccion real) con un adaptador residual invariante a la meteorologia de 2 capas; un modulo de audio espacial (Spatial A-JEPA) que preserva la fisica de 8 microfonos a 48 kHz con resolucion temporal de 100 ms (10 Hz); y un mecanismo de alineacion entre modalidades basado en la Hipotesis de Representacion Platonica (una rotacion ortogonal de Procrustes en O(128)) mas un puente asimetrico de tokens audio-a-video.

El resultado es un planificador que predice K=6 trayectorias cinematicas multimodales de 0,0 s a +4,0 s en pasos de 0,5 s, primero para el trafico circundante y oculto y despues para el vehiculo ego. Es relevante porque demuestra que la integracion de audio espacial con vision mejora de forma medible la deteccion de peligros ocultos y reduce la tasa de colision en escenarios de incorporacion a ciegas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo audio-visual con backbone ViT-L (Drive-JEPA, congelado) + adaptador residual de 2 capas + Spatial A-JEPA + alineacion Procrustes + puente de tokens audio-a-video |
| Parametros totales | 303,9 M en el backbone Drive-JEPA ViT-L; total del modelo unificado no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas causales de audio de 3,0 s; horizonte de prediccion de 4,0 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (.pt); backbone Drive-JEPA en .pt |
| Tamano del repo | 2,0 GB |
| Resolucion temporal | 10 Hz (100 ms) |
| Audio | 48 kHz, 8 microfonos, 28 pares GCC-PHAT, banda 30-350 Hz |
| Salida | K=6 trayectorias multimodales, 0,0 s a +4,0 s en pasos de 0,5 s |

## Arquitectura y entrenamiento

El modelo separa deliberadamente las modalidades en lugar de fusionarlas en un encoder compartido. La vision se procesa con un ViT-L de Drive-JEPA congelado (303,9 M de parametros, entrenado sobre 208 horas de conduccion real) al que se anade un adaptador residual ligero de 2 capas invariante a la meteorologia. El audio se procesa con Spatial A-JEPA, que preserva la fisica espacial completa a 48 kHz mediante 28 pares de retardos de llegada GCC-PHAT, potencia cruzada de difraccion de obstaculos en la banda 30-350 Hz y espectros de energia logaritmica de 8 microfonos sobre ventanas causales de 3,0 s.

Cada modalidad se entrena de forma independiente y sin etiquetas de posicion sobre vistas emparejadas por meteorologia del mismo momento de trafico, regularizadas con SIGReg (Balestriero y LeCun, lambda = 0,05), lo que eleva la fraccion de varianza explicada de la escena de trafico en el audio de 0,77 a 0,96-0,97. La alineacion entre modalidades se logra con una unica rotacion ortogonal de Procrustes Q en O(128), motivada por la Hipotesis de Representacion Platonica, que alcanza un 60,1 por ciento de recuperacion cruzada top-5 en grupos de 128 clips frente al 3,9 por ciento del azar, sin etiquetas de posicion. Un puente asimetrico de 2 capas (P audio-a-video) conecta los tokens de audio con el espacio de representacion del video.

## Capacidades

- Prediccion de trayectorias cinematicas multimodales: genera K=6 trayectorias de 0,0 s a +4,0 s en pasos de 0,5 s, con 0,00 por ciento de colapso estacionario y 99,95 por ciento de plausibilidad de confort NAVSIM.
- Deteccion de trafico oculto y fuera de campo de vision: estima la posicion de vehiculos no visibles por la camara usando audio espacial.
- Razonamiento audio-visual conjunto: integra sonido y video sin suprimir objetos ocluidos.
- Planificacion de movimiento para el vehiculo ego en condiciones adversas (seco, lluvia, niebla, nieve).
- Estimacion de riesgo de colision y tiempo hasta la colision (TTC).
- Prediccion de trayectorias para trafico circundante (paso intermedio) y para el ego (objetivo final).
- Capacidades multilingues: no aplica (modelo no linguistico).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible.

## Casos de uso

- Incorporacion en intersecciones ciegas: el modelo usa el audio espacial de vehiculos que se aproximan fuera del campo de vision para reducir la tasa de colision del ego al salir, que baja del 72,50 por ciento (solo video) al 20,83 por ciento (unificado).
- Deteccion de vehiculos ocultos tras obstaculos: en escenarios de vehiculo oculto a menos de 40 m, reduce el error de posicion a +1,0 s de 7,30 m (solo video) a 4,38 m, util para sistemas de asistencia que deben anticipar trafico no visible.
- Frenada de emergencia en peligro inmediato (0-10 m): con error de posicion de 1,94 m y un 85,0 por ciento de predicciones dentro de 3 m, adecuado para alertas de colision inminente y validacion de sistemas AEB.
- Conduccion en niebla y nieve: el adaptador invariante a la meteorologia mantiene el rendimiento en cuatro condiciones (seco, lluvia, niebla, nieve) sobre 45.004 segundos de evaluacion.
- Planificacion de trayectoria del ego en conduccion normal: error de +1,0 s de 0,19 m y 99,94 por ciento de confort NAVSIM, apto para capas de planificacion en vehiculos automatizados.
- Validacion y auditoria de sistemas autonomos: la captura del 78,83 por ciento de las 1.516 colisiones reales con solo un 1,05 por ciento de falsos positivos lo hace util como componente de verificacion de seguridad en pipelines de test.
- Investigacion en modelos de mundo: la separacion de modalidades con alineacion Procrustes y SIGReg sirve como referencia para estudiar representaciones compartidas sin etiquetas de posicion.

## Benchmarks y rendimiento

Resultados sobre el split Eval (45.004 segundos, 380 drives completos, 4 meteorologias), media de 3 semillas (0, 1, 2):

| Tarea y slice | Medida | Solo audio | Solo video | KAYT unificado |
|---|---|---:|---:|---:|
| Peligro en interseccion ciega | Tasa de colision del ego, % | — | 72,50 | 20,83 |
| Conduccion normal (ego en movimiento) | Error a +1,0 s, m / confort, % | — | 0,16 / 99,92 | 0,19 / 99,94 |
| Interseccion despejada | Progreso a 4,0 s, m | — | 23,17 | 23,22 |
| Vehiculo oculto (<40 m, 476 s) | Error de posicion a +1,0 s, m | 5,69 | 7,30 | 4,38 |
| Vehiculo oculto (<40 m, 476 s) | Centro de trayectoria dentro de 5 m, % | 47,27 | 54,20 | 62,96 |
| Fuera de FOV (<40 m, 8.144 s) | Error de posicion a +1,0 s, m | 8,70 | 10,33 | 7,45 |
| Dentro de FOV (<40 m, 7.092 s) | Error de posicion a +1,0 s, m | 8,04 | 2,75 | 2,98 |
| Todo no oculto (<40 m, 15.236 s) | Error de posicion a +1,0 s, m | 8,39 | 6,81 | 5,37 |
| Peligro inmediato (0-10 m, 2.325 s) | Error a +1,0 s, m (<=3 m, %) | 3,09 (75,0) | 3,25 (71,9) | 1,94 (85,0) |
| Peligro inmediato (0-10 m, 2.325 s) | Mejor de 6, error a +1,0 s, m | 1,43 | 1,50 | 0,85 |
| Peligro inmediato (0-10 m, 2.325 s) | Colisiones reales capturadas, % / holgura TTC, s | 82,91 / 0,32 | 71,40 / 0,29 | 87,85 / 0,21 |
| Todos los 45.004 s (0-120+ m) | Error de posicion a +1,0 s, m | 34,92 | 42,78 | 31,19 |
| Todos los 45.004 s (1.516 colisiones) | Colisiones capturadas / falsas alarmas, % | 72,91 / 1,73 | 65,70 / 1,63 | 78,83 / 1,05 |
| Todos los 45.004 s | Holgura TTC, s / plausible, % | 0,47 / 99,61 | 0,33 / 99,97 | 0,29 / 99,95 |

El split Test (47.858 segundos, 363 drives) permanece sellado y no se han publicado resultados sobre el.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 2,0 GB, lo que sugiere que el modelo completo puede cargarse en GPUs con 8-16 GB, pero es una estimacion no confirmada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repo (2,0 GB) y los 303,9 M de parametros del backbone, pero no confirmado.
- Opciones de despliegue: el repo incluye un modulo de inferencia sin dependencias privadas (kayt_unified_model.py) y checkpoints PyTorch de archivo unico; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (modelo no linguistico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo se posiciona frente a variantes unimodales del propio autor (solo audio con A-JEPA y solo video con Drive-JEPA + adaptador), cuyos resultados se recogen en la tabla de benchmarks. No hay datos de modelos externos comparables de la misma categoria.

## Limitaciones y advertencias

- El split Test (47.858 segundos, 363 drives) permanece sellado; todos los resultados publicados son sobre Eval y no hay validacion independiente fuera de ese conjunto.
- El modelo esta especializado en conduccion autonoma y no es un modelo de lenguaje: no soporta generacion de texto, codigo ni tool calling.
- En escenarios dentro del campo de vision, el modelo solo video obtiene mejor error (2,75 m frente a 2,98 m), lo que indica que la fusion audio-visual no siempre mejora y puede introducir ruido cuando la vision es suficiente.
- La holgura de tiempo hasta la colision es menor en el modelo unificado (0,21 s en peligro inmediato frente a 0,32 s solo audio), lo que implica menor margen temporal en algunas detecciones.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo predictivo, el riesgo se traduce en trayectorias fisicamente plausibles pero incorrectas.
- Limitaciones de contexto o idioma: no aplica idioma; la ventana de audio es de 3,0 s y el horizonte de prediccion de 4,0 s.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta garantias ni limitaciones de responsabilidad para despliegue en produccion.
- El modelo depende de audio espacial de 8 microfonos a 48 kHz; su rendimiento puede degradarse con configuraciones de microfonos distintas.
- Los resultados se limitan a cuatro meteorologias (seco, lluvia, niebla, nieve); no se documenta comportamiento en otras condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KAYT-SAVAV/kayt-savav-wave3-unified-model-4weathers-3seeds-261206
- Dataset de drives completos (wave2): https://huggingface.co/datasets/KAYT-SAVAV/kayt-savav-wave2-whole-drives-train-eval-test-5-weathers-261127
- Dataset de segmentos con etiquetas de trayectoria (wave2): https://huggingface.co/datasets/KAYT-SAVAV/kayt-savav-wave2-cut-seconds-train-eval-test-path-labels-5-weathers-261127
- Dataset de resultados (wave3): https://huggingface.co/datasets/KAYT-SAVAV/kayt-savav-wave3-results-261201
- Modulo de inferencia (kayt_unified_model.py): https://huggingface.co/KAYT-SAVAV/kayt-savav-wave3-unified-model-4weathers-3seeds-261206/blob/main/kayt_unified_model.py
- Paper, blog, repositorio o demo adicionales: no disponible
