# Allinsama/desert-ant-labs__clear

## Resumen
Clear es un modelo de mejora de voz (speech enhancement) orientado a la inferencia en dispositivo, desarrollado por Desert Ant Labs y distribuido a traves del repositorio `Allinsama/desert-ant-labs__clear` en Hugging Face. Resuelve un problema concreto: convertir grabaciones de voz capturadas en entornos no acondicionados (cafeterias, habitaciones sin tratamiento acustico, microfonos de movil o Bluetooth) en audio con calidad de estudio, mediante reduccion de ruido, eliminacion de reverberacion y normalizacion de sonoridad. Su pipeline declarado es `audio-to-audio` y su salida se especifica a 48 kHz.

Su relevancia actual reside en el enfoque de despliegue: los pesos se distribuyen en formatos ligeros (TFLite, ONNX, Core ML) y el SDK `desert-ant` los ejecuta en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, sin depender de servicios en la nube. El repositorio ocupa 0,2 GB, lo que indica un modelo de huella reducida, apto para dispositivos de consumo. El autor publica dos variantes con perfiles sonoros distintos, `clear-studio` y `clear-natural`, del mismo tamano y velocidad.

La licencia es propietaria de codigo disponible (`desert-ant-labs-source-available`), no abierta ni estandar, lo que condiciona cualquier uso comercial y de redistribucion. No se han publicado datos sobre arquitectura interna, numero de parametros ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-to-audio para mejora de voz; sin detalle de capas ni tipo de red en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio; no aplica ventana de tokens) |
| Tipos de cuantizacion | no disponible (se distribuyen formatos TFLite, ONNX y Core ML, sin detalle de precision numerica) |
| Idiomas soportados | no disponible |
| Licencia | `desert-ant-labs-source-available` (propietaria, codigo disponible) |
| Formato de pesos | TFLite, ONNX y Core ML; empaquetado en el SDK `desert-ant` |
| Frecuencia de muestreo de salida | 48 kHz |
| Canales | Mono por defecto; estereo opcional con una pasada de inferencia por canal (coste medido de 1,8x respecto a mono) |
| Variantes | `clear-studio` y `clear-natural` (mismo tamano y velocidad, distinto perfil sonoro) |
| Version de pesos | v0.4.1 |
| Plataformas de ejecucion | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (linux-x64, linux-arm64, darwin-arm64) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna: no se especifica si se trata de un transformer, una red convolucional, un modelo hibrido o una arquitectura generativa de audio. Tampoco se documentan el numero de parametros, la composicion del dataset de entrenamiento, el volumen de tokens o horas de audio empleadas, ni si hubo etapas de ajuste con preferencias humanas (RLHF o DPO). No se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal en el material proporcionado.

Lo que si se documenta es el comportamiento funcional y el pipeline de despliegue. Clear actua como un procesador de audio que reduce ruido de fondo (HVAC, teclas, roces de raton, golpes al microfono, zumbido de red, ventiladores de portatil, ambiente de cafeteria), elimina la reverberacion de habitaciones sin tratar y realza los medios-graves para acercar la voz al resultado de un microfono de proximidad. El SDK aplica mastering conjunto entre canales con una unica ganancia y un unico limitador, y expone mediciones de verdadero pico (`measuredTruePeakDBFS`) y de sonoridad LUFS, con presets como el de Spotify. La arquitectura de ejecucion combina Core ML en dispositivos Apple y los denominados Ant Kernels en Android, Linux, Windows y navegador.

## Capacidades
- Reduccion de ruido (denoising): elimina ruido estacionario y no estacionario de fondo en grabaciones de voz.
- Eliminacion de reverberacion (dereverberation): suprime el eco de habitaciones sin tratamiento acustico sin anadir reverberacion propia.
- Normalizacion de sonoridad: ajusta la sonoridad perceptual a un objetivo configurable (por ejemplo, preset de Spotify) y controla el verdadero pico de la senal.
- Realce tonal de voz: eleva los medios-graves para que la voz no suene distante ni delgada, sin picos duros en consonantes sibilantes (S, T, F).
- Preservacion de textura vocal: mantiene respiraciones, plosivas y detalles de la voz, sin artefactos de bombeo ni ruido musical.
- Procesamiento en memoria: API para mejorar audio desde bytes y devolver WAV.
- Salida a 48 kHz y modo mono o estereo con `channelMode: .preserve`.
- Ejecucion en dispositivo (on-device) sin nube en movil, escritorio, navegador y Node.
- Instrumentacion de rendimiento: factor de tiempo real (`realtimeFactor`) y temporizaciones por fase (`phaseTimings.modelPredictSec`).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, agentes ni multilingues, por lo que no aplican a un modelo de audio-to-audio.

## Casos de uso
- Produccion de podcast en movilidad: un podcaster graba en una cafeteria o en una habitacion de hotel y Clear reduce el ruido ambiente y el eco y aplica una normalizacion de sonoridad coherente con las plataformas de distribucion (por ejemplo, el preset de Spotify), todo en el propio dispositivo sin subir el audio a la nube.
- Edicion de video para creadores: el modelo limpia la pista de voz de grabaciones con microfono de camara o Bluetooth y devuelve audio a 48 kHz listo para montaje, con control de verdadero pico para evitar saturaciones en el master.
- Aplicaciones de voz en movil (iOS y Android): integracion mediante Core ML o Ant Kernels para mejorar la entrada de microfono antes de transcripcion o de llamadas, reduciendo errores aguas abajo en reconocimiento de voz.
- Grabacion de reuniones y notas de voz: mejora de audio capturado con microfonos integrados o altavoces Bluetooth y eliminacion de zumbido y ventiladores en salas de reunion compartidas.
- Procesamiento por lotes en servidor: uso del subpath `/native` en Node (linux-x64, linux-arm64, darwin-arm64) para limpiar archivos de audio en pipelines automatizados, con medicion de `realtimeFactor` para dimensionar el throughput.
- Edicion en navegador: uso del build WebAssembly para que herramientas web de grabacion o edicion mejoren audio en el cliente sin exponer datos a servidores.
- Masterizacion estereo conservando la imagen sonora: con `channelMode: .preserve`, la voz o el audio de dos canales se procesa con una ganancia y un limitador comunes, util para podcast con dos voces grabadas en canales separados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como PESQ, STOI, SI-SDR ni evaluaciones MOS, y no aporta resultados comparativos con otros modelos. El unico dato cuantitativo de rendimiento es la mencion a un coste de 1,8x en reproduccion estereo frente a la pasada mono, medida por el propio autor.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 0,2 GB y el modelo se promociona como on-device, por lo que la huella de memoria deberia ser reducida, pero no se publica una cifra de memoria en inferencia.
- GPU recomendadas: no disponible. El despliegue declarado no se apoya en un stack GPU estandar, sino en Core ML (Apple) y Ant Kernels para el resto de plataformas.
- Ejecucion en GPU de consumo: no hay datos especificos; el modelo esta disenado para ejecutarse directamente en hardware de movil (iOS, Android) y de escritorio (macOS, Windows, Linux), no exclusivamente en GPU discretas.
- Opciones de despliegue: SDK `desert-ant` (Swift Package en version 7.1.1, artefacto Kotlin `ai.desertant:clear` con BOM 7.1.1, paquete npm `@desert-ant-labs/clear` con subpath `/native`), con pesos en TFLite, ONNX y Core ML. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no encajan con un modelo de audio-to-audio.
- Latencia y throughput estimados: no se publican cifras absolutas. El SDK expone `realtimeFactor` y `phaseTimings.modelPredictSec` para que la aplicacion mida su propio rendimiento.
- Descarga de pesos: el SDK los obtiene de Hugging Face en el primer uso y los almacena en cache.

## Comparativa con modelos similares
No se dispone de datos de otros modelos de mejora de voz en la informacion proporcionada (ni parametros, ni benchmarks, ni condiciones de licencia de alternativas), por lo que la comparativa cuantitativa no esta disponible. Los unicos elementos comparables documentados son las dos variantes internas del propio modelo:

| Variante | Tamano | Velocidad | Perfil sonoro | Licencia |
|---|---|---|---|---|
| `clear-studio` | Mismo que la variante natural (dato no cifrado) | Igual que la variante natural | Sonido de estudio | `desert-ant-labs-source-available` |
| `clear-natural` | Mismo que la variante studio (dato no cifrado) | Igual que la variante studio | Perfil natural | `desert-ant-labs-source-available` |

## Limitaciones y advertencias
- Licencia propietaria de codigo disponible (`desert-ant-labs-source-available`): no es una licencia de codigo abierto estandar y puede restringir el uso comercial, la redistribucion o el uso en productos derivados. Es imprescindible revisar los terminos en https://license.desertant.com/ antes de integrarlo en produccion.
- La informacion disponible no documenta sesgos ni comportamiento diferencial por tipo de voz, idioma, genero o acento; la ausencia de datos no implica ausencia de sesgo.
- Riesgo de artefactos de audio: la model card afirma que no introduce ruido musical, bombeo ni picos duros, pero no hay evaluaciones objetivas independientes que lo respalden.
- Idiomas y cobertura linguistica: se especifica "no disponible"; no hay lista de idiomas evaluados ni de condiciones acusticas fuera de las descritas en la documentacion.
- Rendimiento estereo: mantener dos canales duplica aproximadamente la carga de inferencia (1,8x respecto a mono), lo que afecta a dispositivos con presupuesto de computo ajustado.
- Dependencia del SDK: el uso del modelo esta ligado a la libreria `desert-ant` (version 7.1.1 en los ejemplos), sin documentarse una via de inferencia autonoma con los formatos TFLite u ONNX.
- Descarga en primer uso: el SDK descarga los pesos de Hugging Face y los cachea; en entornos sin red o con almacenamiento limitado hay que prever este paso.
- Estado del repositorio: el modelo registra 0 descargas y 0 me gusta en la fecha de publicacion, por lo que no hay senales publicas de adopcion ni de validacion por parte de la comunidad.
- Metadatos incompletos: no hay datos de parametros, contexto, cuantizacion, arquitectura ni benchmarks, lo que limita la evaluacion tecnica previa a su adopcion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Allinsama/desert-ant-labs__clear
- Pesos v0.4.1: https://huggingface.co/desert-ant-labs/clear/tree/v0.4.1
- Demo: https://desertant.com/models/clear/
- Licencia: https://license.desertant.com/
- SDK core (repositorio): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion de requisitos del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript y TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descargas y cache de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/clear.md
