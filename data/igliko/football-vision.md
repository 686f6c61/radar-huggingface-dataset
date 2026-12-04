# igliko/football-vision

## Resumen

Football Vision es un prototipo de análisis de vídeo para partidos de fútbol amateur publicado por el usuario igliko en Hugging Face. No se trata de un modelo de lenguaje, sino de una aplicación de visión por computador que combina detección de objetos y seguimiento multiobjeto (YOLO + BoT-SORT) para identificar jugadores y balón en un clip corto, separar a los jugadores en dos equipos por el color de la camiseta y estimar de forma aproximada la posesión del balón.

El sistema se distribuye como una aplicación Gradio que procesa un vídeo de entrada y genera un vídeo anotado, un fichero `detections.csv` con las detecciones por fotograma y un `summary.json` con el resumen de la posesión. Utiliza los pesos `yolo26n.pt` de Ultralytics, que se descargan automáticamente en el primer arranque, y una máscara de césped verde para descartar a personas fuera del terreno de juego (espectadores, banquillos).

Es relevante ahora porque ejemplifica el patrón de "modelo como componente de una aplicación" en el ecosistema open source: un pipeline de visión deportiva de bajo coste, ejecutable en local, orientado a prototipado rápido en analítica de fútbol amateur. El autor lo presenta explícitamente como MVP, sin estadísticas oficiales ni métricas avanzadas (pases, tiros o xG).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión: detección YOLO (Ultralytics, pesos `yolo26n.pt`) + seguimiento multiobjeto BoT-SORT + clasificador de equipos por color de camiseta + máscara de césped |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión por computador; procesa clips de 10-30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (interfaz Gradio; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics YOLO; `yolo26n.pt` descargado automáticamente) |

## Arquitectura y entrenamiento

El sistema no es un modelo único entrenado de extremo a extremo, sino una composición de componentes. La detección de jugadores y balón se apoya en un modelo YOLO de Ultralytics (pesos `yolo26n.pt`), sobre el que se aplica BoT-SORT para asignar identificadores temporales de seguimiento a cada objeto a lo largo de los fotogramas. La clasificación de equipos se realiza en `fv/vision.py` a partir del color de la camiseta, y la lógica de propietario del balón estima la posesión por proximidad del balón a cada jugador. La máscara de césped de `fv/pitch.py` filtra a las personas que no están sobre el terreno.

No se dispone de información sobre el dataset de entrenamiento del detector, el número de tokens (no aplica), ni si hubo ajuste fino específico para fútbol. El autor no documenta innovaciones técnicas más allá de la combinación de detección, seguimiento y heurísticas de color y proximidad. No se menciona RLHF, DPO ni técnicas de alineación, por tratarse de un pipeline de visión.

## Capacidades

- Detección de jugadores y del balón en vídeo de partidos de fútbol.
- Seguimiento multiobjeto con BoT-SORT, con identificadores temporales por jugador.
- Clasificación de jugadores en dos equipos según el color de la camiseta.
- Filtrado de personas fuera del terreno de juego mediante máscara de césped verde.
- Estimación aproximada de posesión del balón por proximidad.
- Generación de vídeo anotado, `detections.csv` y `summary.json` como salidas.
- Interfaz Gradio local en `http://127.0.0.1:7860`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Análisis rápido de clips de fútbol amateur: subir un vídeo de 10-30 segundos a la app Gradio y obtener un vídeo anotado con jugadores y balón marcados, útil para revisión informal de jugadas.
- Etiquetado asistido de vídeo deportivo: el `detections.csv` generado sirve como punto de partida para anotar posiciones de jugadores y balón antes de un etiquetado manual más fino.
- Seguimiento de posesión aproximada en entrenamientos: la estimación por proximidad permite obtener una métrica rudimentaria de dominio del balón en sesiones cortas, sin pretensión estadística oficial.
- Segmentación de equipos por color: la clasificación por camiseta facilita separar visualmente a los dos equipos en el vídeo anotado para análisis táctico básico.
- Prototipado de pipelines de visión deportiva: el código modular (`analyzer.py`, `vision.py`, `pitch.py`) sirve como base para desarrolladores que quieran extenderlo con pases, tiros o xG.
- Filtrado de ruido en grabaciones de grada: la máscara de césped descarta espectadores y banquillos, lo que reduce falsos positivos en clips grabados desde fuera del campo.
- Docencia y demos de visión por computador: ejemplo didáctico de combinación de YOLO, BoT-SORT y heurísticas de color en una aplicación Gradio ejecutable en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al usar pesos `yolo26n.pt` (variante "n", la más ligera de la familia YOLO), la huella de memoria es reducida y probablemente cabe en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El autor solo indica que en CPU el procesamiento es lento y recomienda clips de 10-30 segundos.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño "n" del detector, pero sin confirmación del autor.
- Opciones de despliegue: aplicación Gradio local (`python app.py`), con dependencias en `requirements.txt` y ffmpeg para vídeo reproducible en navegador. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles. El autor advierte de lentitud en CPU sin dar cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Detección | Seguimiento | Clasificación de equipos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Football Vision (igliko) | Pipeline YOLO + BoT-SORT | Sí | Sí (BoT-SORT) | Sí (color de camiseta) | AGPL-3.0 | Hugging Face |
| YOLO (Ultralytics) | Detector de objetos | Sí | No (requiere integración) | No | AGPL-3.0 | Hugging Face / GitHub |
| BoT-SORT | Seguidor multiobjeto | No | Sí | No | no disponible | Repositorio académico |
| Alternativas de analítica deportiva open source | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Prototipo declarado por el autor: no produce estadísticas oficiales y no incluye pases, tiros ni xG.
- Los identificadores de seguimiento son temporales; la identidad de un jugador puede cambiar entre fotogramas.
- El balón, al ser pequeño, se pierde con frecuencia en la detección.
- En CPU el procesamiento es lento; se recomienda usar clips de 10-30 segundos.
- La clasificación de equipos depende del color de la camiseta y puede fallar con equipaciones similares o condiciones de iluminación adversas.
- La estimación de posesión es aproximada, basada en proximidad del balón, no en control real del mismo.
- Licencia AGPL-3.0, heredada de Ultralytics YOLO: impone obligaciones de copyleft para uso en red y debe revisarse antes de un uso comercial.
- No se documentan sesgos, riesgos de alucinación (no aplica a visión) ni limitaciones de idioma.
- No hay información sobre el dataset de entrenamiento ni sobre el ajuste del detector al dominio del fútbol.

## Enlaces

- Hugging Face: https://huggingface.co/igliko/football-vision
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- BoT-SORT: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
