# HuangJianlin/Travel

## Resumen

Travel es un artefacto de investigacion publicado por Huang Jianlin (London Metropolitan University) como parte de su tesis de MSc en Inteligencia Artificial, con fecha de diciembre de 2026. No es un modelo de lenguaje al uso, sino un sistema multimodal completo que transforma un video de viaje de Singapur (en ingles o chino) en un itinerario dia a dia con rutas medidas en transporte publico. El repositorio combina reconocimiento de voz (faster-whisper), OCR (PaddleOCR), dos modelos NER externos (GLiNER multilingue y Chinese RoBERTa CLUENER), una base de datos local de 179 lugares de Singapur, la API OneMap para tiempos de viaje y un planificador de rutas basado en OR-Tools o en una politica PPO con graph attention (GAT-PPO).

El componente entrenado propio es la politica GAT-PPO de optimizacion de rutas (700 KB), que reordena las paradas de cada dia para minimizar el tiempo de transporte publico. El resto del sistema es orquestacion de modelos de terceros descargados en el primer uso. El repositorio tiene un tamano de 0.0 GB porque no incluye pesos de los modelos de voz ni de NER, ni videos, ni la disertacion.

La relevancia actual es metodologica: el autor aplica un protocolo de evaluacion preregistrado con hashes SHA-256, intervalos de confianza bootstrap agrupados por creador y tests de sign-flip de una cola, algo poco habitual en artefactos de tesis. Los resultados reportados son modestos pero significativos en las hipotesis principales (H1 y H2), y el sistema recomienda en produccion la ruta de OR-Tools por superar a GAT-PPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: faster-whisper (ASR), PaddleOCR (OCR), GLiNER multilingue + Chinese RoBERTa CLUENER (NER), GAT-PPO (graph attention + PPO) para rutas, OR-Tools como planificador de referencia |
| Parametros totales | No disponible (el unico artefacto propio es la politica GAT-PPO de 700 KB; los modelos de ASR, OCR y NER son externos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (ASR, OCR, NER y reglas de descarte); la base de lugares y el routing cubren solo Singapur |
| Licencia | MIT para el codigo del repositorio; ver NOTICE.md para datos, modelos y librerias de terceros |
| Formato de pesos | `.pt` (PyTorch) para `gat_ppo_greedy_development.pt`; los pesos de ASR/OCR/NER se descargan desde sus repositorios de Hugging Face en el primer uso |

## Arquitectura y entrenamiento

El sistema es una tuberia de seis etapas: extraccion de audio y fotogramas del video subido; reconocimiento de voz con faster-whisper y OCR con PaddleOCR, con fusion de ambas fuentes (las localizaciones que solo aparecen en subtitulos se conservan unicamente si un rotulo corto tipo titulo las nombra); extraccion de toponimos con dos modelos NER y filtrado para quedarse solo con los lugares que el creador recomienda, descartando los que omite, los consejos de zona de alojamiento y las referencias posteriores; emparejamiento contra una base local de 179 lugares de Singapur; reconstruccion de los dias y del orden del creador, calculo de una matriz de tiempos de transporte publico con la API OneMap Routing y ordenacion de cada dia con OR-Tools o con la politica GAT-PPO; y visualizacion del itinerario, las rutas y sus tiempos sobre un mapa MapLibre.

El componente entrenado propio es GAT-PPO: una red de graph attention entrenada con PPO para ordenar paradas. Segun la model card, se entreno sobre dias de dos a cinco lugares. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO. La innovacion metodologica destacable es el protocolo de evaluacion preregistrado: protocolos, reglas de elegibilidad, tamanos muestrales, referencias y reglas de decision se bloquearon con hashes SHA-256 antes de recoger los datos nuevos de cada estudio, y los efectos se reportan como medias entre videos (uno por creador) con intervalos bootstrap del 95 % agrupados por creador y tests de sign-flip de una cola.

## Capacidades

- Extraccion de localizaciones a partir de video de viaje combinando ASR (faster-whisper) y OCR (PaddleOCR) con fusion de ambas fuentes.
- Reconocimiento de entidades nombradas multilingue (GLiNER) y especifico para chino (Chinese RoBERTa CLUENER).
- Filtrado de recomendaciones: distingue lugares recomendados de lugares omitidos, consejos de zona de alojamiento y referencias retrospectivas.
- Emparejamiento de toponimos contra una base de datos local de 179 lugares de Singapur con puntos de routing y horarios de apertura.
- Reconstruccion del orden de visitas del creador y generacion de itinerarios dia a dia.
- Calculo de matrices de tiempos de viaje en transporte publico mediante la API OneMap Routing.
- Optimizacion de rutas con OR-Tools y con la politica GAT-PPO (comparacion de investigacion).
- Visualizacion interactiva en mapa MapLibre con rutas y tiempos, y editor de rutas personalizadas.
- Procesamiento local de todo el pipeline salvo las consultas de tiempos a OneMap y las teselas del mapa.
- Interfaz web Flask con busqueda opcional de hotel y soporte de subida de `.mp4`, `.mov`, `.avi` y `.mkv`.

## Casos de uso

- Planificacion personal de viajes a Singapur a partir de videos de creadores: el sistema extrae los lugares recomendados en el video y genera un itinerario con tiempos reales de transporte publico, util para quien quiere replicar la ruta de un creador sin transcribir el video a mano.
- Investigacion sobre extraccion multimodal de entidades: sirve como banco de pruebas reproducible para medir el efecto de fusionar OCR de rotulos con ASR frente a usar solo ASR (estudio H1 con 74 videos nuevos).
- Evaluacion de politicas de optimizacion de rutas: la politica GAT-PPO y su comparacion con OR-Tools permiten estudiar el rendimiento de RL con graph attention frente a solvers clasicos en problemas de ordenacion de paradas con dos a cinco lugares.
- Reproduccion de estudios preregistrados: los scripts en `experiments/` y los ficheros de bloqueo en `data/evaluation/` permiten replicar los analisis estadisticos con intervalos bootstrap agrupados por creador.
- Docencia en sistemas multimodales: el pipeline completo (ASR, OCR, NER, matching, routing, visualizacion) es un ejemplo didactico de integracion de modelos de terceros con orquestacion propia y tests automatizados (483 tests con pytest).
- Prototipado de asistentes de viaje con restricciones geograficas: la base de 179 lugares y los horarios de apertura permiten construir demostradores de recomendacion acotados a Singapur.
- Analisis de contenido de creadores de viajes: permite comparar la ruta efectivamente recorrida con la ruta optimizada y cuantificar el ahorro de tiempo (6,11 % de media por video en el estudio H2).

## Benchmarks y rendimiento

Resultados de los estudios preregistrados reportados en la model card:

| Estudio | Resultado | Decision |
|---|---|---|
| H1: subtitulos de rotulos filtrados + voz frente a voz sola, 74 videos nuevos en ingles y chino | F1 contra lugares listados por el creador: 0,535 → 0,594 (+0,059; IC 95 % 0,031 a 0,092) | Soportada |
| H2: GAT-PPO frente al orden del creador, 21 videos, un hotel | Reduccion media del tiempo de viaje por video del 6,11 % | Soportada |
| H2 robustez: cinco hoteles, dos horas de salida | 6,63 % | Soportada |
| H2 replicacion: 149 videos nuevos, orden de capitulos | 5,86 % | Soportada |
| H2b: rutas abiertas que terminan en el hotel | 3,63 % | Soportada |
| Refinamientos posteriores al estudio, 31 videos nuevos | No significativo (p = 0,23) | No soportada |

OR-Tools redujo el tiempo de viaje aproximadamente un 11 % (rutas de ida y vuelta) y un 8,7 % (rutas abiertas), por lo que el sistema recomienda la ruta de OR-Tools y muestra GAT-PPO solo como comparacion de investigacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no se trata de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el pipeline carga faster-whisper, PaddleOCR, GLiNER y Chinese RoBERTa CLUENER, cuyos requisitos dependen del tamano de esos modelos externos y de la precision elegida.
- La politica GAT-PPO propia ocupa 700 KB en disco y es muy ligera en memoria; el cuello de botella esta en ASR, OCR y NER.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el perfil de los modelos externos, una GPU consumer con suficiente VRAM para faster-whisper y PaddleOCR seria suficiente, pero no se confirma en la model card.
- Opciones de despliegue: servidor Flask local (`server.py`) en el puerto 5001; requiere Python 3.11, FFmpeg y una cuenta gratuita de OneMap. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El sistema procesa videos completos en local, por lo que el tiempo depende de la duracion del video y del hardware.
- Almacenamiento: el repositorio ocupa 0.0 GB; los pesos de ASR, OCR y NER se descargan en el primer uso a `models/checkpoints/`.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada sistemas comparables de extraccion multimodal de localizaciones y generacion de itinerarios con evaluacion preregistrada. La comparacion interna mas relevante es la del propio autor entre GAT-PPO y OR-Tools:

| Metodo | Reduccion de tiempo de viaje (ida y vuelta) | Reduccion de tiempo de viaje (rutas abiertas) | Uso en el sistema |
|---|---|---|---|
| OR-Tools | ~11 % | ~8,7 % | Ruta recomendada en produccion |
| GAT-PPO | 6,11 % (H2) | 3,63 % (H2b) | Comparacion de investigacion |

## Limitaciones y advertencias

- La referencia de H1 es el conjunto de lugares que cada creador lista en la descripcion o en los capitulos del video, un proxy que puede omitir lugares recomendados o incluir lugares solo mencionados.
- Los resultados de rutas son ahorros medios en dias fijos con paradas, hotel y matriz de tiempos fijos; no se modelan horarios de apertura, duraciones de visita ni comidas.
- La base de lugares, el routing y la evaluacion cubren solo Singapur; el NER y las reglas de descarte cubren solo ingles y chino.
- GAT-PPO se entreno sobre dias de dos a cinco lugares, por lo que no se ha validado con itinerarios mas largos.
- Los tiempos de viaje dependen del servicio OneMap y las teselas del mapa proceden de los servidores publicos de OpenStreetMap, no pensados para uso intensivo.
- El uso previsto es evaluacion academica, reproduccion de los estudios de la disertacion y planificacion personal no comercial de viajes sobre videos que el usuario tenga derecho a procesar; no es un servicio de navegacion ni de reservas.
- Las sugerencias deben contrastarse con horarios oficiales y avisos de transporte.
- Riesgo de sesgo: la base de 179 lugares y los videos de evaluacion provienen de un conjunto limitado de creadores, lo que puede infrarepresentar zonas o tipos de visita.
- Riesgo de alucinacion en el sentido de falsos positivos de NER: toponimos mal reconocidos pueden emparejarse incorrectamente con lugares de la base.
- No se han publicado pesos de los modelos de ASR, OCR y NER en este repositorio; su licencia y condiciones de uso son las de sus repositorios de origen (ver NOTICE.md).
- El repositorio no incluye videos, salidas intermedias ni la disertacion, lo que limita la reproduccion completa de los estudios sin aportar datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HuangJianlin/Travel
- OneMap (servicio de routing y cuenta gratuita): https://www.onemap.gov.sg/
- faster-whisper (ASR, modelo externo): no disponible enlace directo en la informacion proporcionada
- PaddleOCR (OCR, modelo externo): no disponible enlace directo en la informacion proporcionada
- GLiNER multilingue (NER, modelo externo): no disponible enlace directo en la informacion proporcionada
- Chinese RoBERTa CLUENER (NER, modelo externo): no disponible enlace directo en la informacion proporcionada
- OR-Tools: no disponible enlace directo en la informacion proporcionada
- MapLibre: no disponible enlace directo en la informacion proporcionada
- OpenStreetMap (teselas del mapa): no disponible enlace directo en la informacion proporcionada
