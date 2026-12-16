# mobilint/YOLO11l-cls

## Resumen

YOLO11l-cls es la variante de clasificación de imágenes del modelo YOLO11 de Ultralytics, en su escala "large" (l), cuantizada y empaquetada por Mobilint para su despliegue en hardware de aceleración propio (plataforma Aries-RB). No es un modelo de lenguaje, sino un clasificador de imágenes derivado del backbone de YOLO11, convertido al formato propietario MXQv7 de Mobilint y validado mediante su pipeline de release check.

El modelo se distribuye como artefacto cuantizado (variante `c0923-asym-gptaq`, cuantización asimétrica) con un tamaño de 15.825.302 bytes (aproximadamente 15,1 MiB) para el fichero MXQ, dentro de un repositorio de 0,2 GB que incluye también artefactos ONNX. Su relevancia es acotada: está pensado para integrarse en el ecosistema de inferencia de Mobilint, no como modelo de propósito general.

La información pública disponible es escasa: la model card solo documenta el proceso de compilación, los modos de ejecución soportados y una única métrica de precisión sobre ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (backbone YOLO11, escala large, tarea de clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | Cuantización asimétrica (variante `c0923-asym-gptaq`, formato MXQv7); también se distribuyen artefactos ONNX |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX |
| Tamano del fichero MXQ | 15.825.302 bytes (SHA-256 `c319bf724b9a64c32d08d0bedd77973383c5190117884f24b4d4b0778d27cfe8`) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Modelo base | Ultralytics/YOLO11 |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El modelo deriva de Ultralytics/YOLO11 en su variante de clasificación de escala large. La model card no aporta detalles sobre la arquitectura interna (número de capas, canales, bloques C3k2 o C2PSA propios de YOLO11) ni sobre el dataset de entrenamiento, el número de épocas o si se aplicaron técnicas de aumento de datos. Tampoco se documenta ningún proceso de ajuste posterior ni de destilación.

Lo que sí se documenta es el proceso de cuantización y compilación realizado por Mobilint: el modelo se convierte a formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T102214Z-f1019288`), con esquema de inferencia `all` y cuantización asimétrica. El campo `retention_percent` indica que la precisión top-1 se conserva en un 99,78 % respecto al modelo de referencia sin cuantizar, lo que sugiere una pérdida mínima por la cuantización.

## Capacidades

- Clasificación de imágenes en el conjunto ImageNet (1.000 clases estándar).
- Inferencia en cuatro modos de ejecución distintos (`single`, `multi`, `global4`, `global8`), orientados a diferentes configuraciones de paralelismo o agrupación en el hardware Aries-RB.
- Ejecución en el acelerador Aries-RB de Mobilint mediante su librería `mobilint`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No se documentan capacidades de detección, segmentación ni pose (solo clasificación).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo está específicamente compilado y validado para esta plataforma, por lo que su uso principal es el despliegue de clasificación de imágenes en dispositivos con acelerador Mobilint.
- Filtrado previo en pipelines de visión: como clasificador ImageNet con un 78,17 % de top-1, puede usarse para descartar o etiquetar imágenes antes de etapas más costosas (detección, OCR, modelos generativos).
- Moderación de contenido basada en categorías visuales: clasificación rápida de imágenes entrantes en categorías conocidas de ImageNet para triaje automático.
- Organización y etiquetado automático de archivos de imágenes: clasificación por lotes en repositorios fotográficos o datasets internos.
- Benchmarking de cuantización: el par MXQ/ONNX y la métrica de retención (99,78 %) lo convierten en una referencia útil para evaluar el impacto de la cuantización asimétrica en un backbone YOLO11-large.
- Validación de toolchain: al estar asociado a un release check con hash de toolchain y run ID concretos, sirve como caso de prueba reproducible para verificar versiones del compilador de Mobilint.
- Prototipado en edge computing: el tamaño reducido del artefacto MXQ (15,1 MiB) facilita su inclusión en imágenes de firmware o contenedores de dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,78174 (78,17 %) | ImageNet (val) | 50.000 |
| Retencion top-1 tras cuantizacion | 99,783 % | ImageNet (val) | 50.000 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El fichero MXQ ocupa 15,1 MiB, pero no se indica el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible. Existen artefactos ONNX que podrían ejecutarse en GPU genéricas mediante ONNX Runtime, pero no se documenta ni se ha validado ese camino.
- Opciones de despliegue: librería `mobilint` sobre hardware Aries-RB (modos `single`, `multi`, `global4`, `global8`); ONNX Runtime como alternativa no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11l-cls | no disponible | imagen (clasificacion) | 78,17 % | AGPL-3.0 | Hugging Face (9 descargas) |
| Ultralytics/YOLO11 (clasificacion, escala l) | no disponible | imagen (clasificacion) | no disponible en la informacion | AGPL-3.0 | Ultralytics / Hugging Face |
| Otros clasificadores ImageNet (p. ej. ResNet-50, ConvNeXt) | no disponible en esta ficha | imagen (clasificacion) | no disponible en esta ficha | variable | variable |

La comparativa se limita al modelo base declarado, ya que la información proporcionada no incluye métricas de alternativas. No se dispone de datos suficientes para una comparación cuantitativa con otros clasificadores.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere revisión legal, ya que la AGPL exige liberar el código fuente de la obra derivada en determinados escenarios.
- Ámbito muy restringido: solo clasificación de imágenes en las 1.000 clases de ImageNet; no sirve para detección, segmentación ni otras tareas de visión.
- Dependencia de hardware propietario: el formato MXQv7 y los modos de ejecución están ligados al acelerador Aries-RB y a la librería `mobilint`; fuera de ese ecosistema el modelo solo es utilizable vía los artefactos ONNX, sin validación documentada.
- Documentación insuficiente: no se publican parámetros, arquitectura detallada, datos de entrenamiento, sesgos conocidos ni comportamiento fuera de ImageNet.
- Riesgo de sesgo heredado: al derivar de un modelo entrenado sobre ImageNet, arrastra los sesgos de etiquetado y de representación de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en clases ambiguas o imágenes fuera de dominio.
- Uso comercial: condicionado por la AGPL-3.0 y por los términos de Ultralytics para YOLO11.
- Advertencia de producción: el modelo tiene 9 descargas y 0 likes; no hay evidencia pública de uso en producción ni de mantenimiento continuado más allá del release check documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11l-cls
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/YOLO11l_cls
- Código fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
