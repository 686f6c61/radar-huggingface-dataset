# AhmedZi1/realzawy-worker

## Resumen

Realzawy Worker es un componente de infraestructura publicado en Hugging Face Spaces bajo el identificador `AhmedZi1/realzawy-worker`. No se trata de un modelo de pesos: el repositorio ocupa 0.0 GB y la model card describe un servicio FastAPI desplegado como Space con SDK Docker en el puerto 7860, que actua como backend de CPU del estudio web alojado en https://mihrab-studio.surge.sh/.

El worker cubre las tareas de composicion de video que no requieren GPU: compone reels con FFmpeg (capas, subtitulos, bordes y audio) mediante `POST /render-json`, expone listados de recitadores coranicos (`GET /quran/reciters`) con dos fuentes distintas (mp3quran para suras completas y alquran.cloud para versos individuales) y resuelve rangos de suras, versos, juz o hizb a versos con audio y texto (`GET /quran/ayahs`). Para las capas de recitacion, descarga cada verso, mide su duracion real, concatena, mezcla el audio y sincroniza los subtitulos a partir de esas duraciones medidas.

Su relevancia es limitada fuera del proyecto concreto para el que se publica: no hay pesos, ni arquitectura de red neuronal, ni datos de entrenamiento. Quien busque un modelo de IA encontrara aqui un microservicio de procesamiento multimedia; quien necesite reproducir o auditar el pipeline del estudio encontrara una descripcion funcional de la mitad CPU del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA: es un servicio FastAPI con FFmpeg) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0.0 GB sin pesos) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | AhmedZi1/realzawy-worker |
| Autor | AhmedZi1 |
| SDK del Space | docker |
| Puerto de la aplicacion | 7860 |
| Pipeline declarado | no disponible |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-31 |
| Ultima actualizacion | 2026-12-31 |
| Tamano del repositorio | 0.0 GB |
| Etiquetas | region:us |

## Arquitectura y entrenamiento

No hay arquitectura de modelo ni proceso de entrenamiento que describir. El componente es un servidor FastAPI que orquesta utilidades de procesamiento de audio y video. La composicion de video se delega en FFmpeg, con soporte declarado para capas, subtitulos, bordes y audio, invocada a traves del endpoint `POST /render-json`.

La parte especifica del dominio es la gestion de recitacion coranica. El worker consulta dos APIs externas: mp3quran para audio de suras completas y alquran.cloud para audio y texto por verso. El endpoint `GET /quran/ayahs` resuelve consultas por sura, rango de versos, juz o hizb al conjunto de versos correspondiente. En las capas de recitacion, el pipeline descarga cada verso, mide su duracion real, concatena el audio, mezcla las pistas y calcula los tiempos de los subtitulos a partir de esas duraciones medidas, en lugar de estimarlos. La model card indica explicitamente que los renders con modelo en GPU no se sirven desde este worker.

## Capacidades

- Composicion de reels mediante FFmpeg a traves de `POST /render-json`, con capas, subtitulos, bordes y audio.
- Listado de recitadores coranicos mediante `GET /quran/reciters`, con dos fuentes: mp3quran (sura completa) y alquran.cloud (verso a verso).
- Resolucion de consultas coranicas por sura, rango de ayahs, juz o hizb mediante `GET /quran/ayahs`, devolviendo versos con audio y texto.
- Construccion de capas de recitacion: descarga por verso, medicion de duracion real, concatenacion, mezcla de audio y sincronizacion de subtitulos.
- Ejecucion sin GPU: todas las funciones declaradas operan en CPU.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingueismo. Los renders que requieren modelo en GPU quedan fuera del alcance de este worker.

## Casos de uso

- Generacion de reels coranicos con recitacion sincronizada: el worker descarga cada verso desde alquran.cloud, mide la duracion real del audio, concatena los fragmentos y temporiza los subtitulos sobre esas duraciones, lo que evita el desfase tipico de usar duraciones estimadas.
- Composicion de videos con capas y rotulos via FFmpeg: el cliente envia un JSON a `POST /render-json` describiendo capas, subtitulos, bordes y pistas de audio, y el worker produce el render final en CPU sin necesidad de GPU.
- Catalogos de recitadores para interfaces de seleccion: `GET /quran/reciters` devuelve listados de recitadores de dos fuentes distintas, util para poblar selectores en una aplicacion de escucha o de creacion de contenido.
- Recorte de pasajes por juz o hizb: `GET /quran/ayahs` resuelve una consulta por juz o hizb al conjunto exacto de ayahs con texto y audio, adecuado para generar clips tematicos o series de episodios.
- Backend de un editor web de video: el estudio alojado en mihrab-studio.surge.sh delega en este worker la mitad CPU del procesado, de modo que el editor puede ofrecer previsualizaciones y renders basicos aunque el usuario no tenga GPU.
- Automatizacion de publicacion de clips: un script programado puede invocar el render de un reel con un recitador y un rango de versos concretos y publicar el resultado, aprovechando que el servicio no consume GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no existen metricas como MMLU, HumanEval o GSM8K aplicables. La model card no aporta medidas de latencia ni de throughput del worker.

## Requisitos de hardware

- VRAM: no aplica. El worker se declara explicitamente como mitad CPU y no sirve renders con modelo en GPU.
- GPU: no recomendada ni necesaria; la model card indica que funciona sin GPU.
- GPU de consumo: innecesaria. El cuello de botella esperable es CPU (FFmpeg) y ancho de banda durante la descarga de audio de los recitadores.
- Despliegue: Space de Hugging Face con SDK Docker, escuchando en el puerto 7860; la model card no menciona otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican.
- Latencia y throughput: no disponibles. No se publican tiempos de render ni de resolucion de versos.

## Comparativa con modelos similares

No disponible. No hay en la informacion proporcionada modelos comparables, y el componente no es un modelo de lenguaje o multimodal sino un servicio FastAPI de composicion multimedia. Una comparativa con modelos de pesos de la misma categoria carece de sentido; la unica referencia funcional que da la model card es la otra mitad del sistema (los renders con modelo en GPU que este worker no sirve).

## Limitaciones y advertencias

- El repositorio ocupa 0.0 GB y no contiene pesos; no puede usarse como modelo para inferencia de texto, codigo o vision.
- No tiene licencia declarada, por lo que no se puede asumir ningun termino de uso comercial o redistribucion.
- No declara idiomas soportados; el dominio funcional descrito es la recitacion coranica en arabe, pero no se especifica cobertura linguistica formal.
- No se sirven renders con modelo en GPU: cualquier flujo que los requiera fallara o debera resolverse en otro componente.
- Depende de servicios externos (mp3quran y alquran.cloud) y sus APIs pueden imponer limites de peticiones o sufrir cambios que afecten a los endpoints `GET /quran/reciters` y `GET /quran/ayahs`.
- La descarga por verso de audio para generar subtitulos sincronizados implica numerosas peticiones y puede degradar la latencia en pasajes largos.
- Sin pipeline ni documentacion de API publicada (esquemas de entrada y salida de `POST /render-json`), la integracion requiere inspeccionar el codigo del Space.
- Sin benchmarks, sin pruebas de carga y sin historial de versiones publico (el repositorio solo registra actividad el 2026-12-31): la fiabilidad en produccion no esta respaldada por datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AhmedZi1/realzawy-worker
- Estudio que consume el worker: https://mihrab-studio.surge.sh/
- APIs externas referenciadas en la model card: mp3quran (audio de sura completa) y alquran.cloud (audio y texto por verso); no se proporcionan URL directas.
