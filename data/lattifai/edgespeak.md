# LattifAI/EdgeSpeak

## Resumen

EdgeSpeak es un repositorio de pesos publicado por LattifAI que aloja los ficheros de modelo que la aplicacion de escritorio y la CLI EdgeSpeak descargan bajo demanda. No se trata de un modelo unico entrenado desde cero, sino de un paquete de artefactos empaquetados para el runtime on-device de EdgeSpeak; el autor advierte explicitamente de que no estan pensados para cargarse directamente con otras librerias (por ejemplo, transformers o llama.cpp). El repositorio agrupa las piezas necesarias para transcripcion, alineamiento forzado, traduccion, sintesis de voz y una pasarela local compatible con la API de OpenAI.

La relevancia de este repositorio es practica: documenta la distribucion de un stack de IA local orientado a privacidad, que ejecuta todo el procesamiento en el equipo del usuario (macOS Apple Silicon, Windows x64 y CLI Linux x86_64) sin depender de servicios en la nube. El tamano del repositorio (57 GB) sugiere que contiene varios modelos especializados en lugar de un unico LLM generalista.

No se dispone de informacion publica sobre arquitectura, numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento. La model card es deliberadamente escueta y remite a la documentacion del producto para detalles sobre idiomas y modelos soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (se remite a https://edgespeak.com/docs/languages) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetados para el runtime propio de EdgeSpeak) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna de los modelos alojados. La model card indica unicamente que los ficheros estan empaquetados para el runtime on-device de EdgeSpeak y que no deben cargarse con otras librerias, lo que implica un formato o serializacion propietaria o adaptada. El repositorio parece contener varios componentes funcionales distintos (transcripcion, alineamiento forzado, traduccion, TTS y pasarela local), pero no se detalla si cada uno corresponde a un modelo independiente ni sus caracteristicas.

Tampoco hay datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion figura como no disponible.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) en local.
- Alineamiento forzado (forced alignment), util para generar subtitulos con marcas de tiempo precisas.
- Traduccion automatica integrada en el flujo de trabajo de la aplicacion.
- Sintesis de voz (text-to-speech).
- Pasarela local compatible con la API de OpenAI, que permite apuntar clientes existentes a un endpoint en el propio equipo.
- Ejecucion on-device en macOS (Apple Silicon), Windows x64 y Linux x86_64, sin envio de datos a la nube.
- Soporte multilingue: no se detalla la lista concreta, se remite a la documentacion del producto.
- No consta soporte explicito de tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y entrevistas con privacidad: el modelo se ejecuta en el equipo del usuario, de modo que el audio no sale del dispositivo; adecuado para entornos con requisitos de confidencialidad (legal, sanidad, sector publico).
- Generacion de subtitulos sincronizados: el alineamiento forzado permite obtener marcas de tiempo por palabra o frase para postproduccion de video.
- Traduccion de contenido audiovisual: combinando transcripcion y traduccion en un mismo pipeline local, util para doblaje o subtitulado multilingue.
- Lectura de documentos en voz alta: el componente TTS permite convertir texto en audio para accesibilidad o consumo en movilidad.
- Integracion con herramientas existentes mediante la pasarela compatible con OpenAI: los equipos pueden reutilizar SDKs y clientes ya escritos para la API de OpenAI apuntando al endpoint local, lo que reduce el esfuerzo de migracion.
- Despliegue en estaciones de trabajo sin conectividad: la CLI de Linux x86_64 permite procesar audio en servidores aislados o entornos air-gapped.
- Prototipado rapido de asistentes de voz: la combinacion de STT, traduccion y TTS en un unico paquete simplifica la construccion de demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; la aplicacion esta orientada a ejecucion en CPU/GPU integrada de equipos de escritorio (Apple Silicon y Windows x64).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: exclusivamente mediante la aplicacion de escritorio EdgeSpeak (macOS, Windows) o la CLI Linux x86_64; el autor indica que los pesos no estan pensados para cargarse con otras librerias.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio ocupa 57 GB, por lo que conviene prever ese espacio antes de la descarga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EdgeSpeak (LattifAI) | Paquete de modelos para app on-device | no disponible | no disponible | Apache 2.0 | Pesos en HF, uso via app/CLI propia |
| Whisper (OpenAI) | STT | 39M–1.55B | 30 s por ventana | MIT | Pesos abiertos, multi-runtime |
| faster-whisper (SYSTRAN) | STT optimizado | derivado de Whisper | 30 s por ventana | MIT | Pesos abiertos, CTranslate2 |
| Coqui TTS | TTS | variable | no aplica | MPL 2.0 | Pesos abiertos |

La comparativa es aproximada: EdgeSpeak no publica especificaciones que permitan una comparacion cuantitativa directa, y su propuesta de valor se basa en la integracion de varios componentes en un runtime propio mas que en un modelo aislado.

## Limitaciones y advertencias

- Los pesos estan empaquetados para el runtime de EdgeSpeak; el autor advierte de que no deben cargarse con otras librerias, lo que limita su reutilizacion fuera del ecosistema del producto.
- No se publican especificaciones tecnicas (parametros, contexto, cuantizacion), lo que dificulta evaluar su idoneidad para casos concretos.
- No hay informacion sobre sesgos, tasas de alucinacion o calidad por idioma.
- La lista de idiomas soportados no esta en la model card; hay que consultarla en la documentacion del producto.
- Aunque la licencia es Apache 2.0, el empaquetado propietario puede condicionar el uso real en produccion fuera de la aplicacion oficial.
- El repositorio ocupa 57 GB; la descarga y el almacenamiento deben planificarse.
- No se han publicado benchmarks, por lo que no es posible validar el rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LattifAI/EdgeSpeak
- Sitio web y descargas: https://edgespeak.com
- Documentacion: https://edgespeak.com/docs
- Idiomas y modelos soportados: https://edgespeak.com/docs/languages
