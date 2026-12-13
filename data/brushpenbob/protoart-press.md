# brushpenbob/protoart-press

## Resumen

ProtoArt Press no es un modelo de inteligencia artificial, sino una aplicación de escritorio para macOS distribuida a través de Hugging Face. Desarrollada por el usuario brushpenbob bajo el paraguas del proyecto theprotoart, la herramienta comprime imágenes, PDF, vídeo y audio en local, sin realizar ninguna conexión de red. Su relevancia radica en que ofrece un pipeline de compresión por lotes con control de calidad (presupuesto de daño medido en SSIM) y procesamiento íntegramente en el dispositivo, lo que evita subir material sensible a servicios externos.

El repositorio aloja el binario `ProtoArt-Press-2.2.1.dmg` (116 MB) junto con el código fuente en GitHub. Requiere macOS 13 o superior y Apple Silicon (M1 o posterior). La compresión de vídeo se apoya en los codificadores hardware HEVC y H.264 de Apple, mientras que la de imagen busca la calidad JPEG más baja que respete un umbral de SSIM por foto. No hay pesos, arquitectura neuronal ni parámetros que evaluar: la ficha describe, por tanto, las capacidades del software y no las de un modelo generativo.

La licencia es Apache-2.0 y el repositorio ocupa 0,5 GB. Al no existir pipeline de Hugging Face ni idiomas declarados, las secciones de arquitectura, benchmarks y requisitos de hardware se reinterpretan en términos de la aplicación: motores de códec, requisitos de sistema y rendimiento estimado del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación nativa de macOS; motores de códec del sistema (ImageIO/CoreGraphics para imagen, AVFoundation para vídeo y audio) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica; niveles de calidad JPEG por presupuesto SSIM, HEVC/H.264 en calidad constante, AAC y Apple Lossless |
| Idiomas soportados | no disponible (interfaz de la app; no declarados en el repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible; se distribuye un `.dmg` (116 MB) y código fuente |
| Version | 2.2.1 |
| Sistema operativo | macOS 13 o superior |
| CPU | Apple Silicon (M1 o posterior) |
| Tamaño del repositorio | 0,5 GB |
| SHA-256 del binario | `93893e81d9004023283f7662d2476b0171bac2de22515508cc7422ada8114a81` |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La aplicación orquesta códecs del sistema: para imagen, busca iterativamente la calidad JPEG mínima que mantiene la similitud estructural (SSIM) por encima de un presupuesto configurable por foto, y reempaqueta los PNG de forma sin pérdida. Para PDF, recompone únicamente las imágenes incrustadas, redimensionándolas según el tamaño con que se muestran en la página, y copia sin tocar texto, fuentes y arte vectorial.

En vídeo emplea los codificadores hardware HEVC o H.264 de Apple en modo de calidad constante, con reescalado opcional. La versión 2.2.1 introduce un motor de vídeo nativo que libera cada fotograma a medida que avanza, manteniendo la memoria plana independientemente de la duración del clip, y que se ejecuta a baja prioridad y se detiene si escasea la memoria; los vídeos con transparencia se conservan intactos. En audio soporta AAC y Apple Lossless. El modo CONVERT (novedad en 2.2) acepta JPEG, PNG, HEIC, TIFF, WebP, AVIF y RAW de cámara, y exporta a JPEG, PNG, HEIC, WebP o TIFF, con reescalado, renombrado por patrón, marca de agua y recetas reutilizables.

## Capacidades

- Compresión de imágenes JPG y PNG con control de calidad basado en SSIM y reempaquetado sin pérdida de PNG.
- Compresión de PDF que reoptimiza solo las imágenes incrustadas, preservando texto, fuentes y vectores.
- Compresión de vídeo MP4, MOV y M4V con HEVC o H.264 hardware en calidad constante y reescalado opcional.
- Compresión de audio en WAV, AIFF, FLAC, MP3, M4A y CAF a AAC o Apple Lossless.
- Conversión de formato de imagen entre JPEG, PNG, HEIC, TIFF, WebP, AVIF y RAW de cámara.
- Reescalado, renombrado por patrón (nombre, número, fecha de captura, tamaño) y marca de agua de texto o logotipo.
- Recetas guardables para aplicar el mismo flujo a lotes posteriores.
- Orientación automática de fotos y eliminación de metadatos de localización.
- Umbral mínimo de ahorro, carpeta `Pressed` o reemplazo en el sitio con envío de originales a la papelera.
- Funcionamiento totalmente offline: la app no realiza conexiones de red.

## Casos de uso

- Reducción de peso de portfolios fotográficos: se aplica un presupuesto SSIM por foto para bajar la calidad JPEG hasta el límite aceptable, con lo que se obtiene el menor tamaño posible sin degradación perceptible en pantalla.
- Preparación de PDF para correo o portales administrativos: el texto y las fuentes se conservan intactos y solo se recomprimen las imágenes, ajustadas al tamaño de visualización en página, lo que reduce el archivo sin afectar a la legibilidad ni a la búsqueda de texto.
- Archivo doméstico de vídeo familiar: se transcodifica a HEVC con el codificador hardware del Mac en calidad constante; el motor 2.2.1 mantiene la memoria plana en grabaciones largas, por lo que es viable procesar clips de horas sin agotar la RAM.
- Digitalización de audio para bibliotecas musicales: conversión de WAV o FLAC a AAC o Apple Lossless según el destino (reproducción móvil o archivo maestro).
- Estandarización de lotes de imágenes de un equipo de diseño: el modo CONVERT unifica formatos de entrada dispares (HEIC, RAW, TIFF, WebP) a un formato de salida único, con renombrado por patrón y marca de agua aplicada mediante receta.
- Publicación de material con datos sensibles: al no existir conexiones de red y eliminar la geolocalización de las fotos, la herramienta es apta para flujos con requisitos de confidencialidad, como documentación médica o jurídica escaneada.
- Optimización de assets web antes de subirlos a un CMS: compresión por lotes de JPG y PNG con umbral mínimo de ahorro, de modo que los archivos que no ganan tamaño suficiente se descarten automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de ratio de compresión, tiempos de proceso ni métricas SSIM medidas; solo describe el método (búsqueda de la calidad JPEG mínima bajo un presupuesto SSIM y uso de los codificadores hardware de Apple).

## Requisitos de hardware

- Sistema: macOS 13 (Ventura) o superior, exclusivamente Apple Silicon (M1 o posterior).
- Almacenamiento: 116 MB para el `.dmg`; el repositorio completo ocupa 0,5 GB.
- Memoria: el motor de vídeo 2.2.1 mantiene consumo plano independientemente de la duración del clip; no se publican cifras de RAM pico.
- Aceleración: codificadores hardware HEVC y H.264 integrados en los chips Apple Silicon; no se documenta uso de GPU discreta ni eGPU.
- Despliegue: instalación arrastrando la app a la carpeta Aplicaciones; no se distribuye vía Homebrew, Mac App Store ni contenedores.
- Firma: el binario no está notarizado, por lo que el primer arranque requiere clic derecho > Abrir o autorización en Ajustes del Sistema > Privacidad y seguridad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Plataforma | Formatos de entrada | Procesamiento local | Licencia | Distribución |
|---|---|---|---|---|---|
| ProtoArt Press 2.2.1 | macOS (Apple Silicon) | JPG, PNG, PDF, MP4, MOV, M4V, WAV, AIFF, FLAC, MP3, M4A, CAF, HEIC, TIFF, WebP, AVIF, RAW | Sí, sin red | Apache-2.0 | `.dmg` en Hugging Face y código en GitHub |
| ImageOptim | macOS | Imágenes raster | Sí | Open source (GPL) | Web y Homebrew |
| HandBrake | macOS, Windows, Linux | Vídeo | Sí | GPL | Web y gestores de paquetes |
| Squoosh | Navegador | Imágenes | Sí (WASM en el navegador) | Apache-2.0 | Web |

La comparativa se limita a herramientas de compresión, dado que no existe un modelo de IA equivalente en el repositorio. ProtoArt Press se diferencia por integrar imagen, PDF, vídeo y audio en una sola app nativa y por el control de calidad vía SSIM; sus alternativas cubren cada formato por separado.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, código ni imágenes; cualquier evaluación como modelo lingüístico carece de sentido.
- Exclusivo de macOS 13 o superior sobre Apple Silicon; no hay versión para Intel, Windows ni Linux.
- El binario no está notarizado, lo que exige un paso manual de autorización en el primer arranque y puede bloquearse en entornos gestionados con políticas estrictas.
- La compresión de imagen es con pérdida (JPEG) salvo el reempaquetado de PNG; el presupuesto SSIM es una aproximación perceptual y no garantiza ausencia de artefactos en todo tipo de contenido.
- La compresión de vídeo depende de los codificadores hardware de Apple; la calidad y el rendimiento variarán según el chip (M1 frente a M3/M4).
- No se documentan idiomas de interfaz ni localización; la model card está redactada en inglés.
- Sin métricas publicadas de ratio de compresión, tiempos o consumo, no es posible estimar el ahorro antes de probarla.
- La licencia Apache-2.0 permite uso comercial, pero al no haber notarización ni auditoría de seguridad publicada, conviene verificar el binario contra el SHA-256 indicado antes de desplegarlo en flotas corporativas.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brushpenbob/protoart-press
- Binario 2.2.1: https://huggingface.co/brushpenbob/protoart-press/resolve/main/ProtoArt-Press-2.2.1.dmg
- Código fuente y notas de versión: https://github.com/theprotoart/protoart-press
