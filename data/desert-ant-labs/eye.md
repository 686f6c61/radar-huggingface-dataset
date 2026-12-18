# desert-ant-labs/eye

## Resumen

Eye es un modelo de clasificacion de imagenes desarrollado por Desert-Ant-Labs, disenado para ejecutarse en el dispositivo (on-device) y analizar fotografias de forma local. Etiqueta imagenes con 558 escenas, evalua su calidad tecnica (nitidez, ojos cerrados, encuadre), detecta personas, mascotas y rostros, puntua la estetica y propone recortes. Su proposito es que las aplicaciones puedan organizar, filtrar y priorizar bibliotecas fotograficas sin enviar imagenes a la nube.

El modelo se distribuye a traves de SDKs nativos para iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node, con un unico backend de inferencia (LiteRT en movil y WebAssembly en navegador) que garantiza que los mismos bytes de pixel lleguen al modelo en todas las plataformas. El repositorio ocupa 0,3 GB y la version de pesos actual es v1.2.0. El modelo se encuentra en estado beta.

Es relevante porque cubre una tarea de vision aplicada muy concreta (curacion y etiquetado de fotos) con un modelo compacto y multiplataforma, con confianzas calibradas que permiten fijar umbrales operativos (0,5 recomendado, 0,9 estricto) sin recalibrar por etiqueta. La licencia es source-available de Desert-Ant-Labs, no open source estandar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para clasificacion de imagenes; backend LiteRT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen; las etiquetas se exponen como identificadores) |
| Licencia | desert-ant-labs-source-available (licencia "other", enlace en license.desertant.com) |
| Formato de pesos | no disponible (distribucion via SDKs y LiteRT; repo de 0,3 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (tipo de backbone, numero de capas o parametros) ni los datos de entrenamiento (numero de imagenes, composicion del dataset, procesos de anotacion o ajuste). El modelo se ejecuta mediante LiteRT en plataformas moviles y mediante "Ant Kernels" compilados a WebAssembly en navegador, con builds nativos precompilados para linux-x64, linux-arm64 y darwin-arm64 en Node.

Un detalle tecnico destacable es la normalizacion de la entrada: todos los SDK leen los pixeles de forma identica, ignoran el canal alfa (un pixel transparente cuenta como el color subyacente, igual que Pillow en los pipelines que generaron los resultados del modelo), respetan la orientacion EXIF y reducen imagenes de mas de 2^25 pixeles (33,5 millones, como 8192 x 4096) manteniendo la relacion de aspecto. En Android se recomienda decodificar con `inPremultiplied = false` para conservar el color bajo pixeles transparentes.

## Capacidades

- Etiquetado de fotos con 558 escenas y confianza calibrada por etiqueta (0,5 recomendado, 0,9 estricto).
- Clasificacion del tipo de imagen: `photo`, `selfie`, `screenshot`, `photo_of_screen`, `receipt`, `document`, `id_card`, `whiteboard`, `map`, `chart_or_slide`, `meme_or_graphic`, `illustration_or_art`, `shopping_reference`, `medical_reference`, `repair_reference`, `other` y `reference`.
- Criterios de conservacion o descarte: `keeper`, `forgettable`, `accidental`, `technical_flaw`, `unusable`, `bad_framing`, `bad_lighting`, `test_or_duplicate_shot`, `reference_photo`, `low_content`.
- Evaluacion de calidad: `sharp`, `blurry` y otros indicadores de nitidez del encuadre.
- Analisis de rostros y personas: deteccion de caras, `eyesClosed`, fotos en grupo y retratos.
- Deteccion de mascotas (por ejemplo `dog`) y objetos.
- Puntuacion estetica en percentil (por ejemplo 0,81 significa "mejor que el 81 % de las fotos").
- Propuesta de recorte (`bestCrop(aspect:)`) y deteccion de rotacion (`rotation`).
- Agrupacion de duplicados (`Eye.duplicates`) y seleccion de la mejor toma de una rafaga (`Eye.best`).
- Deteccion de contenido sensible con umbral estricto.
- Ejecucion on-device multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Cancelacion cooperativa de tareas (`CancellationError` en Swift).

## Casos de uso

- Curacion automatica de bibliotecas fotograficas: el SDK etiqueta cada foto y permite filtrar por `has(.screenshot)` o `has(.receipt)` para archivar, o por `has(.dog) && !has(.blurry)` para conservar, usando los umbrales calibrados de 0,5 y 0,9.
- Deteccion de contenido sensible en apps de mensajeria o galerias: `has(.sensitive, .strict)` con umbral 0,9 permite ocultar imagenes antes de mostrarlas, con alta precision para acciones que no consultan al usuario.
- Seleccion de la mejor foto de una rafaga: `Eye.best(of: burst)` y la puntuacion estetica en percentil eligen la toma principal sin intervencion manual.
- Deduplicacion de galerias: `Eye.duplicates(in:dates:)` agrupa imagenes repetidas o casi identicas y devuelve los grupos ordenados, util en apps de almacenamiento y copias de seguridad.
- Generacion de miniaturas inteligentes: `bestCrop(aspect: 1)` propone un recorte cuadrado en coordenadas normalizadas 0-1, adecuado para avatares y vistas de cuadricula.
- Clasificacion de documentos y capturas: distinguir `receipt`, `document`, `id_card`, `whiteboard` o `chart_or_slide` permite enrutar automaticamente capturas a carpetas o flujos de digitalizacion.
- Control de calidad en flujos de subida: marcar `blurry`, `bad_framing` o `bad_lighting` antes de aceptar una foto en una app de inventario, inmobiliaria o de reparaciones.
- Procesamiento local en movil y escritorio sin conexion: al ejecutarse con LiteRT y WebAssembly, el analisis no requiere red, lo que encaja en apps con requisitos de privacidad o entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo esta disenado para inferencia on-device; el repositorio ocupa 0,3 GB, por lo que el peso en disco es reducido.
- VRAM o memoria de trabajo estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU dedicada.
- Cabe en dispositivos consumer (moviles iOS y Android, portatiles y navegador) segun la propia documentacion del SDK, aunque no se detallan minimos de hardware.
- Opciones de despliegue: SDKs oficiales para Swift (Swift Package Manager), Kotlin (BOM `ai.desertant:bom:7.0.1`) y JavaScript (`@desert-ant-labs/eye` para navegador y `/native` para Node con builds linux-x64, linux-arm64 y darwin-arm64). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eye (desert-ant-labs) | Clasificacion de imagenes on-device | no disponible | no aplica | source-available (desert-ant-labs) | SDKs multiplataforma + HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en los datos proporcionados, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Estado beta: el propio autor lo declara, por lo que la API y el comportamiento pueden cambiar.
- Licencia source-available de Desert-Ant-Labs, no open source estandar; es necesario revisar los terminos en license.desertant.com antes de cualquier uso comercial o redistribucion.
- No se han publicado datos de arquitectura, parametros ni entrenamiento, lo que dificulta evaluar sesgos y robustez.
- La calibracion de confianza es un punto critico: los umbrales 0,5 y 0,9 estan calibrados para las etiquetas del modelo, pero no se documenta su comportamiento fuera de la distribucion de entrenamiento.
- El canal alfa se ignora y las imagenes de mas de 33,5 millones de pixeles se reducen al decodificar, lo que puede afectar a analisis de detalle en imagenes muy grandes.
- En Android, un `Bitmap` premultiplicado pierde el color bajo pixeles transparentes; hay que decodificar con `inPremultiplied = false`.
- Las etiquetas se exponen como identificadores en ingles (`dog`, `blurry`, `eyesClosed`); no se documenta localizacion ni soporte multilingue de etiquetas.
- No se documentan limitaciones especificas de sesgo demografico o geografico en la informacion disponible.
- Riesgo de alucinacion de etiquetas: no se aportan tasas de falsos positivos o negativos por etiqueta, solo la recomendacion de umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/eye
- Pesos v1.2.0: https://huggingface.co/desert-ant-labs/eye/tree/v1.2.0
- Demo: https://desertant.com/models/eye/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion fuente de la model card: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/eye.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
