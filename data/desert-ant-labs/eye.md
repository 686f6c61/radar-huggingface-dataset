# desert-ant-labs/eye

## Resumen

Eye es un modelo de clasificación de imágenes desarrollado por Desert Ant Labs, diseñado específicamente para el análisis de fotografías en el propio dispositivo (on-device). A diferencia de los grandes modelos multimodales, Eye se centra en una tarea concreta: etiquetar, puntuar y recortar fotos de forma local, sin enviar datos a la nube. El modelo identifica el tipo de imagen (captura de pantalla, recibo, selfi, documento), el contenido (558 escenas distintas), la calidad técnica (desenfoque, ojos cerrados) y la presencia de personas, mascotas y rostros, todo ello con confianzas calibradas.

La relevancia de Eye radica en su enfoque de privacidad y eficiencia: se distribuye como pesos LiteRT/TFLite y Core ML, con tamaños de repositorio de 0,2 GB, lo que permite su ejecución en dispositivos móviles y de escritorio sin necesidad de GPU dedicada. El modelo está en estado beta y su licencia es "source-available" (código disponible pero no open source pleno), lo que condiciona su uso comercial.

La arquitectura subyacente no se detalla en la información proporcionada, pero por el pipeline y los formatos (LiteRT, TFLite, Core ML) se infiere un modelo de visión compacto optimizado para inferencia en el borde. No se especifican parámetros totales, longitud de contexto ni datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión para clasificación de imágenes, optimizado para LiteRT/TFLite y Core ML) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye en formato LiteRT/TFLite y Core ML, probablemente cuantizado para on-device) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | desert-ant-labs-source-available (licencia personalizada, enlace: https://license.desertant.com/) |
| Formato de pesos | LiteRT, TFLite, Core ML |

## Arquitectura y entrenamiento

No se proporciona información detallada sobre la arquitectura interna (tipo de backbone, número de capas, mecanismos de atención) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). La model card indica que el modelo genera etiquetas con confianzas calibradas, lo que sugiere un entrenamiento supervisado con calibración de probabilidades, probablemente mediante técnicas de calibración post-entrenamiento (temperature scaling o similar) para que los umbrales de 0,5 y 0,9 sean consistentes entre etiquetas.

El modelo está optimizado para inferencia en el borde: se ejecuta en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node. En navegador utiliza WebGPU o WebAssembly, y en el resto de plataformas emplea los runtimes nativos de LiteRT o Core ML. Esta orientación a dispositivos implica un diseño compacto, probablemente con cuantización y poda, aunque no se especifican los detalles técnicos.

## Capacidades

- Clasificación de imágenes en 558 escenas distintas (playa, perro, etc.) con confianza calibrada.
- Detección del tipo de foto: selfi, captura de pantalla, recibo, documento, tarjeta de identificación, pizarra, mapa, gráfico, meme, ilustración, referencia médica, etc.
- Evaluación de calidad fotográfica: nitidez, desenfoque, bokeh, momento cumbre, rotación.
- Análisis de personas: presencia de personas, foto grupal (tres o más rostros), retrato (un rostro principal), sonrisas, ojos cerrados, todos sonriendo, todos mirando.
- Análisis facial por rostro: ojos cerrados, sonrisa, mirando a cámara, mirando hacia otro lado, feliz, sorprendido.
- Detección de contenido sensible (etiqueta `sensitive` con subcategorías no detalladas).
- Puntuación estética (0-1, percentil de calidad estética).
- Detección de mascotas y personas.
- Selección de recortes (bestCrop) para miniaturas cuadradas u otras relaciones de aspecto.
- Detección de duplicados y selección del mejor de una ráfaga (burst).
- Soporte de orientación EXIF y rotación automática.
- Ejecución on-device en múltiples plataformas (iOS, Android, web, escritorio).
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling (es un modelo de visión especializado).

## Casos de uso

- Organización automática de bibliotecas fotográficas: el modelo etiqueta cada foto con escenas, tipo y calidad, permitiendo filtrar por "perro", "playa" o "recibo" sin conexión. Es adecuado porque funciona on-device y respeta la privacidad.
- Limpieza de galería: identifica fotos accidentales, borrosas, con los ojos cerrados o duplicadas, y sugiere cuáles eliminar. La confianza calibrada permite usar el umbral estricto (0,9) para acciones destructivas.
- Creación de miniaturas inteligentes: `bestCrop` selecciona el mejor recorte cuadrado para avatares o vistas previas, útil en apps de galería o redes sociales.
- Moderación de contenido sensible: la etiqueta `sensitive` con umbral estricto permite ocultar o marcar fotos potencialmente delicadas antes de mostrarlas, sin enviar imágenes a servidores externos.
- Selección de la mejor foto de una ráfaga: `Eye.best(of: burst)` elige la toma con mejor calidad técnica y momento cumbre, útil en apps de cámara o edición.
- Archivado de documentos y recibos: detecta capturas de pantalla, recibos y documentos para clasificarlos automáticamente en carpetas o para OCR posterior.
- Filtrado en apps de citas o redes sociales: detecta selfis, grupos, sonrisas y ojos cerrados para mejorar la presentación de perfiles.
- Análisis de calidad en pipelines de fotografía profesional: puntuación estética y detección de desenfoque para preseccionar imágenes antes de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, pero al ser un modelo LiteRT/TFLite de 0,2 GB de repositorio, se espera que quepa en memoria de dispositivos móviles (menos de 1 GB de RAM).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de móviles y en GPU integradas. En navegador puede usar WebGPU.
- Cabe en GPU consumer: sí, y en la mayoría de dispositivos móviles sin GPU dedicada.
- Opciones de despliegue: SDKs propios para Swift (iOS/macOS/tvOS/visionOS), Kotlin (Android), JavaScript (navegador y Node). Usa LiteRT/TFLite y Core ML como runtimes.
- Latencia y throughput: no disponibles. Al ser on-device, la latencia depende del dispositivo; se espera del orden de milisegundos a decenas de milisegundos por imagen en móviles modernos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eye (Desert Ant Labs) | Clasificador de imágenes on-device | No disponible | No aplica | Source-available | Hugging Face, SDKs |
| CLIP (OpenAI) | Visión-lenguaje | 150M-400M | No aplica | MIT (variantes) | Hugging Face |
| MobileNetV3 | Clasificador de imágenes | 1.5M-5.4M | No aplica | Apache 2.0 | TensorFlow Hub |
| NIMA (Google) | Evaluación estética | No disponible | No aplica | No disponible | Investigación |

Eye se diferencia de CLIP en que no es un modelo visión-lenguaje general, sino un clasificador especializado con etiquetas predefinidas y confianzas calibradas. Frente a MobileNetV3, Eye ofrece un conjunto de etiquetas mucho más específico para fotografía (calidad, rostros, escenas) y está empaquetado con SDKs multiplataforma. La licencia source-available es más restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Licencia source-available: no es open source plena; el uso comercial puede estar restringido. Consultar el enlace de licencia antes de integrar en productos.
- Modelo en estado beta: puede contener errores o cambios incompatibles en futuras versiones.
- No es un modelo de propósito general: no genera texto, no responde preguntas, no razona. Solo clasifica imágenes según etiquetas predefinidas.
- Riesgo de falsos positivos/negativos en etiquetas sensibles: aunque la confianza está calibrada, el umbral estricto (0,9) reduce pero no elimina errores.
- Sesgos potenciales: no se documentan sesgos demográficos o culturales en la model card; al ser un modelo entrenado con datos no especificados, puede tener sesgos en la detección de rostros o escenas.
- Limitaciones de idioma: no aplica (no procesa texto).
- Dependencia de plataformas: los SDKs están atados a versiones específicas de Swift, Kotlin y JavaScript; la integración en Linux/Windows requiere pasar píxeles decodificados manualmente.
- No se especifican requisitos de memoria exactos ni latencia, lo que dificulta la planificación de producción.
- La model card no detalla el proceso de entrenamiento ni la composición del dataset, lo que limita la evaluación de su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/eye
- Demo: https://desertant.com/models/eye/
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación de requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Documentación de Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Documentación de JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
