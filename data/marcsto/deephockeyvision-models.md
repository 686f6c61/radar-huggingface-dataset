# marcsto/deephockeyvision-models

## Resumen

DeepHockeyVision Model Suite es un conjunto de checkpoint de PyTorch en modo solo inferencia desarrollado por marcsto, junto con ensamblados de arboles en formato `.npz` libre de pickle, que conforma el motor de la pipeline de codigo abierto DeepHockeyVision. Su proposito es transformar video de retransmision de hockey de la NHL en datos estructurados de seguimiento optico: posiciones de jugadores sobre el hielo, identidades, trayectorias del disco en 2D y 3D, posesion a 10 Hz, pases, contexto de tiro y eventos de zona.

El paquete no es un modelo de lenguaje fundacional, sino una suite de nueve componentes especializados de vision por computador y analitica: calibracion de camara, deteccion de jugadores, identidad dual (apariencia y dorsal), deteccion de disco visible, inferencia de disco oculto, refinado 3D del disco y modelos de arboles para analitica de juego. El repositorio ocupa aproximadamente 0,4 GB y los checkpoints suman unos 441 MB, lo que lo hace desplegable en hardware modesto frente a modelos de vision de proposito general.

Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) a los sistemas propietarios de analitica deportiva, con pesos verificables por SHA-256 y carga estricta con `weights_only=True`, lo que reduce la superficie de ataque al cargar checkpoints de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite heterogenea: redes convolucionales y transformer espaciotemporal (EntityPuck con 5 canales DINOv2-S micro-temporal afinado), cabezas de segmentacion y regresion de camara, detectores de objetos y ensamblados de arboles GBDT |
| Parametros totales | No disponible (no se declara el numero de parametros por componente; si el tamano en disco) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; EntityPuck opera sobre ventanas temporales de 3 fotogramas para Puck y de 30 Hz uniformes para PuckTrajNet3D |
| Tipos de cuantizacion | No disponible (checkpoints de PyTorch en punto flotante; los arboles se exportan en `.npz` libre de pickle) |
| Idiomas soportados | Ingles (`en`); el modelo no es linguistico, la etiqueta se refiere a la documentacion y a la terminologia de la NHL |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints de PyTorch (inferencia, sin metadatos de entrenamiento ni rutas locales) y ensamblados `.npz` libre de pickle para los modelos de arboles |

## Arquitectura y entrenamiento

La suite esta organizada en torno a un bucketing por etapas de la pipeline. DeepHockeyVision-Camera (47,9 MB, version 1.1.0) segmenta las lineas y marcas del hielo y resuelve la pose 3D de la camara como un estudiante entrenado sobre 32 pistas durante varias temporadas, produciendo la homografia que mapea pixeles a coordenadas `(x_ft, y_ft)`. DeepHockeyVision-HomeAwayRef (59,9 MB) clasifica cada recorte en camiseta oscura, camiseta clara, oficial arbitro o persona fuera del hielo; DeepHockeyVision-GroundPoint (13,9 MB) regresa los escalares de geometria de pinhole que corrigen el paralaje de la caja delimitadora hasta el punto real de la cuchilla sobre el hielo.

La identificacion de jugadores combina dos modelos: DeepHockeyVision-Players (57,0 MB, dos ficheros) reconoce a 1.316 patinadores consolidados por apariencia aunque el dorsal este oculto, y DeepHockeyVision-Numbers (55,7 MB) lee dorsales de dos digitos (00 a 99) de forma invariante al color de la camiseta, entrenado sobre tres temporadas, para novatos, recien incorporados y traspasados. El disco se resuelve con tres modelos: Puck (7,9 MB) detecta el disco visible de forma consistente a lo largo de 3 fotogramas consecutivos y se abstiene cuando esta tapado; PuckScene (35,8 MB) estima la nube de probabilidad espacial del disco oculto a partir de la escena completa en rifas y bandas; y EntityPuck (162,0 MB, version 7.4.0, 17 ficheros) es un transformer de entidades espaciotemporal que fusiona los patinadores rastreados, recortes de movimiento de palo y cuerpo, y ambas senales del disco sobre tiempo para resolver la altura 3D (`z_ft`), la posesion a 10 Hz, los pases y las perdidas. Su diseno incluye una cabeza multi-escala 2D+T SpaceTimeGridHead (34x80), feedback bidireccional GridToEntityFeedback y un refinador de trayectoria monocular PuckTrajNet3D a 30 Hz uniformes con Pre-Lift, ray-height por mosaicos y recuperacion silenciosa selectiva.

Los componentes de arbol, DeepHockeyVision-Analytics (0,9 MB, 8 ficheros), cubren el relleno de huecos de posesion, la tipificacion de entradas de zona en 5v5 (conduccion frente a dump) y el selector de disco inferido. No se detalla en la informacion disponible el numero total de tokens, la composicion del dataset de imagenes ni el uso de tecnicas de RLHF o DPO, dado que no son aplicables a este tipo de modelos; los pesos se exportan como solo inferencia y se verifican por SHA-256 mediante `deephockeyvision models --verify`. El dataset asociado es `marcsto/deephockeyvision-games`.

## Capacidades

- Deteccion de lineas y marcas del hielo y resolucion de la pose 3D de la camara de retransmision, con homografia hacia coordenadas de pista en pies.
- Clasificacion de recortes entre camiseta oscura, camiseta clara, arbitro y persona fuera del hielo.
- Regresion del GroundPoint: punto de imagen en el hielo bajo los hombros del jugador, corrigiendo el paralaje de la caja delimitadora.
- Identificacion dual de jugadores: reconocimiento de apariencia de 1.316 patinadores y lectura de dorsales de dos digitos invariante al color de la camiseta.
- Deteccion del disco visible con puntuaciones calibradas y abstencion explicita cuando esta oculto.
- Estimacion de la ubicacion probable del disco oculto a partir de la escena completa (mapas de calor de creencia).
- Refinado de trayectoria monocular del disco en 3D, incluyendo altura del disco en vuelo (`z_ft`) y trayectoria continua a 30 Hz.
- Calificacion de posesion y control a 10 Hz, deteccion de pases y perdidas, contexto de tiro y eventos de zona.
- Analitica de juego con arboles: relleno de huecos de posesion, tipificacion de entradas de zona en 5v5 y seleccion de disco inferido.
- Capacidades linguisticas: no aplica; la etiqueta de idioma refleja la documentacion en ingles.

## Casos de uso

- Analitica de partidos de la NHL: la pipeline convierte el video de la retransmision en trayectorias `(x_ft, y_ft)` por jugador y posesion a 10 Hz, lo que permite calcular metricas agregadas de zona y control sin etiquetado manual.
- Scouting y evaluacion de jugadores: el reconocimiento de apariencia de 1.316 patinadores junto con la lectura de dorsales permite agregar eventos por jugador a lo largo de varias temporadas, incluidos novatos y recien incorporados identificados por dorsal.
- Deteccion automatica de pases y perdidas: PuckTrajNet3D y las cabezas de posesion y perdida producen una linea temporal continua de cambios de control, util para reconstruir secuencias de posesion y analizar eficiencia de transicion.
- Revision de jugadas y arbitraje asistido: la reconstruccion de la altura 3D del disco (`z_ft`) y de las coordenadas sobre el hielo permite revisar eventos cerca de la porteria y del cierre de zona con datos geometricos en pies.
- Sistemas de vision para retransmision: la calibracion de camara y la homografia permiten superponer graficos sobre el hielo (zonas, distancia a porteria, campo de vision) alineados con la perspectiva real de la camara.
- Investigacion y docencia en vision por computador: la suite sirve como banco de pruebas para seguimiento de objetos pequenos y ocultos, calibracion monocular y fusion espaciotemporal, con pesos verificables y licencia permisiva.
- Investigacion en deportes con dataset publico: el dataset de partidos de la comunidad y el explorador interactivo permiten reproducir experimentos y comparar contra los benchmarks publicados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de metricas y benchmarks de DeepHockey.com, sin incluir cifras concretas en el material proporcionado.

## Requisitos de hardware

- Huella total del repositorio: aproximadamente 0,4 GB; los checkpoints suman unos 441 MB, con EntityPuck como componente dominante (162,0 MB) y el resto por debajo de 60 MB cada uno.
- VRAM estimada: no disponible de forma explicita; por el tamano de los pesos, la suite completa cabe con holgura en una GPU de consumo, aunque la inferencia de EntityPuck con recortes de DINOv2-S a 34x80 y ventanas a 30 Hz es el componente que mas memoria y computo consume.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano de los checkpoints, una GPU de consumo tipo RTX 4090 es suficiente en terminos de memoria; para procesar partidos completos a mayor velocidad se pueden emplear A100, H100 o L40S, sin que el autor publique cifras comparativas.
- Compatibilidad con GPU de consumo: previsiblemente si, al no haber componentes de miles de millones de parametros ni cuantizacion declarada; no se especifica la VRAM minima.
- Opciones de despliegue: PyTorch en modo inferencia con `weights_only=True`; los arboles se cargan como `.npz` libre de pickle. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos; el despliegue se realiza a traves de la CLI y de la pipeline del repositorio de GitHub, con verificacion SHA-256 mediante `deephockeyvision models --verify`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de seguimiento optico de hockey ni cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo fundacional: no genera texto, codigo ni respuestas conversacionales, pese a estar alojado en un hub generalista.
- El dominio esta restringido a hockey sobre hielo de la NHL y a video de retransmision; el rendimiento fuera de ese dominio (otras ligas, camaras fijas, deportes distintos) no esta documentado.
- El dataset de entrenamiento y los datos de la composicion no se detallan en la informacion disponible, por lo que el sesgo por pista, temporada, equipo o condiciones de iluminacion no puede evaluarse.
- La identificacion de jugadores cubre 1.316 patinadores consolidados; los jugadores fuera de esa lista dependen de la lectura de dorsal, con riesgo de error cuando el numero esta oculto o deformado.
- El disco es un objeto de pocos pixeles y puede quedar oculto en rifas o bandas; Puck se abstiene en esos casos y la posicion pasa a depender de PuckScene y EntityPuck, con incertidumbre asociada que conviene propagar en analisis posteriores.
- El repositorio contiene checkpoints de terceros; aunque el autor declara exportacion solo inferencia y carga estricta con `weights_only=True`, se recomienda verificar SHA-256 antes de cargarlos en produccion.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantias; no se especifican restricciones adicionales sobre los datos ni sobre las imagenes de la NHL empleadas en entrenamiento.
- No hay cifras publicadas de latencia ni de precision en el material disponible, por lo que cualquier decision de despliegue en produccion exige una evaluacion propia sobre el corpus objetivo.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/marcsto/deephockeyvision-models
- Codigo y pipeline en GitHub: https://github.com/marcsto/deephockeyvision
- Benchmarks y metricas: https://www.deephockey.com/metrics/
- Dataset de partidos de la comunidad: https://huggingface.co/datasets/marcsto/deephockeyvision-games
- Explorador interactivo del dataset: https://www.deephockey.com/dataset/
- Perfil en X / Twitter: https://x.com/marcsto
