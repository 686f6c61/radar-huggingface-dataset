# maxexcloo/u2netp-radiance

## Resumen

`maxexcloo/u2netp-radiance` es una conversión del modelo de segmentación de imagen U²-Net small (`u2netp.pth`) de los autores originales de [U-2-Net](https://github.com/xuebinqin/U-2-Net) a un contenedor `.rad` propietario del framework Radiance, orientado a la generación de máscaras de sujeto (eliminación de fondo) mediante el endpoint `/v1/images/mask`. El modelo no ha sido reentrenado ni modificado en sus pesos: la conversión solo cambia el formato del fichero, con un tamaño resultante de 5.181.440 bytes y un SHA-256 publicado (`6bc771e2b90ef4eba7268f4ec994efd2b5815b1b54f7fa289bbf4f4baef438ba`).

El interés práctico es limitado pero concreto: permite ejecutar la segmentación de sujeto de U²-Net small dentro del ecosistema Radiance, un runtime alternativo de inferencia. Sin embargo, el propio autor advierte de que el contenedor requiere soporte de *subject-mask* en Radiance que todavía no está fusionado (PR [StillDeadcode/radiance#1332](https://codeberg.org/StillDeadcode/radiance/pulls/1332)), por lo que la versión estándar de Radiance no puede cargarlo.

La ficha se publica en castellano para desarrolladores que necesiten evaluar rápidamente si este artefacto es utilizable en su pipeline de eliminación de fondo. Dado que se trata de un modelo de visión de propósito específico, las secciones de arquitectura de lenguaje, contexto, tool calling y benchmarks de LLM no aplican y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net small (U2NETP), red de segmentación de imágenes basada en bloques residuales U (RSU) con supervisión profunda |
| Parametros totales | No disponible en la información proporcionada (el checkpoint `u2netp.pth` original ronda los 4,7 M de parámetros según la documentación del proyecto U-2-Net, pero no se explicita en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (la receta de conversión se llama `u2net-bf16.recipe`, lo que sugiere bfloat16, pero no se detalla) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario de Radiance); el original es `.pth` de PyTorch |
| Tamano del fichero | 5.181.440 bytes (`u2netp.rad`) |
| SHA-256 | `6bc771e2b90ef4eba7268f4ec994efd2b5815b1b54f7fa289bbf4f4baef438ba` |
| Pipeline | image-segmentation |
| Libreria | radiance |

## Arquitectura y entrenamiento

El modelo subyacente es U²-Net small (U2NETP), una variante reducida de la arquitectura U²-Net propuesta por Qin et al. (2020). U²-Net es una red totalmente convolucional de tipo encoder-decoder con dos niveles de anidamiento: bloques RSU (Residual U-blocks) dentro de un encoder y un decoder simétrico, con supervisión profunda en múltiples escalas. Está diseñada específicamente para *salient object detection* y eliminación de fondo, y su variante small reduce el número de canales y profundidad para permitir inferencia en tiempo real en CPU o GPU modesta.

Este repositorio no aporta información sobre el entrenamiento: no se detallan el dataset (el original de U-2-Net usa DUTS, DUT-OMRON, HKU-IS, ECSSD, PASCAL-S y SOD), el número de épocas, la función de pérdida ni si hubo ajuste fino. La conversión se realizó con la herramienta `rad-convert` y la receta `u2net-bf16.recipe` del PR mencionado, sin cambios en los pesos más allá del cambio de formato. No se documentan innovaciones técnicas adicionales en esta conversión.

## Capacidades

- Segmentación de sujeto en imágenes: genera una máscara de primer plano (alpha) para recortar el sujeto principal.
- Eliminación de fondo: caso de uso directo del endpoint `/v1/images/mask` de Radiance.
- Inferencia sobre imágenes RGB estándar; no se documentan capacidades de vídeo, segmentación semántica multi-clase ni detección de instancias.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documenta modo de razonamiento (*thinking*) ni otras capacidades especiales.
- Compatibilidad: requiere una versión de Radiance con soporte de *subject-mask* (PR #1332, no fusionado en el momento de la publicación).

## Casos de uso

- Eliminación de fondo en un pipeline de procesado de imágenes: el modelo devuelve una máscara de sujeto que se puede aplicar como canal alfa sobre la imagen original para generar PNG con transparencia, integrándose en un servicio HTTP que llame a `/v1/images/mask`.
- Generación de miniaturas y avatares: recortar automáticamente el sujeto principal de fotos de producto o retratos para catálogos de e-commerce, aprovechando que U²-Net small está pensado para inferencia rápida.
- Preprocesado para modelos de visión posteriores: usar la máscara para aislar el sujeto antes de pasarlo a un clasificador, un modelo de captioning o un sistema de búsqueda visual, reduciendo el ruido de fondo.
- Edición fotográfica automatizada: integrar la máscara en herramientas de sustitución de fondo o composición, donde el usuario final no quiere seleccionar manualmente el sujeto.
- Procesado por lotes en servidor: al ser un modelo pequeño (fichero de ~5 MB), se puede desplegar en un contenedor ligero junto a Radiance para procesar grandes volúmenes de imágenes sin requerir GPU dedicada.
- Filtrado previo en datasets: generar máscaras de sujeto para curar o anonimizar fondos en conjuntos de imágenes antes de entrenar otros modelos.
- Prototipado de funcionalidades de recorte en aplicaciones móviles o de escritorio que ya usen Radiance como backend de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de segmentación (IoU, F-measure, MAE) ni comparativas con el checkpoint original de U-2-Net. Tampoco se documentan latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Por el tamaño del fichero (5,18 MB) y la arquitectura U²-Net small, la inferencia cabe holgadamente en cualquier GPU consumer, pero no hay cifras oficiales.
- GPU recomendadas: no especificadas. Cualquier GPU con soporte de Radiance debería ser suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna (RTX 3060 o superior) e incluso en iGPU, aunque no se aportan mediciones.
- Opciones de despliegue: Radiance (requiere la versión con el PR #1332 fusionado para cargar el `.rad`). No se documentan exportaciones a ONNX, TensorRT, GGUF ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `maxexcloo/u2netp-radiance` | No disponible (U2NETP ~4,7 M según el proyecto original) | Segmentación de sujeto / eliminación de fondo | `.rad` (Radiance) | Apache 2.0 | Requiere Radiance con PR #1332 |
| `xuebinqin/U-2-Net` (`u2netp.pth`) | ~4,7 M (U2NETP) | Segmentación de sujeto / eliminación de fondo | `.pth` (PyTorch) | Apache 2.0 | Disponible en GitHub, ampliamente usado |
| `briaai/RMBG-1.4` | No disponible | Eliminación de fondo | PyTorch / ONNX | Licencia propia (uso comercial con condiciones) | Hugging Face, muy popular |
| `rembg` (colección de modelos) | Variable | Eliminación de fondo | ONNX | MIT (código) | Paquete Python |

La comparativa se limita a modelos de la misma tarea (eliminación de fondo / segmentación de sujeto). No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Disponibilidad bloqueada: el contenedor `.rad` no se puede cargar con la versión estándar de Radiance hasta que se fusione el PR #1332; el propio autor lo advierte explícitamente.
- Sin datos de entrenamiento ni evaluación: no se documenta el dataset, el proceso de entrenamiento ni métricas de calidad, por lo que no se puede verificar el rendimiento frente al checkpoint original.
- Sesgos heredados: al ser una conversión sin reentrenamiento, hereda los sesgos del U²-Net original (posible sesgo hacia sujetos prominentes o centrales, dificultad con fondos complejos o sujetos múltiples).
- Riesgo de máscaras imperfectas en imágenes con varios objetos, fondos con texturas similares al sujeto o sujetos parcialmente ocluidos.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica que la conversión no otorga derechos adicionales más allá de los del proyecto original.
- No es un modelo de lenguaje: no aplican capacidades de contexto, tool calling ni multilingüismo; cualquier evaluación debe hacerse en el dominio de visión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/maxexcloo/u2netp-radiance
- Proyecto original U-2-Net: https://github.com/xuebinqin/U-2-Net
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte de subject-mask en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1332
