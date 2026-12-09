# desert-ant-labs/groove

## Resumen

Groove es un modelo de análisis musical en dispositivo desarrollado por Desert-Ant-Labs, distribuido en formato LiteRT (TFLite) y Core ML. No es un modelo de lenguaje: es una red neuronal especializada en extraer la estructura rítmica de una canción (pulsos, compases, tempo, golpes de batería, secciones y energía) a partir de audio. Resuelve el problema de la sincronización musical en tiempo real en aplicaciones móviles y de escritorio sin depender de la nube.

El modelo se ejecuta sobre ventanas de 30 segundos con solapamiento de 6 segundos, procesando audio mezclado a mono a 22.050 Hz y convertido a espectrograma log-mel. Su tamaño es notablemente reducido: 1,4 MB en Core ML y 4,9 MB en TFLite, lo que permite inferencia en el Neural Engine de Apple, en Android y en navegador mediante WebAssembly.

La relevancia actual radica en que cubre una tarea clásica de MIR (music information retrieval) con un modelo lo bastante pequeño para ejecutarse localmente, con SDKs oficiales en Swift, Kotlin y JavaScript. La licencia es "source available" con restricciones, no open source plena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional sobre espectrograma log-mel (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 30 s de audio con solapamiento de 6 s |
| Tipos de cuantizacion | no disponible (pesos distribuidos en Core ML y TFLite ya optimizados) |
| Idiomas soportados | no aplica (modelo de audio, independiente del idioma) |
| Licencia | desert-ant-labs-source-available |
| Formato de pesos | `.mlmodelc` (Apple), `.tflite` (LiteRT), mas `groove_meta.json` y `mel_filters.f32` |

## Arquitectura y entrenamiento

La informacion publica no detalla la arquitectura interna mas alla de que opera sobre espectrogramas log-mel calculados por el SDK a 22.050 Hz en mono. El modelo se ejecuta en ventanas de 30 segundos que se solapan 6 segundos y cuyos resultados se unen para construir la linea temporal completa de la cancion. La salida incluye pulsos, compases (downbeats), tempo, golpes de bateria (bombo, caja, charles) con intensidad, secciones con indice y grupo, y una curva de energia por banda.

No se han publicado datos sobre volumen de entrenamiento, composicion del dataset, ni si hubo ajuste fino con RLHF o preferencias. El SDK permite pasar tempo y compas conocidos como opcion, lo que sugiere que el modelo acepta condicionamiento en la inferencia. La innovacion principal es la integracion de multiples tareas MIR en un unico modelo pequeno con inferencia on-device y API uniforme entre plataformas.

## Capacidades

- Deteccion de pulsos (beats) y compases (downbeats) con tolerancia estandar de 70 ms.
- Estimacion de tempo en BPM (por ejemplo, 120,4 en el ejemplo de la model card).
- Deteccion del numero de pulsos por compas (beats per bar).
- Transcripcion de golpes de bateria: bombo, caja y charles, con fuerza relativa.
- Segmentacion estructural en secciones, con agrupacion de secciones equivalentes (el segundo estribillo comparte grupo con el primero).
- Calculo de fuerza de cambio entre secciones (0 a 1) para filtrar transiciones importantes.
- Curva de energia por banda de frecuencia (valor entre 0 y 1) consultable en cualquier instante.
- Funcion `position(at:)` que devuelve compas, pulso y fase (0 a 1) para sincronizar animaciones, luces o haptica.
- Entrada flexible: ruta de archivo, bytes o muestras decodificadas a cualquier frecuencia de muestreo.
- Opcion de pasar tempo y compas conocidos para mejorar el analisis.
- SDKs oficiales en Swift, Kotlin y JavaScript (navegador via WebAssembly y Node via nucleo nativo).

## Casos de uso

- Edicion de video con corte al ritmo: el modelo entrega los pulsos y compases con precision de 70 ms, de modo que un editor puede alinear cortes de escena a los downbeats y usar `strength` para marcar cambios de seccion.
- Iluminacion sincronizada en directo: `position(at:)` devuelve la fase del pulso, permitiendo que luces o haptica pulsen con el bombo y se acentuen en el downbeat, sin buscar en la lista de pulsos en cada fotograma.
- Videojuegos de ritmo: la deteccion de compases y la agrupacion de secciones permiten generar niveles cuya dificultad se adapta a la estructura real de cada cancion.
- Herramientas para DJ: la alineacion de dos pistas se apoya en tempo y downbeats detectados; el SDK permite pasar un tempo conocido si se quiere forzar la rejilla.
- Etiquetado automatico de bibliotecas musicales: extraer tempo, compas y estructura para indexar y recomendar canciones por caracteristicas ritmicas.
- Aplicaciones de fitness y danza: sincronizar metronomo o instrucciones de movimiento con la fase del pulso y la energia por banda.
- Transcripcion de bateria para produccion musical: obtener golpes de bombo, caja y charles con intensidad para generar MIDI o cuantizar patrones.

## Benchmarks y rendimiento

Los resultados publicados son F-measure de mir_eval en porcentaje, con tolerancia de 70 ms para pulsos y compases, y 50 ms para golpes de bateria.

| Tarea | Conjunto | Canciones | Metrica | Resultado |
|---|---|---:|---|---:|
| Beats | GTZAN | 999 | F-measure | 89,9 |
| Bars (downbeats) | GTZAN | 999 | F-measure | 80,4 |
| Bombo | MDB Drums | 23 | F-measure | 85,4 |
| Caja | MDB Drums | 23 | F-measure | 82,5 |
| Charles | MDB Drums | 23 | F-measure | 76,3 |
| Bombo | ENST-Drums | 64 | F-measure | 86,4 |
| Caja | ENST-Drums | 64 | F-measure | 78,6 |
| Charles | ENST-Drums | 64 | F-measure | 80,4 |
| Inicio de seccion a 0,5 s | Harmonix | 116 | porcentaje | 41,9 |
| Inicio de seccion a 3 s | Harmonix | 116 | porcentaje | 61,0 |

Los resultados se obtuvieron con Core ML sobre el Apple Neural Engine. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo pesa 1,4 MB en Core ML y 4,9 MB en TFLite, por lo que cabe en memoria unificada o RAM movil sin problema.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en el Apple Neural Engine en dispositivos Apple y en CPU o aceleradores LiteRT en Android, Linux, Windows y navegador.
- Cabe en cualquier dispositivo de consumo: iPhone, iPad, Mac, Apple TV, Vision Pro, telefonos Android, navegador y Node.
- Opciones de despliegue: SDK oficial de Desert-Ant-Labs para Swift, Kotlin y JavaScript; en navegador usa LiteRT.js sobre WebAssembly; en Node usa un nucleo nativo precompilado.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento es por ventanas de 30 s con 6 s de solapamiento, lo que implica que la latencia total depende de la duracion del audio y del hardware.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos MIR en la informacion disponible. Como referencia de categoria, Groove compite con herramientas como librosa (algoritmos clasicos de beat tracking, no neuronal) y modelos MIR de mayor tamano, pero no hay datos comparativos publicados que permitan una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Groove | no disponible | ventanas de 30 s | source available | Hugging Face, SDKs oficiales |
| Alternativas MIR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia "desert-ant-labs-source-available" no es open source plena; el uso comercial esta sujeto a los terminos en license.desertant.com, que deben revisarse antes de integrar en produccion.
- La segmentacion estructural es la tarea mas debil: solo el 41,9 % de los inicios de seccion caen dentro de 0,5 s y el 61 % dentro de 3 s en Harmonix, por lo que no es fiable para cortes de precision.
- El modelo esta especializado en musica con ritmo y bateria; su rendimiento en musica sin percusion, ritmo libre o grabaciones muy ruidosas no esta documentado.
- El analisis se hace sobre ventanas de 30 s con solapamiento de 6 s; canciones muy largas requieren union de ventanas y pueden acumular errores en los bordes.
- No se han publicado datos sobre sesgos por genero musical, origen cultural del ritmo ni rendimiento en compases irregulares (por ejemplo, 7/8 o cambios de metrica).
- Riesgo de alucinacion en el sentido de falsos positivos de golpes o pulsos en pasajes ambiguos; los umbrales de confianza no estan documentados.
- El modelo no procesa lenguaje ni texto; cualquier expectativa de uso como LLM es incorrecta.
- El repositorio muestra 0 descargas y 0 likes, lo que indica adopcion temprana y poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/groove
- Pesos v1.0.0: https://huggingface.co/desert-ant-labs/groove/tree/v1.0.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del SDK (requisitos Swift, Android, JavaScript): https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
