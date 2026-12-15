# atorsvn/Sophia-Face-Models

## Resumen

Sophia Face Models es un paquete de modelos de visión por computador publicado por el usuario atorsvn que reúne dos componentes clásicos para pipelines de avatares animados: un detector de rostros BlazeFace (variante short-range de Google MediaPipe) y dos generadores de lip-sync basados en Wav2Lip (versiones GAN a 96x96 y v2 a 256x256). El repositorio no contiene pesos entrenados desde cero, sino conversiones y empaquetados de modelos ya existentes en múltiples formatos de despliegue: TFLite, ONNX y Core ML, con cuantizaciones fp32, fp16 e int8.

El conjunto está pensado para alimentar el rig de "Sophia Supra 8", un sistema de avatar que necesita detectar la cara en la imagen y sincronizar los labios con audio. Su relevancia práctica reside en que ofrece los mismos modelos en formatos listos para móvil (TFLite), servidor (ONNX) y Apple Neural Engine (Core ML), con verificaciones de paridad numérica entre conversiones documentadas en la model card.

El repositorio ocupa 1,0 GB, tiene licencia Apache-2.0 y se publicó en diciembre de 2026. No incluye idiomas declarados ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlazeFace (detector de rostros CNN tipo SSD) y Wav2Lip (generador GAN condicionado por audio) |
| Parametros totales | No disponible (pesos por archivo: BlazeFace TFLite 224 KB, ONNX 409 KB; Wav2Lip GAN ONNX 145 MB; Wav2Lip v2 ONNX 214 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int8 e int8 con pesos int8 (int8w) según el archivo |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite, ONNX, Core ML (.mlpackage) |

## Arquitectura y entrenamiento

BlazeFace es un detector de rostros CNN diseñado por Google MediaPipe para GPUs móviles, con una entrada de 128x128x3 en RGB normalizado a [-1, 1] y dos salidas: regresores de cajas (1, 896, 16) y clasificadores (1, 896, 1). En este repositorio se distribuye en TFLite (224 KB), ONNX (409 KB, conversión directa de los pesos de MediaPipe realizada por el proyecto fernandotonon/QtMeshEditor-blazeface-onnx) y Core ML en fp16 (276 KB) e int8 (208 KB), estas últimas obtenidas mediante onnx2torch y coremltools 9.0 para macOS 13 o superior.

Wav2Lip, publicado por Prajwal, Mukhopadhyay, Namboodiri y Jawahar (IIIT Hyderabad) en ACM MM 2020, es un generador GAN que recibe un espectrograma mel (B, 1, 80, 16; en TFLite con layout NHWC) y una cara enmascarada junto con una referencia (B, 6, H, H) y produce un fotograma predicho (B, 3, H, H) en BGR en el rango [0, 1]. Se incluyen dos variantes: Wav2Lip GAN a 96x96 y Wav2Lip v2 a 256x256, con batch 8 salvo indicación. Las conversiones a ONNX son exportaciones nuevas en fp32 desde los checkpoints; las de TFLite y Core ML cubren fp16 e int8, con la advertencia de que el TFLite fp16 de v2 falla al prepararse en la implementación actual de LiteRT (transpose_conv en CPU), mientras que int8 funciona.

La model card documenta verificaciones de paridad: el ONNX de BlazeFace difiere del TFLite en un máximo absoluto de 2,6e-4 y produce la misma detección principal (puntuación 0,944) sobre una cara real; en Core ML, fp16 obtiene 0,9343 frente a 0,9340 en ONNX con el mismo ancla, e int8 obtiene 0,9361 con diferencias medias absolutas de 0,31 y 0,22.

## Capacidades

- Detección de rostros en rango corto con BlazeFace, con 896 anclas por imagen de 128x128.
- Sincronización labial (lip-sync) condicionada por audio mediante Wav2Lip en dos resoluciones: 96x96 y 256x256.
- Procesamiento por lotes (batch 8) en las variantes Wav2Lip.
- Ejecución en dispositivos móviles y embebidos vía TFLite, en servidores vía ONNX Runtime y en Apple Neural Engine vía Core ML.
- Cuantización a fp16 e int8 para reducir huella de memoria y acelerar inferencia.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: son modelos puramente de visión.

## Casos de uso

- Avatares animados en tiempo real: BlazeFace localiza la cara en cada fotograma y Wav2Lip GAN a 96x96 genera la boca sincronizada con el audio; el tamaño reducido permite latencias de cuadro en GPU de consumo o móvil.
- Aplicaciones móviles de doblaje o videollamada: los archivos TFLite int8 de BlazeFace (224 KB) y Wav2Lip permiten empaquetar el pipeline completo en una app Android o iOS sin servidor.
- Postproducción de vídeo con Wav2Lip v2 a 256x256: para doblaje de mayor calidad donde la resolución de salida importa, usando el ONNX fp32 de 214 MB en un servidor con GPU.
- Integración en macOS con Core ML: el pipeline de detección y lip-sync puede ejecutarse en el Apple Neural Engine de equipos con macOS 13 o superior, aprovechando los .mlpackage fp16 e int8 incluidos.
- Pipelines de investigación en Python: los ONNX exportados permiten usar ONNX Runtime o PyTorch (vía onnx2torch) para experimentar con el modelo sin depender de TensorFlow.
- Sistemas de accesibilidad o telepresencia: generar un avatar parlante a partir de una foto y una pista de audio en aplicaciones de asistencia o comunicación.
- Validación de conversiones: los datos de paridad documentados sirven como referencia para verificar que una conversión propia de BlazeFace o Wav2Lip mantiene las puntuaciones de detección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas de paridad entre conversiones (diferencias máximas y medias absolutas, y puntuaciones de detección sobre una cara real), no benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelos.

## Requisitos de hardware

- BlazeFace: 224 KB en TFLite y 409 KB en ONNX; cabe en cualquier dispositivo, incluidos móviles y microcontroladores con soporte TFLite.
- Wav2Lip GAN (96x96): ONNX fp32 de 145 MB; VRAM estimada inferior a 1 GB en inferencia con batch 1, y del orden de 1-2 GB con batch 8.
- Wav2Lip v2 (256x256): ONNX fp32 de 214 MB; VRAM estimada de 1-2 GB con batch 1 y 2-4 GB con batch 8, según la implementación.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para Wav2Lip; las variantes int8 de TFLite están pensadas para CPU móvil y NPU. No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, tanto Wav2Lip GAN como v2 en cuantización fp16 o int8.
- Opciones de despliegue: ONNX Runtime (archivos .onnx), LiteRT/TFLite (archivos .tflite), Core ML en macOS 13+ (archivos .mlpackage), y PyTorch tras convertir con onnx2torch. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de visión.
- Latencia y throughput: no disponibles; la model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sophia Face Models (este repo) | BlazeFace + Wav2Lip (GAN y v2) | 128x128 deteccion; 96x96 y 256x256 lip-sync | TFLite, ONNX, Core ML | Apache-2.0 | Hugging Face (atorsvn) |
| MediaPipe BlazeFace original | Detector de rostros | 128x128 | TFLite | Apache-2.0 | Google MediaPipe |
| Wav2Lip original (Rudrabha) | Lip-sync GAN | 96x96 | PyTorch | Uso no comercial (según el proyecto original) | GitHub |
| Wav2Lip v2 / HD (comunidad) | Lip-sync GAN | 256x256 | PyTorch | Variable según fork | GitHub |

La ventaja diferencial de este repositorio es la disponibilidad de los mismos modelos en tres formatos de despliegue con paridad verificada, algo que ni MediaPipe ni el Wav2Lip original ofrecen de forma conjunta. La licencia Apache-2.0 del empaquetado es más permisiva que la del Wav2Lip original, aunque conviene revisar las condiciones del proyecto de origen para uso comercial.

## Limitaciones y advertencias

- Los modelos no son de lenguaje: no tienen contexto, idiomas ni capacidad de razonamiento; cualquier expectativa de ese tipo es inaplicable.
- Wav2Lip está entrenado para caras frontales y bien iluminadas; el rendimiento cae con perfiles, oclusiones o baja resolución.
- El TFLite fp16 de Wav2Lip v2 falla al prepararse en LiteRT actual (transpose_conv en CPU); debe usarse la variante int8 o el formato ONNX.
- La conversión Core ML de BlazeFace no está incluida en el repositorio, solo la de Wav2Lip y la de BlazeFace en .mlpackage; el resto de conversiones no cubren todas las combinaciones de formato y cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.
- La licencia del Wav2Lip original puede restringir el uso comercial de los pesos derivados; la Apache-2.0 del repositorio cubre el empaquetado, pero conviene verificar la cadena de licencias antes de producción.
- No se documentan sesgos ni evaluaciones de robustez; el detector BlazeFace short-range está optimizado para distancias cortas y puede fallar con caras pequeñas o lejanas.
- No hay datos de latencia ni throughput, por lo que los requisitos de tiempo real deben medirse en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/atorsvn/Sophia-Face-Models
- Conversión ONNX de BlazeFace: https://huggingface.co/fernandotonon/QtMeshEditor-blazeface-onnx
- Paper de Wav2Lip (ACM MM 2020): https://arxiv.org/abs/2008.10010
- Paper de BlazeFace (Google MediaPipe, 2019): https://arxiv.org/abs/1907.05019
- Proyecto MediaPipe: https://github.com/google-ai-edge/mediapipe
- Proyecto Wav2Lip original: https://github.com/Rudrabha/Wav2Lip
