# geek-at/BEN3-ONNX

## Resumen

BEN3-ONNX es una exportación no oficial a formato ONNX del modelo de eliminación de fondos PramaLLC/BEN3, publicada por el usuario geek-at. El modelo original lo desarrolla Prama LLC y su propósito es la segmentación de primer plano y la generación de mattes alfa (canales de transparencia) a partir de imágenes RGB. Esta exportación está pensada específicamente para ejecutarse en el navegador mediante ONNX Runtime Web, con soporte para WebGPU y WebAssembly.

Técnicamente, el modelo es un encoder DINOv3 ViT-B/16 afinado para la tarea de background removal. Se distribuye como un único fichero ONNX de 217 MB en precisión fp16, con entrada fija de 1024x1024 píxeles y salida de una máscara alfa del mismo tamaño. La conversión mantiene los pesos originales salvo el paso a media precisión, y el autor reporta una diferencia máxima inferior a 0.001 frente al modelo PyTorch original sobre la misma entrada.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa práctica para integrar eliminación de fondos de calidad en aplicaciones web sin depender de servidores; por otro, aclara las condiciones de licencia (DINOv3 License, no MIT) que condicionan su uso comercial, un punto crítico para cualquier equipo que evalúe desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-B/16 (encoder DINOv3 afinado para segmentación) |
| Parametros totales | no disponible (encoder ViT-B/16, orden de ~86 M en el encoder; cifra total no confirmada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de imagen 1024x1024) |
| Tipos de cuantizacion | fp16 (pesos); entrada y salida en float32 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | DINOv3 License (restricciones de uso militar, armamentístico, nuclear e ITAR) |
| Formato de pesos | ONNX (fichero `onnx/model_fp16.onnx`, 217 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer de tipo ViT-B/16 procedente del encoder DINOv3 de Meta, afinado por Prama LLC para la tarea de eliminación de fondos. La exportación ONNX conserva la arquitectura y los pesos, limitándose a convertir los parámetros a fp16. La entrada es un tensor float32 de forma `[1, 3, 1024, 1024]` en RGB, escalado a 0..1 y normalizado con media ImageNet `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]`.

Una particularidad del grafo exportado es que el modelo original predice tres máscaras candidatas con una puntuación asociada a cada una; la selección de la máscara de mayor puntuación y la aplicación de la sigmoide están incorporadas dentro del propio grafo ONNX. La salida es un tensor float32 `[1, 1, 1024, 1024]` que representa el matte alfa en el rango 0..1 y debe reescalarse al tamaño de la imagen original. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Segmentación de primer plano y generación de mattes alfa a partir de imágenes RGB.
- Eliminación de fondos con salida de transparencia suave (alpha matte), apta para composición posterior.
- Selección automática de la mejor máscara entre tres candidatas, integrada en el grafo.
- Ejecución en navegador mediante ONNX Runtime Web con WebGPU o WebAssembly.
- Inferencia local sin necesidad de servidor ni conexión a API externa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Edición de fotos en el navegador: una aplicación web puede cargar el modelo ONNX y generar el matte alfa en el cliente, evitando subir imágenes a un servidor y reduciendo costes de infraestructura.
- Herramientas de diseño gráfico: integración en editores para recortar sujetos y exportar PNG con transparencia directamente desde el navegador, aprovechando la salida alfa de 1024x1024.
- Comercio electrónico: generación automática de imágenes de producto con fondo transparente en pipelines de preprocesado, sin depender de servicios de terceros.
- Procesado por lotes en el cliente: aplicaciones de escritorio o web que procesan colecciones de imágenes localmente, con la ventaja de privacidad al no enviar datos fuera del dispositivo.
- Creación de contenido para redes sociales: separación de sujeto y fondo para componer escenas, cambiar fondos o aplicar efectos, con la máscara de calidad que ofrece un encoder ViT-B/16 afinado.
- Integración en flujos de vídeo fotograma a fotograma: aunque no está diseñado específicamente para vídeo, puede aplicarse a frames individuales en herramientas de postproducción ligeras, siempre que se acepte la latencia de una inferencia de 1024x1024 por fotograma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la diferencia máxima de salida inferior a 0.001 respecto al modelo PyTorch original sobre la misma entrada, lo que indica una fidelidad numérica alta de la exportación ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX ocupa 217 MB en fp16, por lo que el consumo de memoria en GPU será del orden de varios cientos de MB, dependiendo del runtime y de las activaciones intermedias a 1024x1024.
- GPU recomendadas: no disponibles en la información proporcionada; al ejecutarse en navegador, la aceleración depende de WebGPU (GPUs integradas y dedicadas compatibles) o de WebAssembly en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la documentación disponible.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly); también puede ejecutarse con otros runtimes ONNX en servidor, aunque no se documenta en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos de eliminación de fondos, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia DINOv3: aunque el modelo original BEN3 se publica bajo MIT, esta exportación incorpora un encoder DINOv3 ViT-B/16 de Meta y se distribuye bajo la DINOv3 License, que restringe usos militares, armamentísticos, nucleares y controlados por ITAR, además de incluir cláusulas de control de exportaciones.
- Es una exportación no oficial: no está mantenida por Prama LLC ni por Meta, y puede quedar desactualizada respecto al modelo original.
- Corresponde al modelo abierto de primera etapa, no al BEN3 comercial con red de fusión, por lo que la calidad puede ser inferior a la versión comercial.
- Entrada fija de 1024x1024: imágenes de otras resoluciones deben redimensionarse antes de la inferencia y la máscara debe reescalarse después, lo que puede introducir artefactos en bordes.
- Riesgo de segmentación imperfecta en sujetos con bordes complejos (pelo, transparencias, movimiento) inherente a la tarea de matting.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni razonamiento; su uso está acotado a segmentación de imágenes.
- No se documentan sesgos específicos ni evaluación de robustez por tipo de imagen; conviene validar en el dominio concreto antes de producción.
- Al ejecutarse en navegador, el rendimiento depende del soporte de WebGPU del dispositivo del usuario, con posible degradación a WebAssembly.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geek-at/BEN3-ONNX
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Repositorio con el script de exportación: https://github.com/geek-at/removebg (carpeta `scripts/export-ben3`)
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
