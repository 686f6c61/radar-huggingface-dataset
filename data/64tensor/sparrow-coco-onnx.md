# 64Tensor/sparrow-coco-onnx

## Resumen

Sparrow (COCO) ONNX es una conversión del modelo de segmentación de instancias Sparrow de Solenvo (checkpoint `53f6b95`), empaquetada por 64Tensor para su ejecución directa en el navegador mediante ONNX Runtime Web sobre WebGPU y WASM. El modelo resuelve detección de objetos y segmentación de instancias en una única pasada: devuelve cajas, puntuaciones, clases COCO y máscaras por objeto, lo que permite integrarlo en aplicaciones web sin servidor de inferencia.

La exportación es idéntica a la de los autores salvo un cambio puntual: se desactiva `ceil_mode` en los dos nodos `AveragePool`, porque el backend WebGPU de ONNX Runtime Web no lo soporta. Según el autor de la conversión, sobre 35 fotos de prueba las salidas son idénticas.

Su relevancia radica en que demuestra que un segmentador de instancias de calidad COCO (mask AP 37,8, box AP 43,4) puede ejecutarse a ~56 ms por imagen en un Apple M1 Max desde Chrome con WebGPU, habilitando flujos de edición de imagen en cliente, como el recorte por contorno que hace `@64tensor/retouch-ml`.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de detección y segmentación de instancias de tipo YOLO/RTMDet con cabeza de prototipos de máscara (conversión a ONNX del modelo Sparrow) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no aplica (visión; entrada fija de 640×640) |
| Tipos de cuantización | no disponible (el repo contiene pesos ONNX en precisión original; etiqueta `base_model:quantized` en los tags sin detalle del esquema) |
| Idiomas soportados | no disponible (modelo de visión; las 80 clases COCO se identifican por índice, no por texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, reconstruible con `patch.py`) |

Detalles de entrada y salida del grafo ONNX:

| Tensor | Forma | Descripción |
|---|---|---|
| `images` | `[1, 3, 640, 640]` float32 | RGB en rango 0–1, letterbox sobre gris 114 y centrado |
| `detections` | `[1, 640, 6]` | x0, y0, x1, y1 en píxeles de entrada, score y clase COCO |
| `coefficients` | `[1, 640, 32]` | pesos de máscara por detección |
| `prototypes` | `[1, 32, 160, 160]` | máscaras prototipo |

## Arquitectura y entrenamiento

El modelo base es Sparrow, un detector con una máscara por objeto descrito en el repositorio `Solenvo/sparrow`. La salida sigue el esquema de segmentación por prototipos: por cada detección se emiten 32 coeficientes que, multiplicados por los 32 prototipos de 160×160, generan la máscara de la instancia, recortada a su caja y umbralizada a un logit de −0,12. Las detecciones se solapan, por lo que se requiere aplicar NMS después de la inferencia.

Los pesos provienen del checkpoint `53f6b95` de `Solenvo/sparrow` y se entrenaron con el conjunto COCO (80 clases), según indican los metadatos del repo y la model card. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste posteriores como RLHF o DPO (no aplicables a un modelo de visión).

La única modificación técnica de la conversión afecta a los nodos `AveragePool`: se elimina `ceil_mode` para compatibilidad con WebGPU en ONNX Runtime Web. El script `patch.py` del repositorio permite regenerar `model.onnx` a partir de los pesos originales.

## Capacidades

- Detección de objetos en 80 clases COCO con cajas, puntuación y clase.
- Segmentación de instancias: genera una máscara binaria por detección a partir de coeficientes y prototipos.
- Inferencia en navegador con ONNX Runtime Web sobre WebGPU (~56 ms/imagen) y WASM monohilo (~470 ms/imagen).
- Entrada de imagen de tamaño fijo 640×640 con preprocesado estándar (letterbox a 114 y normalización a 0–1).
- Operación en cliente sin GPU dedicada cuando se usa el backend WASM.
- No incluye capacidades de texto, tool calling, agentes, audio ni razonamiento multi-paso: es exclusivamente un modelo de visión.

## Casos de uso

- Herramientas de recorte y retoque en navegador: usar la máscara de cada detección para recortar o aislar el objeto por su contorno, como hace `@64tensor/retouch-ml` en `@64tensor/retouch`.
- Eliminación de fondo orientada a objetos: combinar las máscaras de las instancias detectadas para construir un alfa por objeto antes de exportar la imagen en cliente.
- Anonimización de imágenes en el navegador: detectar personas u otros objetos etiquetados y aplicar desenfoque o emborronado localizado sin enviar las imágenes al servidor.
- Preetiquetado para anotación: generar cajas y máscaras iniciales en COCO en una aplicación web de etiquetado, que el usuario revisa y corrige antes de exportar.
- Moderación y filtrado visual en cliente: detectar la presencia de categorías sensibles o de interés en imágenes subidas a un formulario y bloquear el envío antes de salir del dispositivo.
- Segmentación interactiva ligera en editores educativos o de bajo coste: ofrecer selección por objeto con resultados inmediatos en equipos sin GPU, usando el backend WASM.
- Análisis offline por lotes en navegador o Node con WASM: procesar carpetas de imágenes sin infraestructura de servidor, aceptando el coste de ~470 ms por imagen en mono hilo.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Box AP | 43,4 | 500 imágenes de COCO val2017, fichero de los autores y runner ONNX |
| Mask AP | 37,8 | 500 imágenes de COCO val2017, fichero de los autores y runner ONNX |
| Latencia WebGPU | ~56 ms/imagen | Chrome sobre Apple M1 Max |
| Latencia WASM | ~470 ms/imagen | WASM mono hilo, mismo equipo |

No se han publicado resultados de benchmarks de precisión en navegador (WebGPU o WASM) en la información disponible; las cifras de AP corresponden al fichero de los autores con su runner ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio se registra como 0,0 GB, sin detalle del tamaño del fichero `model.onnx`.
- Preprocesado con entrada fija `[1, 3, 640, 640]`, lo que acota la memoria de activaciones por imagen.
- GPU recomendadas: WebGPU disponible en Chrome sobre Apple M1 Max (~56 ms); no se publican mediciones en H100, A100 ni RTX 4090.
- Cabe en GPU de consumo con WebGPU moderno; en equipos sin WebGPU puede ejecutarse con WASM (~470 ms/imagen en mono hilo).
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM); el modelo base Sparrow puede ejecutarse con runners ONNX genéricos, aunque la model card solo valida ORT Web.
- Latencia y throughput: ~56 ms (WebGPU) y ~470 ms (WASM mono hilo) por imagen; no se publica throughput agregado en lote ni latencia con NMS y postprocesado de máscaras incluidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 64Tensor/sparrow-coco-onnx (este) | no disponible | Imagen 640×640 | Box AP 43,4 / Mask AP 37,8 (COCO val2017) | Apache-2.0 | HF, ONNX para ORT Web |
| Solenvo/sparrow | no disponible | Imagen 640×640 | Mismo checkpoint base (`53f6b95`) | Apache-2.0 | HF, pesos originales |
| Otros segmentadores de instancias ONNX para navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con modelos de YOLO-seg, Mask R-CNN u otros segmentadores, por lo que no se dispone de cifras de terceros en la información proporcionada.

## Limitaciones y advertencias

- Entrada fija de 640×640 con letterbox: objetos muy pequeños o imágenes con relaciones de aspecto extremas pueden perder resolución y precisión.
- Requiere NMS posterior; sin él las detecciones se solapan y las máscaras duplicadas contamunan el resultado.
- La máscara se genera multiplicando coeficientes por prototipos y umbralizando a un logit de −0,12, con recorte a la caja; errores de caja degradan la máscara.
- La versión WebGPU no soporta `ceil_mode`; se ha parcheado eliminándolo. Sobre 35 fotos de prueba las salidas son idénticas, pero no se ha verificado exhaustivamente sobre el dataset completo.
- Clases limitadas a las 80 de COCO, sin OCR, texto ni atributos finos.
- No se publican sesgos conocidos ni análisis de errores por clase o grupo demográfico.
- Licencia Apache-2.0 permite uso comercial con atribución y aviso de cambios (ver `NOTICE`); el script de parcheo es de 64Tensor bajo la misma licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-25: no hay validación comunitaria.
- La etiqueta `base_model:quantized` no viene acompañada de detalle del esquema de cuantización; conviene verificar el tamaño y precisión de `model.onnx` antes de producción.
- Sin contexto de texto: no es apto para tareas de razonamiento, diálogo ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/64Tensor/sparrow-coco-onnx
- Modelo base: https://huggingface.co/Solenvo/sparrow
- Repositorio de Sparrow: https://github.com/Solenvo/sparrow
- Script de parcheo: https://huggingface.co/64Tensor/sparrow-coco-onnx/blob/main/patch.py
- Proyecto que lo utiliza: https://github.com/64Tensor/retouch
- Licencia: https://huggingface.co/64Tensor/sparrow-coco-onnx/blob/main/LICENSE
- Aviso de licencia: https://huggingface.co/64Tensor/sparrow-coco-onnx/blob/main/NOTICE
- Dataset: https://cocodataset.org/
