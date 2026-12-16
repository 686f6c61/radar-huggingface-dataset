# BalaMindlens/office-privacy-rfdetr-small-coco

## Resumen

`office-privacy-rfdetr-small-coco` es un export en formato ONNX del checkpoint público RF-DETR Small entrenado sobre COCO, publicado por Roboflow bajo licencia Apache-2.0. El repositorio lo mantiene el usuario BalaMindlens y no introduce ningún ajuste fino ni datos privados: se limita a alojar el archivo convertido para que un servicio sin GPU pueda descargarlo por URL y verificar su integridad mediante sha256.

El modelo resuelve la detección de objetos de las clases COCO `tv`, `laptop` y `cell phone`, con el objetivo concreto de localizar pantallas en fotografías de oficina y aplicarles un desenfoque antes de compartir la imagen. No está pensado para medición ni para análisis forense, sino exclusivamente para anonimización visual. Su relevancia radica en que ofrece un detector DETR de tamaño pequeño (aproximadamente 129,8 MB en un único archivo ONNX) ejecutable en CPU, lo que simplifica el despliegue en pipelines de tratamiento de imágenes sin infraestructura acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer de detección de objetos tipo DETR, variante Small de Roboflow) |
| Parametros totales | no disponible (el archivo ONNX ocupa 129.777.098 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), archivo `rfdetr-small-coco.onnx` |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Small, un detector de objetos basado en arquitectura transformer (familia DETR) desarrollado por Roboflow. La entrada es un tensor `input` de tipo float32 con forma (1, 3, 512, 512), en RGB escalado a 0-1 y normalizado con media y desviación estándar de ImageNet. La salida consta de dos tensores: `dets` con forma (1, 300, 4), que contiene 300 cajas en formato cx, cy, w, h normalizadas respecto a la entrada, y `labels` con forma (1, 300, 91), que contiene logits de clase con identificadores COCO a los que hay que aplicar una sigmoide.

El export se generó con `rfdetr==1.13.2` y `torch==2.8`, ejecutando `RFDETRSmall(device="cpu").export()` en opset 17; el script de conversión es `apps/office-assessment-worker/scripts/export_screen_finder.py` en el repositorio fuente. No se realizó ningún ajuste fino ni se emplearon datos de clientes o privados: los pesos son los originales de Roboflow. Sobre 26 fotos de prueba, el archivo ONNX produjo las mismas cajas que el modelo PyTorch, con un IoU mínimo de 0,984 y diferencias de puntuación inferiores a 0,001. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Detección de objetos en imágenes con las 80 clases de COCO (91 identificadores con huecos), con énfasis práctico en las clases `tv`, `laptop` y `cell phone`.
- Localización de hasta 300 cajas por imagen con puntuaciones de confianza por clase.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- Integración sencilla en servicios HTTP: descarga por URL y verificación de integridad con sha256.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, capacidades de agente ni multilingües.
- No incluye modo de pensamiento ni capacidades de audio.

## Casos de uso

- Anonimización de fotografías de oficina: el modelo detecta pantallas (`tv`, `laptop`, `cell phone`) y el servicio aplica un desenfoque sobre las cajas resultantes antes de publicar o compartir la imagen, evitando filtrar contenido sensible mostrado en las pantallas.
- Cumplimiento de privacidad en pipelines internos: integrado en un worker de evaluación de oficinas, el detector se ejecuta en CPU sobre cada imagen subida y marca las regiones a difuminar de forma automática y verificable.
- Procesamiento por lotes sin GPU: al ser un único archivo ONNX de 129,8 MB, puede desplegarse en contenedores ligeros o funciones serverless con CPU y memoria moderada, sin dependencias de CUDA.
- Verificación de integridad en producción: el sha256 publicado permite comprobar que el archivo descargado por URL es exactamente el esperado antes de cargarlo en el servicio.
- Filtrado previo de imágenes en repositorios documentales: detectar la presencia de pantallas para decidir si una foto requiere revisión manual o desenfoque obligatorio.
- Prototipado rápido de detección de dispositivos: servir como línea base para experimentos de detección de objetos en imágenes de interiores usando las clases COCO ya entrenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la equivalencia entre el export ONNX y el modelo PyTorch original sobre 26 fotos de prueba: IoU mínimo de 0,984 y diferencias de puntuación inferiores a 0,001.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el archivo float32 de 129,8 MB requiere aproximadamente 0,5 GB de memoria contando activaciones para entrada 512x512.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, aunque el modelo está orientado a CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM libre.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa en servicios Python; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| office-privacy-rfdetr-small-coco (este) | no disponible (129,8 MB ONNX) | no aplica | no disponible | Apache-2.0 | Hugging Face, ONNX |
| RF-DETR Small original (Roboflow) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | GitHub roboflow/rf-detr |
| RF-DETR otras variantes (Nano, Medium, Large) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | GitHub roboflow/rf-detr |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas como YOLO u otros detectores DETR; la información proporcionada solo cubre el export ONNX y su equivalencia con el checkpoint original de Roboflow.

## Limitaciones y advertencias

- El modelo está pensado únicamente para desenfocar pantallas; no debe usarse para medición ni para tareas de precisión.
- Solo detecta las clases COCO; pantallas u objetos fuera de esas categorías no se reconocerán.
- Riesgo de falsos positivos y negativos inherente a un detector genérico: una pantalla no detectada no se desenfocará, por lo que conviene combinarlo con revisión humana en flujos sensibles.
- No se documentan sesgos específicos, pero al derivar de COCO hereda los sesgos de ese dataset en cuanto a condiciones de iluminación, ángulos y tipos de dispositivos.
- La licencia Apache-2.0 permite uso comercial con atribución y sin garantías; el repositorio no añade restricciones adicionales, pero tampoco ofrece soporte.
- El modelo no procesa texto ni idiomas; cualquier expectativa de capacidades lingüísticas es improcedente.
- No se documentan latencias ni throughput, por lo que el rendimiento en producción debe medirse en el entorno concreto.

## Enlaces

- Hugging Face: https://huggingface.co/BalaMindlens/office-privacy-rfdetr-small-coco
- Repositorio original RF-DETR de Roboflow: https://github.com/roboflow/rf-detr
