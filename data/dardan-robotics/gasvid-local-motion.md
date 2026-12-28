# dardan-robotics/gasvid-local-motion

## Resumen

GasVid local motion es un modelo de visión por computador desarrollado por Dardan Robotics, Inc. orientado a la detección de movimiento local y revisión de primera inspección en cámaras estacionarias para imagen de gas óptico (optical gas imaging, OGI), con foco en fugas de metano en equipos marcados. Se distribuye como repositorio PyTorch de 0,0 GB con pesos y scripts de evaluación, y forma parte de una familia junto al modelo previo "wide model" (gasvid-coherence). Su pipeline declarada es "robotics".

El modelo resuelve un problema concreto de inspección industrial: combinar dos ramas de decisión (una clasificadora de fotograma completo y una red local sobre una pieza de equipo marcada) y emitir una revisión cuando las puntuaciones discrepan o el movimiento persiste por debajo de los umbrales individuales. El autor lo restringe explícitamente a **evaluación offline**, no a autorización automática ni a alarmas. El repositorio no publica parámetros, arquitectura ni longitud de contexto: los datos disponibles son evaluaciones sobre 3.640 observaciones de 13 grabaciones, 312 clips adicionales de cinco segundos, y 135 comparaciones en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch; dos ramas: clasificador de fotograma completo y red local sobre equipo marcado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no aplica (modelo de vision); procesa clips de 5 segundos a 8 muestras/s sobre 40 fotogramas reales |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio PyTorch de 0,0 GB; se mencionan seis ficheros seed activos y un subdirectorio previo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de red, capas, parametros) ni el volumen o composicion del dataset de entrenamiento. Se documenta que el sistema consta de dos ramas que operan sobre las mismas 40 imagenes reales de camara: el modelo amplio anterior (gasvid-coherence), centrado en cambios a lo largo del tiempo en una camara estacionaria, y tres redes adicionales que inspeccionan una pieza de equipo marcada. La entrada es video en escala de grises de 320x240, estacionario, a 8 muestras/s; el CLI decodifica desde la rejilla original de presentacion temporal (FFmpeg/FFprobe).

El mecanismo de decision combina ambas ramas: cuando las puntuaciones discrepan o el movimiento persiste por debajo de los umbrales individuales, se solicita una segunda opinion (revision). El autor descarta explicitamente publicar una mezcla ponderada seleccionada por validacion (que fallaba 19 clips elevados antes del filtrado de calidad) para exponer la discrepancia. Se mencionan tres datasets de referencia: dardan-robotics/gasvid-source-audit, dardan-robotics/gasvid-camera-windows y dardan-robotics/voc-irleak-equipment-review. No se indica si hubo RLHF, DPO ni entrenamiento por refuerzo; en el contexto de vision, esos datos no aplican y no estan disponibles.

## Capacidades

- Deteccion de movimiento local sobre una region de equipo marcada en camaras estacionarias.
- Clasificacion de fotograma completo como rama complementaria (modelo previo gasvid-coherence).
- Solicitud de revision cuando las dos ramas discrepan o el movimiento persistente queda bajo los umbrales individuales.
- Replay offline sobre peliculas originales autorizadas, con ventana de inicio y conteo configurables (por ejemplo `--start 184 --count 12 --center 186 182`).
- Gestion de calidad de entrada: rechazo a revision de entradas congeladas, de bajo rango, mal formadas o con ancla invalida.
- Soporte de rejilla temporal: el software informa del tiempo al final de un clip completo de cinco segundos, con desplazamientos relativos al horario.
- Trazabilidad de la decision legacy: la bandera original del clasificador amplio permanece visible cuando hay discrepancia o falta la marca de equipo.
- No se declara soporte de tool calling, agentes, razonamiento multilingue ni modalidades de audio o vision generativa.

## Casos de uso

- Revision de turnos en planta con camara fija: el modelo procesa clips consecutivos de cinco segundos, marca clips elevados y abre una cola de revision humana cuando las puntuaciones discrepan; es adecuado porque mantiene visible la decision legacy y separa la revision de la alarma.
- Auditoria offline de grabaciones historicas OGI: mediante `dual.py` con `--start` y `--count` se reproduce el primer minuto de un escalon de nivel sobre el punto de equipo registrado, permitiendo revivir decisiones sin repetir la captura.
- Generacion de colas de inspeccion priorizadas: el proceso deriva casos de baja puntuacion elevada (19 de los 312 clips adicionales) a inspeccion manual, reduciendo el volumen frente a una revision exhaustiva.
- Control de calidad de geometria en equipos etiquetados: el sistema detecta centros que violan el margen de borde de imagen (8 de 65 en la coleccion VOC IR leak) y los envia a revision en lugar de decidir.
- Diagnostico de transferencia entre vistas: en la coleccion de segundo equipo, 57 de 57 regiones con geometria aceptada superaron el umbral local, lo que sirve como caso de fallo documentado para calibrar el despliegue.
- Replay reproducible en CPU: 135 comparaciones en CPU coincidieron con las decisiones registradas por clip, lo que permite integrar el modelo en pipelines de validacion sin GPU.
- Analisis de sensibilidad a registro: las barridas de jitter (8 y 16 pixeles en cuatro direcciones) sobre el mismo conjunto permiten cuantificar la estabilidad de las decisiones ante errores de centrado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 3.640 observaciones originales de la familia de camara de evaluacion, con 312 clips adicionales de cinco segundos:

| Intervalo programado | Previous flag | Previous review | Previous reference-like | Both flagged | Paired review | Paired reference-like |
|---|---:|---:|---:|---:|---:|---:|
| Elevated, 3.185 clips | 3.147 | 8 | 30 | 3.134 | 40 | 11 |
| Low reference, 455 clips | 1 | 0 | 454 | 0 | 2 | 453 |

Otros datos reportados:

| Experimento | Resultado |
|---|---|
| Subconjunto central de 2.496 clips, red completa | 17 clips elevados no detectados y 4 diferidos |
| Subconjunto central de 2.496 clips, red local | 22 clips elevados no detectados y 4 diferidos |
| Mezcla ponderada seleccionada por validacion | 19 clips elevados no detectados antes del filtrado de calidad |
| Overhead de revision del flujo emparejado | 34 revisiones humanas adicionales sobre las 8 previas |
| Grabaciones de Colorado State (mismo ensayo) | Ambas rutas marcaron 6/6 clips de liberacion; el modelo amplio previo marco 3/6 posteriores a cierre; la decision conjunta marco 1 y pidio revision en 2 |
| Segunda coleccion de equipos (65 regiones) | 56 banderas conjuntas, 9 revisiones, 8 centros fuera de margen, 1 desacuerdo entre modelos, 57/57 regiones con geometria aceptada superaron el umbral local |
| Replay en CPU | 135/135 coincidencias; 130 entradas congeladas, de bajo rango, mal formadas o ancla invalida a revision |
| Jitter de 8 y 16 px en cuatro direcciones | Clips elevados restantes como reference-like: 4 a 5; peticiones de revision de bajo flujo: 1 a 5 |

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican parametros ni huella de memoria).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: repositorio PyTorch con entorno Python 3.12 aislado, dependencias de `requirements.txt` y PyArrow; requiere FFmpeg y FFprobe en PATH; CLI `dual.py` y scripts `test_policy.py` y `verify.py`. Se documenta replay en CPU (135 comparaciones) sin requisito GPU.
- Latencia y throughput: no disponible. La entrada es video estacionario de 320x240 en escala de grises a 8 muestras/s, con clips de cinco segundos y 40 fotogramas reales por decision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GasVid local motion (este) | no disponible | no aplica (video de 5 s) | Tablas propias de la seccion anterior | cc-by-4.0 | Repositorio HF PyTorch, 0 descargas |
| GasVid wide model (gasvid-coherence) | no disponible | no aplica | 3/6 clips posteriores a cierre en el ensayo de Colorado State | no disponible en la informacion | Referenciado por el autor |
| Alternativas de deteccion de fugas de metano con OGI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de terceros con parametros, contexto o benchmarks publicos equiparables.

## Limitaciones y advertencias

- Restriccion explicita del autor: solo evaluacion offline. Este lanzamiento no debe ser la base de una autorizacion automatica ni de una alarma; una revision es un caso sin resolver con coste real y resultado desconocido.
- Las puntuaciones de confianza son puntuaciones de movimiento sin calibrar.
- El enrutamiento a revision humana se duplica respecto al flujo previo: 34 revisiones adicionales frente a las 8 anteriores, con menor cobertura de marcado automatico de clips elevados.
- El caso de Colorado State es un fallo diagnostico documentado: vistas consecutivas correlacionadas de la misma prueba y un horario que no puede establecer el cierre total del gas; dos grabaciones del mismo ensayo inflan la aparente consistencia.
- Transferencia limitada: en la segunda coleccion de equipos, 57 de 57 regiones con geometria aceptada superaron el umbral local, lo que impide generalizar a equipos nuevos sin revalidacion.
- El registro a 18,6 m en el caso MOV_1472 excede el rango descrito en el articulo de referencia; no se dispone de telemetria simultanea de valvula.
- La red local no es sustituta de la red amplia: en el subconjunto central de 2.496 clips falla mas (22 frente a 17) y no debe omitirse la rama previa.
- El jitter de 8 y 16 pixeles cambia las peticiones de revision de 1 a 5, lo que indica sensibilidad al punto de registro del equipo.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero las advertencias del autor sobre uso no automatico siguen aplicando en produccion.
- El repositorio se publica con 0 descargas y 0 likes y tamano de 0,0 GB; la reproducibilidad depende de pesos y peliculas autorizadas no incluidas en el repo (se mencionan seis ficheros seed activos y un subdirectorio previo).
- La longitud de las ventanas (5 s) y la rejilla de presentacion impiden, segun el autor, usar el sistema para resolver eventos con resolucion temporal mas fina que la del clip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dardan-robotics/gasvid-local-motion
- Dataset de revision de fuentes y cola de etiquetas: https://huggingface.co/datasets/dardan-robotics/gasvid-source-audit
- Dataset de ventanas de camara: https://huggingface.co/datasets/dardan-robotics/gasvid-camera-windows
- Dataset de coleccion de equipos (VOC IR leak): https://huggingface.co/datasets/dardan-robotics/voc-irleak-equipment-review
- Modelo previo (wide model): https://huggingface.co/dardan-robotics/gasvid-coherence
- Observaciones emparejadas: `evaluation/paired.parquet` (en el repositorio del modelo)
- Eventos retardados: `evaluation/onset.json` (en el repositorio del modelo)
- Resumen de estrés de camara: `evaluation/summary.json`
- Barridos de registro: `evaluation/jitter.parquet`
- Replay en CPU: `cpu.json`
- Pruebas de politica: `test_policy.py`
