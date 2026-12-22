# desert-ant-labs/moderator

## Resumen

Moderator es un clasificador de imágenes para moderación de contenido NSFW desarrollado por Desert Ant Labs. Su función es puntuar una imagen de 0 a 1 en función de la presencia de desnudez o actividad sexual, permitiendo aplicar un umbral configurable (0,5 por defecto) para obtener una decisión binaria. El modelo está diseñado específicamente para ejecutarse en el dispositivo (on-device), de modo que las imágenes no abandonan el hardware del usuario.

El punto fuerte del modelo es su tamaño reducido: los pesos ocupan 9,3 MB en formato Ant Kernels con cuantización int8, lo que lo hace apto para despliegue en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. Además de la puntuación global, devuelve confianza por región (pezones, genitales, nalgas, desnudez y actividad sexual), lo que permite políticas granulares como "permitir torso desnudo".

Es relevante porque cubre la moderación de imágenes en el cliente sin enviar contenido sensible a servidores, con SDKs oficiales en Swift, Kotlin y JavaScript, y con entrenamiento basado únicamente en datos con licencia y sintéticos. La versión actual de los pesos es v1.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imágenes; la model card no detalla la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen) |
| Tipos de cuantizacion | int8 (formato Ant Kernels) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | desert-ant-labs-source-available (source available, términos en license.desertant.com) |
| Formato de pesos | Ant Kernels (`ant/moderator.antk`, int8, 9,3 MB); el SDK de Swift genera un modelo Core ML a partir de este archivo |
| Tarea | image-classification (moderación de contenido NSFW) |
| Entrada | Imagen (archivo, imagen de plataforma o píxeles RGB/RGBA) |
| Salida | Puntuación NSFW 0-1, decisión booleana según umbral y confianza por región (nipples, genitals, buttocks, nude, sexAct) |
| Resolución máxima de entrada | 2^25 píxeles (33,5 millones); se reduce manteniendo la relación de aspecto |
| Plataformas | iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador, Node |
| Librería | desert-ant (SDK propio) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna de la red neuronal (tipo de backbone, número de capas o parámetros). Lo que sí se indica es que el modelo se distribuye en formato Ant Kernels con cuantización int8 y que el SDK de Swift construye un modelo Core ML a partir de ese archivo, mientras que el resto de plataformas lo ejecutan directamente sobre Ant Kernels (en navegador, mediante WebAssembly).

Respecto al entrenamiento, el autor declara que el modelo se ha entrenado "únicamente con datos con licencia y sintéticos". No se detallan el número de imágenes, la composición del dataset ni si hubo etapas de ajuste fino o refuerzo. Sí se menciona que está ajustado para dejar pasar fotos reales de bañador y lencería mientras marca desnudez y contenido sexual reales.

Un detalle técnico relevante es la estrategia de inferencia por recortes: el SDK puntúa varios recortes de la imagen y toma el máximo. El modo `accurate` (el usado en la evaluación) puntúa cuatro mosaicos multiescala y sus versiones espejo; `balanced` puntúa los cuatro mosaicos; `fast` puntúa un único recorte central, pensado para fotogramas de vídeo. Además, el canal alfa se ignora (un píxel transparente cuenta como el color almacenado debajo), y el SDK respeta la orientación EXIF al decodificar.

## Capacidades

- Clasificación binaria de contenido NSFW con puntuación continua de 0 a 1 y umbral configurable (0,5 por defecto).
- Detección por región: `nipples`, `genitals`, `buttocks`, `nude` y `sexAct`, con una confianza independiente por región.
- Políticas configurables: `standard` y `allowTopless` (ignora el torso desnudo aislado, pero sigue marcando genitales, nalgas, desnudez total y actividad sexual).
- Control de equilibrio velocidad/recall mediante el parámetro `quality` (`fast`, `balanced`, `accurate`).
- Inferencia on-device en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Procesamiento local: las imágenes no salen del dispositivo.
- Gestión de imágenes grandes: reducción automática a 2^25 píxeles manteniendo la relación de aspecto.
- Cancelación de tareas en curso (en Swift lanza `CancellationError`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Moderación antes de subir contenido en una red social o foro: el cliente puntúa la imagen localmente antes de enviarla al servidor; si la puntuación supera el umbral, se bloquea la subida sin transmitir la imagen.
- Difuminado automático en galerías y mensajería: al recibir una foto, el SDK devuelve `isNSFW` y la aplicación aplica blur antes de mostrarla, con la opción de que el usuario la revele manualmente.
- Moderación de fotogramas de vídeo en tiempo casi real: con `quality: fast` (un único recorte central) se puede puntuar cada fotograma con menor coste computacional.
- Aplicación de políticas por región: por ejemplo, un foro con política `allowTopless` deja pasar torsos desnudos pero bloquea genitales, nalgas o actividad sexual, usando las confianzas por región en lugar de la puntuación global.
- Cumplimiento normativo y privacidad: aplicaciones que no pueden enviar imágenes de usuarios a terceros pueden ejecutar la moderación íntegramente en el dispositivo, con 9,3 MB de pesos descargados una sola vez y cacheados.
- Moderación en el navegador: mediante el build WebAssembly del paquete `@desert-ant-labs/moderator`, un formulario web puede validar una imagen antes de enviarla, sin backend adicional.
- Procesamiento por lotes en servidor con Node: usando el subpath `/native` (precompilado para linux-x64, linux-arm64 y darwin-arm64) y píxeles decodificados con `sharp`, se puede moderar una cola de imágenes en un pipeline backend.
- Control parental o filtrado en aplicaciones infantiles: clasificación local de imágenes recibidas o mostradas, con umbral más alto para reducir falsos positivos a costa de mayor recall.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de precisión, recall, AUC ni comparaciones numéricas con otros modelos. Solo se afirma cualitativamente que el modelo está ajustado para dejar pasar fotos reales de bañador y lencería y para marcar desnudez y contenido sexual reales.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; los pesos ocupan 9,3 MB en int8, por lo que la huella de memoria es mínima y cabe en cualquier dispositivo.
- GPU recomendadas: no se especifican. El modelo está pensado para ejecución on-device en CPU/GPU/NPU de móviles y ordenadores; en Swift se compila a Core ML (puede usar Neural Engine en Apple Silicon), y en el resto de plataformas se ejecuta sobre Ant Kernels.
- Cabe en GPU consumer: sí, con enorme margen; también en dispositivos móviles de gama media y en navegador vía WebAssembly.
- Opciones de despliegue: SDK oficial de Desert Ant en Swift (Swift Package Manager, versión 7.0.3 o superior), Kotlin (BOM `ai.desertant:bom:7.0.3`) y JavaScript (`@desert-ant-labs/moderator`, con build de navegador y subpath `/native` para Node en linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia; solo indica que el modo `fast` es el más rápido (un recorte) y `accurate` el más costoso (cuatro mosaicos más sus espejos).

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. Como referencia estructural, este modelo se diferencia de clasificadores NSFW genéricos por su formato de despliegue (Ant Kernels int8 de 9,3 MB, con SDKs nativos multiplataforma y ejecución on-device), pero no hay cifras públicas que permitan comparar precisión o recall frente a alternativas.

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|
| desert-ant-labs/moderator | No disponible | No aplica | Source available | On-device, SDK multiplataforma | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las puntuaciones por región no son probabilidades calibradas: la model card advierte explícitamente que un 0,8 no significa un 80 % de probabilidad. Sirven para ordenar imágenes, no para interpretarlas como confianza estadística.
- El umbral por defecto (0,5) es un compromiso: subirlo reduce falsos positivos sobre imágenes seguras a costa de dejar pasar más contenido NSFW.
- El modelo está ajustado para no marcar bañador y lencería reales, lo que implica un riesgo de falsos negativos en imágenes ambiguas o de contenido sexual no explícito.
- La licencia es "source available" (desert-ant-labs-source-available), no open source estándar: es necesario revisar los términos en license.desertant.com antes de usar el modelo comercialmente.
- El modelo está etiquetado como `not-for-all-audiences`, por lo que su uso y su distribución deben tratarse con las precauciones habituales de contenido sensible.
- El canal alfa se ignora: los píxeles transparentes se interpretan como el color subyacente, lo que puede afectar a imágenes con transparencias. En Android, la model card recomienda decodificar con `inPremultiplied = false`.
- Las imágenes de más de 2^25 píxeles se reducen al decodificar, por lo que detalles finos en imágenes muy grandes pueden perderse.
- No se publican datos de sesgo, evaluación por demografía ni métricas de robustez frente a imágenes adversariales.
- No hay información sobre idiomas ni texto: el modelo solo procesa imágenes, por lo que no puede moderar contenido textual.
- El despliegue depende de los SDK propios de Desert Ant; no se ofrece un formato estándar (safetensors, ONNX, GGUF) para integrarlo en otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/moderator
- Pesos v1.3.0: https://huggingface.co/desert-ant-labs/moderator/tree/v1.3.0
- Demo: https://desertant.com/models/moderator/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos y caché de descargas del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#model-downloads-and-caching
- Documentación fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/moderator.md
