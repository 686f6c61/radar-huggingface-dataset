# desert-ant-labs/moderator

## Resumen

Moderator es un modelo de clasificación de imágenes especializado en detección de contenido NSFW (desnudez y actividad sexual), desarrollado por Desert Ant Labs. Su propósito es marcar imágenes antes de que se suban o se muestren en una aplicación, ejecutándose íntegramente en el dispositivo del usuario sin enviar datos a servidores externos. El modelo se distribuye en dos formatos compilados de 8 bits: Core ML para plataformas Apple y LiteRT/TFLite para el resto.

El modelo es deliberadamente compacto: 9,7 MB en Core ML y 9,2 MB en LiteRT, lo que permite inferencia local en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Devuelve una puntuación de 0 a 1 junto con una decisión binaria según un umbral configurable (0,5 por defecto) y desglose por regiones (pezones, genitales, glúteos, desnudez y acto sexual), lo que permite aplicar políticas matizadas como permitir torso desnudo.

Su relevancia actual radica en dos factores: la privacidad por diseño (las imágenes nunca salen del dispositivo) y la procedencia controlada de los datos de entrenamiento, un rasgo poco habitual en modelos de moderación NSFW, donde lo normal es recurrir a raspado web. La licencia es propietaria de tipo *source-available*.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de imágenes (detalle no disponible); compilada a Core ML y LiteRT/TFLite |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | int8 (pesos distribuidos ya cuantizados) |
| Idiomas soportados | no aplica (clasificación visual; sin idiomas) |
| Licencia | desert-ant-labs-source-available (propietaria, *source-available*) |
| Formato de pesos | `moderator.mlmodelc` (Core ML compilado, int8) y `moderator.tflite` (LiteRT/TFLite, int8) |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna concreta (familia de red, número de capas o parámetros). Lo que sí se especifica es que el modelo se distribuye como artefactos compilados y cuantizados a int8 para dos runtimes: Core ML (Apple) y LiteRT/TFLite (multiplataforma). La salida es multi-etiqueta a nivel de región, con puntuaciones independientes para `nipples`, `genitals`, `buttocks`, `nude` y `sexAct`, y la puntuación global es el máximo de las regiones que la política activa considera.

En cuanto a datos, el autor afirma que la procedencia está totalmente controlada: nada se ha raspado de internet. Cada imagen de entrenamiento es o bien de licencia permisiva (dominio público o Creative Commons) o generada sintéticamente. El modelo está ajustado para aceptar fotos reales de bañador y lencería y marcar desnudez y contenido sexual reales. No se indican el número de imágenes, la composición exacta del dataset ni si hubo fases de ajuste fino específicas.

## Capacidades

- Clasificación binaria NSFW con puntuación continua de 0 a 1 y umbral configurable.
- Desglose por regiones: `nipples`, `genitals`, `buttocks`, `nude`, `sexAct`.
- Políticas configurables: `standard` y `allowTopless` (ignora el torso desnudo aislado, pero sigue marcando genitales, glúteos, desnudez completa y actividad sexual).
- Modos de calidad que intercambian velocidad por exhaustividad: `fast` (un recorte central), `balanced` (cuatro mosaicos multiescala) y `accurate` (los mosaicos y sus reflejos).
- Procesamiento de orientación EXIF al decodificar ficheros y `Data`.
- Cancelación de tareas en curso (lanza `CancellationError`).
- Ejecución totalmente en dispositivo, sin envío de imágenes a servidores.
- Soporte multiplataforma mediante SDK: Swift, Kotlin y JavaScript/TypeScript (navegador y Node).

## Casos de uso

- Moderación previa a la subida en apps de fotos y redes sociales: el SDK puntúa la imagen en el propio dispositivo antes de enviarla al backend, de modo que el contenido NSFW se bloquea o difumina sin que la imagen llegue a salir del teléfono.
- Filtrado de avatares y fotos de perfil: con el umbral por defecto (0,5) y el modo `accurate` se obtiene un 88 % de recall y un 94 % de especificidad, adecuado para bloquear imágenes problemáticas en el registro de usuario.
- Moderación de vídeo en tiempo casi real: el modo `fast` (74 % de recall, 97 % de especificidad) puntúa un recorte central por fotograma; muestreando varios fotogramas se recupera recall y se mantiene el coste bajo.
- Aplicación de políticas matizadas: con `allowTopless` se permite torso desnudo en contextos como playa o piscina, mientras se siguen marcando genitales, glúteos, desnudez completa y actividad sexual.
- Moderación en clientes de escritorio y web: el paquete npm con núcleo nativo para Node o LiteRT en el navegador permite filtrar imágenes subidas a un foro o a una herramienta interna sin montar infraestructura de inferencia en servidor.
- Cumplimiento de privacidad en sectores regulados: al no salir la imagen del dispositivo, encaja en flujos donde el envío de contenido sensible a terceros plantea problemas de RGPD o de política interna.
- Prefiltrado en pipelines de contenido generado por usuarios: descartar en origen el contenido NSFW antes de pasarlo a revisión humana, reduciendo el volumen que llega a los moderadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes. El autor sí publica métricas de recall y especificidad por modo de calidad:

| Calidad | Recall | Especificidad | Uso recomendado |
|---|---:|---:|---|
| `fast` | 74 % | 97 % | Fotogramas de vídeo; el muestreo entre fotogramas recupera recall |
| `balanced` | 84 % | 95 % | Mayor recall por fotograma |
| `accurate` (por defecto) | 88 % | 94 % | Imágenes sueltas |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 9,7 MB (Core ML) o 9,2 MB (LiteRT) y se ejecuta en el propio dispositivo, sin GPU dedicada.
- GPU recomendadas: no requiere GPU de servidor; usa la aceleración disponible del dispositivo (Neural Engine/GPU en Apple vía Core ML, aceleración LiteRT en Android y otras plataformas).
- Cabe en cualquier dispositivo de consumo: móviles, portátiles, navegador y Node.
- Opciones de despliegue: SDK oficial para Swift (Core ML), Kotlin (LiteRT) y JavaScript/TypeScript (navegador con `@litertjs/core` y Node con núcleo nativo precompilado).
- Latencia y throughput: no disponibles en la información proporcionada; el modo `fast` está pensado para fotogramas de vídeo, lo que sugiere latencias bajas por fotograma, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Ejecución | Licencia | Notas |
|---|---|---|---|---|---|
| Moderator (Desert Ant Labs) | Clasificador NSFW multi-región | 9,2–9,7 MB (int8) | En dispositivo (Core ML, LiteRT) | Source-available propietaria | Procedencia de datos controlada; salida por regiones y políticas |
| Clasificadores NSFW genéricos de la comunidad (p. ej. basados en ResNet/ViT) | Clasificador binario NSFW | Variable, a menudo decenas o cientos de MB | Servidor o dispositivo | Variable (a menudo permisiva) | Datasets habitualmente raspados; sin desglose por regiones |
| APIs comerciales de moderación de imágenes | Servicio en la nube | no aplica | Servidor del proveedor | Comercial | Requieren enviar la imagen fuera del dispositivo; coste por llamada |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones por región no son probabilidades calibradas: un 0,8 no significa un 80 % de probabilidad; sirven para ordenar imágenes, no como medida de confianza.
- El recall no es perfecto: en el modo por defecto (`accurate`) es del 88 %, por lo que aproximadamente una de cada ocho imágenes NSFW podría no marcarse; en `fast` baja al 74 %.
- La especificidad también es imperfecta (94 % en `accurate`), de modo que algunas imágenes seguras se marcarán como NSFW; conviene ajustar el umbral según el coste relativo de falsos positivos y negativos.
- La licencia es propietaria *source-available* (`desert-ant-labs-source-available`), con términos en https://license.desertant.com/; es imprescindible revisarlos antes de cualquier uso comercial.
- El modelo está etiquetado como `not-for-all-anchored`/`not-for-all-audiences` en Hugging Face por la naturaleza de su tarea; su uso debe enmarcarse en moderación legítima.
- No se especifican idiomas ni capacidades de texto: es exclusivamente un clasificador de imágenes.
- No se detallan sesgos demográficos ni de otro tipo; al ser un modelo de moderación, conviene auditar su comportamiento en distintos grupos y tipos de cuerpo antes de producción.
- El SDK descarga los pesos de Hugging Face en el primer uso y los cachea: hay que prever conectividad inicial o empaquetar los pesos en la app.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/moderator
- Pesos v1.1.0: https://huggingface.co/desert-ant-labs/moderator/tree/v1.1.0
- Demo: https://desertant.com/models/moderator/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/moderator.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
- Descarga y caché de modelos: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Licencia: https://license.desertant.com/
