# kornitsovivan/topmax

## Resumen

`kornitsovivan/topmax` es un detector de objetos publicado en Hugging Face por el usuario kornitsovivan, distribuido en formato ONNX y etiquetado con el pipeline `object-detection`. El modelo está especializado en un dominio muy concreto: la detección de elementos propios de una estación de servicio, con cuatro clases definidas (surtidor de combustible, manguera de combustible, marquesina y panel de precios). No se trata de un modelo de lenguaje, sino de un modelo de visión por computador orientado a la inferencia en producción.

La relevancia de este modelo es limitada y muy específica: cubre una tarea de nicho (inspección o monitorización de gasolineras) con una licencia AGPL-3.0 que condiciona fuertemente su uso comercial. El repositorio no incluye información sobre arquitectura interna, número de parámetros, resolución de entrada ni datos de entrenamiento, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos podrían no estar efectivamente alojados o que la información está incompleta.

No hay métricas publicadas, ni descargas, ni likes en el momento de la consulta, y la fecha de creación indicada (2026-12-07) es futura respecto a la redacción habitual de este tipo de fichas, lo que conviene tratar con cautela. En conjunto, debe evaluarse como un artefacto experimental o de uso interno más que como un modelo listo para adopción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de detección de objetos, sin especificar backbone ni cabeza) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un único `weights.onnx`; no se documentan variantes INT8/FP16) |
| Idiomas soportados | no disponible (no procesa texto; las clases están en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna: no se indica si se trata de una familia YOLO, RT-DETR, Faster R-CNN, SSD o una red propietaria. Tampoco se especifica el backbone, el número de parámetros, la resolución de entrada esperada, el número de épocas ni el volumen o composición del dataset de entrenamiento. Lo único verificable es el formato de exportación (ONNX), lo que implica que el modelo está pensado para ejecutarse con runtimes de inferencia como ONNX Runtime, sin dependencia de PyTorch en producción.

El repositorio incluye tres artefactos: `weights.onnx` (la red), `miner.py` (script de inferencia con la interfaz `Miner(path).predict_batch(batch_images, offset, n_keypoints)`) y `chute_config.yml` (configuración de la imagen de servicio). La firma de `predict_batch` sugiere procesamiento por lotes y algún tipo de salida con keypoints o puntos de referencia (`n_keypoints`), aunque no se detalla su semántica. No hay información sobre técnicas de aumento de datos, función de pérdida ni procesos de ajuste fino.

## Capacidades

- Detección de objetos en imágenes con cuatro clases cerradas: surtidor de combustible, manguera de combustible, marquesina y panel de precios.
- Inferencia por lotes mediante `predict_batch(batch_images, offset, n_keypoints)`.
- Posible salida con puntos clave o referencias geométricas, a juzgar por el parámetro `n_keypoints`, aunque su comportamiento exacto no está documentado.
- Ejecución sobre ONNX Runtime, lo que permite despliegue en CPU y GPU sin framework de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No hay capacidades multilingües ni de visión-lenguaje: es un detector puro.
- No se documentan modos especiales (thinking, audio, vídeo, segmentación).

## Casos de uso

- Inventario automatizado de estaciones de servicio: el modelo puede detectar surtidores y mangueras en fotografías de una gasolinera para generar un recuento y verificar la configuración instalada, aprovechando que las clases están definidas exactamente para ese dominio.
- Auditoría de imagen de marca: la detección de marquesina y panel de precios permite comprobar la presencia y ubicación de elementos corporativos en inspecciones periódicas.
- Mantenimiento predictivo visual: la detección de mangueras y surtidores en imágenes capturadas por operarios o cámaras fijas puede alimentar alertas cuando falte un elemento o esté fuera de su posición esperada.
- Control de cumplimiento normativo: verificar que el panel de precios está visible y correctamente situado en cada estación, integrando el detector en un pipeline de revisión por lotes de fotografías.
- Análisis de expansión de red: procesar imágenes de ubicaciones candidatas o de la competencia para catalogar qué elementos existen (surtidores, marquesinas, paneles) y comparar con el estándar propio.
- Procesamiento por lotes en backend: dado que se distribuye en ONNX y con un script de inferencia por lotes, puede integrarse en un servicio contenedorizado (la configuración `chute_config.yml` sugiere un despliegue como imagen de servicio) para procesar colas de imágenes sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no conocerse el número de parámetros ni la resolución de entrada, no puede estimarse con rigor.
- GPU recomendadas: no disponibles. Al ser un modelo ONNX de detección de objetos, es probable que funcione en GPU consumer (RTX 3060, RTX 4090) e incluso en CPU, pero no hay datos que lo confirmen.
- Compatibilidad con GPU consumer: probable pero no verificada.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y potencialmente TensorRT u OpenVINO tras conversión. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kornitsovivan/topmax | Detección de objetos en gasolineras | 4 (surtidor, manguera, marquesina, panel) | ONNX | AGPL-3.0 | Hugging Face, sin descargas |
| YOLOv8 / YOLO11 (Ultralytics) | Detección de objetos genérica | 80 (COCO) o personalizables | PyTorch, ONNX, TensorRT | AGPL-3.0 / comercial | Amplia, muy documentada |
| RT-DETR (Peking University / Baidu) | Detección de objetos genérica | 80 (COCO) | PyTorch, ONNX | Apache-2.0 | Hugging Face, con benchmarks públicos |
| DETR (Meta) | Detección de objetos genérica | 80 (COCO) | PyTorch | Apache-2.0 | Hugging Face, con benchmarks públicos |

La comparación es estructural: los modelos genéricos citados permiten ajuste fino a dominios concretos con métricas publicadas, mientras que `topmax` ofrece un dominio ya especializado pero sin documentación ni evaluación disponible.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican arquitectura, parámetros, resolución de entrada ni proceso de entrenamiento, lo que impide evaluar su calidad de forma objetiva.
- Sin métricas publicadas: no hay mAP, precisión, recall ni curvas PR, por lo que no puede compararse con alternativas.
- Dominio extremadamente cerrado: solo detecta cuatro clases de gasolinera; no es reutilizable fuera de ese contexto sin reentrenamiento.
- Licencia AGPL-3.0: cualquier uso en un servicio en red obliga a liberar el código fuente derivado, lo que restringe seriamente su adopción comercial cerrada.
- Riesgo de alucinación visual: como todo detector, puede producir falsos positivos en escenas con objetos similares (otros surtidores, toldos, carteles) sin que se conozca su calibración de confianza.
- Tamaño del repo indicado como 0.0 GB: existe riesgo de que los pesos no estén realmente disponibles o de que el artefacto esté incompleto.
- Fecha de creación futura (2026-12-07): metadato anómalo que sugiere que el repositorio puede ser de prueba o estar mal configurado.
- Sin descargas ni likes: no hay evidencia de uso en producción ni validación por la comunidad.
- No hay información sobre sesgos demográficos o geográficos del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kornitsovivan/topmax
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
