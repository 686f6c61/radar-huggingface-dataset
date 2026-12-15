# Kepler365/DunoonDaemon-App

## Resumen

Dunoon Daemon 2.1.2 no es un modelo de lenguaje, sino una aplicación de escritorio para Windows que actúa como interfaz y orquestador de modelos locales en formato GGUF mediante llama.cpp. Desarrollada por Kepler365, permite gestionar personajes de IA con personas persistentes, memoria, conversaciones individuales, lore de campaña y escenas multijugador ("Arena") con varios personajes simultáneos. Su relevancia radica en que ofrece una alternativa local y privada a los servicios de chat en la nube, con inferencia ejecutada íntegramente en la máquina del usuario.

La distribución publicada en Hugging Face es una versión experimental del código fuente en Python, extraída de una instantánea congelada del 31 de octubre de 2026 y verificada contra los 70 módulos Python embebidos en la aplicación instalada 2.1.2.0. El autor advierte explícitamente de que no es una versión estable validada: 40 pruebas existentes fallan y seis sondas independientes reproducen carencias de comportamiento en el modo Arena.

El repositorio no contiene pesos de modelo, ejecutables ni runtime de inferencia nativo: el usuario debe aportar por su cuenta un binario compatible de `llama-server.exe` (CPU, CUDA o Vulkan) y los modelos GGUF que desee cargar. La licencia del código de la aplicación es MIT, mientras que los pesos y sus licencias son independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicación de escritorio que orquesta modelos GGUF externos mediante llama.cpp |
| Parametros totales | No disponible (no incluye pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo GGUF cargado) |
| Tipos de cuantizacion | No disponible (depende del modelo GGUF cargado) |
| Idiomas soportados | No disponibles (la interfaz y las personas iniciales están orientadas a inglés) |
| Licencia | MIT (código de la aplicación); los modelos cargados conservan su licencia propia |
| Formato de pesos | No aplica: consume GGUF externos y, para modelos con visión, archivos mmproj compatibles |

## Arquitectura y entrenamiento

El proyecto es una aplicación Python de escritorio con 70 módulos, lanzador moderno (`modern_shell.py`) y dependencias fijadas para Windows con Python 3.12 en `requirements-windows-py312.lock.txt`. Incluye `ctranslate2==4.8.1` para componentes de voz, pygame y NumPy para la interfaz y el procesamiento. La inferencia de lenguaje se delega en un proceso externo `llama-server.exe` que la aplicación arranca, con soporte para backends separados en `bin/cpu`, `bin/cuda` y `bin/vulkan`, y una variable de entorno `DUNOON_DAEMON_BACKEND=cpu` como override.

No hay entrenamiento de modelos en el sentido habitual: no se publican datos de preentrenamiento, tokens consumidos ni fases de ajuste (RLHF/DPO). El valor técnico está en la capa de orquestación: gestión de personas y memoria persistente, procesamiento de eventos, sistema de lore de campaña, escenas Arena multi-personaje, integración de TTS (Edge TTS en línea, SAPI5 local) y reconocimiento de voz con Whisper (cuya adquisición del modelo puede requerir descarga). El acceso por LAN es opcional y está desactivado por defecto.

## Capacidades

- Conversaciones locales con personajes de IA y personas persistentes con memoria entre sesiones.
- Escenas multijugador ("Arena") con varios personajes interactuando en un mismo contexto.
- Sistema de lore de campaña para mantener coherencia narrativa en sesiones largas.
- Carga de modelos GGUF arbitrarios compatibles con llama.cpp, incluidos modelos con capacidad de visión si se aporta el archivo mmproj correspondiente.
- Síntesis de voz mediante Edge TTS (servicio en línea) y voces SAPI5 de Windows.
- Reconocimiento de voz con Whisper, sujeto a descarga del modelo.
- Ejecución de la interfaz sin runtime nativo ni modelo cargado; la carga de modelo falla hasta disponer de un `llama-server.exe` compatible.
- Directorio de datos configurable mediante `DUNOON_DAEMON_USER_ROOT` para aislar ejecuciones de prueba.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de lo que permita el modelo subyacente.

## Casos de uso

- Roleplay y narrativa interactiva local: la aplicación gestiona personas persistentes y memoria, de modo que el modelo GGUF elegido mantiene continuidad entre sesiones sin enviar datos a servicios externos.
- Campañas de rol de mesa asistidas: el sistema de lore de campaña permite almacenar y recuperar contexto del mundo, y las escenas Arena facilitan que varios personajes (PNJ) respondan en una misma conversación.
- Prototipado de asistentes conversacionales privados: al ejecutarse íntegramente en local, es adecuado para entornos donde no se permite enviar texto a la nube, como investigación con datos sensibles o uso doméstico sin conexión.
- Evaluación comparativa de modelos GGUF: la aplicación sirve como banco de pruebas para comparar cuantizaciones y modelos distintos con las mismas personas y prompts, cambiando simplemente el GGUF cargado.
- Accesibilidad mediante voz: la combinación de Whisper para entrada y Edge TTS/SAPI5 para salida permite interacción hablada con los personajes, útil en escenarios de manos libres o discapacidad visual.
- Desarrollo y auditoría del propio proyecto: al publicarse el código fuente con un informe de validación y sumas SHA-256, es posible reproducir el entorno con Python 3.12, ejecutar `pip check` y revisar los 40 tests fallidos antes de contribuir o adaptar módulos.
- Despliegue en red local opcional: con el acceso LAN activado, varios dispositivos de la misma red pueden conectarse a la instancia, aunque esta función está desactivada por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible; depende exclusivamente del modelo GGUF cargado y de su cuantización. La aplicación en sí no requiere GPU.
- GPU recomendadas: no disponibles. El proyecto admite backends CPU, CUDA y Vulkan de llama.cpp, por lo que funciona con cualquier GPU soportada por esas compilaciones; no se ha cualificado ninguna versión concreta de llama.cpp para esta publicación.
- GPU de consumo: no disponible como requisito propio; la viabilidad en tarjetas como RTX 4090 depende del tamaño del GGUF elegido.
- Despliegue: ejecución nativa en Windows x64 con Python 3.12 (CPython 3.12.10 en la comprobación de arranque limpio), entorno virtual con `requirements-windows-py312.lock.txt` y un `llama-server.exe` compilado desde el proyecto oficial de llama.cpp. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 1.0 GB; los modelos GGUF y el runtime nativo se añaden aparte.

## Comparativa con modelos similares

No disponible. Dunoon Daemon es una aplicación de escritorio, no un modelo, y la información proporcionada no incluye alternativas comparables de la misma categoría (interfaces locales para modelos GGUF con gestión de personas y memoria).

## Limitaciones y advertencias

- Versión experimental: 40 tests existentes fallan y seis sondas independientes reproducen carencias de comportamiento en Arena; no es una versión estable validada.
- La descarga actual de Microsoft Store no ha sido verificada de forma independiente.
- No incluye pesos de modelo, ejecutables, MSIX, DLL ni runtime de inferencia nativo; sin un `llama-server.exe` compatible la carga de modelos falla.
- Los tres ejecutables `llama-server` de la carpeta congelada no están firmados y no se distribuyen en esta publicación; Smart App Control puede rechazar componentes nativos de terceros (pygame, NumPy, CTranslate2).
- Edge TTS usa un servicio en línea y el calentamiento de voz puede generar peticiones de red; Whisper puede requerir descarga de modelos. La privacidad total solo se garantiza con SAPI5 y modelos ya presentes en disco.
- La aplicación invoca Windows PowerShell para operaciones de hardware y punto de acceso; las políticas de dispositivos gestionados pueden afectar a esas funciones.
- El archivo de bloqueo de dependencias no es un lock criptográfico de hashes; las sumas SHA-256 verifican identidad de archivo, no confianza del editor.
- Licencia MIT para el código de la aplicación, pero los modelos GGUF cargados mantienen sus propias licencias, que deben revisarse por separado antes de uso comercial.
- Idiomas soportados no documentados; las personas iniciales y la documentación están en inglés.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible y heredados del modelo GGUF que se cargue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kepler365/DunoonDaemon-App
- Código fuente (ZIP): https://huggingface.co/Kepler365/DunoonDaemon-App/resolve/main/DunoonDaemon_v2.1.2_source.zip?download=true
- Sumas de verificación: https://huggingface.co/Kepler365/DunoonDaemon-App/blob/main/SHA256SUMS.txt
- Informe de validación: https://huggingface.co/Kepler365/DunoonDaemon-App/blob/main/VALIDATION-REPORT.md
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Instrucciones de compilación de llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md
- Descargas de Python para Windows: https://www.python.org/downloads/windows/
- Guía de Smart App Control de Microsoft: https://learn.microsoft.com/en-us/windows/apps/develop/smart-app-control/overview
