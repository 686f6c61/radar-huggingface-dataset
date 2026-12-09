# DeKUT-DSAIL/cakd-coco-2d-pose

## Resumen

cakd-coco-2d-pose es una familia de modelos de estimación de pose 2D en imágenes (detección de keypoints) publicada por DeKUT-DSAIL en Hugging Face. Se compone de tres variantes (`small`, `medium` y `large`) que combinan un backbone convolucional propio (`CustomSmallCNN`) con una cabeza de regresión de keypoints `RTMCCHead`, siguiendo el enfoque top-down característico de la familia RTMPose. El modelo detecta los 17 keypoints del esqueleto COCO (nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos) sobre un recorte RGB de 192x256 píxeles.

La relevancia de esta publicación reside en su extrema ligereza: la variante por defecto (`medium`) tiene solo 4,15 millones de parámetros y 0,402 GFLOPs, y la mayor (`large`) no supera los 6,69 millones de parámetros con 0,689 GFLOPs. A pesar de ello, alcanza un AP de 69,05 % en COCO para la variante media y 71,51 % para la grande, lo que la sitúa en un rango competitivo para despliegues en dispositivos con recursos limitados. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y se acompaña de un script de inferencia en PyTorch puro (`pose.py`) que no depende de frameworks de pose externos. No se han publicado datos sobre idiomas ni sobre el proceso de entrenamiento más allá del dataset COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN personalizada (`CustomSmallCNN`) + cabeza `RTMCCHead` (top-down) |
| Parametros totales | 2,30 M (`small`), 4,15 M (`medium`), 6,69 M (`large`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 192x256 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline top-down de dos etapas: primero se recorta la región de la persona y después se estiman los keypoints sobre ese recorte de 192x256 píxeles. El backbone es una CNN propia denominada `CustomSmallCNN`, a la que se añade la cabeza `RTMCCHead`, un diseño de regresión de keypoints con atención espacial y ramas de clasificación y regresión coordinadas, habitual en la familia RTMPose. La normalización de entrada usa media `[123.675, 116.28, 103.53]` y desviación típica `[58.395, 57.12, 57.375]`.

El entrenamiento se realizó sobre el dataset COCO, según declara la model card. No se especifican el número de tokens (no aplica), el volumen exacto de imágenes, la composición del dataset ni si hubo fases de ajuste fino, RLHF o DPO. Tampoco se detalla la estrategia de aumento de datos ni la función de pérdida. La innovación técnica destacable es la relación entre precisión y coste computacional: la variante `large` logra 71,51 % de AP con solo 0,689 GFLOPs, lo que la hace apta para inferencia en tiempo real en hardware modesto.

## Capacidades

- Estimación de pose 2D de una persona sobre recortes RGB de 192x256 píxeles.
- Detección de los 17 keypoints del esqueleto COCO: nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos.
- Salida de coordenadas de keypoints y puntuaciones de confianza por punto.
- Tres variantes de tamaño (`small`, `medium`, `large`) seleccionables en tiempo de carga.
- Función auxiliar `draw_pose` para renderizar el esqueleto COCO con paleta de colores sobre la imagen original.
- Inferencia en PyTorch puro sin dependencias de frameworks de pose de terceros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Análisis deportivo automatizado: el modelo puede estimar la postura de un atleta en cada fotograma de un vídeo de entrenamiento y calcular ángulos articulares para evaluar la técnica, gracias a su bajo coste (0,402 GFLOPs en la variante media) que permite procesar secuencias a alta frecuencia.
- Seguridad y ergonomía en el puesto de trabajo: integrado en una cámara fija, detecta posturas forzadas o repetitivas de los trabajadores y genera alertas cuando los ángulos de hombros, codos o rodillas superan umbrales ergonómicos.
- Rehabilitación y fisioterapia: el modelo registra la ejecución de ejercicios por parte del paciente y compara los keypoints con una plantilla de referencia para dar retroalimentación correctiva en tiempo real.
- Animación y captura de movimiento de bajo coste: a partir de una webcam o de vídeo grabado con un móvil, se extraen los keypoints y se trasladan a un rig 2D o 3D para animación de personajes sin necesidad de trajes de captura.
- Control de calidad en fabricación: verificación de la postura de operarios en líneas de montaje para detectar gestos inseguros o incumplimientos de protocolo, desplegando la variante `small` en dispositivos embebidos.
- Investigación en visión por computador: modelo de referencia ligero para experimentos de estimación de pose con recursos limitados, útil para ablaciones y comparaciones con RTMPose u otros modelos top-down.
- Aplicaciones de realidad aumentada: superposición de efectos o filtros que siguen el esqueleto del usuario en tiempo real en dispositivos móviles, donde el reducido tamaño del modelo (2,30 M de parámetros en `small`) facilita la ejecución en el dispositivo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre COCO (entrada 192x256):

| Variante | Parametros | GFLOPs | AP | AP50 | AP75 | AR |
|---|---|---|---|---|---|---|
| `small` | 2,30 M | 0,194 | 63,62 % | 88,47 % | 71,17 % | 66,62 % |
| `medium` (por defecto) | 4,15 M | 0,402 | 69,05 % | 90,62 % | 76,57 % | 71,96 % |
| `large` | 6,69 M | 0,689 | 71,51 % | 91,58 % | 78,58 % | 74,27 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (RTMPose, YOLO-Pose, etc.) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las variantes; el modelo completo en safetensors ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece holgura para procesar vídeo en tiempo real.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 2050 y similares, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: inferencia nativa en PyTorch mediante el script `pose.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada; los GFLOPs (0,194 a 0,689) sugieren latencias de milisegundos en GPU de gama media, pero no se confirma con mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, la familia se sitúa en la categoría de estimadores top-down ligeros, comparable en filosofía a RTMPose (de la que toma la cabeza `RTMCCHead`), pero no se dispone de cifras de parámetros, contexto ni rendimiento de esos modelos en esta ficha, por lo que no se incluye tabla comparativa.

| Modelo | Parametros | Contexto | AP (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cakd-coco-2d-pose (large) | 6,69 M | no aplica | 71,51 % | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo top-down: requiere que la región de la persona haya sido recortada previamente; no detecta personas por sí mismo ni gestiona escenas con múltiples personas sin un detector externo.
- Entrenado exclusivamente sobre COCO; puede degradarse en dominios distintos (imágenes médicas, deportes extremos, iluminación no convencional) sin ajuste fino.
- Resolución de entrada fija de 192x256 píxeles: keypoints en personas muy pequeñas o muy grandes respecto al recorte pueden perder precisión.
- No se han documentado sesgos demográficos ni análisis de equidad; como todo modelo entrenado en COCO, puede presentar diferencias de precisión según complexión, ropa o etnia.
- Riesgo de falsos positivos en keypoints ocluidos: las puntuaciones de confianza deben usarse para filtrar detecciones poco fiables en producción.
- No hay información sobre cuantización ni sobre optimizaciones para despliegue en dispositivos móviles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la fecha de creación del repositorio (2026-12-03) y el reducido número de descargas (37) indican que se trata de una publicación reciente y poco validada por la comunidad.
- No se han publicado resultados de benchmarks frente a alternativas, por lo que la comparación de rendimiento debe hacerse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeKUT-DSAIL/cakd-coco-2d-pose
- Repositorio de pesos y script de inferencia: incluido en el propio repositorio de Hugging Face (carpeta `models/` y archivo `pose.py`)
- Dataset COCO: https://cocodataset.org
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web realizada.
