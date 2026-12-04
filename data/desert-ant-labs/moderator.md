# desert-ant-labs/moderator

## Resumen

Moderator es un clasificador de imágenes diseñado para detectar desnudos y contenido sexual antes de que una imagen se suba o se muestre en una aplicación. Lo desarrolla Desert Ant Labs y se distribuye como un componente del SDK desert-ant-core, con pesos compilados en Core ML (int8) para Apple y en LiteRT/TFLite (int8) para el resto de plataformas. El modelo es deliberadamente minúsculo: 9,7 MB en Core ML y 9,2 MB en LiteRT, lo que permite ejecutarlo íntegramente en el dispositivo sin enviar imágenes a un servidor.

La salida es un score de 0 a 1 para desnudo o actividad sexual, junto con decisiones por región (pezones, genitales, glúteos, desnudo y acto sexual), lo que permite aplicar políticas como "permitir torso desnudo" sin rechazar la imagen completa. El umbral por defecto es 0,5 y es configurable. La relevancia ahora es doble: por un lado, la procedencia de los datos de entrenamiento está controlada (solo datos con licencia permisiva o sintéticos, sin scraping de internet); por otro, el despliegue on-device evita los problemas de privacidad y latencia de enviar imágenes a un servicio en la nube.

No es un modelo generativo ni un LLM: es un clasificador de imágenes pequeño, orientado a moderación de contenido, con licencia source-available propia de Desert Ant Labs y con la etiqueta not-for-all-audiences en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificación de imágenes (detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | int8 (Core ML y LiteRT/TFLite) |
| Idiomas soportados | no aplica (clasificador de imágenes); la documentación está en inglés |
| Licencia | desert-ant-labs-source-available (license: other) |
| Formato de pesos | Core ML compilado (.mlmodelc), LiteRT/TFLite (.tflite) |
| Tamaño de los pesos | 9,7 MB (Core ML int8), 9,2 MB (LiteRT int8) |
| Entrada | imagen (archivo, píxeles RGB/RGBA, UIImage, Bitmap, ImageData, etc.) |
| Salida | score NSFW 0-1, decisión booleana según umbral, scores por región (nipples, genitals, buttocks, nude, sexAct) |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Versión de pesos | v1.1.0 |
| Descargas | 1.238 |
| Likes | 10 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible: la model card solo indica que es un clasificador de imágenes exportado a Core ML y LiteRT/TFLite en int8, y que el SDK puntúa varios recortes (crops) por imagen y toma el máximo como score final. El ajuste `quality` controla cuántos recortes se evalúan: `fast` puntúa un recorte central, `balanced` cuatro teselas multiescala y `accurate` esas teselas más sus espejos, que es la configuración con la que se evalúa el modelo.

El dato diferencial está en los datos de entrenamiento: según el autor, ninguna imagen se ha extraído de internet; todas son de dominio público o Creative Commons, o bien generadas de forma sintética. La model card se interrumpe al describir esta sección, por lo que no se especifican el número de imágenes, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales. Tampoco se documenta el uso de técnicas como RLHF/DPO, que en un clasificador de imágenes no aplicarían del mismo modo.

## Capacidades

- Clasificación binaria de contenido NSFW (desnudo o actividad sexual) con score continuo de 0 a 1 y umbral configurable (por defecto 0,5).
- Detección por región: pezones, genitales, glúteos, desnudo y acto sexual, con un score independiente por cada una.
- Políticas configurables: `standard` y `allowTopless`, que ignora el torso desnudo aislado pero sigue marcando genitales, glúteos, desnudo completo y acto sexual.
- Ajuste de calidad/recall: `fast` (recall 74 %, especificidad 97 %), `balanced` (84 % / 95 %) y `accurate` (88 % / 94 %, configuración de evaluación).
- Ejecución totalmente on-device: las imágenes no salen del dispositivo.
- Soporte multiplataforma mediante SDK en Swift, Kotlin y JavaScript/TypeScript (navegador y Node).
- Manejo de orientación EXIF al decodificar archivos y datos.
- Cancelación de tareas en curso (en Swift lanza `CancellationError`).
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Moderación previa a la subida en apps de fotos y redes sociales: el SDK analiza la imagen en el dispositivo antes de enviarla al servidor y permite difuminarla o bloquearla según `result.isNSFW`, sin coste de subida ni exposición de contenido sensible.
- Filtrado de avatares y fotos de perfil: con `quality: accurate` y umbral 0,5 se obtiene un recall del 88 % y una especificidad del 94 %, suficiente para interceptar la mayoría de desnudos manteniendo baja la tasa de falsos positivos en fotos de playa o ropa interior.
- Moderación de vídeo en tiempo casi real: con `quality: fast` (un recorte central) se procesan fotogramas a bajo coste y se recupera recall muestreando varios fotogramas, útil para previsualizaciones o transmisiones.
- Aplicaciones de mensajería con detección de sexting no consentido: el análisis local evita que la imagen salga del dispositivo del usuario, lo que encaja con requisitos de privacidad y con marcos regulatorios de protección de menores.
- Políticas de contenido diferenciadas por producto: `allowTopless` permite implementar una política que acepte torso desnudo pero rechace genitales, glúteos, desnudo completo y acto sexual, sin necesidad de un segundo modelo.
- Moderación en el navegador o en Node sin backend de visión: el paquete `@desert-ant-labs/moderator` con `@litertjs/core` permite clasificar imágenes en el cliente o en un servicio Node con pesos de 9,2 MB descargados bajo demanda y cacheados.
- Cumplimiento en dispositivos sin conectividad o con ancho de banda limitado: al pesar menos de 10 MB y ejecutarse en local, es viable en Android, iOS, Linux, Windows, tvOS y visionOS sin depender de una API externa.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un clasificador de imágenes. Sí ofrece métricas de recall y especificidad por configuración de calidad:

| Calidad | Recall | Especificidad | Uso recomendado |
|---|---:|---:|---|
| `fast` | 74 % | 97 % | Fotogramas de vídeo; el muestreo entre fotogramas recupera recall |
| `balanced` | 84 % | 95 % | Mayor recall por fotograma |
| `accurate` (por defecto) | 88 % | 94 % | Imágenes sueltas |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card advierte que los scores por región ordenan imágenes pero no son probabilidades calibradas: un 0,8 no equivale a un 80 % de probabilidad.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo corre en CPU/GPU/NPU del dispositivo con pesos int8 de menos de 10 MB.
- GPU recomendadas: no requiere GPU dedicada; se ejecuta en Apple Neural Engine/Core ML en plataformas Apple y en LiteRT (CPU o aceleradores disponibles) en Android, Linux, Windows, navegador y Node.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles de gama baja, dado el tamaño del modelo.
- Opciones de despliegue: SDK oficial de Desert Ant Labs para Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (LiteRT en navegador y Node). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica; dependen del dispositivo y del ajuste `quality` (de un recorte a ocho recortes por imagen en `accurate`).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desert Ant Moderator | Clasificador de imágenes NSFW on-device | 9,2-9,7 MB (int8) | Score global y por región, políticas configurables | Source-available (Desert Ant Labs) | Hugging Face, SDK Swift/Kotlin/JS |
| Clasificadores NSFW genéricos basados en CNN/ViT | Clasificador de imágenes | Variable (decenas a cientos de MB) | Score binario o por categorías | Variable (a menudo permisiva) | Repositorios públicos |
| APIs de moderación en la nube | Servicio gestionado | No aplica | Moderación multimodal | Comercial | Servicios de pago |

No se dispone de datos de benchmarks comparativos con alternativas concretas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento entre modelos queda como no disponible. La ventaja diferencial documentada de Moderator es el tamaño reducido, la procedencia controlada de los datos y la inferencia local.

## Limitaciones y advertencias

- Los scores por región no son probabilidades calibradas; no deben interpretarse como porcentajes de confianza.
- El recall no es perfecto: en la configuración de evaluación (`accurate`) es del 88 %, por lo que aproximadamente una de cada ocho imágenes NSFW podría pasar; en `fast` baja al 74 %.
- La especificidad del 94 % en `accurate` implica falsos positivos sobre imágenes seguras, con impacto en experiencias de usuario si el umbral no se ajusta.
- La model card está incompleta en la sección de datos de entrenamiento (se corta al describir la composición del dataset), por lo que no se puede verificar el volumen ni la diversidad de los datos.
- Licencia source-available propia (desert-ant-labs-source-available): es necesario revisar los términos en https://license.desertant.com/ antes de un uso comercial; no es una licencia de código abierto estándar.
- El repositorio tiene la etiqueta not-for-all-an-audiences y el modelo está pensado para moderación, no para visualización de contenido sensible.
- No cubre otros ejes de moderación (violencia, drogas, discurso de odio, texto en imágenes); su alcance es exclusivamente desnudo y contenido sexual.
- No hay información sobre sesgos demográficos ni sobre el rendimiento en distintos tonos de piel, tipos de cuerpo o contextos culturales.
- Dependencia del SDK de Desert Ant Labs y de la descarga de pesos desde Hugging Face en el primer uso; conviene planificar el cacheo en entornos sin red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/moderator
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/moderator/tree/v1.1.0
- Demo: https://desertant.com/models/moderator/
- Licencia: https://license.desertant.com/
- Repositorio del SDK desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md
- Documentación de descargas y cacheo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
