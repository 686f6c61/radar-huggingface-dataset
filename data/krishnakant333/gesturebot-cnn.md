# KrishnaKant333/gesturebot-cnn

## Resumen

GestureBot CNN es un modelo de visión por computador desarrollado por KrishnaKant333 (usuario de Hugging Face) para clasificar seis gestos de la mano y traducirlos a comandos de un robot simulado. Forma parte de un sistema de control de robots por visión construido con PyTorch, OpenCV, FastAPI y Next.js, y el repositorio documenta la evolución del sistema desde la versión V5 hasta la V6.

El modelo es una red neuronal convolucional (CNN) propia, denominada GestureCNN, que recibe imágenes RGB de 128 × 128 píxeles y devuelve una de seis clases: `stop`, `backward`, `forward`, `left`, `right` y `neutral`. La V6 cuenta con 914.566 parámetros y una capa de pooling adaptativo de 4 × 4 que preserva información espacial, lo que permite distinguir gestos visualmente parecidos (como uno, dos o tres dedos alzados) que la V5 confundía.

Aunque la precisión reportada en el conjunto de test es del 99,67 %, el propio autor advierte de que la generalización en entornos reales no está establecida y de que el modelo es experimental y no está certificado para controlar robots físicos. Es un proyecto de carácter didáctico y de investigación temprana, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN personalizada (GestureCNN) |
| Parametros totales | 914.566 (V6); 386.566 (V5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 128 × 128 × 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) |

Datos adicionales de la arquitectura: entrada de 3 canales RGB, 6 clases de salida, bloques convolucionales de 32 → 64 → 128 → 256 canales en la V6, pooling adaptativo de 4 × 4 (frente a 1 × 1 en V5) y clasificador totalmente conectado con dropout. Función de pérdida: Cross Entropy Loss. Optimizador: Adam. Entrenamiento realizado en CPU.

## Arquitectura y entrenamiento

GestureCNN es una red convolucional pura (no transformer, no MoE ni SSM) orientada a clasificación de imágenes. La V6 amplía la V5 con bloques de 32, 64, 128 y 256 canales y cambia el pooling adaptativo de 1 × 1 a 4 × 4, conservando más información espacial antes del clasificador. Esta modificación es la responsable del salto de precisión: la V5 con pooling global tendía a colapsar las diferencias finas entre gestos direccionales, mientras que la V6 las mantiene.

El conjunto de datos es propio y se recogió manualmente: 6.600 imágenes, 1.100 por clase y seis clases, repartidas en 4.200 de entrenamiento (sesiones 1–7), 1.800 de validación (sesiones 8–10) y 600 de test (sesión 11). La división se hizo por sesión de grabación para evitar fugas de imágenes de la misma sesión entre particiones. Las grabaciones se realizaron en una habitación de residencia estudiantil con variaciones de posición de la mano, distancia, iluminación y condiciones de grabación. No se menciona uso de RLHF, DPO ni aprendizaje por refuerzo; es entrenamiento supervisado estándar con Cross Entropy Loss y optimizador Adam.

## Capacidades

- Clasificación de imágenes en seis clases de gestos de la mano: palma abierta (`stop`), puño cerrado (`backward`), un dedo alzado (`forward`), dos dedos (`left`), tres dedos (`right`) y ausencia de gesto (`neutral`).
- Traducción directa de cada clase a un comando de robot: STOP, BACKWARD, FORWARD, LEFT, RIGHT y STOP (para `neutral`).
- Integración con un pipeline de visión: el README indica un preprocesado concreto (redimensionado a 128 × 128, conversión BGR a RGB, normalización a [0, 1] con media 0,5 y desviación estándar 0,5).
- Inferencia en CPU mediante PyTorch; el checkpoint se carga con `torch.load(..., map_location="cpu", weights_only=True)`.
- Forma parte de un sistema mayor con OpenCV (captura), FastAPI (servicio) y Next.js (interfaz), orientado a simulación de robots.

## Casos de uso

- Control de un robot simulado: el modelo recibe fotogramas de una cámara y traduce el gesto detectado en una de las cinco órdenes del robot. Es el caso equivalente al diseño original del proyecto y encaja con su arquitectura ligera.
- Prototipos educativos de robótica: en un aula o taller, el modelo sirve para enseñar clasificación de imágenes con PyTorch, desde la captura del dataset hasta el despliegue con FastAPI.
- Interfaces sin contacto en entornos controlados: como demostrador de interacción gestual con pantallas o simuladores, siempre que la iluminación y el fondo se parezcan a los del dataset.
- Base para proyectos de visión robótica más amplios: el repositorio documenta una comparativa V5/V6 que sirve como caso de estudio de cómo el pooling adaptativo afecta a la precisión en clases visualmente similares.
- Evaluación comparativa de arquitecturas CNN: con 386.566 y 914.566 parámetros en dos versiones, permite medir el compromiso entre capacidad y precisión en una tarea de clasificación de 6 clases.
- Pruebas de integración de un sistema CPG (captura, inferencia, acción): permite validar el bucle completo cámara → OpenCV → PyTorch → FastAPI → robot simulado antes de añadir componentes más pesados.
- Benchmark de pipelines de visión en tiempo cuasi-real: la V6 es lo bastante pequeña para inferencia en CPU, lo que permite medir latencia en máquinas sin GPU.

## Benchmarks y rendimiento

Resultados de evaluación sobre 600 imágenes de test de la sesión 11 (no vista en entrenamiento):

| Metrica | V5 | V6 |
|---|---|---|
| Precision_global (accuracy) | 60,50 % | 99,67 % |
| F1 macro | no disponible | 99,67 % |
| Aciertos / errores | no disponible | 598 / 2 |

Informe de clasificación de la V6:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| STOP | 1,00 | 1,00 | 1,00 |
| BACKWARD | 1,00 | 1,00 | 1,00 |
| FORWARD | 1,00 | 0,99 | 0,99 |
| LEFT | 0,98 | 1,00 | 0,99 |
| RIGHT | 1,00 | 0,99 | 0,99 |
| NEUTRAL | 1,00 | 1,00 | 1,00 |

Los dos errores de la V6 fueron un `forward` predicho como `left` y un `right` predicho como `left`.

Informe de clasificación de la V5:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| STOP | 0,56 | 0,89 | 0,68 |
| BACKWARD | 0,89 | 0,68 | 0,77 |
| FORWARD | 0,56 | 0,56 | 0,56 |
| LEFT | 0,35 | 0,27 | 0,30 |
| RIGHT | 0,29 | 0,24 | 0,26 |
| NEUTRAL | 0,96 | 0,99 | 0,98 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 914.566 parámetros en la V6, por lo que ocupa unos pocos megabytes en memoria (el repositorio completo mide 0,0 GB según Hugging Face). Cabe de sobra en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se requiere GPU; el entrenamiento se realizó en CPU. Para inferencia basta cualquier CPU moderna, y cualquier GPU consumer (por ejemplo, una RTX 3060 o superior) acelera la inferencia sin problema.
- Cabe en consumer GPU: sí, en todas las gamas actuales, incluida GPU integrada.
- Opciones de despliegue: PyTorch nativo sobre CPU; el README muestra la carga con `torch.load(..., map_location="cpu", weights_only=True)` y la integración con FastAPI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a una CNN de este tamaño).
- Latencia y throughput estimados: no disponibles. El README menciona que la estabilidad y latencia de la predicción en tiempo real son áreas de mejora, pero no aporta cifras.

## Comparativa con modelos similares

No hay modelos comparables documentados en la información proporcionada. La tabla inferior recoge únicamente la comparativa interna entre versiones del mismo proyecto:

| Modelo | Parametros | Contexto / entrada | Accuracy en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GestureBot CNN V5 | 386.566 | imagen RGB 128 × 128 | 60,50 % | MIT | Repositorio Hugging Face |
| GestureBot CNN V6 | 914.566 | imagen RGB 128 × 128 | 99,67 % | MIT | Repositorio Hugging Face |
| Alternativas comerciales o académicas de clasificación de gestos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La precisión del 99,67 % procede de una única sesión de grabación (sesión 11) realizada en un entorno concreto (habitación de residencia). La generalización a otros fondos, iluminaciones, cámaras, orientaciones y personas no está establecida.
- El propio autor indica que no se ha validado la generalización en el mundo real y que el modelo no está certificado para controlar robots físicos.
- El conjunto de datos procede de una sola ubicación y probablemente de un número limitado de personas; no se documenta diversidad de tonos de piel, tamaños de mano ni proporciones anatómicas.
- Riesgo de falsos positivos en clase `neutral`: el modelo puede confundir personas visibles que no están gesticulando con un gesto activo, lo que en robótica es un riesgo de seguridad.
- No hay información sobre sesgos demográficos, rendimiento en condiciones adversas ni estabilidad temporal de la predicción.
- El repositorio incluye pesos (`.pth`) que requieren definir la arquitectura en código externo (`ml.models.gesture_cnn`) para cargarse; no hay pesos en formato GGUF, ONNX ni safetensors, lo que dificulta la portabilidad.
- El nombre del módulo `ml.models.gesture_cnn` no está incluido en el repositorio del modelo, por lo que la carga requiere reconstruir la arquitectura manualmente a partir del README.
- El preprocesado es obligatorio y específico (resize 128 × 128, RGB, normalización con media 0,5 y desviación 0,5); cualquier desviación provoca degradación severa.
- Licencia MIT: uso comercial permitido sin restricciones significativas, siempre que se incluya la atribución y el aviso de copyright.
- Es un modelo experimental con 0 descargas y 0 likes en el momento de la ficha; la madurez y el mantenimiento del proyecto no están garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KrishnaKant333/gesturebot-cnn
- No se han encontrado enlaces adicionales (papers, blogs, repositorios, demos) en la información proporcionada.
