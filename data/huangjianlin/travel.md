# HuangJianlin/Travel

## Resumen

Travel es un sistema multimodal de investigacion desarrollado por Huang Jianlin (London Metropolitan University) como artefacto de su tesis de MSc en Inteligencia Artificial, con fecha de diciembre de 2026. No es un modelo de lenguaje en sentido estricto, sino un pipeline completo que transforma un video de viaje de Singapur (en ingles o chino) en un itinerario dia a dia con rutas medidas en transporte publico. Combina reconocimiento de voz (faster-whisper), OCR (PaddleOCR), reconocimiento de entidades nombradas con dos modelos (GLiNER multilingue y RoBERTa chino CLUENER), una base de datos local de 179 lugares de Singapur y optimizacion de rutas mediante OR-Tools o una politica PPO con graph attention (GAT-PPO).

El repositorio tiene un tamano de 0.0 GB, 33 descargas y ninguna interaccion social, lo que refleja su naturaleza de artefacto academico mas que de modelo listo para produccion. Los pesos de los modelos de voz y NER no se incluyen en el repositorio: se descargan de sus propios repositorios de Hugging Face en el primer uso. El unico peso propio es la politica GAT-PPO (700 KB, `gat_ppo_greedy_development.pt`).

La relevancia actual es limitada fuera del ambito academico: se trata de una prueba de concepto reproducible con evaluacion preregistrada (protocolos bloqueados con SHA-256) que demuestra mejoras medibles en extraccion de lugares e itinerarios, pero restringida a Singapur, a dos idiomas y a videos de viaje. Es util como referencia metodologica para pipelines multimodales de extraccion de informacion y para investigacion en optimizacion de rutas con aprendizaje por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: faster-whisper (ASR), PaddleOCR, GLiNER multilingue, RoBERTa chino CLUENER, GAT-PPO (graph attention + PPO) y OR-Tools |
| Parametros totales | no disponible (no se publican los pesos de los componentes; la politica GAT-PPO ocupa 700 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT (codigo del repositorio); datos, modelos y librerias de terceros segun NOTICE.md |
| Formato de pesos | `.pt` (PyTorch) para GAT-PPO; los pesos de ASR y NER se descargan de sus repositorios de Hugging Face |

## Arquitectura y entrenamiento

El sistema es un pipeline de seis etapas: (1) extraccion de audio y fotogramas del video subido; (2) reconocimiento de voz con faster-whisper y OCR con PaddleOCR, con fusion de ambas fuentes y conservacion de lugares solo presentes en subtitulos cuando un titulo corto los nombra; (3) deteccion de toponimos con GLiNER multilingue y RoBERTa chino CLUENER, filtrando para quedarse solo con lugares recomendados por el creador (excluyendo lugares omitidos, consejos de zona de alojamiento y referencias posteriores); (4) emparejamiento con una base local de 179 lugares de Singapur; (5) reconstruccion de los dias y el orden del creador, calculo de una matriz de tiempos de viaje en transporte publico con la API OneMap Routing y ordenacion de cada dia con OR-Tools o con la politica GAT-PPO entrenada con PPO; (6) visualizacion del itinerario y las rutas en un mapa MapLibre.

La politica GAT-PPO se entreno con aprendizaje por refuerzo (PPO) sobre grafos de lugares, con dias de dos a cinco paradas. La evaluacion se realizo con estudios preregistrados: protocolos, reglas de elegibilidad, tamanos de muestra y reglas de decision bloqueados con hashes SHA-256 antes de recoger los datos nuevos de cada estudio. Los efectos se reportan como medias entre videos (uno por creador) con intervalos de confianza bootstrap del 95% agrupados por creador y pruebas de sign-flip unilaterales. Todo el sistema, excepto las consultas de tiempos de viaje a OneMap y las teselas del mapa, se ejecuta localmente.

## Capacidades

- Extraccion de lugares a partir de video: combina ASR (faster-whisper) y OCR (PaddleOCR) para recuperar toponimos mencionados o mostrados en pantalla.
- Reconocimiento de entidades nombradas multilingue (ingles y chino) con GLiNER y RoBERTa CLUENER.
- Filtrado de recomendaciones: distingue lugares recomendados por el creador de lugares omitidos, consejos de alojamiento y referencias posteriores.
- Generacion de itinerarios dia a dia a partir del orden reconstruido del creador.
- Optimizacion de rutas con OR-Tools y con una politica GAT-PPO entrenada con PPO.
- Calculo de tiempos de viaje en transporte publico mediante la API OneMap Routing.
- Visualizacion geoespacial con MapLibre sobre teselas de OpenStreetMap.
- Editor de rutas personalizado en la interfaz web.
- Procesamiento local de todo el pipeline salvo las consultas de rutas y las teselas del mapa.

## Casos de uso

- Planificacion de itinerarios a partir de videos de viaje: el sistema ingiere un video de Singapur en ingles o chino y devuelve un itinerario dia a dia con los lugares que el creador recomienda, util para agencias o creadores de contenido que quieran convertir material audiovisual en guias estructuradas.
- Extraccion de lugares recomendados de contenido audiovisual: el pipeline de ASR + OCR + NER permite recuperar toponimos de videos sin transcripcion manual, aprovechable en catalogacion de contenido turistico.
- Optimizacion de rutas urbanas en transporte publico: OR-Tools reduce el tiempo de viaje aproximadamente un 11% en rutas de ida y vuelta y un 8.7% en rutas abiertas, adecuado para generar ordenaciones eficientes de paradas diarias.
- Investigacion en aprendizaje por refuerzo aplicado a rutas: la politica GAT-PPO y los protocolos preregistrados sirven como referencia reproducible para comparar heuristicas clasicas (OR-Tools) frente a politicas aprendidas.
- Evaluacion de sistemas multimodales de extraccion de informacion: los seis estudios con intervalos bootstrap y pruebas de sign-flip ofrecen un marco metodologico replicable para medir fusion de modalidades (voz + OCR) y NER.
- Prototipado de asistentes de viaje locales: al ejecutarse casi por completo en local, el sistema puede desplegarse en entornos con requisitos de privacidad para procesar videos sin enviarlos a servicios externos.
- Docencia y demostraciones de pipelines multimodales: el repositorio incluye 481 tests de pytest y documentacion tecnica fechada, lo que facilita su uso como material didactico.

## Benchmarks y rendimiento

| Estudio | Resultado | Decision |
|---|---|---|
| H1: subtitulos de tarjetas de titulo filtrados + voz frente a voz sola, 74 videos nuevos en ingles y chino | F1 frente a lugares listados por el creador 0.535 → 0.594 (+0.059, IC 95% 0.031 a 0.092) | Soportado |
| H2: GAT-PPO frente al orden del creador, 21 videos, un hotel | reduccion media del tiempo de viaje por video del 6.11% | Soportado |
| H2 robustez: cinco hoteles, dos horas de salida | 6.63% | Soportado |
| H2 replicacion: 149 videos nuevos, orden de capitulos | 5.86% | Soportado |
| H2b: rutas abiertas que terminan en el hotel | 3.63% | Soportado |
| Refinamientos del sistema posteriores al estudio, 31 videos nuevos | no significativo (p = 0.23) | No soportado |

OR-Tools redujo el tiempo de viaje aproximadamente un 11% (rutas de ida y vuelta) y un 8.7% (rutas abiertas), por lo que el sistema recomienda la ruta de OR-Tools y muestra GAT-PPO solo como comparacion de investigacion. Los resultados completos de cada estudio estan en `outputs/research_evaluation/`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende de los modelos de ASR y NER descargados, no de un unico modelo de gran tamano).
- GPU recomendadas: no disponible; el sistema esta pensado para ejecutarse en local con Python 3.11 y FFmpeg, sin requisitos de GPU especificados en la informacion disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: servidor Flask (`server.py`) en `http://127.0.0.1:5001/`; requiere FFmpeg y una cuenta gratuita de OneMap para los tiempos de transporte publico.
- Latencia y throughput: no disponibles; la model card menciona un chequeo de tiempo de computo de GAT-PPO y OR-Tools en `h2_computation_time`, pero no se publican cifras en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (sistemas multimodales de extraccion de lugares e itinerarios a partir de video).

## Limitaciones y advertencias

- La referencia del estudio H1 es el conjunto de lugares que cada creador lista en la descripcion o capitulos del video, un proxy que puede omitir lugares recomendados o incluir lugares solo mencionados.
- Los resultados de rutas son ahorros medios en dias fijos con paradas, hotel y matriz de tiempos fijos; no se modelan horarios de apertura, duraciones de visita ni comidas.
- La base de lugares, el enrutamiento y la evaluacion cubren solo Singapur; el NER y las reglas de omision cubren solo ingles y chino.
- GAT-PPO se entreno con dias de dos a cinco lugares.
- Los tiempos de viaje dependen del servicio OneMap; las teselas del mapa provienen de servidores publicos de OpenStreetMap, no pensados para uso intensivo.
- El repositorio no incluye videos, salidas intermedias ni la tesis; los pesos de ASR y NER se descargan de terceros.
- Uso previsto academico; no hay evidencia de validacion en produccion ni datos de sesgo o alucinacion.
- La licencia MIT cubre el codigo del repositorio, pero los datos, modelos y librerias de terceros se rigen por NOTICE.md, lo que puede imponer restricciones adicionales para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/HuangJianlin/Travel
- OneMap (servicio de rutas): https://www.onemap.gov.sg/
- OpenStreetMap (teselas del mapa): https://www.openstreetmap.org/
- Repositorio de referencia del proyecto: no disponible como URL externa en la informacion proporcionada (documentacion interna en `PROJECT_README.md`, `docs/`, `NOTICE.md`, `LICENSE`, `CITATION.cff`, `SECURITY.md`, `CHANGELOG.md`)
