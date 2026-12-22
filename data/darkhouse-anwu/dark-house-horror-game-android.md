# darkhouse-anwu/dark-house-horror-game-android

## Resumen

El repositorio `darkhouse-anwu/dark-house-horror-game-android` no contiene un modelo de inteligencia artificial, sino un videojuego independiente de terror y escape en 3D para Android, distribuido en formato APK. Lo publica el usuario `darkhouse-anwu` bajo el nombre comercial "暗屋 · Dark House", con soporte para chino y ingles. El paquete, de 11,9 MB, es compatible con Android 4.4 hasta Android 16 y se distribuye con su codigo fuente y pruebas de regresion en JVM.

El juego plantea una experiencia cooperativa de hasta tres jugadores en linea, con opcion de jugar en solitario o acompanado de uno o dos companeros controlados por IA local. La mecanica principal consiste en explorar una casa antigua de dos plantas, reunir herramientas y llaves, evitar a una antagonista que porta una lampara y escapar por la puerta principal. La version 1.27 introduce mejoras en la logica de deteccion durante el ocultamiento y en la planificacion de rutas de los companeros de IA.

Aunque la ficha se redacta con la estructura habitual de modelos, conviene senalar desde el principio que no existe arquitectura neuronal, pesos ni proceso de entrenamiento documentado en la informacion disponible. Los datos tecnicos que siguen corresponden al artefacto de software distribuido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicacion Android) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en (la model card menciona 8 idiomas en la interfaz) |
| Licencia | other |
| Formato de pesos | no disponible (se distribuye un APK y un ZIP con codigo fuente) |

Datos adicionales del artefacto: paquete `com.darkhouse.granny`, version 1.27 (versionCode 28), SHA-256 `2990a9df9f8daa2fd50532b5491e10d3db7093a78f7febb5ee1aa41328146b70`, firma CN=DarkHouse y tamano del repositorio de 0,1 GB.

## Arquitectura y entrenamiento

No disponible. La informacion proporcionada no describe una arquitectura de red neuronal, un conjunto de datos de entrenamiento ni un proceso de ajuste (RLHF, DPO u otros). El repositorio contiene un proyecto de videojuego para Android con logica de juego en Java/Kotlin, pruebas JVM y recursos multimedia.

Lo unico que cabe destacar en el ambito de "IA" es la presencia de companeros controlados por IA local dentro del juego. Segun la model card, la version 1.27 rehace su comportamiento de huida mediante un planificador que combina un campo de distancias respecto a la antagonista, busqueda A* con multiples candidatos y penalizacion de callejones sin salida. No se documenta que tecnica de aprendizaje automatico, si alguna, sustenta esos agentes.

## Capacidades

- Generacion de texto: no disponible.
- Razonamiento, codigo o matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de modelo; el juego incluye agentes de IA local para companeros.
- Capacidades multilingues: interfaz en chino y ingles, con mencion a 8 idiomas en la interfaz.
- Capacidad especial: juego de terror y escape en primera persona en 3D, con modo solitario, companeros de IA local y multijugador en linea de hasta 3 personas.
- Interaccion: punteria con retícula, tableta de vigilancia, ocultamiento en armarios y mecanica de persecucion con musica dinamica.

## Casos de uso

- Distribucion de un juego indie para Android: el APK se instala directamente en dispositivos con Android 4.4 a Android 16, permitiendo pruebas de campo sin pasar por una tienda de aplicaciones.
- Evaluacion de mecanicas de escape cooperativo: el modo multijugador de hasta tres personas permite probar diseno de niveles, sincronizacion de estado y balance de dificultad en un entorno controlado.
- Investigacion sobre agentes de IA en videojuegos: los companeros controlados por IA local, con planificacion A* y campo de distancias, sirven como banco de pruebas para estudiar navegacion y evasion en entornos cerrados.
- Pruebas de regresion automatizadas: el repositorio incluye 26 suites JVM con 1085 pruebas, lo que permite integrar el proyecto en pipelines de integracion continua para validar cambios de logica.
- Docencia en desarrollo de videojuegos: el codigo fuente y las notas de instalacion y jugabilidad facilitan usar el proyecto como ejemplo de juego 3D para Android con multijugador.
- Analisis de rendimiento en dispositivos de gama baja: la compatibilidad con Android 4.4 permite medir consumo de recursos y latencia en hardware antiguo.
- Localizacion y accesibilidad: la interfaz multilingue y el ajuste de brillo al 70 % sirven para estudiar adaptacion de juegos de terror a distintos publicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta resultados de pruebas de software: 26 suites JVM con 1085 pruebas, de las cuales 1084 pasan; la unica fallida es una asercion de temporizacion en bucle local de `MpGameSyncTest`, tambien presente en la linea base v1.26. La version 1.27 anade `V127RegressionTest` con 30 pruebas que pasan en su totalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo de IA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplica.
- Dispositivos objetivo: telefonos Android con version 4.4 a Android 16.
- Opciones de despliegue: instalacion directa del APK `GrannyDarkHouse_v1.27.apk` (11,9 MB), con posibilidad de sobrescribir versiones 1.0 a 1.26 sin desinstalar.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 0,1 GB; el APK pesa 11,9 MB.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion recibida, y el artefacto no es un modelo de lenguaje ni de vision, por lo que no procede compararlo con alternativas de esa categoria.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal. Cualquier uso previsto para generacion de texto, codigo o razonamiento queda fuera de su proposito.
- Licencia "other": las condiciones exactas no estan detalladas en la informacion disponible; conviene revisar el repositorio antes de cualquier uso comercial o redistribucion.
- La model card menciona 8 idiomas en la interfaz, pero los metadatos del repositorio solo declaran chino e ingles; existe una discrepancia que conviene verificar.
- La distribucion se realiza mediante APK fuera de tiendas oficiales, lo que exige permitir la instalacion de fuentes desconocidas en el dispositivo.
- El repositorio registra 0 descargas y 0 "likes", por lo que no hay evidencia publica de adopcion ni de validacion por parte de la comunidad.
- Existe una prueba automatizada fallida conocida (`MpGameSyncTest`) relacionada con temporizacion en bucle local, lo que puede afectar a la fiabilidad de las pruebas de sincronizacion multijugador.
- La fecha de creacion indicada (2026-12-22) es posterior a la fecha actual en el momento de redactar esta ficha; conviene contrastar la procedencia y autenticidad del artefacto antes de instalarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/darkhouse-anwu/dark-house-horror-game-android
- Pagina de descarga del juego: https://darkhouse-anwu-dark-house.static.hf.space
- APK v1.27: https://huggingface.co/darkhouse-anwu/dark-house-horror-game-android/resolve/main/GrannyDarkHouse_v1.27.apk
- Guia de instalacion y jugabilidad: https://huggingface.co/darkhouse-anwu/dark-house-horror-game-android/resolve/main/暗屋_DarkHouse_v1.27_安装与玩法说明.md
- Codigo fuente y pruebas: https://huggingface.co/darkhouse-anwu/dark-house-horror-game-android/resolve/main/DarkHouse_源码与测试_v1.27.zip
- Musica de persecucion (muestra): https://huggingface.co/darkhouse-anwu/dark-house-horror-game-android/resolve/main/暗屋_追逐BGM_试听_v1.27.m4a
