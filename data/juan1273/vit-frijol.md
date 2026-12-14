# Juan1273/vit-frijol

## Resumen

`Juan1273/vit-frijol` es un modelo de clasificación de imágenes desarrollado por Juan1273 (Juan Angel Duarte Rueda, estudiante del programa ADSO) que identifica el estado sanitario de hojas de fríjol en tres categorías: hoja sana (`healthy`), mancha angular (`angular_leaf_spot`) y roya (`bean_rust`). Se trata de un ajuste fino por transfer learning del Vision Transformer `google/vit-base-patch16-224-in21k`, con 85,8 millones de parámetros y un tamaño de repositorio de aproximadamente 0,3 GB.

El modelo resuelve una tarea acotada de visión por computador aplicada a la agricultura: clasificar fotografías de hojas de fríjol para apoyar la detección temprana de enfermedades foliares. Es relevante como ejemplo de fine-tuning ligero (3 épocas, 52 segundos en una Tesla T4) sobre un dataset público pequeño (1.295 imágenes), lo que lo convierte en un caso práctico de transfer learning accesible para desarrolladores con recursos limitados.

No es un modelo generativo ni multimodal conversacional: es un clasificador de imágenes de 3 clases, sin capacidades de texto, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), base `google/vit-base-patch16-224-in21k` (patch 16, resolución 224 px) |
| Parametros totales | 85.800.963 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de imagen; etiquetas en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Vision Transformer (ViT) del checkpoint `google/vit-base-patch16-224-in21k`, que divide la imagen en parches de 16x16 píxeles a resolución 224x224 y aplica mecanismos de auto-atención sobre la secuencia de parches. La cabeza de clasificación se sustituye por una de 3 clases correspondientes a las categorías del dataset.

El entrenamiento consistió en transfer learning sobre el dataset público `AI-Lab-Makerere/beans` (1.295 imágenes: 1.034 de entrenamiento, 133 de validación y 128 de prueba). Se entrenó durante 3 épocas con batch size 16, learning rate 0,0002, optimizador por defecto de `Trainer`, precisión FP16 y una GPU NVIDIA Tesla T4 en Google Colab, con un tiempo total de aproximadamente 52 segundos. El preprocesado convirtió las imágenes a RGB y aplicó el procesador de imágenes del modelo base. No se documenta el número de tokens ni el uso de RLHF/DPO, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificación de imágenes de hojas de fríjol en 3 clases: `healthy`, `angular_leaf_spot` y `bean_rust`.
- Salida de probabilidades por clase mediante `pipeline("image-classification")` de Transformers.
- Inferencia sobre imágenes RGB a 224x224 procesadas con el `ViTImageProcessor` del modelo base.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general más allá de la clasificación entrenada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni modo "thinking"; las etiquetas de salida están en inglés.
- No procesa audio ni vídeo.

## Casos de uso

- **Aplicación móvil de diagnóstico agrícola en campo**: el modelo puede clasificar una foto de hoja de fríjol tomada con el móvil y devolver la clase más probable con su probabilidad, sirviendo de primera criba para el agricultor antes de consultar a un especialista.
- **Sistema de alerta temprana en cultivos**: integrado en un pipeline que procesa imágenes capturadas periódicamente por drones o cámaras fijas, permite detectar brotes de mancha angular o roya y activar avisos al técnico agrícola.
- **Herramienta educativa para formación agraria**: los estudiantes pueden subir imágenes y comparar la predicción del modelo con la diagnosis real, gracias a que el modelo es ligero (0,3 GB) y se ejecuta en CPU o GPU modesta.
- **Etiquetado asistido de datasets**: el modelo puede pre-etiquetar grandes lotes de imágenes de hojas de fríjol para acelerar la anotación manual, revisando después los casos de baja confianza.
- **Investigación en transfer learning**: sirve como referencia reproducible de fine-tuning de ViT con hiperparámetros documentados (3 épocas, lr 2e-4, batch 16) sobre un dataset pequeño, útil para comparar estrategias de ajuste.
- **Integración en cuadernos de campo digitales**: un backend que recibe fotos desde una app web puede invocar el pipeline de Transformers y registrar la clasificación junto a coordenadas y fecha para construir historiales por parcela.
- **Filtrado en repositorios de imágenes agrícolas**: para separar automáticamente imágenes sanas de imágenes con síntomas antes de un análisis más profundo con modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de validación y prueba sobre el dataset `AI-Lab-Makerere/beans`:

| Conjunto | Época | Loss | Exactitud |
|---|---:|---:|---:|
| Validación | 1 | 0,076882 | 98,50 % |
| Validación | 2 | 0,062945 | 97,74 % |
| Validación | 3 | 0,036485 | 98,50 % |
| Prueba | — | 0,073626 | 98,44 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible. Las cifras anteriores corresponden exclusivamente al conjunto de prueba de 128 imágenes del dataset de fríjol y no son comparables con benchmarks generales de visión.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP32, los 85,8 M de parámetros ocupan aproximadamente 343 MB de pesos; en FP16, unos 172 MB. Con overhead de activaciones y batch pequeño, el consumo realista se sitúa entre 0,5 y 1,5 GB de VRAM.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA Tesla T4. Para inferencia en producción, A100, H100, L4 o RTX 4090 están sobradamente dimensionadas.
- **Consumer GPU**: cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con más de 2 GB de memoria compartida. También es viable en CPU para inferencias puntuales.
- **Opciones de despliegue**: `transformers` con `pipeline("image-classification")`; exportación a ONNX para inferencia optimizada; TorchScript; o servidores de inferencia como TorchServe. No hay pesos GGUF publicados, por lo que `llama.cpp` no aplica directamente; sería necesario convertir previamente a ONNX u otro formato.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. El entrenamiento de 3 épocas sobre 1.034 imágenes tardó unos 52 segundos en una Tesla T4, lo que sugiere una inferencia del orden de milisegundos por imagen en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| `Juan1273/vit-frijol` | ViT-Base patch16-224 | 85,8 M | 3 (fríjol) | Imagen 224x224 | no disponible | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ViT-Base patch16-224 | ~86 M | 1.000 (ImageNet-21k) | Imagen 224x224 | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224` | ViT-Base patch16-224 | ~86 M | 1.000 (ImageNet-1k) | Imagen 224x224 | Apache 2.0 | Hugging Face |

El modelo de Juan1273 es un fine-tuning especializado del primero de la tabla; su ventaja es la tarea concreta de clasificación de enfermedades del fríjol, mientras que los checkpoints de Google son modelos genéricos de clasificación de imágenes. No se dispone de comparativas publicadas frente a otros clasificadores específicos de enfermedades del fríjol (por ejemplo, variantes basadas en ResNet o EfficientNet entrenadas sobre el mismo dataset).

## Limitaciones y advertencias

- **Dominio muy restringido**: solo reconoce las 3 clases entrenadas (`healthy`, `angular_leaf_spot`, `bean_rust`); cualquier otra enfermedad o cultivo se clasificará erróneamente en una de esas tres categorías.
- **Sensibilidad a condiciones de imagen**: el rendimiento puede degradarse con iluminación, fondos, calidad o ángulos distintos a los del dataset original, según advierte el propio autor.
- **Dataset pequeño**: 1.295 imágenes en total y 128 en prueba; las métricas del 98,44 % de exactitud tienen un intervalo de confianza amplio y no garantizan generalización a campo real.
- **Riesgo de alucinación en el sentido de falsos positivos/negativos**: una predicción incorrecta puede llevar a diagnosticar mal el estado de la planta; el autor recomienda revisión humana antes de tomar decisiones.
- **No sustituye a un especialista agrícola**: el propio modelo lo declara fuera de alcance.
- **Licencia no disponible**: no se especifica licencia, por lo que el uso comercial y la redistribución quedan en un limbo legal que conviene aclarar con el autor antes de producción.
- **Idioma de etiquetas**: las clases están en inglés; si se integra en una interfaz en castellano habrá que mapear etiquetas.
- **Sin cuantizaciones publicadas**: no hay versiones GGUF, ONNX ni cuantizadas listas para usar; habría que generarlas.
- **Sesgos desconocidos**: no se documenta análisis de sesgo por variedad de fríjol, región geográfica, tipo de cámara o condiciones de captura.
- **Caveat de producción**: para uso real en campo se recomienda validar con un conjunto propio de imágenes del entorno objetivo y, si es posible, ampliar el dataset con más clases y condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juan1273/vit-frijol
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Paper original de ViT (referencia del modelo base): https://arxiv.org/abs/2010.11929
