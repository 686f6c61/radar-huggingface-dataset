# denizkaryaacikbas/Madeline-Handwriting-Recognition-Model

## Resumen

Madeline Handwriting Recognition Model es un clasificador de imágenes basado en ResNet-50 que reconoce un único carácter manuscrito (un dígito o una letra mayúscula) a partir de una imagen en escala de grises de 28 × 28 píxeles. Lo desarrolla denizkaryaacikbas como componente del proyecto Madeline, una aplicación Android de escritura en el aire: la trayectoria que dibuja un dedo frente a la cámara se rasteriza en una imagen y se entrega a este modelo para obtener el carácter correspondiente. El modelo se distribuye como fichero TorchScript (94,9 MB, 23,6 millones de parámetros) listo para PyTorch Mobile.

Técnicamente es una adaptación de `torchvision.resnet50` con pesos ImageNet preentrenados, cuya capa final se sustituye por una de 36 salidas (dígitos 0-9 y mayúsculas A-Z). Se ha ajustado sobre el split ByClass de EMNIST filtrado para eliminar minúsculas, con 533.993 imágenes de entrenamiento y 89.264 de test. El modelo incorpora internamente el redimensionado de 28 × 28 a 112 × 112, la replicación a tres canales y la normalización con las medias y desviaciones de ImageNet, de modo que el consumidor solo debe proporcionar la imagen en el rango 0-1.

Es relevante como ejemplo de modelo pequeño, desplegable en dispositivo (on-device) y con un pipeline de preprocesado bien documentado, pensado para latencia baja y funcionamiento sin conexión en Android. No es un modelo de lenguaje ni un sistema multimodal general: es un clasificador cerrado de 36 clases con limitaciones explícitas en pares ambiguos (0/O, 1/I).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (torchvision), capa final de 36 salidas |
| Parámetros totales | 23,6 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantización | no disponible (solo se publica el fichero TorchScript en float32) |
| Idiomas soportados | no disponible (reconoce caracteres latinos: 0-9 y A-Z) |
| Licencia | no disponible |
| Formato de pesos | TorchScript (`.pt`), compatible con PyTorch Mobile |
| Entrada | tensor `1 × 1 × 28 × 28` float32, valores 0-1, escritura blanca sobre negro |
| Salida | tensor `1 × 36` float32, orden `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar de torchvision inicializada con pesos ImageNet por defecto, con la capa fully-connected final reemplazada por una de 36 unidades. El fichero TorchScript incluye el preprocesado: redimensionado de 28 × 28 a 112 × 112, replicación del canal único a tres canales y normalización con las estadísticas de ImageNet. El entrenamiento usó el split ByClass de EMNIST sin minúsculas (533.993 imágenes), reservando un décimo de cada clase para validación, lo que deja aproximadamente 480.000 imágenes de entrenamiento. El conjunto de test son 89.264 imágenes del split oficial de EMNIST no vistas en entrenamiento.

El ajuste fino se realizó durante 12 épocas con muestreo balanceado (3.000 imágenes por clase y época, 108.000 por época), a pesar del fuerte desbalanceo de EMNIST (38.374 imágenes de `1` frente a 2.468 de `K`). Se aplicó aumento de datos geométrico (rotación hasta 15 grados, escalado, estiramiento, inclinación, traslación y variación del grosor del trazo), pérdida de entropía cruzada con label smoothing 0,1, optimizador AdamW con weight decay 0,05 y un ciclo de learning rate que asciende hasta 0,001 y decae, con precisión mixta y batch de 128. Se conservaron los pesos de la época 11, la de mejor media por carácter en validación. El entrenamiento completo requirió unos 21 minutos en una GPU de Google Colab (107 segundos por época).

## Capacidades

- Clasificación de un único carácter manuscrito entre 36 clases: dígitos `0`-`9` y letras mayúsculas `A`-`Z`.
- Procesamiento por lotes: acepta entradas `N × 1 × 28 × 28` y devuelve `N × 36`, lo que permite clasificar varias imágenes en una sola pasada.
- Preprocesado integrado en el grafo TorchScript: redimensionado, conversión a tres canales y normalización ImageNet.
- Despliegue en dispositivo mediante PyTorch Mobile en Android (probado con `org.pytorch:pytorch_android:2.1.0`).
- Salida de puntuaciones no normalizadas; la softmax sobre las 36 da probabilidades calibradas de forma aproximada (mediana 0,90 para aciertos y 0,59 para errores en test).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento. Es exclusivamente un clasificador de imágenes de un carácter.

## Casos de uso

- Escritura en el aire en Android: la aplicación Madeline rasteriza la trayectoria del dedo frente a la cámara a una imagen de 28 × 28 y la pasa al modelo para obtener el carácter; el modelo está optimizado para ejecutarse on-device con PyTorch Mobile y sin conexión.
- Entrada de texto por gestos en aplicaciones móviles: integración como teclado de trazos donde cada carácter se clasifica individualmente y se compone la palabra en la capa de aplicación.
- Digitalización de formularios con caracteres aislados: uso en pipelines de OCR restringido a dígitos y mayúsculas (por ejemplo, códigos postales, matrículas o identificadores) donde el recorte de cada carácter ya está resuelto.
- Reconocimiento de dígitos manuscritos en dispositivos de bajo consumo: al ser un modelo de 23,6 millones de parámetros y 94,9 MB, cabe en terminales modestos y permite inferencia local sin enviar datos a la nube.
- Clasificación por lotes de recortes de caracteres: con entrada `N × 1 × 28 × 28` se pueden procesar lotes de recortes en un servidor para tareas de anotación o verificación.
- Prototipado educativo de visión por computador: ejemplo completo de ajuste fino de ResNet-50, exportación a TorchScript y despliegue móvil, útil como referencia en cursos y tutoriales.
- Desambiguación asistida en interfaces de escritura: combinado con lógica de contexto (como hace Madeline), permite resolver pares ambiguos sumando las probabilidades de `0`/`O` y `1`/`I` y decidiendo según lo escrito previamente.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre el fichero TorchScript exportado y el split de test de EMNIST (89.264 imágenes):

| Métrica | Resultado |
|---|---|
| Acierto global (todas las imágenes) | 93,2% (83.157 de 89.264) |
| Acierto en dígitos | 94,5% |
| Acierto en mayúsculas | 90,8% |
| Media por las 36 clases | 95,3% |
| Acierto agrupando `0`/`O` y `1`/`I` como una sola forma | 97,7% |
| Validación en época 11 (global) | 93,4% |
| Validación en época 11 (media por clase) | 95,5% |

Errores más frecuentes (sobre el total de 6.106 fallos, dos tercios corresponden a los pares `0`/`O` y `1`/`I`):

| Escrito | Leído como | Frecuencia |
|---|---|---|
| `O` | `0` | 38,2% de las `O` |
| `I` | `1` | 36,9% de las `I` |
| `0` | `O` | 19,3% de los `0` |
| `1` | `I` | 9,7% de los `1` |
| `2` | `Z` | 8,0% de los `2` |
| `5` | `S` | 4,8% de los `5` |
| `S` | `5` | 3,8% de las `S` |
| `0` | `D` | 2,2% de los `0` |
| `4` | `Y` | 2,0% de los `4` |
| `6` | `G` | 1,7% de los `6` |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para una sola imagen; el modelo ocupa 94,9 MB en disco y 23,6 millones de parámetros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; para lotes grandes, una RTX 3060 o superior es suficiente. En servidor, A100 o H100 no aportan ventaja relevante por el tamaño reducido del modelo.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una GPU integrada moderna; también en CPU con latencia aceptable.
- Despliegue en Android con PyTorch Mobile (`org.pytorch:pytorch_android:2.1.0`); en Python con `torch.jit.load`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento tardó 107 segundos por época en una GPU de Colab, lo que da una idea del orden de magnitud del coste de una pasada completa sobre 108.000 imágenes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, la model card cita el paper de EMNIST (arXiv:1702.05373) y el de ResNet (arXiv:1512.03385) como base metodológica, pero no incluye comparaciones numéricas con otros clasificadores de caracteres manuscritos. Los campos de parámetros, contexto, rendimiento y licencia de alternativas se indican como no disponibles.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madeline Handwriting Recognition | 23,6 M | no aplica | 93,2% test EMNIST | no disponible | Hugging Face, TorchScript |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo reconoce un carácter por imagen: no segmenta palabras ni frases; la segmentación debe hacerla la aplicación.
- Confusión estructural entre `0`/`O` y `1`/`I`: dos tercios de los errores en test corresponden a estos pares. Sin lógica de contexto, la precisión efectiva cae respecto al 93,2% global.
- Confusiones adicionales documentadas: `2`/`Z`, `5`/`S`, `0`/`D`, `4`/`Y` y `6`/`G`.
- Sensible al preprocesado: espera caracteres de 20-24 píxeles sobre 28, centrados, con trazo de 2-3 píxeles y bordes suaves, y el píxel más fuerte a 1. Desviarse de este formato degrada el rendimiento.
- Las puntuaciones de salida no son probabilidades; requieren softmax. Por el label smoothing, un acierto seguro ronda 0,9, no 1,0.
- Solo mayúsculas y dígitos: no reconoce minúsculas, signos de puntuación ni caracteres no latinos.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Modelo de primera versión (2026-11-28) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción fuera de la aplicación Madeline.
- Riesgo de alucinación en sentido estricto no aplica (es un clasificador cerrado), pero sí de clasificación errónea con alta confianza en formas ambiguas.
- No hay información sobre sesgos por estilo de escritura, demografía o calidad del trazo más allá de los datos de EMNIST.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denizkaryaacikbas/Madeline-Handwriting-Recognition-Model
- Repositorio de la aplicación Madeline: https://github.com/denizkarya1999/Madeline
- Paper de EMNIST: https://arxiv.org/abs/1702.05373
- Paper de ResNet (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
