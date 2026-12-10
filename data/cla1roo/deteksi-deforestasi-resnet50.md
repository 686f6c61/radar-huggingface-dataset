# cla1roo/deteksi-deforestasi-resnet50

## Resumen

Deteksi Aktivitas Deforestasi — ResNet50 es un modelo de clasificación de imágenes multietiqueta desarrollado por Riyan Zakaria Zulkarnain y Andrian Maulana en el marco de un proyecto académico de la asignatura Praktisi Data Science del TRPL Politeknik Negeri Madiun (Indonesia). El modelo detecta actividades de deforestación en selvas tropicales a partir de imágenes de satélite, etiquetando cada imagen con una o varias de 17 categorías de actividad antrópica y fenómenos atmosféricos. Se alinea con el Objetivo de Desarrollo Sostenible 15, meta 15.2.

Técnicamente es un ResNet50 preentrenado en ImageNet, al que se le sustituyó la cabeza de clasificación por un Dropout de 0,3 seguido de una capa Linear de 17 salidas. Se entrenó en dos fases sobre el conjunto Planet: Understanding the Amazon from Space, con 40.478 imágenes limpias, y alcanzó un F2 micro de 0,9044 en el conjunto de test con umbrales por etiqueta calibrados en validación.

El modelo es relevante como ejemplo reproducible de aplicación de visión por computador a teledetección ambiental con recursos limitados (entrenamiento en Google Colab), aunque su alcance es acotado: detecta indicios en una imagen individual, no cambios temporales, y varias etiquetas con pocos ejemplos presentan un rendimiento nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet50 (torchvision), backbone preentrenado en ImageNet con cabeza Dropout(0,3) + Linear(17) |
| Parametros totales | no disponible (ResNet50 estándar: ~25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en state_dict PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | `model_terbaik.pt` (state_dict de PyTorch, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo parte de un ResNet50 de torchvision con pesos iniciales de ImageNet. La cabeza original se reemplaza por un Dropout de probabilidad 0,3 y una capa Linear de 17 salidas, una por etiqueta, con activación sigmoide para clasificación multietiqueta (una imagen puede tener varias etiquetas simultáneas). El entrenamiento se realizó en dos etapas sobre Google Colab: primero se entrenó únicamente la cabeza con el backbone congelado, y después se hizo fine-tuning del bloque `layer4` durante 3 épocas.

El conjunto de datos es Planet: Understanding the Amazon from Space, con 40.478 imágenes limpias divididas en 28.335 de entrenamiento, 6.071 de validación y 6.072 de test. Las imágenes se redimensionan a 224x224 y se normalizan con la media y desviación estándar de ImageNet. No se menciona uso de RLHF ni de técnicas de alineación, algo esperable en un modelo de clasificación visual. La innovación principal del trabajo es metodológica: calibración de umbrales por etiqueta sobre validación, que se congelan antes de la evaluación final en test.

## Capacidades

- Clasificación multietiqueta de imágenes de satélite en 17 categorías de actividad y fenómenos (por ejemplo, deforestación, minería, carreteras, cultivos, nubes, etc., según el esquema del dataset Planet).
- Detección de indicios de actividad humana sobre selva tropical en una imagen individual.
- Salida de 17 logits que se convierten en probabilidades mediante sigmoide y se comparan con umbrales por etiqueta.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades.

## Casos de uso

- **Skrining inicial de deforestación**: el modelo permite priorizar imágenes de satélite con indicios de actividad antrópica para revisión humana, reduciendo el volumen de imágenes que un analista debe inspeccionar manualmente.
- **Monitorización de concesiones madereras**: integrado en un pipeline que procesa imágenes Planet periódicas, puede señalar parcelas con señales de tala o apertura de vías para auditoría posterior.
- **Investigación académica en teledetección**: sirve como línea base reproducible (F2 micro 0,9044) para comparar con arquitecturas más modernas o enfoques temporales.
- **Educación y formación**: por su simplicidad (ResNet50 + state_dict) y su licencia MIT, es útil como caso práctico en cursos de deep learning aplicado a problemas ambientales.
- **Detección de minería ilegal y cultivos**: las etiquetas del dataset Planet cubren actividades como minería y agricultura, lo que permite usarlo en alertas tempranas sobre zonas protegidas.
- **Prototipado rápido en ONG y organismos locales**: al requerir solo una GPU consumer o incluso CPU para inferencia, permite desplegar un servicio de clasificación de imágenes sin infraestructura costosa.
- **Generación de datasets etiquetados**: las predicciones pueden usarse como preetiquetado para acelerar el etiquetado humano en proyectos de conservación.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de test del dataset Planet (una sola evaluación al final, con umbrales por etiqueta fijados en validación):

| Modelo | F2 micro (test) |
|---|---|
| ResNet50 (este modelo) | 0,9044 |
| Random Forest (tuning) | 0,8207 |
| Logistic Regression (tuning) | 0,7134 |

El objetivo del proyecto era 0,87 y se superó. La etiqueta `blow_down` obtuvo F2 de 0 porque solo hay 15 imágenes de test con esa etiqueta; en general, las etiquetas con pocos ejemplos presentan bajo rendimiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de visión.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP32, un ResNet50 ocupa aproximadamente 100 MB de pesos; con activaciones y batch pequeño, menos de 1 GB de VRAM.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100). El modelo se entrenó en Google Colab, lo que indica que una GPU consumer o una T4 es suficiente.
- **Cabe en GPU consumer**: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- **Opciones de despliegue**: PyTorch nativo (carga del state_dict), TorchServe, ONNX Runtime tras exportación, FastAPI + PyTorch, o integración en pipelines de procesamiento por lotes. No hay versiones GGUF ni Ollama publicadas.
- **Latencia y throughput estimados**: no disponible en la información proporcionada; para un ResNet50 en una GPU moderna se espera un throughput de cientos a miles de imágenes por segundo con batch grande, pero no se ha medido ni publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet50 deforestación (este modelo) | ~25,6 M | Imagen 224x224 | F2 micro 0,9044 (test Planet) | MIT | Hugging Face (state_dict) |
| Random Forest (mismo proyecto) | no aplica | Features tabulares/visuales | F2 micro 0,8207 | no disponible | Solo en repo GitHub |
| Logistic Regression (mismo proyecto) | no aplica | Features tabulares/visuales | F2 micro 0,7134 | no disponible | Solo en repo GitHub |

No se dispone de información sobre otros modelos públicos comparables de clasificación multietiqueta sobre el dataset Planet en la información proporcionada.

## Limitaciones y advertencias

- **Detección estática, no temporal**: el modelo analiza una imagen individual y no cambios en el tiempo; el autor advierte que el resultado es material de skrining inicial y requiere verificación temporal.
- **Etiquetas con pocos ejemplos**: `blow_down` obtiene F2 de 0 en test (solo 15 imágenes); otras etiquetas minoritarias probablemente también rinden por debajo de la media.
- **Riesgo de alucinación**: como todo clasificador, puede producir falsos positivos y falsos negativos; los umbrales por etiqueta están calibrados para un conjunto concreto y pueden no generalizar a otras regiones o sensores.
- **Dependencia del dataset Planet**: entrenado exclusivamente con imágenes del Amazonas; su aplicación a otras selvas tropicales o a otros sensores requiere validación adicional.
- **Licencia MIT**: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- **Formato de pesos**: solo se publica el state_dict de PyTorch; no hay versiones ONNX, GGUF ni cuantizadas, lo que limita el despliegue en entornos sin PyTorch.
- **Documentación limitada**: la model card está en indonesio y el repositorio GitHub asociado contiene el código y los umbrales, pero no hay una API ni demo alojada en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cla1roo/deteksi-deforestasi-resnet50
- Repositorio GitHub del proyecto: https://github.com/Riyanzakaria/deteksi-deforestasi-sdg15
- Dataset Planet: Understanding the Amazon from Space: no disponible en la información proporcionada (referenciado en la model card sin enlace directo)
