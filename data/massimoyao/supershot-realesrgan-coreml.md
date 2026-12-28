# massimoYao/supershot-realesrgan-coreml

## Resumen

`supershot-realesrgan-coreml` es un paquete de artefactos Core ML que empaqueta el modelo Real-ESRGAN x4 de Xintao Wang y coautores para su ejecución en el dispositivo (iOS/macOS). Lo publica el usuario massimoYao como soporte del proyecto SuperShot y consiste en una conversión a Core ML realizada por Daisuke Majima (john-rocky), con dos variantes: una versión estándar que toma imágenes de 512 × 512 y devuelve 2048 × 2048, y una versión "tile256" que toma 256 × 256 y devuelve 1024 × 1024 para dispositivos con menos memoria.

El problema que resuelve es el reescalado 4× de imágenes generadas o capturadas en dispositivos Apple sin recurrir a la nube. Al ser un `.mlpackage` en formato Core ML, se ejecuta con la Neural Engine o con GPU/CPU del dispositivo, lo que permite integrarlo en apps iOS para mejorar la calidad percibida de miniaturas, fotos o renders generados. Es relevante ahora porque los modelos de generación de imagen en dispositivo suelen producir resoluciones bajas, y un upscaler local de este tamaño (unos 62 MB comprimidos) cabe cómodamente en el paquete de una app.

No dispone de model card con datos de entrenamiento del autor del reempaquetado; la información técnica proviene de la conversión original de Real-ESRGAN, de la que este repositorio es un espejo byte a byte del ZIP fuente para el caso estándar, y una copia con descripciones de entrada/salida modificadas para el caso tile256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red generativa de superresolución Real-ESRGAN con módulos RRDB (conversión a Core ML) |
| Parametros totales | no disponible (pesos idénticos entre ambas variantes; el ZIP pesa 62 076 106 y 62 075 926 bytes respectivamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (paquetes Core ML precompilados, sin cuantizaciones anunciadas) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | Core ML `.mlpackage` dentro de archivo `.zip` |
| Entrada / salida | Estándar: 512 × 512 → 2048 × 2048. Tile256: 256 × 256 → 1024 × 1024 |
| Tamaño del repositorio | 0,1 GB |
| Librería | coreml |

## Arquitectura y entrenamiento

El modelo subyacente es Real-ESRGAN, una red generativa de superresolución construida sobre bloques RRDB (residual in residual dense blocks) con una trayectoria de mejora adversarial. La conversión a Core ML conserva los pesos y adapta el grafo para su ejecución nativa en el ecosistema Apple (Neural Engine, GPU o CPU). En este repositorio no se incluye información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens de imagen procesados ni si hubo etapas de entrenamiento con pérdidas perceptuales o adversariales específicas; todo ello debe consultarse en el proyecto original de Real-ESRGAN.

La variante `tile256` no cambia los pesos: según la model card, únicamente se alteran las dimensiones de imagen declaradas en la descripción del modelo, lo que reduce la memoria pico durante la inferencia a costa de procesar una ventana de entrada cuatro veces menor en área.

## Capacidades

- Superresolución de imagen con factor 4× en una sola pasada.
- Procesamiento íntegramente en dispositivo mediante Core ML, sin dependencia de servicios en la nube.
- Dos configuraciones de entrada/salida: 512 × 512 → 2048 × 2048 y 256 × 256 → 1024 × 1024 para dispositivos con memoria limitada.
- Integración en pipelines de imagen‑a‑imagen de Core ML (pipeline `image-to-image`).
- Aplicable a imagen fotográfica, renders y contenido generado, siempre que la ventana de entrada respete las dimensiones fijadas.
- No se documentan capacidades de texto, razonamiento, código, audio, vídeo, tool calling ni agentes.

## Casos de uso

- Mejora de miniaturas y fotos en apps iOS: insertar el `.mlpackage` en un pipeline de Core ML que reciba recortes de 512 × 512 y devuelva 2048 × 2048, útil para ampliar sin pérdida aparente al visualizar en pantallas Retina.
- Restauración de contenido generado en dispositivo: los modelos de difusión ligeros para iPhone suelen producir imágenes de 256 × 256 o 512 × 512; el upscaler eleva la resolución antes de mostrarlas o guardarlas.
- Gestión de memoria en dispositivos antiguos: con la variante `tile256`, una app puede aplicar el mismo modelo en iPhones/iPads con menor RAM procesando mosaicos de 256 × 256 y recomponiendo la salida a 1024 × 1024.
- Procesado por lotes offline: en apps de edición de fotos, aplicar el upscaler a múltiples recortes al exportar, aprovechando la aceleración de la Neural Engine.
- Integración en flujos de captura: mejorar la vista previa o el recorte seleccionado por el usuario antes de subirlo a una red social o compartirlo.
- Evaluación y benchmarking de Core ML en iOS: usar el `.mlpackage` como referencia reproducible (SHA-256 publicado para ambos ZIP) en pruebas de latencia y consumo energético de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas PSNR/SSIM, latencias ni comparativas con otros upscalers.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explícita; con entrada de 512 × 512 la ventana de activaciones es mayor que con 256 × 256, de ahí la variante `tile256` para equipos con menos memoria.
- GPU/dispositivos recomendados: dispositivos Apple con soporte Core ML (iPhone, iPad y Mac con Neural Engine o GPU compatible); no se especifica modelo mínimo.
- Dispositivos no Apple: no compatibles directamente con el formato `.mlpackage`; requerirían reconversión.
- Opciones de despliegue: ejecución nativa con Core ML (Core ML Tools, Xcode), integración en apps iOS/macOS o en pipelines de macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de imagen Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| `supershot-realesrgan-coreml` | Core ML (iOS) | 512→2048 / 256→1024 | BSD-3-Clause | Hugging Face, ZIP Core ML |
| `mlboydaisuke/Real-ESRGAN-x4-CoreML` | Core ML (origen de la conversión) | 512→2048 | no disponible en este documento | Hugging Face |
| Real-ESRGAN original (xinntao) | PyTorch | configurable | no disponible en este documento | GitHub |
| Otros upscalers Core ML del zoo de mlboydaisuke | Core ML | variable | no disponible en este documento | Hugging Face (`coreml-zoo`) |

## Limitaciones y advertencias

- Es un reempaquetado de terceros: no hay model card propia con detalles de entrenamiento, evaluación ni sesgos.
- Las dimensiones de entrada son fijas (512 × 512 o 256 × 256); imágenes mayores deben dividirse en mosaicos, lo que puede introducir artefactos en las costuras.
- Riesgo de halucinación visual: los upscalers generativos pueden añadir texturas inexistentes, especialmente en texto o rostros de baja resolución.
- Licencia BSD-3-Clause permite uso comercial, pero requiere conservar el aviso de copyright y la atribución a los autores originales (Xintao Wang y coautores) y a la conversión (Daisuke Majima).
- No se documentan idiomas ni datos multilingües; no aplica a tareas de lenguaje.
- Solo útil en el ecosistema Apple: requiere Core ML y no se ejecuta en entornos Linux/Windows sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; conviene verificar la integridad de los ZIP mediante los SHA-256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/massimoYao/supershot-realesrgan-coreml
- Proyecto original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Model card de la conversión Core ML: https://huggingface.co/mlboydaisuke/Real-ESRGAN-x4-CoreML
- ZIP fuente en coreml-zoo: https://huggingface.co/mlboydaisuke/coreml-zoo/resolve/8a2d84e9da809e64aec488d6b0ced42d0197a5ee/realesrgan/RealESRGAN_x4.mlpackage.zip
- Licencia: https://huggingface.co/massimoYao/supershot-realesrgan-coreml/blob/main/LICENSE
- SHA-256 estándar: 5fd9d7ea7e6187ffb53a1125d5b20f3e76503e89f994aebf189d965977afdda5
- SHA-256 tile256: 38a376267a22739017ec25b7c694c45e03aeb0e34dcb5c21d47098f28b5de9be
