# desert-ant-labs/who

## Resumen

Who es un modelo de diarización de hablantes (speaker diarization) desarrollado por Desert Ant Labs, orientado a la ejecución en dispositivo (on-device) en plataformas Apple, Android, Linux, Windows, navegador y Node. Su función es etiquetar quién habla en cada momento de un audio o vídeo, devolviendo turnos por persona con marcas de tiempo de inicio y fin, numerando a los hablantes en orden de primera aparición y marcando solapamientos cuando dos personas hablan a la vez.

El modelo se distribuye como SDK multiplataforma (Swift, Kotlin, JavaScript/TypeScript) con 32 MB de pesos en 8 bits y ficheros de soporte; en Apple se ejecuta sobre el Neural Engine mediante Core ML, y en el resto de plataformas sobre los Ant Kernels propios (con soporte ONNX). El repositorio de Hugging Face ocupa 0,4 GB y la librería declarada es litert.

Su relevancia actual radica en que resuelve diarización de alta calidad sin depender de la nube: procesa secciones de cinco minutos en una sola pasada, empareja voces entre secciones y admite grabaciones de cualquier longitud, con un coste declarado de 19 ms por minuto de audio en un iPhone 18 Pro. Está en estado beta y su licencia es source-available, no open source clásica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de diarizacion de hablantes; ejecucion via Core ML y Ant Kernels/ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa secciones de 5 minutos en una pasada y empareja voces entre secciones; admite audio de cualquier longitud) |
| Tipos de cuantizacion | pesos en 8 bits (32 MB descargados por el SDK) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | desert-ant-labs-source-available (licencia "other", enlace: https://license.desertant.com/) |
| Formato de pesos | Core ML (Apple), ONNX / Ant Kernels (resto de plataformas); libreria declarada: litert |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion ni numero de parametros). Lo que si se documenta es el esquema de ejecucion: en Apple se compilan cinco programas Core ML en el dispositivo y se ejecuta sobre el Neural Engine; en Android, Linux, Windows y navegador se usan los Ant Kernels; en Node se emplea Core ML en macOS y los Ant Kernels en Linux. El SDK descarga 32 MB de pesos en 8 bits junto con ficheros auxiliares.

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de tokens o muestras, ni si hubo etapas de ajuste fino o refuerzo. La unica informacion de evaluacion son las metricas de Diarization Error Rate (DER) declaradas por el autor en el model-index sobre distintos conjuntos de test (AMI, VoxConverse, NOTSOFAR-1, Earnings-21, DiPCo y CHiME-6), todas marcadas como no verificadas.

## Capacidades

- Diarizacion de hablantes con marcas de tiempo: devuelve turnos con `speaker`, `start` y `end` en segundos.
- Numeracion de hablantes en orden de primera aparicion (0, 1, 2, ...).
- Deteccion de solapamientos: cuando dos personas hablan a la vez, marca a ambas.
- Procesamiento de audio de cualquier longitud mediante secciones de cinco minutos y emparejamiento de voces entre secciones.
- Entrada flexible: rutas de fichero o muestras mono decodificadas a cualquier frecuencia de muestreo (por ejemplo, 48 kHz o 16 kHz).
- Ejecucion on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- SDK con APIs en Swift, Kotlin y JavaScript/TypeScript.
- No se documentan capacidades de generacion de texto, vision, tool calling ni agentes; el modelo es exclusivamente de audio.

## Casos de uso

- Etiquetado de transcripciones por hablante: se ejecuta la diarizacion sobre el audio y se cruzan los turnos con la transcripcion (por ejemplo, de un ASR) para asignar cada frase a su interlocutor; es adecuado porque devuelve intervalos precisos de inicio y fin.
- Edicion de podcasts e entrevistas: los turnos permiten saltar a la siguiente intervencion de un invitado concreto o cortar automaticamente cada cambio de hablante, gracias a las marcas de tiempo por turno.
- Analisis de reuniones: el modelo procesa secciones de cinco minutos y empareja voces entre secciones, lo que permite analizar reuniones completas de duracion arbitraria y contar participantes.
- Actas y resumenes de llamadas: en llamadas con multiples participantes (2-20 hablantes segun los conjuntos evaluados), la diarizacion aporta la estructura necesaria para generar actas por interviniente.
- Procesamiento local con privacidad: al ejecutarse on-device (Neural Engine en Apple, Ant Kernels en el resto), el audio no sale del dispositivo, lo que encaja en aplicaciones sanitarias, legales o corporativas con requisitos de confidencialidad.
- Aplicaciones moviles y de escritorio en tiempo casi real: con un coste declarado de 19 ms por minuto de audio en iPhone 18 Pro, es viable diarizar grabaciones largas en el propio telefono sin backend.
- Pipelines en servidor o navegador: las variantes para Linux, Windows, Node y navegador permiten integrar la diarizacion en flujos web o de escritorio sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (Diarization Error Rate, menor es mejor; todos marcados como no verificados):

| Conjunto de evaluacion | Muestras | DER |
|---|---|---|
| AMI meetings, headset mix, reuniones completas | 16 | 0,126 |
| VoxConverse, grabaciones completas, hasta 4 hablantes | 86 | 0,084 |
| VoxConverse, grabaciones completas, 2-21 hablantes | 232 | 0,175 |
| NOTSOFAR-1, far-field, reuniones completas, hasta 4 hablantes | 65 | 0,162 |
| NOTSOFAR-1, far-field, reuniones completas, 3-8 hablantes | 129 | 0,243 |
| Earnings-21, llamadas completas, 2-20 hablantes | 44 | 0,277 |
| DiPCo, cenas far-field, sesiones completas | 10 | 0,411 |
| CHiME-6, cenas far-field, sesiones completas | 2 | 0,399 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos de diarizacion.

## Requisitos de hardware

- VRAM: no disponible; el modelo esta disenado para inferencia en dispositivo con 32 MB de pesos en 8 bits, sin necesidad de GPU dedicada.
- GPU recomendadas: no aplica; en Apple se usa el Neural Engine (Core ML) y en el resto de plataformas los Ant Kernels.
- Compatibilidad con GPU de consumo: no requiere GPU; el calculo se realiza en CPU/NPU del dispositivo.
- Plataformas de despliegue: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, mediante el SDK desert-ant-core (v7.0.3 o superior) con paquetes Swift, Kotlin y npm (`@desert-ant-labs/who`).
- Latencia y throughput: 19 ms por minuto de audio en un iPhone 18 Pro, segun el autor; no se publican cifras para otras plataformas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, DER en los mismos conjuntos ni licencia) para establecer una comparativa rigurosa. Los unicos puntos de referencia son los propios resultados DER del modelo en AMI, VoxConverse, NOTSOFAR-1, Earnings-21, DiPCo y CHiME-6, que podrian compararse con otros sistemas de diarizacion evaluados en esos mismos conjuntos, pero esos datos no estan incluidos aqui.

## Limitaciones y advertencias

- Licencia source-available (desert-ant-labs-source-available): no es una licencia open source clasica; es necesario revisar https://license.desertant.com/ antes de cualquier uso comercial o redistribucion.
- Estado beta: el propio autor lo declara, por lo que la estabilidad de API y resultados puede cambiar entre versiones.
- Metricas no verificadas: todos los DER del model-index estan marcados como `verified: false`; conviene reproducirlos antes de tomar decisiones de produccion.
- Rendimiento degradado en escenarios far-field y con muchos hablantes: el DER sube a 0,411 en DiPCo, 0,399 en CHiME-6 y 0,277 en Earnings-21, y a 0,175 en VoxConverse con 2-21 hablantes, frente a 0,084 con hasta 4 hablantes.
- Sesgos conocidos: no disponible; no se documentan sesgos por idioma, acento, genero o edad.
- Alucinacion: no aplica en el sentido de generacion de texto, pero si existen riesgos de confusion o fusion de hablantes en audio ruidoso o con voces similares.
- Idiomas: no disponible; no se especifica cobertura linguistica del audio.
- Arquitectura y datos de entrenamiento no publicados: dificulta la auditoria tecnica y la reproducibilidad.
- Dependencia del SDK propietario: la integracion se realiza a traves de desert-ant-core, no como pesos autonomos de uso generico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/who
- Pesos v0.3.5: https://huggingface.co/desert-ant-labs/who/tree/v0.3.5
- Demo: https://desertant.com/models/who/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
