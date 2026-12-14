# lordkeremello45/Hwcontrol2.0

## Resumen

HWcontrol2.0 no es un modelo de inteligencia artificial, sino una aplicación de escritorio multiplataforma para la monitorización y el control de hardware de PC. El repositorio de Hugging Face `lordkeremello45/Hwcontrol2.0` actúa como punto de distribución del proyecto, que está desarrollado por el usuario lordkeremello45 y se publica bajo licencia GPL-3.0. La aplicación cubre Windows 10/11, Linux y macOS 14+ en Apple Silicon, y su arquitectura combina un panel Flutter/Dart con un puente local en Go autenticado que ejecuta los recolectores de telemetría y los adaptadores de control por plataforma.

El proyecto se centra en reportar temperaturas de CPU y GPU, uso de memoria y almacenamiento, velocidades de ventilador y otros sensores cuando el sistema operativo y los drivers los exponen, además de ofrecer controles de ventilador y rendimiento con salvaguardas de seguridad en dispositivos compatibles. Incluye componentes opcionales de IA local (análisis con Gemma) y de audio (síntesis de voz Piper y un estudio de control de audio), aunque el núcleo de monitorización no depende de ellos. El proyecto se encuentra en fase Beta y la cobertura de hardware varía según dispositivo, driver, sistema operativo y permisos disponibles.

La relevancia de esta ficha radica en aclarar que el artefacto alojado en Hugging Face no contiene pesos ni parámetros de un modelo de lenguaje, por lo que las secciones habituales de arquitectura, benchmarks y requisitos de inferencia no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicación de escritorio (Flutter/Dart + puente Go + helpers nativos C++/CMake) |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | No disponible (el repositorio distribuye código y paquetes de aplicación, no pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado. La arquitectura del proyecto es una aplicación de escritorio con una ruta de ejecución verificada: GUI de escritorio en Flutter/Dart, puente local en Go autenticado sobre localhost, y recolectores de telemetría y adaptadores de control específicos de plataforma implementados en Go. Los componentes de IA y audio en C++/CMake se ejecutan como helpers nativos separados y no forman parte del motor actual de control de hardware.

No existe información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, ya que el artefacto no es un modelo de lenguaje. Entre las innovaciones técnicas del proyecto destacan la comunicación segura en loopback entre el panel y el puente, la matriz de capacidades de hardware, la detección de anomalías con estados de salud a prueba de fallos, y la validación SHA-256 de las actualizaciones descargadas desde GitHub Releases.

## Capacidades

- Telemetría de CPU, memoria, SSD/HDD/NVMe, GPU y ventiladores cuando el sistema operativo o el driver los exponen.
- Uso por volumen de almacenamiento, capacidad libre y rendimiento de lectura/escritura; el estado de salud del dispositivo solo se reporta si existe una fuente de salud fiable específica de la plataforma.
- Historial de temperaturas y alertas configurables de temperatura.
- Comandos de control de hardware para plataformas y dispositivos compatibles.
- Presets de aplicación Performance / Balanced / Quiet, con adaptadores separados de perfil de energía para Windows 11 y Linux (validación en tiempo de ejecución pendiente).
- Modo juego (Game Mode).
- Editor de curvas de ventilador inteligentes normalizadas por seguridad, con suelo de refrigeración distinto de cero, anulación de emergencia térmica y control automático condicionado a las capacidades detectadas.
- Inventario de ventiladores por canal, objetivos manuales independientes, perfiles locales de ventilador y selección de CPU/GPU/sensor más caliente donde la plataforma exponga canales PWM validados.
- Telemetría opcional de refrigeración líquida en modo solo lectura mediante la CLI externa `liquidctl` (temperatura de refrigerante, RPM de bomba y ventilador, flujo y nivel solo si se reportan explícitamente).
- Reglas locales de automatización por temperatura.
- Microbenchmark acotado solo de CPU.
- Panel de capacidad de batería y estado de carga en modo solo lectura (validación de hardware pendiente).
- Indicador de condición térmica saludable de CPU/GPU (no es una estimación de desgaste del silicio ni de vida restante).
- Análisis local opcional con Gemma, solo como recomendación y no requerido para la monitorización principal.
- Integración opcional de texto a voz offline con Piper (runtime y modelo se suministran por separado).
- Estudio de control de audio y pantalla offline de práctica de puntería (no integrada en juegos).
- Contrato local de metadatos y capacidades de extensiones.
- Perfiles de usuario locales y configuración de curvas de ventilador.
- Diagnósticos del puente, matriz de capacidades de hardware, detección de anomalías y estados de salud a prueba de fallos.
- Historial persistente de telemetría y almacenamiento local de perfiles.
- Descarga verificada de actualizaciones desde GitHub Releases con validación SHA-256 cuando los digests de los assets están disponibles.

## Casos de uso

- Monitorización térmica en estaciones de trabajo: el panel consulta temperaturas de CPU y GPU y el historial permite detectar picos sostenidos durante cargas de compilación o renderizado, con alertas configurables cuando se supera un umbral.
- Control de ventiladores en equipos de sobremesa: en placas y drivers que exponen canales PWM validados, el editor de curvas permite definir perfiles locales con suelo de refrigeración y anulación de emergencia térmica, reduciendo ruido en reposo y asegurando refrigeración bajo carga.
- Diagnóstico de almacenamiento en servidores domésticos: la aplicación reporta uso por volumen, capacidad libre y rendimiento de lectura/escritura de SSD, HDD y NVMe, útil para detectar volúmenes cerca del llenado o caídas de throughput.
- Automatización de perfiles de energía en portátiles: los presets Performance/Balanced/Quiet y los adaptadores de perfil de energía de Windows 11 y Linux permiten cambiar el comportamiento del sistema según la carga térmica detectada.
- Refrigeración líquida en modo solo lectura: mediante `liquidctl` instalado externamente se pueden consultar temperatura de refrigerante, RPM de bomba y ventilador, flujo y nivel, lo que ayuda a supervisar bucles personalizados sin escribir en el controlador.
- Validación de capacidades antes de desplegar control: la matriz de capacidades de hardware y los diagnósticos del puente permiten saber qué sensores y canales de control están disponibles en cada máquina, evitando intentar controlar rutas no soportadas que permanecen en modo solo monitorización.
- Análisis asistido opcional: si se instala el modelo local Gemma, la aplicación puede ofrecer recomendaciones sobre la telemetría, siempre como sugerencia y sin que el núcleo de monitorización dependa de él.
- Práctica de puntería offline: la pantalla de práctica de puntería incluida sirve para entrenar precisión de ratón sin integrarse en juegos, útil en entornos de formación o pruebas de periféricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El proyecto menciona un microbenchmark acotado solo de CPU, pero no se proporcionan cifras de rendimiento en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no es un modelo de IA y no requiere GPU para su función principal.
- GPU recomendadas: no disponible; la aplicación monitoriza GPU, pero no se especifican modelos concretos soportados.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: paquetes de aplicación para Windows, Linux y macOS 14+ Apple Silicon distribuidos mediante GitHub Releases (canal Beta). La ruta de ejecución es GUI Flutter/Dart más puente Go en localhost; los helpers C++/CMake de IA y audio son componentes separados.
- Latencia y throughput estimados: no disponible.
- Requisitos adicionales: permisos del sistema operativo y drivers que expongan los sensores; para refrigeración líquida opcional, la CLI `liquidctl` instalada externamente; para análisis con Gemma y texto a voz con Piper, los modelos y runtimes se suministran por separado.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de IA, por lo que no existen modelos comparables en la misma categoría de pesos o inferencia. Como referencia de categoría de software, podría compararse con utilidades de monitorización de hardware como HWiNFO, LibreHardwareMonitor o `lm-sensors`, pero la información proporcionada no incluye datos de rendimiento ni comparativas con esas herramientas.

## Limitaciones y advertencias

- El proyecto está en fase Beta: la cobertura de hardware y las capacidades de control dependen del sistema operativo, los drivers y el hardware detectado.
- Las rutas de control no soportadas permanecen en modo solo monitorización; no se debe asumir que un sensor o ventilador sea controlable.
- La validación en hardware físico está pendiente para varias funciones, incluidos los adaptadores de perfil de energía de Windows 11 y Linux y el panel de batería.
- El estado de salud del almacenamiento solo se reporta cuando existe una fuente de salud fiable específica de la plataforma; en caso contrario, no hay estimación.
- El indicador de condición térmica de CPU/GPU no es una estimación de desgaste del silicio ni de vida restante.
- El análisis con Gemma es opcional y solo advisory; no debe usarse como única fuente para decisiones de control.
- La licencia GPL-3.0 impone obligaciones de copyleft: si se distribuye una versión modificada o se integra en un producto, deben respetarse las condiciones de la GPL, lo que puede ser restrictivo para uso comercial propietario.
- No se dispone de información sobre idiomas de la interfaz ni sobre sesgos, alucinaciones o limitaciones de contexto, ya que no es un modelo de lenguaje.
- Los assets de release solo deben considerarse descargables cuando los paquetes esperados están presentes en la página de releases y acompañados de manifiestos SHA-256.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lordkeremello45/Hwcontrol2.0
- Sitio web del proyecto: https://lordkeremello45.github.io/Hwcontrol2.0/
- Repositorio en GitHub: https://github.com/lordkeremello45/HWcontrol2.0
- Releases en GitHub: https://github.com/lordkeremello45/HWcontrol2.0/releases
- Espejo en GitLab: https://gitlab.com/lordkeremello45/HWcontrol2.0
- Espejo en Codeberg: https://codeberg.org/lordkeremelllo45/HWcontrol2.0
- Comunidad en Discord: https://discord.gg/nVF6The3Nu
- Comunidad en Reddit: https://www.reddit.com/r/HWcontrol2_0Community/
- Estado de implementación actual: docs/CURRENT-IMPLEMENTATION-STATUS.md (dentro del repositorio de GitHub)
- Runbook de release final: docs/FINAL-RELEASE-RUNBOOK.md (dentro del repositorio de GitHub)
