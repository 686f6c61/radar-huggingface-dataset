# delvek/versalit-match-analytics

## Resumen

Versalit Match-Analytics es un pipeline de analisis de futbol construido integramente desde cero por Delvek de Sousa (ingeniero de IA e investigador de la UFPA, proyecto Versalit). No emplea YOLO ni modelos preentrenados: convierte el video en eventos de una camara neuromorfica simulada (DVS), agrupa esos eventos en posiciones, clasifica cada aglomerado como jugador o ruido mediante una red neuronal de impulsos (SNN) de 595.154 parametros, mantiene la identidad de cada jugador con un filtro de Kalman escrito desde cero, separa los equipos por color de camiseta con k-means y proyecta todo a un radar 2D en metros mediante una homografia de 4 puntos.

El modelo resuelve el problema de la analitica de partidos en escenarios de recursos limitados y sin dependencia de detectores genericos: la representacion por eventos reduce drasticamente el coste computacional y la SNN actua como filtro de ruido sobre candidatos generados por agrupamiento. El repositorio incluye tambien un detector SNN experimental de extremo a extremo (estilo CenterNet, 185.603 parametros) con precision 0,85 y recall 0,31 sobre un clip fuera de su distribucion de entrenamiento.

Es relevante ahora por su enfoque neuromorfico aplicado a un dominio concreto (deportes), por la ausencia total de anotacion manual (rotulos automaticos por reglas geometricas) y por una licencia Apache-2.0 permisiva. El repositorio tiene 0,0 GB y no redistribuye los videos ni los datos derivados del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SNN convolucional (2 convoluciones + LIF + densa de 128, salida con acumulacion de potencial); detector experimental estilo CenterNet |
| Parametros totales | 595.154 (clasificador de jugador); 185.603 (detector experimental) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por eventos, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues, ingles (documentacion y etiquetas) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt: player_snn.pt, snn_detector.pt) |

## Arquitectura y entrenamiento

El pipeline se compone de cinco etapas encadenadas. Primero, un simulador DVS (src/events.py) genera eventos ON/OFF a partir del contraste en log-intensidad con referencia adaptativa, incluyendo compensacion del movimiento de camara por correlacion de fase. Segundo, los aglomerados de eventos se interpretan como posiciones candidatas. Tercero, una SNN (src/player_snn.py) clasifica cada aglomerado como jugador o ruido: dos convoluciones, neuronas LIF, capa densa de 128 unidades y salida que acumula potencial a lo largo de 10 pasos de tiempo. Cuarto, un filtro de Kalman con estado [x, y, vx, vy] y coste de color y forma asocia detecciones y mantiene identidades. Quinto, un k-means en RGB sobre el tronco de la camiseta (excluyendo el verde del cesped) separa los equipos, y una homografia de 4 puntos calibrada por archivo calib_*.json proyecta las posiciones a un campo de 105x68 metros con zonas de Voronoi y distancia recorrida por equipo.

El entrenamiento es integramente supervisado por reglas: los rotulos se generan automaticamente (jugador = dentro del campo y con proporcion de persona) sobre 43.377 aglomerados, de los que el 15% se reserva para test. No hay anotacion humana ni RLHF. El detector experimental se entrena con auto-rotulos de tres clips y se evalua en 600 fotogramas de un cuarto clip no visto. La innovacion tecnica principal es la sustitucion de un detector denso por un esquema eventos-agrupamiento-clasificacion, que explota la naturaleza dispersa de la camara de eventos.

## Capacidades

- Deteccion y localizacion de jugadores en video de futbol mediante eventos DVS simulados.
- Clasificacion binaria jugador/ruido por aglomerado de eventos (SNN de 10 pasos temporales).
- Seguimiento multiobjeto con identidad persistente mediante filtro de Kalman y coste de apariencia.
- Segmentacion de equipos por color de uniforme con k-means en RGB.
- Proyeccion a radar 2D en metros con homografia de 4 puntos y calculo de zonas de control de Voronoi.
- Estimacion de distancia recorrida por equipo.
- Detector de extremo a extremo experimental (CenterNet-style) sobre eventos, con precision 0,85 y recall 0,31.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidad de lenguaje; es un sistema de vision por eventos especifico de dominio.

## Casos de uso

- Analitica de partidos amateur: procesar grabaciones de camara fija con el pipeline completo para obtener posiciones, equipos y distancia recorrida sin infraestructura de GPU de gran escala, gracias al bajo coste de la representacion por eventos.
- Investigacion en vision neuromorfica: usar la SNN clasificadora y el detector experimental como baseline reproducible para comparar arquitecturas de impulsos en tareas de deteccion deportiva.
- Seguimiento de jugadores en retransmisiones: el filtro de Kalman con coste de color y forma mantiene identidades estables en secuencias multi-turno de oclusiones parciales, adecuado para generar estadisticas por jugador.
- Generacion de mapas de calor y zonas de control: la homografia y el calculo de Voronoi permiten producir graficos tacticos (dominio territorial) a partir de un solo video calibrado con 4 puntos.
- Docencia y prototipado: el codigo esta modularizado (events, auto_label, player_snn, tracker, teams, homography, demo_match) y todo esta escrito desde cero, lo que facilita su uso en cursos de vision por computador y aprendizaje por impulsos.
- Preprocesado para sistemas de retransmision aumentada: el radar 2D en metros puede alimentar overlays graficos o sistemas de narracion automatica que necesiten coordenadas reales de jugadores.
- Deteccion de eventos de bajo consumo en hardware neuromorfico: la naturaleza de la SNN y el flujo por eventos la hacen candidata para despliegue en chips neuromorficos, aunque el repositorio no incluye dicha integracion.

## Benchmarks y rendimiento

| Metrica | Modelo | Valor |
|---|---|---|
| Concordancia global con auto-rotulos | Clasificador SNN (595K params) | 97,1% |
| Concordancia clase jugador | Clasificador SNN | 96,8% |
| Concordancia clase ruido | Clasificador SNN | 97,4% |
| Precision | Detector SNN experimental (186K params) | 0,85 |
| Recall | Detector SNN experimental | 0,31 |

Las cifras del clasificador se miden sobre 6.506 aglomerados de test (15% de 43.377), muestreados de los auto-rotulos generados por regla; miden la reproduccion de esa regla, no la concordancia con anotacion humana. El detector experimental se evalua en 600 fotogramas de un clip fuera de su entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el clasificador SNN (595K parametros) y para el detector experimental (186K parametros); el cuello de botella es el preprocesado de video y la simulacion DVS, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien es viable en CPU para el clasificador, aunque el procesado de video completo se acelera con GPU.
- Cabe en GPU consumer: si, ampliamente (RTX 4090, RTX 3080, RTX 3060, e incluso GPUs de gama baja).
- Opciones de despliegue: PyTorch nativo (el repositorio no incluye integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo); el codigo se ejecuta con `python -m src.demo_match`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Versalit Match-Analytics | 595K (clasificador) + 186K (detector) | Eventos DVS + SNN + Kalman + k-means | Apache-2.0 | Hugging Face |
| YOLOv8 / YOLO11 (deteccion de personas) | 3M-68M | Deteccion densa en frames RGB | AGPL-3.0 / Enterprise | Ultralytics |
| ByteTrack / BoT-SORT (tracking) | no aplica (algoritmico) | Tracking multiobjeto sobre detecciones | MIT | Repositorios publicos |
| Sports analytics comerciales (p. ej. SkillCorner, Signality) | no disponible | Deteccion + tracking + calibracion de campo | Propietaria | Comercial |

La comparativa es cualitativa: no hay benchmarks comunes publicados entre Versalit y los detectores genericos. Versalit no usa modelos preentrenados y opera sobre eventos en lugar de frames, lo que reduce el coste pero limita el recall del detector experimental (0,31) frente a detectores densos entrenados a gran escala.

## Limitaciones y advertencias

- Los 97,1% de concordancia se miden contra auto-rotulos generados por regla, no contra anotacion humana; no deben interpretarse como precision real de deteccion.
- El detector de extremo a extremo tiene recall 0,31: pierde la mayoria de jugadores, especialmente los que estan parados y no generan eventos; por eso la demo usa la ruta agrupamiento + clasificador.
- Dependencia de calibracion manual: cada video requiere un archivo calib_*.json con 4 puntos imagen-campo; una calibracion incorrecta invalida el radar y las distancias.
- Sensible a condiciones de iluminacion, movimiento de camara y calidad del video; el simulador DVS es una aproximacion, no una camara de eventos real.
- No redistribuye videos ni datos derivados del entrenamiento original; el usuario debe aportar material con derechos de uso.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; su aplicacion esta acotada a vision por eventos en deportes.
- Posibles sesgos derivados de la regla de auto-etiquetado (definicion de "dentro del campo" y "proporcion de persona"), que puede excluir jugadores en bordes o con oclusiones.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida.
- Documentacion principal en portugues; el resumen en ingles cubre lo esencial pero puede no estar sincronizado con el codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-match-analytics
- Pagina del modelo con explicacion completa: https://versalit.ia.br/modelos/match-analytics.html
- Repositorio clonable: https://huggingface.co/delvek/versalit-match-analytics (git clone)
- Demo (GIF incluido en el repo): demo/match-events.gif
