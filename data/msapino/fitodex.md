# msapino/fitodex

## Resumen

Fitodex no es un modelo de lenguaje al uso, sino un APK de Android que empaqueta un sistema completo de diagnóstico agronómico para hojas de lechuga y lo ejecuta íntegramente en el dispositivo. Desarrollado como Proyecto Final de Ingeniería Informática en el ITBA (Argentina) por Valentina Marti Reta, Matías Sapino y Julieta Techenski, el paquete combina un clasificador de imágenes, un corpus agronómico y dos modelos de lenguaje de Google (`gemma-3-4b-it` y `gemma-3-1b-it`) que viajan dentro del propio archivo de instalación.

El problema que resuelve es el diagnóstico de enfermedades y deficiencias nutricionales en lechuga a partir de una fotografía, en escenarios sin conectividad. Cuando hay red disponible, la app delega en un servicio en la nube (habitualmente apagado por coste); cuando no la hay, o el usuario deniega el permiso de internet, todo el procesamiento ocurre localmente y la imagen no sale del teléfono. El APK ocupa 3,93 GB y requiere Android 7.0 o superior sobre arquitecturas `arm64-v8a` o `x86_64`.

La relevancia de esta ficha es acotada: se trata de un entregable académico sin mantenimiento comprometido, sin métricas de calidad comparativas entre los dos modelos y con un clasificador cuyo rendimiento se degrada fuera de su conjunto de entrenamiento. No es un modelo base publicable ni un producto listo para producción, sino un caso de estudio de despliegue de LLM en el borde con restricciones reales de memoria y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el APK integra `gemma-3-4b-it` y `gemma-3-1b-it`, ambos transformers de Google; no se detalla la arquitectura interna del clasificador de imágenes) |
| Parametros totales | No disponible para el sistema completo; los LLM empaquetados son Gemma 3 de 4B y 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona que los modelos se copian fuera del APK en la primera consulta, pero no especifica el formato) |
| Idiomas soportados | No disponible en la ficha; la model card está redactada en castellano rioplatense y la interfaz de la app también |
| Licencia | Mixta (`other`): código MIT, pesos Gemma bajo Gemma Terms of Use, una imagen de ejemplo bajo CC BY-SA 3.0 |
| Formato de pesos | No disponible (empaquetados dentro del APK `fitodex-1.0.7.apk`) |
| Tamano del artefacto | 3.934.242.360 bytes (~3,93 GB) |
| Hash SHA-256 | `2c2fa2c89fca8a330e821170d81e006c90e68c5391ba45e46ce8f1090ac0b77d` |
| Android minimo | 7.0 (API 24) |
| ABI soportadas | `arm64-v8a`, `x86_64` |
| Identificador de paquete | `ar.edu.itba.asesordebolsillo` |

## Arquitectura y entrenamiento

El sistema Fitodex es una aplicación Android que integra tres componentes: un clasificador de imágenes para hojas de lechuga (entrenado con conjuntos propios y con PlantVillage, según se deduce de las atribuciones de licencia), un corpus agronómico que actúa como base de conocimiento y un modelo de lenguaje generativo que redacta la recomendación final. La app intenta cargar primero `gemma-3-4b-it` y, si el dispositivo no dispone de memoria suficiente, cae a `gemma-3-1b-it`, indicándolo explícitamente en la pantalla de resultado con la advertencia de que la calidad del modelo pequeño no está medida.

No se proporcionan detalles sobre el proceso de entrenamiento del clasificador (número de épocas, composición exacta del dataset, técnicas de aumento de datos), ni sobre el mecanismo de integración del LLM (si usa cuantización, qué runtime emplea, cómo gestiona la memoria). La model card menciona que la primera consulta copia los modelos fuera del APK, lo que sugiere una extracción a almacenamiento interno antes de la inferencia. Tampoco se documenta si hubo ajuste fino, RLHF o DPO sobre los Gemma empaquetados; todo apunta a que se usan tal cual, en modo instruct.

La innovación técnica destacable es el despliegue completamente local de un LLM de 4B parámetros en un teléfono de 2018 (Galaxy S9+ con 5,45 GiB de RAM), con un mecanismo de degradación controlada a un modelo menor y una salvaguarda de abstención cuando el clasificador no alcanza confianza suficiente.

## Capacidades

- Diagnóstico de enfermedades y deficiencias nutricionales en hojas de lechuga a partir de una fotografía tomada con la cámara del teléfono.
- Clasificación de imágenes con abstención explícita: cuando el sistema no está seguro, responde en segundos indicando que no puede contestar, en lugar de inventar un diagnóstico.
- Detección de especies fuera de alcance: reconoce la espinaca de Malabar y avisa de que no la diagnostica.
- Generación de recomendaciones agronómicas en lenguaje natural mediante el LLM empaquetado, con latencias de 9 a 17 minutos en hardware de 2018.
- Funcionamiento completamente offline cuando se deniega el permiso de internet o no hay conectividad.
- Delegación opcional a un servicio en la nube cuando hay red disponible, con respuestas en segundos.
- Historial de consultas persistente entre actualizaciones (excepto entre versiones 1.0.0/1.0.1 y posteriores, que usan claves de firma distintas).
- Seis fotografías de ejemplo incluidas en la app, dos con resolución completa y cuatro que demuestran el comportamiento de abstención.

## Casos de uso

- Diagnóstico de campo sin cobertura: un agricultor o técnico fotografía una hoja de lechuga en una parcela sin señal y obtiene un diagnóstico local, sin que la imagen salga del dispositivo. Adecuado por el modo offline completo y la política de privacidad por defecto.
- Docencia y demostración de despliegue de LLM en el borde: el APK sirve como caso práctico para asignaturas de ingeniería informática que quieran mostrar las restricciones reales de memoria, latencia y cuantización en dispositivos móviles.
- Evaluación de arquitecturas de degradación controlada: el mecanismo de fallback de `gemma-3-4b-it` a `gemma-3-1b-it` con aviso en pantalla es un patrón reutilizable en otras apps que necesiten adaptarse a hardware heterogéneo.
- Investigación sobre abstención en clasificadores agrícolas: las cuatro consultas de ejemplo que se abstienen documentan el comportamiento del sistema ante entradas dudosas, útil para estudiar calibración y umbrales de confianza.
- Prototipado de asistentes agronómicos con corpus local: el patrón de empaquetar corpus + clasificador + LLM en un único artefacto es replicable para otros cultivos o dominios con requisitos de privacidad.
- Pruebas de integración Android con modelos grandes: el proyecto documenta problemas concretos de instalación (fallo con gestores de archivos, necesidad de abrir desde el navegador, requisitos de espacio) que sirven como referencia para otros despliegues de APK con pesos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la comparación de calidad entre `gemma-3-4b-it` y `gemma-3-1b-it` no se realizó, y que las cifras del clasificador están en la pantalla *Alcance* de la app, no en la ficha. Los únicos datos de rendimiento publicados son de latencia en hardware concreto:

| Escenario | Hardware | Latencia observada |
|---|---|---|
| Consulta con abstención (4 de 6 ejemplos) | Galaxy S9+ (2018), Android 10 | Segundos |
| Consulta con recomendación redactada (2 de 6 ejemplos) | Galaxy S9+ (2018), Android 10 | 9 a 17 minutos |
| Instalación del APK | Galaxy S9+ (2018), Android 10 | Correcta abriendo desde Chrome; falla con gestor de archivos |

## Requisitos de hardware

- RAM: el Galaxy S9+ de 2018 con 5,45 GiB ejecuta `gemma-3-4b-it`; por debajo de ese umbral la app cae a `gemma-3-1b-it`.
- Almacenamiento: el APK ocupa 3,93 GB y Android necesita espacio adicional para instalarlo; la primera consulta copia los modelos fuera del APK, por lo que el requisito real de disco es sustancialmente mayor.
- Arquitectura: `arm64-v8a` o `x86_64`; Android 7.0 (API 24) o superior.
- GPU: no se documenta aceleración por GPU; la inferencia parece ser en CPU.
- Opciones de despliegue: instalación directa del APK vía navegador o mediante `adb install`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia: de segundos (abstención) a 9-17 minutos (generación completa) en un S9+; no hay datos para hardware más reciente.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. Fitodex no es un modelo de lenguaje publicable sino un APK con dos modelos de Google empaquetados; la comparación natural sería contra otros despliegues de Gemma 3 en el borde o contra apps agrícolas comerciales, pero no se proporcionan datos de ninguno de los dos casos en la información disponible.

| Criterio | Fitodex | Gemma 3 4B IT (pesos sueltos) | Gemma 3 1B IT (pesos sueltos) |
|---|---|---|---|
| Naturaleza | APK Android con sistema completo | Modelo de lenguaje | Modelo de lenguaje |
| Parametros | No disponible (incluye 4B y 1B) | 4B | 1B |
| Contexto | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Licencia | Mixta (MIT + Gemma Terms + CC BY-SA) | Gemma Terms of Use | Gemma Terms of Use |
| Disponibilidad | Hugging Face (repo `msapino/fitodex`) | No verificada en esta ficha | No verificada en esta ficha |
| Rendimiento medido | Latencia 9-17 min en S9+ | No disponible | No disponible |

## Limitaciones y advertencias

- No sustituye a un agrónomo: la propia model card advierte que una hoja que parece sana no descarta una enfermedad.
- Solo diagnostica lechuga; reconoce la espinaca de Malabar únicamente para rechazarla.
- El clasificador se degrada mucho fuera de su conjunto de entrenamiento, según reconoce el autor.
- La calidad relativa entre `gemma-3-4b-it` y `gemma-3-1b-it` no se midió; la app avisa en pantalla cuando usa el modelo pequeño.
- El servicio en la nube está apagado casi siempre por coste; su ausencia es el comportamiento normal, no un error.
- Es un entregable académico sin canal de actualizaciones ni compromiso de mantenimiento; solo se publicaría una versión nueva si un defecto deja el archivo inservible.
- Licencia mixta: el código es MIT, pero los pesos Gemma se rigen por los Gemma Terms of Use, que imponen restricciones de uso comercial y de redistribución distintas de MIT.
- Una de las imágenes de ejemplo (tizón tardío en tomate) procede de PlantVillage y se distribuye bajo CC BY-SA 3.0, lo que impone obligaciones de atribución y compartir igual sobre ese contenido.
- La instalación falla con algunos gestores de archivos («No se ha podido analizar el paquete»); hay que abrir el APK desde el navegador.
- Las versiones 1.0.0 y 1.0.1 usaban otra clave de firma y requieren desinstalación previa, lo que borra el historial.
- No hay datos publicados sobre sesgos, alucinación o comportamiento multilingüe del sistema.
- El tamaño del repo (29 GB) y del APK (3,93 GB) lo hacen poco práctico para distribución masiva o integración en pipelines automatizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/msapino/fitodex
- Model card / licencia mixta: https://huggingface.co/msapino/fitodex/blob/main/README.md
- Gemma Terms of Use (referenciado, no enlazado explícitamente en la ficha): no disponible
- Dataset PlantVillage: https://github.com/spMohanty/PlantVillage-Dataset
- Artículo de PlantVillage (Mohanty, Hughes, Salathé, Frontiers in Plant Science 7:1419, 2016): no disponible como enlace directo en la información proporcionada
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Repositorio del proyecto con instrucciones de compilación: mencionado en la model card pero sin URL en la información disponible
