# HeartMuLa/HeartMuLaGen

## Resumen

HeartMuLaGen es un modelo de generacion de audio musical texto-a-audio publicado por MuLa Labs dentro de la familia HeartMuLa, un conjunto de modelos fundacionales de musica de codigo abierto bajo licencia Apache 2.0. El modelo genera canciones completas con voces a partir de letras y etiquetas de estilo, y forma parte de un ecosistema que incluye el modelo base HeartMuLa-oss-3B, el codec de audio HeartCodec-oss y el transcriptor HeartTranscriptor-oss. Se distribuye a traves de Hugging Face con el pipeline `text-to-audio` y cuenta con 3412 descargas y 37 likes en el momento de la consulta.

La propuesta del modelo es cubrir el ciclo completo de produccion musical asistida: generar una cancion desde cero a partir de letras, crear covers y remixes, y editar pasajes concretos de una cancion existente mediante la interfaz MuLa Studio. El soporte multilingue declarado abarca chino, ingles, japones, coreano y espanol, lo que lo posiciona como una alternativa abierta a sistemas propietarios de generacion musical.

La relevancia actual del modelo radica en su licencia permisiva (Apache 2.0), que permite uso comercial y despliegue local sin dependencia de servicios en la nube, y en la existencia de un repositorio de inferencia (`heartlib`) que facilita la ejecucion en infraestructura propia. No obstante, la informacion publica disponible sobre arquitectura interna, numero de parametros y datos de entrenamiento es limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el modelo base de la familia, HeartMuLa-oss-3B, tiene 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingual, zh, en, ja, ko, es |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de HeartMuLaGen. La familia HeartMuLa se describe como un conjunto de modelos fundacionales de musica, e incluye componentes separados para la generacion (HeartMuLa-oss-3B, con 3 mil millones de parametros), la codificacion y decodificacion de audio (HeartCodec-oss) y la transcripcion (HeartTranscriptor-oss). El paper asociado (arXiv:2601.10547) es la fuente tecnica de referencia para conocer la arquitectura exacta, los datos de entrenamiento y las tecnicas de alineacion empleadas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal. Cualquier afirmacion al respecto requeriria consultar el paper.

## Capacidades

- Generacion de canciones completas con voces a partir de letras y etiquetas de estilo.
- Generacion texto-a-audio con pipeline `text-to-audio`.
- Creacion de covers y remixes de canciones existentes.
- Edicion de pasajes concretos de una cancion (funcionalidad disponible en MuLa Studio).
- Reescritura de lineas individuales de una letra (funcionalidad de la web).
- Soporte multilingue en chino, ingles, japones, coreano y espanol.
- Ejecucion local mediante el repositorio `heartlib`.
- Uso en linea sin GPU a traves de heartmula.com.

## Casos de uso

- Produccion musical asistida: un compositor introduce una letra y etiquetas de estilo para obtener una maqueta cantada completa, lo que acelera la iteracion creativa antes de entrar en estudio.
- Generacion de jingles y musica publicitaria: el modelo permite crear piezas cortas con voz en varios idiomas (en, es, zh, ja, ko) para campanas segmentadas por mercado.
- Creacion de covers y remixes: a partir de una cancion existente se pueden generar versiones alternativas, util para sellos discograficos que exploran variantes de un tema.
- Edicion de letras y lineas concretas: la funcionalidad de reescritura de lineas permite corregir o adaptar una letra sin regenerar la cancion completa, lo que reduce el coste computacional.
- Contenido para creadores y plataformas de video: generacion de musica original libre de reclamaciones de derechos para videos, podcasts y streams, gracias a la licencia Apache 2.0.
- Localizacion de canciones: adaptar una misma melodia o estilo a letras en distintos idiomas soportados para mercados internacionales.
- Prototipado rapido en investigacion musical: uso del modelo y de `heartlib` en entornos academicos para experimentar con generacion condicionada por letra y estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de la familia tiene 3B parametros, lo que sugiere que podria ejecutarse en GPUs de consumo, pero no se confirma en la model card.
- Opciones de despliegue: ejecucion local mediante el repositorio `heartlib` (https://github.com/HeartMuLa/heartlib); servicio en linea en heartmula.com sin necesidad de GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un modelo generativo de musica y voz, es plausible que herede sesgos de los datos de entrenamiento, pero no se detalla.
- Riesgo de alucinacion y de artefactos en la generacion de audio: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: solo se declaran cinco idiomas (zh, en, ja, ko, es) mas la etiqueta multilingual; no se especifica cobertura mas alla de estos.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero conviene revisar el paper y el repositorio para condiciones adicionales sobre los datos de entrenamiento.
- La ausencia de especificaciones tecnicas (parametros, contexto, cuantizacion) en la model card dificulta la planificacion de despliegues en produccion.
- El uso de voces generadas puede plantear cuestiones de derechos de imagen y voz si se imitan artistas reales; la model card no aborda esta cuestion.

## Enlaces

- Hugging Face: https://huggingface.co/HeartMuLa/HeartMuLaGen
- Repositorio GitHub: https://github.com/HeartMuLa/heartlib
- Paper: https://arxiv.org/abs/2601.10547
- Web oficial: https://heartmula.com
- Demo: https://heartmula.github.io/
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Codec de audio: https://huggingface.co/HeartMuLa/HeartCodec-oss
- Transcriptor: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
