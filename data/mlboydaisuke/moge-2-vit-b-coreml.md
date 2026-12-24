# mlboydaisuke/MoGe-2-ViT-B-CoreML

## Resumen

MoGe-2-ViT-B-CoreML es la conversión a Core ML del modelo MoGe-2 (ViT-B/14, 504×504) de Microsoft, presentado en CVPR 2025 y distribuido originalmente como `Ruicheng/moge-2-vitb-normal`. El modelo resuelve la reconstrucción geométrica monocular a partir de una sola imagen: estima profundidad métrica (no solo relativa), normales de superficie y una máscara de confianza, usando un backbone DINOv2 ViT-B/14.

Esta versión concreta está empaquetada como `.mlpackage` para ejecución completamente local (on-device) en iPhone, iPad y Mac mediante Core ML, con un tamaño de descarga de 184 MB y un pico de RAM estimado de ~600 MB. Requiere iOS 17.0 o superior. El paquete es stateless: toda la lógica de secuenciación y buffering recae en el código Swift del integrador.

Su relevancia radica en trasladar un modelo de geometría de vanguardia a un formato Apple nativo sin necesidad de servidor, habilitando aplicaciones de AR, medición, fotogrametría ligera y robótica directamente en dispositivo. Se trata de una cuantización/conversión de terceros (autor: mlboydaisuke, también conocido como john-rocky), no del modelo original de los autores upstream, y el estado de su licencia comercial merece atención detallada por un cambio reciente de la licencia upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv2 ViT-B/14 (visión), orientado a estimación de profundidad monocular y normales |
| Parametros totales | no disponible (el modelo base es ViT-B/14; el conteo exacto no figura en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión sobre imagen fija; resolución de entrada 504×504) |
| Tipos de cuantizacion | no disponible explícitamente; empaquetado Core ML verificado con `compute_units = all`, con FP16 en la conversión |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | MIT (heredada upstream en el momento de la conversión), ver advertencias sobre el cambio upstream a CC BY-NC-SA 4.0 el 11 de diciembre de 2026 |
| Formato de pesos | Core ML `.mlpackage` (comprimido en zip, 184 MB) |
| Resolucion de entrada | 504×504 |
| Requisito minimo de sistema | iOS 17.0 o superior |
| Pico de memoria estimado | ~600 MB |
| Libreria | coreml / coremltools |

## Arquitectura y entrenamiento

El modelo upstream, MoGe-2, emplea un backbone DINOv2 ViT-B/14 para extraer representaciones de una imagen única y decodificarlas en tres salidas de geometría: profundidad métrica (escala real), normales de superficie y máscara de confianza. La variante aquí convertida es la `vitb-normal` a resolución 504×504. El modelo proviene de Microsoft (presentado en CVPR 2025, con referencia al paper arXiv:2507.02546).

La conversión a Core ML se realizó con `coremltools` y fue verificada específicamente con la configuración `compute_units = all`. La model card advierte que cambiar esta configuración puede alterar la numerics: menciona desbordamiento de atención en FP16 y posibles fallos en la GPU si se reubica el paquete. Durante la conversión se documentaron problemas con límites de buffer del ANE (Apple Neural Engine) y manejo de stride, recogidos en las notas de conversión del repositorio. El paquete resultante es stateless, sin estado interno de secuencia.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (típicamente no aplicables a un modelo de estimación de profundidad, pero se indica explícitamente como no disponible).

## Capacidades

- Estimación de profundidad métrica a partir de una sola imagen (monoculocular depth).
- Generación de normales de superficie (surface normals).
- Generación de una máscara de confianza para filtrar áreas poco fiables.
- Inferencia completamente on-device en iPhone, iPad y Mac vía Core ML, sin conexión ni servidor.
- Ejecución con la configuración `compute_units = all`, aprovechando CPU, GPU y ANE.
- Modelo stateless: apto para flujos de imagen a imagen, sin gestión de contexto entre invocaciones.
- No soporta texto, tool calling, function calling, agentes ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Medición de distancias en AR en dispositivo: la profundidad métrica y la máscara de confianza permiten convertir una foto o fotograma en un mapa de profundidad con escala real, útil para aplicaciones de medición interior o de dimensiones de objetos sin pasar por el servidor.
- Reconstrucción 3D ligera en iPhone/iPad: combinando la profundidad y las normales de superficie generadas se puede alimentar una malla o una nube de puntos instanciada localmente en SwiftUI para visores y apps de fotogrametría de baja fidelidad.
- Efectos de profundidad y retoque fotográfico: la máscara de confianza permite controlar el bokeh sintético o la segmentación de planos de primer y segundo plano en apps de edición de fotos, con un pico de ~600 MB de RAM compatible con dispositivos iOS 17.
- Robótica y navegación en robots Apple-adjacent o en Mac: al ejecutarse como Core ML en macOS, puede integrarse en pipelines de percepción que requieran estimación de profundidad de bajo coste por fotograma sin dependencias de red.
- Escaneo de documentos y modelos de productos: para apps de tasación o inventario que necesiten dimensiones aproximadas de objetos, la profundidad métrica con máscara de confianza permite descartar regiones inestables y usar solo la franja fiable.
- Prototipado de realidad aumentada offline: en una app de muestra SwiftUI (`sample_apps/MoGe2Demo`) se puede probar la salida de profundidad y normales sin servidor, ideal para demos, investigación de interacción y validación de UX.
- Procesado de vídeo por lotes en Mac: al ser stateless, el modelo encaja en un bucle de fotogramas gestionado en Swift, permitiendo estimar profundidad y normales por frame para reconstrucción posterior en una máquina de escritorio Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas operativas de la conversión: tamaño de descarga 184 MB, pico de RAM ~600 MB, mínimo iOS 17.0 y configuración `compute_units = all` verificada. No se proporcionan valores de latencia, throughput ni métricas de precisión de profundidad o normales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de ~600 MB de memoria residente en dispositivo.
- Hardware objetivo: iPhone, iPad y Mac con soporte de Core ML y iOS 17.0 o superior.
- Cabe en hardware consumer Apple: sí, cualquier dispositivo compatible con iOS 17.0 que cumpla el requisito de memoria del pico (~600 MB).
- Configuración de ejecución obligatoria: `compute_units = .all` según la conversión verificada; cambiar la configuración puede alterar la numerics (desbordamiento FP16 en atención) o provocar fallos en GPU.
- Opciones de despliegue: integración directa como `.mlpackage` en un target de Xcode (compilado en build time) o compilación en runtime mediante `MLModel.compileModel(at:)`. También ejecutable en la app "Models Zoo" de la App Store sin compilar.
- Requisito de descarga: `hf download mlboydaisuke/coreml-zoo --include "moge2/*"` (184 MB en zip).
- Latencia y throughput estimados: no disponibles (no publicados en la ficha).

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Salida | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MoGe-2 ViT-B Core ML (este) | Estimación de profundidad monocular | DINOv2 ViT-B/14 | Profundidad métrica, normales, máscara de confianza | MIT (heredada en conversión); upstream pasó a CC BY-NC-SA 4.0 | Core ML / iOS / macOS on-device | 184 MB, ~600 MB RAM pico, stateless |
| Ruicheng/moge-2-vitb-normal (upstream) | Estimación de profundidad monocular | DINOv2 ViT-B/14 | Profundidad métrica, normales, máscara | CC BY-NC-SA 4.0 (solo uso no comercial) | Hugging Face, ejecución en Python | Licencia actual no comercial |
| Modelos de profundidad Apple/Core ML (otros) | Estimación de profundidad | no disponible | no disponible | no disponible | Core ML | No se dispone de datos concretos en la información |

No se dispone de datos de comparación numérica con alternativas concretas (métricas de profundidad o normales) en la información proporcionada.

## Limitaciones y advertencias

- Licencia: el modelo hereda MIT del momento de la conversión, pero los autores upstream cambiaron la licencia de sus pesos pretrained a CC BY-NC-SA 4.0 el 11 de diciembre de 2026 (uso no comercial). La model card indica que los autores "no pueden comentar" sobre copias descargadas antes de ese cambio. En producción comercial este punto requiere revisión legal explícita.
- Configuración de computation: cambiar `compute_units` de `.all` respecto a la conversión verificada puede alterar la numerics (desbordamiento FP16 en atención) o causar fallos en GPU; es una restricción de uso, no una recomendación.
- Modelo stateless: no mantiene estado interno; toda la secuenciación y buffering debe residir en el código del integrador. No apto por sí solo para flujos que requieran memoria temporal entre inferencias.
- Resolución fija de 504×504: la salida de profundidad y normales estará condicionada a esta resolución; no se indica soporte de resolución dinámica.
- Sin benchmarks publicados: no hay métricas de precisión ni de latencia en la información disponible, lo que impide comparar objetivamente con otros modelos de profundidad.
- Modelo de solo visión: no maneja texto ni idiomas; no genera explicaciones ni justificaciones de la profundidad estimada.
- Riesgo de alucinación geométrica: como modelo de profundidad monocular, puede producir profundidades o normales plausibles pero incorrectas en escenas ambiguas, oclusiones severas, superficies reflectantes o transparentes; la máscara de confianza debe usarse siempre para filtrar.
- Sesgos: no se han publicado análisis de sesgos en la información disponible; el rendimiento puede degradarse en dominios de imagen alejados de los datos de entrenamiento de DINOv2/MoGe-2.
- Restricción de despliegue: requiere iOS 17.0 o superior y el ecosistema Apple (Core ML); no es portable directamente a Android ni a servidores Linux/Windows sin reconvertir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/MoGe-2-ViT-B-CoreML
- Modelo base: https://huggingface.co/Ruicheng/moge-2-vitb-normal
- Repositorio upstream: https://github.com/microsoft/MoGe
- Issue sobre el cambio de licencia: https://github.com/microsoft/MoGe/issues/183
- App de muestra SwiftUI: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/MoGe2Demo
- Apps en App Store (Models Zoo): https://apps.apple.com/app/id6762083207
- Script de conversión: https://github.com/john-rocky/CoreML-Models/blob/master/conversion_scripts/convert_moge2.py
- Notas de conversión Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- Model index: https://github.com/john-rocky/CoreML-Models
- Core ML Model Zoo (colección): https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Repositorio de peticiones: https://github.com/john-rocky/on-device-requests
- Paper: https://arxiv.org/abs/2507.02546
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
