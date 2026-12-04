# fastforks/mediapipe-hand

## Resumen

MediaPipe Hand Landmarker es el modelo de detección de manos en dos etapas de la API MediaPipe Tasks de Google, empaquetado y distribuido por el proyecto fastforks como un runner portable en PyTorch. El sistema combina un detector de palmas (entrada 192 x 192, anclas SSD sobre los mapas de stride 8 y 16, NMS ponderado) que localiza siete keypoints de la palma, y una red de landmarks (recorte de 224 x 224) que devuelve 21 puntos de la mano junto con una puntuación de presencia. El recorte de cada palma se escala 2,6 veces su lado mayor, se desplaza hacia los dedos y se rota según la dirección muñeca-dedo corazón.

La relevancia de esta ficha no está en el modelo en sí, sino en el port: fastforks lee los dos grafos TFLite del bundle original y los ejecuta como operadores torch nativos, sin necesidad de runtime TFLite, con exportación ONNX disponible mediante `module()`. Esto permite integrar el pipeline en stacks PyTorch existentes, aprovechar CUDA y `torch.compile`, y desplegar sobre GPUs modernas con latencias muy inferiores a la implementación original.

Este repositorio es únicamente la model card: no aloja pesos. fastforks descarga los pesos del autor desde los enlaces indicados y verifica su integridad mediante SHA-256. La tarea declarada es pose (detección de keypoints), con tier "stable" y backend `portable`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector de palmas (SSD con anclas sobre mapas de stride 8/16) + red de landmarks sobre recorte rotado |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, una imagen por llamada) |
| Tipos de cuantización | fp16 (por defecto en GPU), fp32; pesos originales en float16 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | TFLite originales (`hand_landmarker.task`), ejecutados como operadores torch; exportable a ONNX |

## Arquitectura y entrenamiento

El pipeline consta de dos redes convolucionales. La primera, el detector de palmas, recibe una imagen de 192 x 192 y produce anclas SSD sobre los mapas de características de stride 8 y 16, con supresión no máxima ponderada para quedarse con las palmas candidatas, cada una con siete keypoints. La segunda, la red de landmarks, recibe un recorte de 224 x 224 de cada palma —escalado 2,6 veces el lado mayor, desplazado hacia los dedos y rotado según el eje muñeca-dedo corazón— y devuelve 21 landmarks junto con una probabilidad de presencia de mano. El port de fastforks reproduce la detección, los recortes rotados y la proyección siguiendo los grafos de Tasks.

El entrenamiento corrió a cargo de Google con imágenes propias: aproximadamente 30.000 fotos reales anotadas con 21 landmarks, complementadas con renders sintéticos de manos. No se trata de un dataset público. No se documentan en la información disponible detalles sobre RLHF, DPO ni fases de ajuste posteriores, algo esperable en un modelo de visión por keypoints. La innovación técnica destacable es el runner portable: ejecuta los dos grafos TFLite como operadores torch planos, sin runtime TFLite, y expone la red de landmarks como módulo exportable a ONNX.

## Capacidades

- Detección de manos en imágenes RGB con 21 landmarks por mano en píxeles de la imagen de entrada (coordenadas x, y).
- Puntuación de confianza por keypoint y probabilidad de presencia de mano.
- Detección de palmas con siete keypoints previa al refinamiento de landmarks.
- Procesamiento de una caja por persona, con salida de keypoints y scores por cada persona detectada.
- Ejecución sobre CUDA con fp16 por defecto y fp32 opcional.
- Exportación ONNX de la red de landmarks mediante `module()`.
- Compatibilidad con `torch.compile` (acelera de 3,07 ms a 1,18 ms en el caso medido).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Control por gestos en tiempo real: con 3,10 ms por fotograma en el backend portable sobre una RTX 5060 Ti, el pipeline es apto para interactuar con interfaces mediante gestos de la mano en aplicaciones de escritorio o juegos.
- Análisis ergonómico y de postura manual: los 21 landmarks permiten medir ángulos de dedos y muñeca en fotografías de trabajadores para evaluar riesgos posturales en entornos industriales.
- Rehabilitación y seguimiento clínico: el modelo puede cuantificar el rango de movimiento de la mano en sesiones de fisioterapia comparando posiciones de landmarks entre capturas.
- Realidad aumentada y filtros: la detección de palma y los landmarks permiten anclar objetos virtuales a la mano en aplicaciones de RA, con la ventaja de ejecutarse dentro de un stack PyTorch.
- Automatización de UX en capturas de pantalla: detección de manos en imágenes de producto o demos para recortar, etiquetar o censurar regiones de forma automática.
- Preprocesado para reconocimiento de lenguaje de signos: los 21 keypoints por mano sirven como entrada compacta a un clasificador posterior de secuencias de signos.
- Integración en pipelines de visión existentes: al ser exportable a ONNX y ejecutable con operadores torch, se puede insertar en un grafo mayor de preprocesado sin añadir el runtime TFLite.

## Benchmarks y rendimiento

Rendimiento medido sobre NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120), torch 2.14.1+cu130, fastforks 7c774f5fe, 2026-11-30. "Original" es el código de Google en la precisión del port (fp16).

| Métrica | Original | Portable |
|---|---|---|
| Tiempo por imagen (1080x1920, foto de manos) | 27,8 ms | 3,10 ms |
| Memoria pico (MiB, asignada / reservada) | no disponible | 106 / 180 |
| Carga del modelo (s) | 0,04 | 0,43 |
| Primera llamada (s) | 0,03 | 0,00 |
| Tiempo con `torch.compile` (640x960) | no disponible | 1,18 ms |
| Tiempo portable sin compilar (640x960) | no disponible | 3,07 ms |

Precisión sobre COCO-WholeBody val2017 (manos de al menos 64 px, imagen completa de entrada; error / tamaño de caja %, keypoints dentro del 10 % %, manos encontradas %):

| Variante | Original fp32 | Portable | Portable fp32 |
|---|---|---|---|
| mediapipe-hand-landmarker | 13,98 / 63,3 / 65,9 | 13,60 / 63,4 / 66,5 | 13,59 / 63,5 / 66,5 |

Paridad con el código original: en CPU con float32, diferencia máxima absoluta <= 0,2; en GPU con float16, diferencia media <= 0,08 y p99 <= 0,3 sobre los keypoints de salida. TensorRT no es compatible con este port: falla por exportación de torch del ejecutor genérico de TFLite.

## Requisitos de hardware

- VRAM estimada: 106 MiB asignados y 180 MiB reservados en el pico para el caso medido a 1080x1920 en fp16; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el benchmark de referencia usa una RTX 5060 Ti de 16 GB. También funciona en CPU en float32.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos ~0,5 GB de VRAM libre; no se requieren A100 ni H100.
- Opciones de despliegue: librería fastforks (`pose.load`), exportación ONNX mediante `module()`, `torch.compile` para acelerar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 3,10 ms por imagen de 1080x1920 en portable fp16; 1,18 ms con `torch.compile` a 640x960. Entrada de hasta 3000x4000 probada (0,4 GiB pico). Procesa una imagen por llamada (batch 1) y sin tracking entre fotogramas.

## Comparativa con modelos similares

| Modelo | Tipo | Keypoints | Entrada | Licencia | Ejecución |
|---|---|---|---|---|---|
| MediaPipe Hand Landmarker (fastforks) | Detección de manos en dos etapas | 21 por mano | Cualquier H x W >= 32, múltiplo de 32 | Apache-2.0 | PyTorch, ONNX, CUDA |
| MediaPipe Hand Landmarker (original Google) | Detección de manos en dos etapas | 21 por mano (+ z, world landmarks, handedness) | Fija según grafo | Apache-2.0 | Runtime TFLite |
| MediaPipe Pose Landmarker | Detección de pose corporal | 33 por persona | Fija según grafo | Apache-2.0 | Runtime TFLite |
| YOLO-pose (variantes) | Detección de pose de una etapa | 17 por persona | Configurable | GPL/AGPL según variante | PyTorch, ONNX, TensorRT |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada más allá de la comparación directa original vs. portable ya recogida.

## Limitaciones y advertencias

- `module()` exporta solo la red de landmarks sobre recortes; la detección de palmas, los recortes y la proyección quedan fuera del grafo exportado.
- Solo devuelve coordenadas x, y: no incluye la profundidad relativa z, los world landmarks métricos ni la lateralidad izquierda/derecha de la API Tasks.
- Procesa una imagen por llamada (batch 1) y no hace tracking: cada llamada ejecuta el detector de palmas completo, a diferencia del modo VIDEO de Tasks, que reutiliza las manos del fotograma anterior.
- TensorRT no es compatible con el port: la exportación de torch del ejecutor genérico de TFLite falla.
- El repositorio no aloja pesos; depende de enlaces externos de Google para descargarlos, lo que introduce un punto de fallo en la cadena de suministro (mitigado por verificación SHA-256).
- El modelo original se entrenó con unas 30.000 imágenes reales y renders sintéticos de Google, no con un dataset público; no se documentan sesgos específicos, pero cabe esperar sesgos de dominio en condiciones de iluminación, tono de piel y oclusiones no representadas.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí puede producir falsos positivos de palma en texturas con patrones similares a manos.
- Licencia Apache-2.0 para código y pesos, con uso comercial permitido; conviene revisar los términos del paquete de investigación de fastforks antes de otros usos.
- Para producción, la ausencia de tracking implica mayor coste computacional en vídeo frente a la API Tasks original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/mediapipe-hand
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de MediaPipe (commit cad7f3ab99eb): https://github.com/google-ai-edge/mediapipe
- Pesos originales (`hand_landmarker.task`): https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
- Ficha de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Definición del modelo en `card.toml`: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/pose/models/mediapipe_hand/card.toml
- Licencia original de MediaPipe: https://github.com/google-ai-edge/mediapipe/blob/cad7f3ab99ebf175947e40c5252c642612aae927/LICENSE
