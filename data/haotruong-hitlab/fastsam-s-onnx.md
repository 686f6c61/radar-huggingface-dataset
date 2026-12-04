# haotruong-hitlab/fastsam-s-onnx

## Resumen

FastSAM-S ONNX es la exportación a formato ONNX del modelo FastSAM-S (Fast Segment Anything, variante small), un modelo de segmentación de instancias basado en YOLOv8-seg que sustituye el paradigma de prompt por un enfoque de "todo es un objeto": genera máscaras para todas las regiones de la imagen sin necesidad de puntos o cajas de entrada. El modelo original lo desarrolla el CASIA-IVA-Lab (Chinese Academy of Sciences), y esta ficha concreta es una copia sin modificar de los ficheros publicados por Qualcomm AI Hub en su release qai-hub-models v0.53.1, subida por el usuario haotruong-hitlab.

El repositorio contiene únicamente artefactos de inferencia: el grafo `fastsam_s.onnx` (96 KB) y los pesos en `fastsam_s.data` (47 MB), junto con un `metadata.json` con las formas de entrada y salida y un `MANIFEST.json` con SHA-256. No incluye código de entrenamiento, tokenizador ni pipeline de preprocesado más allá del ejemplo de uso con ONNX Runtime.

Su relevancia práctica es que permite ejecutar segmentación de instancias en CPU con ONNX Runtime sin dependencias de PyTorch, lo que facilita el despliegue en entornos con recursos limitados o en pipelines de visión por computador ya basados en ONNX. Al ser una exportación float32 de un modelo pequeño (del orden de decenas de millones de parámetros), el coste computacional es contenido en comparación con SAM o SAM 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8-seg (detector de objetos con rama de segmentación y prototipos de máscara), exportado a ONNX |
| Parametros totales | no disponible (pesos de 47 MB en float32, del orden de ~11-12 M de parámetros estimados a partir del tamaño del fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 1 x 3 x 640 x 640 píxeles) |
| Tipos de cuantizacion | float32 únicamente en este repositorio (el release de origen de Qualcomm AI Hub incluye variantes adicionales, pero no se detallan aquí) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (grafo `.onnx` + pesos externos `.data`), float32 |

Entradas y salidas del grafo:

| Nombre | Forma | Descripcion |
|---|---|---|
| `image` (entrada) | 1 x 3 x 640 x 640, float32 | RGB normalizado a rango 0-1 |
| `boxes` | 1 x 8400 x 4 | cajas candidatas |
| `scores` | 1 x 8400 | confianza por caja |
| `mask_coeffs` | 1 x 8400 x 32 | coeficientes de máscara por caja |
| `mask_protos` | 1 x 32 x 160 x 160 | prototipos de máscara |

## Arquitectura y entrenamiento

FastSAM se construye sobre la arquitectura de YOLOv8-seg: un backbone CNN con cuello de agregación de características y dos cabezas, una de detección (cajas y puntuaciones) y otra que produce 32 prototipos de máscara a resolución 160 x 160. La máscara final de cada instancia se obtiene combinando linealmente los coeficientes (`mask_coeffs`) con los prototipos (`mask_protos`), operación que debe realizarse fuera del grafo ONNX. El modelo se entrena sobre el conjunto de datos SA-1B de Segment Anything, reetiquetado automáticamente con las máscaras de SAM para convertir la tarea de segmentación promptable en una tarea de segmentación de instancias clásica, lo que permite eliminar el codificador de prompts y reducir drásticamente el coste de inferencia.

En esta ficha no se dispone de información sobre el número exacto de tokens o imágenes de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable en un modelo de visión). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal, que no forman parte de esta arquitectura. La exportación a ONNX procede de Qualcomm AI Hub y preserva el grafo y los pesos sin modificaciones respecto al release original.

## Capacidades

- Segmentación de instancias "todo a la vez": genera máscaras para todas las regiones detectadas en la imagen sin necesidad de prompts de punto o caja.
- Detección de objetos: devuelve cajas delimitadoras y puntuaciones de confianza por instancia.
- Segmentación semántica derivada: las máscaras de instancia pueden agregarse para obtener mapas semánticos por clase.
- Inferencia en CPU: el grafo ONNX con `CPUExecutionProvider` permite ejecución sin GPU.
- Integración con ONNX Runtime: compatible con los execution providers de ONNX Runtime (CPU, CUDA, TensorRT, OpenVINO, etc., según disponibilidad del entorno).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión-lenguaje ni audio.

## Casos de uso

- Segmentación de imágenes en producción sin GPU: al ejecutarse con ONNX Runtime en CPU, puede integrarse en servicios backend con recursos limitados para separar objetos del fondo en imágenes de catálogo o documentos escaneados.
- Preprocesado para pipelines de visión: generar máscaras de instancia que alimenten etapas posteriores (OCR por región, clasificación por objeto, medición de áreas) en flujos ya basados en ONNX.
- Anonimización y borrado selectivo: detectar y enmascarar personas u objetos concretos en capturas o vídeo frame a frame, usando las cajas y máscaras devueltas para aplicar desenfoque o recorte.
- Automatización de anotación de datasets: producir máscaras preliminares que un humano revisa y corrige, reduciendo el coste de etiquetado en proyectos de segmentación.
- Análisis de imágenes industriales o de satélite: contar y medir instancias (piezas, vehículos, edificios) a partir de las máscaras generadas, con la ventaja de un modelo pequeño y desplegable en el borde.
- Edición de imágenes asistida: usar las máscaras como selección inicial para herramientas de recorte, sustitución de fondo o retoque, integrándolas en una aplicación de escritorio o web.
- Prototipado rápido en investigación: comparar la calidad de segmentación de FastSAM-S frente a SAM o SAM 2 con un coste de inferencia mucho menor, sin necesidad de instalar PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo float32 de ~47 MB de pesos requiere menos de 1 GB de VRAM incluyendo activaciones a 640 x 640.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño como para no necesitar hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre; también funciona solo en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, OpenVINO), y potencialmente otros runtimes compatibles con ONNX como ONNX Runtime Web o ejecutores móviles.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del execution provider.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastSAM-S (este) | ~11-12 M (estimado por tamaño de pesos) | 640 x 640 fija | YOLOv8-seg, segmentación todo-a-la-vez | AGPL-3.0 | ONNX en este repo; original en GitHub de CASIA-IVA-Lab |
| FastSAM-X | no disponible | 1024 x 1024 | YOLOv8-seg, variante grande | AGPL-3.0 | GitHub de CASIA-IVA-Lab |
| SAM (ViT-B/L/H) | 91 M / 308 M / 636 M | 1024 x 1024 | Transformer promptable | Apache-2.0 | Meta AI, pesos públicos |
| SAM 2 | no disponible | variable | Transformer con memoria para vídeo | Apache-2.0 (código) / licencia de pesos específica | Meta AI |

La comparación cuantitativa de rendimiento (mIoU, latencia) no está disponible en la información proporcionada; para una evaluación rigurosa conviene consultar el paper de FastSAM y los resultados publicados por Qualcomm AI Hub.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el código fuente derivado bajo la misma licencia; revisar implicaciones legales antes de integrarlo en productos propietarios.
- Modelo de visión sin capacidades de texto: no admite prompts en lenguaje natural ni tool calling; cualquier interacción debe construirse alrededor de las salidas numéricas.
- Resolución de entrada fija de 640 x 640: objetos muy pequeños o imágenes de alta resolución requieren redimensionado o teselado, con posible pérdida de detalle.
- Riesgo de falsos positivos y negativos: al segmentar "todo", puede generar máscaras espurias en texturas o fondos complejos; las puntuaciones de confianza deben filtrarse con umbrales calibrados.
- Sin información sobre sesgos: no se han documentado evaluaciones de sesgo por tipo de imagen, iluminación o demografía; el entrenamiento sobre SA-1B puede heredar sesgos de ese dataset.
- Repositorio de 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente de esta exportación concreta.
- Los pesos están en un fichero `.data` externo: es obligatorio mantener `fastsam_s.onnx` y `fastsam_s.data` en la misma carpeta o la carga fallará.
- No se documentan variantes cuantizadas en este repositorio; para despliegue en dispositivos de borde conviene explorar el release original de Qualcomm AI Hub.

## Enlaces

- Hugging Face: https://huggingface.co/haotruong-hitlab/fastsam-s-onnx
- Repositorio original de FastSAM: https://github.com/CASIA-IVA-Lab/FastSAM
- Release de Qualcomm AI Hub (origen de los ficheros): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fastsam_s/releases/v0.53.1/fastsam_s-onnx-float.zip
- Paper de FastSAM: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
