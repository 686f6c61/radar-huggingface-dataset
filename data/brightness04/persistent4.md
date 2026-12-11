# brightness04/persistent4

## Resumen

`brightness04/persistent4` es un modelo de detección de objetos publicado en Hugging Face por el usuario `brightness04`. El modelo se distribuye exclusivamente en formato ONNX (`weights.onnx`) y está especializado en la detección de cuatro clases concretas del dominio de las estaciones de servicio: surtidor de combustible (petrol pump), manguera de combustible (petrol hose), marquesina (roof canopy) y panel de precios (price board).

Se trata de un modelo de nicho, orientado a un caso de uso muy específico (inspección o monitorización visual de gasolineras) y no a propósito general. El repositorio incluye además un script de inferencia (`miner.py`) con una API propia (`Miner(path).predict_batch(...)`) y un fichero de configuración de servicio (`chute_config.yml`), lo que sugiere un despliegue empaquetado en contenedor para servir predicciones por lotes.

La información pública disponible es mínima: no se detalla la arquitectura de red, el número de parámetros, el dataset de entrenamiento ni resultados de benchmarks. El tamaño declarado del repositorio es de 0.0 GB, lo que impide estimar el tamaño real de los pesos. La licencia es AGPL-3.0, con las implicaciones que ello tiene para uso en red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de detección de objetos exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un único `weights.onnx`; se desconoce si está cuantizado) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. El artefacto publicado es un grafo ONNX de detección de objetos con cuatro clases de salida (petrol pump, petrol hose, roof canopy, price board). No se especifica si deriva de una familia conocida (YOLO, DETR, Faster R-CNN, RT-DETR, etc.), ni el backbone, ni la resolución de entrada esperada.

Tampoco se documentan los datos de entrenamiento: ni el número de imágenes, ni la procedencia, ni si hubo aumento de datos, ni el proceso de anotación. No consta información sobre técnicas de ajuste (RLHF, DPO u otras), algo por otra parte ajeno a un detector de objetos. La única pieza de código asociada es `miner.py`, que expone un método `predict_batch(batch_images, offset, n_keypoints)`, lo que indica soporte para inferencia por lotes y, presumiblemente, salida de keypoints además de cajas, aunque esto no está confirmado.

## Capacidades

- Detección de objetos en imágenes para cuatro clases: surtidor de combustible, manguera de combustible, marquesina y panel de precios.
- Inferencia por lotes mediante `Miner(path).predict_batch(batch_images, offset, n_keypoints)`.
- Posible salida de puntos clave (keypoints) por objeto, a juzgar por el parámetro `n_keypoints` de la API; no confirmado en la documentación.
- Despliegue empaquetado para servir imágenes vía `chute_config.yml`.
- Ejecución en runtime ONNX (ONNX Runtime u otro compatible), lo que facilita el despliegue sin dependencias de frameworks de deep learning completos.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; no aplican a este tipo de modelo.

## Casos de uso

- Monitorización de estaciones de servicio: detectar surtidores y mangueras en imágenes de cámaras para inventariar equipos o verificar su presencia y estado.
- Auditoría de marquesinas y señalización: comprobar mediante visión que la marquesina (roof canopy) y el panel de precios (price board) están presentes y correctamente ubicados en la imagen.
- Control de calidad de despliegues de imagen de marca: validar que cada estación cumple el estándar visual de la compañía (marquesina, panel de precios, surtidores) a partir de fotografías enviadas por inspectores.
- Automatización de inspecciones con drones o cámaras fijas: procesar lotes de imágenes con `predict_batch` para generar informes de detección sin intervención manual.
- Integración en pipelines de visión en producción: al ser ONNX, el modelo puede servirse con ONNX Runtime, Triton o similar dentro de un contenedor definido por `chute_config.yml`.
- Análisis de imágenes históricas: aplicar el detector de forma retroactiva sobre archivos fotográficos para etiquetar y buscar estaciones por elementos detectados.
- Preprocesado para tareas posteriores: usar las detecciones (y posibles keypoints) como entrada para un sistema de medición, conteo o verificación geométrica de la estación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al desconocerse el tamaño de `weights.onnx` no puede estimarse. El repositorio declara 0.0 GB, dato no fiable para dimensionar.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de detección, es probable que funcione en GPU consumer, pero no hay datos que lo confirmen.
- ¿Cabe en GPU consumer? No confirmado; depende del tamaño real de los pesos y de la resolución de entrada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), Triton Inference Server, o el contenedor descrito en `chute_config.yml`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada, y las alternativas genéricas de detección de objetos (YOLO, DETR, RT-DETR) no son directamente comparables sin conocer la arquitectura base ni el rendimiento de este modelo.

## Limitaciones y advertencias

- Información pública muy escasa: sin arquitectura, parámetros, dataset ni métricas, es imposible evaluar su calidad objetivamente.
- Dominio muy restringido: solo detecta cuatro clases del ámbito de las gasolineras; no es un detector de propósito general.
- Riesgo de sobreajuste al dominio de entrenamiento: al no documentarse la composición del dataset, se desconoce su robustez ante cambios de iluminación, ángulos, países o tipos de estación.
- Licencia AGPL-3.0: el uso en servicios accesibles por red obliga a liberar el código fuente del servicio que lo integre; revisar implicaciones antes de uso comercial.
- Sin garantías de mantenimiento: repositorio con 0 descargas y 0 likes, actualizado una sola vez; no hay evidencia de soporte.
- Posible riesgo de alucinación o falsos positivos en detecciones, habitual en modelos de visión sin métricas publicadas; requiere validación propia antes de producción.
- No se documenta el preprocesado esperado (resolución, normalización, formato de color), lo que puede provocar resultados incorrectos si se usa de forma ingenua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brightness04/persistent4
