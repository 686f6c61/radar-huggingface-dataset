# Mr-J-369/Faces_04_N-Upscale

## Resumen

Faces_04_N-Upscale es un paquete de pesos de reescalado de imagen (upscaling 4x) derivado del modelo Faces_04_N, empaquetado por el autor Mr-J-369 para su ejecución en la NPU (unidad de procesamiento neuronal) de chips Qualcomm Snapdragon mediante el runtime QNN. No es un modelo de lenguaje ni un generador de texto-a-imagen en sentido estricto, pese a la etiqueta `pipeline_tag: text-to-image`: su función real es la de un modelo de superresolución de caras que se integra en aplicaciones Android de generación y mejora de imágenes.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye en tres variantes de compatibilidad (`min`, `8gen1`, `8gen2`) orientadas a distintos rangos de SoC Snapdragon. La relevancia de esta ficha radica en que muestra un caso de despliegue de modelos de visión en dispositivo (on-device), sin GPU dedicada, apoyándose exclusivamente en la NPU del móvil.

La información técnica publicada es muy escasa: no se detallan arquitectura interna, número de parámetros ni datos de entrenamiento del modelo original. Todo lo que sigue se limita a lo que el autor expone en la model card y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de upscaling de imagen; el autor no publica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos empaquetados para QNN en NPU Qualcomm) |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquetes ZIP para QNN (no se debe descomprimir; se renombra según el caso de uso: `upscaler_realistic` o `upscaler_anime`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo original Faces_04_N ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas similares). El autor únicamente indica que el modelo procede de OpenModelDB, un repositorio comunitario de modelos de superresolución, y que esta versión ha sido adaptada para ejecutarse en la NPU de Qualcomm mediante el runtime QNN.

La innovación destacable de este paquete no está en el modelo en sí, sino en su empaquetado: se ofrecen tres variantes (`min`, `8gen1`, `8gen2`) que ajustan el nivel de optimización al SoC objetivo. La variante `min` busca la máxima compatibilidad con chips no insignia (7 Gen 1, 8s Gen 3 y similares); `8gen1` cubre Snapdragon 8 Gen 1 y superiores; y `8gen2` está optimizada para Snapdragon 8 Gen 2 y posteriores, con mayor velocidad en esos dispositivos.

## Capacidades

- Upscaling de imágenes 4x, con especialización en rostros (según el nombre del modelo original, Faces_04_N).
- Dos modos de uso diferenciados por nombre de archivo: `upscaler_realistic` para fotografías realistas y `upscaler_anime` para ilustración y anime.
- Ejecución en NPU Qualcomm mediante QNN, pensada para dispositivos Android.
- Integración en aplicaciones móviles concretas: Local Dream (proyecto open source en GitHub) y LaylaAI, además de la propia app del autor, Fancy AI.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Mejora de retratos en apps de fotografía móvil: el modelo reescala caras de baja resolución a 4x directamente en la NPU, lo que permite procesar imágenes sin enviar datos a la nube y con consumo energético contenido.
- Restauración de fotos antiguas o escaneadas: al estar especializado en rostros, resulta adecuado para recuperar detalle facial en fotografías históricas de baja calidad antes de su archivo o impresión.
- Integración en generadores de imagen on-device: apps como Local Dream pueden generar una imagen a baja resolución y aplicar después este upscaler para obtener una salida final de mayor calidad sin salir del dispositivo.
- Pipeline de ilustración anime: la variante `upscaler_anime` permite ampliar ilustraciones o frames de animación manteniendo trazos nítidos, útil en apps de edición o en flujos de postprocesado de contenido.
- Optimización de cargas en servidores móviles: al delegar el reescalado a la NPU, se libera la CPU y la GPU del dispositivo, lo que reduce la latencia percibida en apps que ya realizan otras tareas de visión.
- Prototipado de apps Android con QNN: el paquete sirve como ejemplo práctico de cómo empaquetar y desplegar un modelo de superresolución en la NPU de Snapdragon, útil para desarrolladores que quieran replicar el flujo en sus propias aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de PSNR, SSIM, LPIPS ni comparativas de velocidad entre las variantes `min`, `8gen1` y `8gen2`.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en la NPU del SoC, no en una GPU dedicada. El repositorio completo ocupa unos 0,1 GB.
- GPU recomendadas: no aplica; el despliegue está orientado a NPU Qualcomm Snapdragon.
- Compatibilidad con GPU de consumo: no aplica; no se documenta soporte para CUDA, ROCm ni Metal.
- SoC compatibles: Snapdragon 7 Gen 1, 8s Gen 3 y similares con la variante `min`; Snapdragon 8 Gen 1 o superior con `8gen1`; Snapdragon 8 Gen 2 o superior con `8gen2`.
- Opciones de despliegue: runtime QNN de Qualcomm, integrado en apps Android como Local Dream, LaylaAI o Fancy AI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El autor solo indica cualitativamente que la variante `8gen2` es "mucho más rápida" en dispositivos 8 Gen 2 y posteriores.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de upscaling (como Real-ESRGAN, SwinIR o GFPGAN) ni con otras variantes de Faces_04_N publicadas en OpenModelDB.

## Limitaciones y advertencias

- La información técnica publicada es mínima: no hay datos de arquitectura, parámetros, dataset de entrenamiento ni métricas de calidad, lo que dificulta evaluar su rendimiento frente a alternativas.
- El modelo está especializado en rostros; su uso en escenas generales, paisajes o texto puede producir resultados inferiores a los de upscalers de propósito general.
- Al ser un modelo de superresolución, puede generar artefactos o inventar detalle facial no presente en la imagen original, con el riesgo de distorsionar la identidad de la persona retratada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla las condiciones del modelo original Faces_04_N en OpenModelDB, por lo que conviene verificar la licencia de la fuente antes de un despliegue comercial.
- El paquete está pensado exclusivamente para NPU Qualcomm; no es portable a otros aceleradores sin reconversión.
- Instrucciones críticas de uso: no descomprimir el ZIP, renombrarlo a `upscaler_realistic` o `upscaler_anime` según el caso antes de cargarlo en la app. Ignorar este paso provoca que la aplicación no reconozca el archivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del funcionamiento en distintos dispositivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mr-J-369/Faces_04_N-Upscale
- Modelo original Faces_04_N en OpenModelDB: https://openmodeldb.info/models/4x-Faces-04-N
- App Fancy AI en Google Play: https://play.google.com/store/apps/details?id=com.fancyai
- Local Dream (GitHub): https://github.com/xororz/local-dream
- LaylaAI: https://www.layla-network.ai/
- Apoyo al autor (Ko-fi): https://ko-fi.com/mrj369
