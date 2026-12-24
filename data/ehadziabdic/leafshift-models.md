# ehadziabdic/leafshift-models

## Resumen

LeafShift models es un repositorio de Hugging Face que contiene dos clasificadores de imágenes basados en ResNet18, desarrollados por el usuario ehadziabdic para la aplicación prototipo LeafShift. El objetivo es el reconocimiento de enfermedades en hojas de tomate y patata, resolviendo la clasificación automática de 10 clases (8 de tomate y 2 de patata) a partir de fotografías de laboratorio.

Ambos modelos comparten el mismo protocolo de entrenamiento con pesos preentrenados de ImageNet-1K y se diferencian únicamente en la variante de entrada: fotografías a color y fotografías segmentadas con el fondo eliminado (fondo negro). El repositorio tiene un tamaño de 0,1 GB y se distribuye bajo licencia MIT, lo que facilita su reutilización en proyectos de investigación y prototipado.

La relevancia actual reside en la combinación de un modelo ligero (ResNet18) con métricas de validación en dominio muy altas (macro-F1 de 0,9884 y 0,9706) y una estrategia explícita de umbralización para cobertura incierta, útil para prototipos de diagnóstico agrícola asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN convolucional con conexiones residuales) |
| Parametros totales | no disponible (ResNet18 estándar con cabeza lineal de 10 clases) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | state-dict de PyTorch (.pth) |

## Arquitectura y entrenamiento

Se trata de una red ResNet18 estándar inicializada con pesos preentrenados de ImageNet-1K, a la que se sustituye la cabeza clasificadora por una capa lineal de 10 clases. El entrenamiento sigue un protocolo congelado en dos fases: 4 épocas de entrenamiento solo de la cabeza y después ajuste fino hasta un máximo de 12 épocas, con parada temprana de paciencia 3, tamaño de lote 32, semilla 42 y selección del checkpoint según macro-F1 de validación.

Los datos provienen del conjunto PlantVillage (fotografías a color y sus contrapartidas segmentadas proporcionadas por el dataset), con una partición congelada por grupos de 13.734 imágenes de entrenamiento y 3.332 de validación. Para la variante segmentada, las máscaras de entrenamiento provienen del propio dataset, mientras que en la aplicación prototipo las máscaras se generan con un pipeline GrabCut congelado, con retroceso a la fotografía redimensionada si GrabCut falla. La preparación de entrada consiste en redimensionar el lado corto a 256 píxeles, recorte central de 224x224 y normalización con media (0,485, 0,456, 0,406) y desviación típica (0,229, 0,224, 0,225).

## Capacidades

- Clasificación de imágenes de hojas de tomate y patata en 10 clases: tomate sano, mancha bacteriana, mildiu temprano, mildiu tardío, moho de la hoja, mancha de Septoria, virus del mosaico, virus del rizado amarillo, mildiu temprano de patata y mildiu tardío de patata.
- Dos variantes de entrada: fotografías a color y fotografías segmentadas con fondo negro.
- Generación de probabilidades por clase (softmax), con umbrales de incertidumbre congelados para objetivo de cobertura del 80 % (0,999750 en color y 0,998127 en segmentado).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general fuera de hojas ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de enfermedades en hojas de tomate en prototipos de investigación: el modelo a color permite etiquetar fotografías de laboratorio con alta fiabilidad (macro-F1 0,9884) y sirve como base para experimentos de diagnóstico asistido.
- Evaluación comparativa de preprocesado: la variante segmentada permite estudiar el impacto de eliminar el fondo en la precisión del clasificador en un mismo protocolo de entrenamiento.
- Filtrado con abstención controlada: los umbrales congelados de probabilidad máxima permiten derivar a revisión humana las imágenes dudosas para alcanzar una cobertura objetivo del 80 %.
- Integración en aplicaciones móviles o de borde: ResNet18 es lo suficientemente ligero para ejecutarse en CPU o GPU de consumo en prototipos de campo, sin necesidad de infraestructura de servidor.
- Análisis de pipelines de segmentación: el retroceso de GrabCut a la fotografía redimensionada permite medir la degradación cuando la segmentación falla en condiciones reales.
- Docencia y experimentación con transferencia de aprendizaje: el repositorio documenta el protocolo completo (fases, semilla, partición) y los hashes SHA256 de los pesos, lo que facilita la reproducción de resultados.

## Benchmarks y rendimiento

| Modelo | Macro-F1 (validación) | Errores de 3.332 |
|---|---:|---:|
| CNN color | 0,9884 | 30 |
| CNN segmentado | 0,9706 | 79 |

Los resultados corresponden a una validación de laboratorio en dominio con partición congelada por grupos, sobre 9 clases con estimación en validación (el virus del mosaico del tomate es solo de entrenamiento y no tiene estimación en dominio). El autor indica que otra ejecución distinta del 9 de diciembre obtuvo 0,9818 y 0,9779, y que los hashes SHA256 identifican la pareja de modelos descrita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño de ResNet18 (unos 11,7 millones de parámetros en configuración estándar) el requisito es muy bajo, del orden de cientos de MB a 1 GB en FP32.
- GPU recomendadas: no especificadas; cualquier GPU modesta es suficiente, incluidas RTX 3060, RTX 4090, T4 o A100, aunque no es necesario hardware de centro de datos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (carga de state-dict con reconstrucción manual de ResNet18 y cabeza lineal de 10 clases); no se documentan exportaciones a ONNX, TorchScript ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeafShift ResNet18 (color) | no disponible | Imagen 224x224 | Macro-F1 0,9884 en validación de laboratorio | MIT | Hugging Face |
| LeafShift ResNet18 (segmentado) | no disponible | Imagen 224x224 | Macro-F1 0,9706 en validación de laboratorio | MIT | Hugging Face |
| Otros clasificadores de PlantVillage | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente como prototipo de investigación; no constituye diagnóstico ni asesoramiento agrícola.
- Las métricas son de validación en laboratorio y en dominio; el autor no reclama rendimiento en condiciones de campo.
- Las máscaras de segmentación de entrenamiento provienen del dataset PlantVillage, mientras que las máscaras del prototipo provienen de GrabCut; esta discrepancia puede degradar el rendimiento fuera de laboratorio.
- El virus del mosaico del tomate no tiene estimación de validación en dominio, por lo que su fiabilidad no está cuantificada.
- Los umbrales de incertidumbre deben aplicarse sin recalibrar en fotografías nuevas; recalibrarlos invalida la cobertura objetivo del 80 %.
- Los archivos son únicamente state-dicts: es obligatorio reconstruir ResNet18 sin pesos preentrenados, sustituir la cabeza por una capa lineal de 10 clases y cargar el state-dict; no se incluye código de carga ni configuración de arquitectura.
- Existen al menos dos ejecuciones con resultados distintos (0,9818/0,9779 frente a 0,9884/0,9706); los hashes SHA256 son el único identificador fiable de la pareja publicada.
- No se documentan sesgos, cuantizaciones ni rendimiento multilingüe, ya que el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/ehadziabdic/leafshift-models
- Dataset PlantVillage en Hugging Face: https://huggingface.co/datasets/mohanty/PlantVillage
